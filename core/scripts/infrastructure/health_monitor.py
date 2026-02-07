#!/usr/bin/env python3
"""
Health Monitor - Monitor VPS health status

Usage:
    python health_monitor.py              # Check all VPS
    python health_monitor.py expenseiq    # Check specific VPS
    python health_monitor.py --quick      # Quick check (endpoints only)
    python health_monitor.py --json       # Output as JSON
"""

import argparse
import json
import subprocess
import sys
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional
from urllib.request import urlopen, Request
from urllib.error import URLError
import os

# VPS Configuration
VPS_CONFIG = {
    "expenseiq": {
        "name": "ExpenseIQ",
        "ip": "72.61.47.86",
        "health_endpoint": "/health",
        "port": 8000,
        "ssh_user": "root",
        "app_dir": "/apps/expenseiq",
        "password_env": "HOSTINGER_EXPENSEIQ_PASSWORD",
    },
    "kpi": {
        "name": "KPI Dashboard",
        "ip": "72.62.9.247",
        "health_endpoint": "/health/",
        "port": 80,
        "ssh_user": "root",
        "app_dir": "/apps/redecomunita",
        "password_env": "HOSTINGER_KPI_PASSWORD",
    },
    "portfolio": {
        "name": "Portfolio Suite",
        "ip": "69.62.98.94",
        "health_endpoint": "/health",
        "port": 443,
        "ssh_user": "root",
        "app_dir": "/opt/projects/portfolio-suite",
        "password_env": "HOSTINGER_PORTFOLIO_PASSWORD",
        "use_domain": "api.lucasbiason.com",
    },
}


@dataclass
class HealthResult:
    """Health check result for a VPS."""
    name: str
    ip: str
    status: str  # OK, WARN, ERROR
    health_ok: bool
    containers_running: Optional[int] = None
    containers_total: Optional[int] = None
    disk_usage_percent: Optional[int] = None
    last_error: Optional[str] = None
    response_time_ms: Optional[int] = None
    checked_at: str = ""

    def __post_init__(self):
        if not self.checked_at:
            self.checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def check_health_endpoint(config: dict, timeout: int = 10) -> tuple[bool, Optional[int]]:
    """Check if health endpoint is responding."""
    try:
        if config.get("use_domain"):
            url = f"https://{config['use_domain']}{config['health_endpoint']}"
        else:
            protocol = "https" if config["port"] == 443 else "http"
            port_str = "" if config["port"] in [80, 443] else f":{config['port']}"
            url = f"{protocol}://{config['ip']}{port_str}{config['health_endpoint']}"

        import time
        start = time.time()

        req = Request(url, headers={"User-Agent": "HealthMonitor/1.0"})
        with urlopen(req, timeout=timeout) as response:
            response_time = int((time.time() - start) * 1000)
            return response.status == 200, response_time
    except URLError as e:
        return False, None
    except Exception as e:
        return False, None


def check_containers_ssh(config: dict) -> tuple[Optional[int], Optional[int]]:
    """Check container status via SSH (requires key auth)."""
    try:
        cmd = [
            "ssh", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=5",
            f"{config['ssh_user']}@{config['ip']}",
            f"cd {config['app_dir']} && docker compose ps --format json 2>/dev/null || docker-compose ps --format json 2>/dev/null"
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)

        if result.returncode == 0 and result.stdout.strip():
            lines = [l for l in result.stdout.strip().split('\n') if l.strip()]
            total = len(lines)
            running = 0
            for line in lines:
                try:
                    container = json.loads(line)
                    if container.get("State") == "running" or "running" in container.get("Status", "").lower():
                        running += 1
                except:
                    if "running" in line.lower():
                        running += 1
            return running, total
    except subprocess.TimeoutExpired:
        pass
    except Exception:
        pass
    return None, None


def check_disk_usage_ssh(config: dict) -> Optional[int]:
    """Check disk usage via SSH."""
    try:
        cmd = [
            "ssh", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=5",
            f"{config['ssh_user']}@{config['ip']}",
            "df -h / | tail -1 | awk '{print $5}' | tr -d '%'"
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)

        if result.returncode == 0 and result.stdout.strip():
            return int(result.stdout.strip())
    except:
        pass
    return None


