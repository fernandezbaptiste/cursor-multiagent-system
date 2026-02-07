#!/usr/bin/env python3
"""
Database Backup - Backup databases from VPS servers

Usage:
    python db_backup.py              # Backup all VPS
    python db_backup.py expenseiq    # Backup specific VPS
    python db_backup.py --list       # List existing backups
    python db_backup.py --cleanup    # Remove old backups (keep 7 days)
"""

import argparse
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path
import json

# VPS Configuration
VPS_CONFIG = {
    "expenseiq": {
        "name": "ExpenseIQ",
        "ip": "72.61.47.86",
        "ssh_user": "root",
        "app_dir": "/apps/expenseiq",
        "db_container": "expenseiq-db",
        "db_user": "postgres",
        "db_name": "expenseiq",
        "backup_cmd": "pg_dump",
    },
    "kpi": {
        "name": "KPI Dashboard",
        "ip": "72.62.9.247",
        "ssh_user": "root",
        "app_dir": "/apps/redecomunita",
        "db_container": "redecomunita-db",
        "db_user": "postgres",
        "db_name": "redecomunita",
        "backup_cmd": "pg_dump",
    },
    "portfolio": {
        "name": "Portfolio Suite",
        "ip": "69.62.98.94",
        "ssh_user": "root",
        "app_dir": "/opt/projects/portfolio-suite",
        "db_container": "portfolio-db",
        "db_user": "postgres",
        "db_name": "portfolio",
        "backup_cmd": "pg_dump",
    },
}

# Backup settings
BACKUP_DIR = Path.home() / "backups" / "vps-databases"
RETENTION_DAYS = 7


def ensure_backup_dir():
    """Ensure backup directory exists."""
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    return BACKUP_DIR


def run_ssh_command(config: dict, command: str, timeout: int = 300) -> tuple[bool, str]:
    """Run command via SSH."""
    ssh_cmd = [
        "ssh", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=10",
        f"{config['ssh_user']}@{config['ip']}",
        command
    ]

    try:
        result = subprocess.run(
            ssh_cmd,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return result.returncode == 0, result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return False, "Command timed out"
    except Exception as e:
        return False, str(e)


def create_backup(vps_id: str) -> tuple[bool, str]:
    """Create database backup for a VPS."""
    config = VPS_CONFIG[vps_id]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"{vps_id}_{timestamp}.sql"
    local_backup_path = ensure_backup_dir() / backup_filename

    print(f"[INFO] Creating backup for {config['name']}...")

    # Create backup on remote server
    remote_backup_path = f"/tmp/{backup_filename}"
    backup_cmd = (
        f"docker exec {config['db_container']} "
        f"{config['backup_cmd']} -U {config['db_user']} {config['db_name']} "
        f"> {remote_backup_path}"
    )

    success, output = run_ssh_command(config, backup_cmd)
    if not success:
        return False, f"Failed to create remote backup: {output}"

    print(f"[INFO] Downloading backup...")

    # Download backup
    scp_cmd = [
        "scp", "-o", "StrictHostKeyChecking=no",
        f"{config['ssh_user']}@{config['ip']}:{remote_backup_path}",
        str(local_backup_path)
    ]

    try:
        result = subprocess.run(scp_cmd, capture_output=True, text=True, timeout=300)
        if result.returncode != 0:
            return False, f"Failed to download backup: {result.stderr}"
    except Exception as e:
        return False, f"SCP failed: {e}"

    # Cleanup remote backup
    run_ssh_command(config, f"rm -f {remote_backup_path}")

    # Get file size
    size_mb = local_backup_path.stat().st_size / (1024 * 1024)

    return True, f"Backup created: {local_backup_path} ({size_mb:.2f} MB)"


def list_backups():
    """List existing backups."""
    backup_dir = ensure_backup_dir()
    backups = sorted(backup_dir.glob("*.sql"), key=lambda p: p.stat().st_mtime, reverse=True)

    if not backups:
        print("No backups found.")
        return

    print(f"\nBackups in {backup_dir}:\n")
    print(f"{'File':<45} {'Size':>10} {'Date':<20}")
    print("-" * 80)

    for backup in backups:
        size_mb = backup.stat().st_size / (1024 * 1024)
        mtime = datetime.fromtimestamp(backup.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")
        print(f"{backup.name:<45} {size_mb:>8.2f} MB {mtime:<20}")

    print(f"\nTotal: {len(backups)} backups")


def cleanup_old_backups():
    """Remove backups older than retention period."""
    backup_dir = ensure_backup_dir()
    cutoff = datetime.now() - timedelta(days=RETENTION_DAYS)
    removed = 0

    for backup in backup_dir.glob("*.sql"):
        mtime = datetime.fromtimestamp(backup.stat().st_mtime)
        if mtime < cutoff:
            print(f"[INFO] Removing old backup: {backup.name}")
            backup.unlink()
            removed += 1

    print(f"\n[OK] Removed {removed} old backups (older than {RETENTION_DAYS} days)")


def main():
    parser = argparse.ArgumentParser(description="Backup VPS databases")
    parser.add_argument("vps", nargs="?", choices=list(VPS_CONFIG.keys()), help="Specific VPS to backup")
    parser.add_argument("--list", action="store_true", help="List existing backups")
    parser.add_argument("--cleanup", action="store_true", help="Remove old backups")
    args = parser.parse_args()

    if args.list:
        list_backups()
        return

    if args.cleanup:
        cleanup_old_backups()
        return

    # Determine which VPS to backup
    vps_list = [args.vps] if args.vps else list(VPS_CONFIG.keys())

    print("=" * 60)
    print(f"DATABASE BACKUP - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print()

    results = []
    for vps_id in vps_list:
        success, message = create_backup(vps_id)
        results.append((vps_id, success, message))

        status = "[OK]" if success else "[ERROR]"
        print(f"{status} {VPS_CONFIG[vps_id]['name']}: {message}")
        print()

    # Summary
    print("-" * 60)
    success_count = sum(1 for _, s, _ in results if s)
    print(f"Summary: {success_count}/{len(results)} backups successful")

    # Cleanup old backups
    cleanup_old_backups()

    # Exit code
    if success_count < len(results):
        sys.exit(1)


if __name__ == "__main__":
    main()