def get_last_error_ssh(config: dict) -> Optional[str]:
    """Get last error from logs via SSH."""
    try:
        cmd = [
            "ssh", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=5",
            f"{config['ssh_user']}@{config['ip']}",
            f"cd {config['app_dir']} && docker compose logs --tail=50 2>/dev/null | grep -i error | tail -1"
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)

        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()[:200]  # Truncate long errors
    except:
        pass
    return None


def check_vps(vps_id: str, quick: bool = False) -> HealthResult:
    """Perform full health check on a VPS."""
    config = VPS_CONFIG[vps_id]

    # Health endpoint check
    health_ok, response_time = check_health_endpoint(config)

    # Quick mode - only check endpoint
    if quick:
        return HealthResult(
            name=config["name"],
            ip=config["ip"],
            status="OK" if health_ok else "ERROR",
            health_ok=health_ok,
            response_time_ms=response_time,
        )

    # Full check with SSH
    containers_running, containers_total = check_containers_ssh(config)
    disk_usage = check_disk_usage_ssh(config)
    last_error = get_last_error_ssh(config) if not health_ok else None

    # Determine status
    status = "OK"
    if not health_ok:
        status = "ERROR"
    elif disk_usage and disk_usage >= 80:
        status = "WARN"
    elif containers_running and containers_total and containers_running < containers_total:
        status = "WARN"

    return HealthResult(
        name=config["name"],
        ip=config["ip"],
        status=status,
        health_ok=health_ok,
        containers_running=containers_running,
        containers_total=containers_total,
        disk_usage_percent=disk_usage,
        last_error=last_error,
        response_time_ms=response_time,
    )


def format_result(result: HealthResult) -> str:
    """Format a single health result for display."""
    status_icon = {"OK": "[OK]", "WARN": "[WARN]", "ERROR": "[ERR]"}[result.status]
    lines = [f"{status_icon} {result.name} ({result.ip})"]

    if result.containers_total is not None:
        lines.append(f"  - Containers: {result.containers_running}/{result.containers_total} running")

    health_str = "OK" if result.health_ok else "FAILED"
    if result.response_time_ms:
        health_str += f" ({result.response_time_ms}ms)"
    lines.append(f"  - Health: {health_str}")

    if result.disk_usage_percent is not None:
        disk_warn = " (!)" if result.disk_usage_percent >= 80 else ""
        lines.append(f"  - Disk: {result.disk_usage_percent}% used{disk_warn}")

    if result.last_error:
        lines.append(f"  - Last Error: {result.last_error}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Monitor VPS health status")
    parser.add_argument("vps", nargs="?", choices=list(VPS_CONFIG.keys()), help="Specific VPS to check")
    parser.add_argument("--quick", action="store_true", help="Quick check (endpoints only)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    # Determine which VPS to check
    vps_list = [args.vps] if args.vps else list(VPS_CONFIG.keys())

    results = []
    for vps_id in vps_list:
        result = check_vps(vps_id, quick=args.quick)
        results.append(result)

    # Output
    if args.json:
        print(json.dumps([asdict(r) for r in results], indent=2))
    else:
        print("=" * 50)
        print(f"VPS HEALTH CHECK - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} (GMT-3)")
        print("=" * 50)
        print()

        for result in results:
            print(format_result(result))
            print()

        # Summary
        ok_count = sum(1 for r in results if r.status == "OK")
        warn_count = sum(1 for r in results if r.status == "WARN")
        err_count = sum(1 for r in results if r.status == "ERROR")

        print("-" * 50)
        print(f"Summary: {ok_count} OK | {warn_count} WARN | {err_count} ERROR")

        # Exit code
        if err_count > 0:
            sys.exit(2)
        elif warn_count > 0:
            sys.exit(1)
        sys.exit(0)


if __name__ == "__main__":
    main()
