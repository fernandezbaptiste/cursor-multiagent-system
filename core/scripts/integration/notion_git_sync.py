#!/usr/bin/env python3
"""
Notion <-> Git Sync

Integrates GitHub PRs with Notion database for task tracking.

Usage:
    python notion_git_sync.py pr-opened --repo=owner/repo --pr=123
    python notion_git_sync.py pr-merged --repo=owner/repo --pr=123
    python notion_git_sync.py pr-closed --repo=owner/repo --pr=123
    python notion_git_sync.py link-commit --repo=owner/repo --commit=abc123 --card=notion_page_id

Environment Variables:
    NOTION_TOKEN - Notion API token
    NOTION_DATABASE_ID - Notion database ID for tasks
    GITHUB_TOKEN - GitHub token for API access (optional)
"""

import argparse
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from urllib.request import Request, urlopen
from urllib.error import HTTPError

# Configuration
NOTION_API_VERSION = "2022-06-28"
NOTION_API_URL = "https://api.notion.com/v1"


@dataclass
class PRInfo:
    """Pull Request information."""
    number: int
    title: str
    url: str
    author: str
    branch: str
    base_branch: str
    state: str
    body: Optional[str] = None
    merged: bool = False
    merged_at: Optional[str] = None


def get_env_or_fail(name: str) -> str:
    """Get environment variable or exit with error."""
    value = os.environ.get(name)
    if not value:
        # Try loading from .env.passwords
        env_file = os.path.expanduser("~/.claude/config/.env.passwords")
        if os.path.exists(env_file):
            with open(env_file) as f:
                for line in f:
                    if line.startswith(f"{name}="):
                        value = line.split("=", 1)[1].strip().strip('"\'')
                        break

    if not value:
        print(f"[ERROR] Environment variable {name} is required")
        sys.exit(1)
    return value


def notion_request(endpoint: str, method: str = "GET", data: Optional[dict] = None) -> dict:
    """Make a request to Notion API."""
    token = get_env_or_fail("NOTION_TOKEN")
    url = f"{NOTION_API_URL}/{endpoint}"

    headers = {
        "Authorization": f"Bearer {token}",
        "Notion-Version": NOTION_API_VERSION,
        "Content-Type": "application/json",
    }

    body = json.dumps(data).encode() if data else None
    req = Request(url, data=body, headers=headers, method=method)

    try:
        with urlopen(req, timeout=30) as response:
            return json.loads(response.read().decode())
    except HTTPError as e:
        error_body = e.read().decode()
        print(f"[ERROR] Notion API error: {e.code} - {error_body}")
        raise


def get_pr_info_from_gh(repo: str, pr_number: int) -> PRInfo:
    """Get PR info using gh CLI."""
    try:
        result = subprocess.run(
            ["gh", "pr", "view", str(pr_number), "--repo", repo, "--json",
             "number,title,url,author,headRefName,baseRefName,state,body,merged,mergedAt"],
            capture_output=True,
            text=True,
            timeout=30,
        )

        if result.returncode != 0:
            print(f"[ERROR] Failed to get PR info: {result.stderr}")
            sys.exit(1)

        data = json.loads(result.stdout)
        return PRInfo(
            number=data["number"],
            title=data["title"],
            url=data["url"],
            author=data["author"]["login"],
            branch=data["headRefName"],
            base_branch=data["baseRefName"],
            state=data["state"],
            body=data.get("body"),
            merged=data.get("merged", False),
            merged_at=data.get("mergedAt"),
        )
    except subprocess.TimeoutExpired:
        print("[ERROR] Timeout getting PR info")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"[ERROR] Failed to parse PR info: {e}")
        sys.exit(1)


def find_notion_card_by_pr(database_id: str, pr_url: str) -> Optional[str]:
    """Find existing Notion card by PR URL."""
    query = {
        "filter": {
            "property": "PR Link",
            "url": {
                "equals": pr_url
            }
        }
    }

    try:
        result = notion_request(f"databases/{database_id}/query", "POST", query)
        if result.get("results"):
            return result["results"][0]["id"]
    except Exception as e:
        print(f"[WARN] Could not search for existing card: {e}")

    return None


def create_notion_card(database_id: str, pr: PRInfo, project: str) -> str:
    """Create a Notion card for the PR."""
    # Determine card type based on branch name
    card_type = "Feature"
    if pr.branch.startswith("fix/"):
        card_type = "Bug Fix"
    elif pr.branch.startswith("refactor/"):
        card_type = "Refactor"
    elif pr.branch.startswith("docs/"):
        card_type = "Documentation"

    properties = {
        "Name": {
            "title": [{"text": {"content": pr.title}}]
        },
        "Status": {
            "select": {"name": "In Review"}
        },
        "Type": {
            "select": {"name": card_type}
        },
        "Project": {
            "select": {"name": project}
        },
        "PR Link": {
            "url": pr.url
        },
        "Branch": {
            "rich_text": [{"text": {"content": pr.branch}}]
        },
        "Author": {
            "rich_text": [{"text": {"content": pr.author}}]
        },
        "PR Number": {
            "number": pr.number
        },
    }

    # Add description as page content
    children = []
    if pr.body:
        children.append({
            "object": "block",
            "type": "paragraph",
            "paragraph": {
                "rich_text": [{"type": "text", "text": {"content": pr.body[:2000]}}]
            }
        })

    data = {
        "parent": {"database_id": database_id},
        "properties": properties,
    }

    if children:
        data["children"] = children

    result = notion_request("pages", "POST", data)
    return result["id"]


def update_notion_card_status(page_id: str, status: str, merged_at: Optional[str] = None) -> None:
    """Update the status of a Notion card."""
    properties = {
        "Status": {
            "select": {"name": status}
        }
    }

    if merged_at:
        properties["Merged At"] = {
            "date": {"start": merged_at}
        }

    notion_request(f"pages/{page_id}", "PATCH", {"properties": properties})


def add_commit_to_card(page_id: str, commit_sha: str, commit_message: str, repo: str) -> None:
    """Add a commit reference to the Notion card."""
    commit_url = f"https://github.com/{repo}/commit/{commit_sha}"

    block = {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {
            "rich_text": [
                {"type": "text", "text": {"content": f"{commit_sha[:7]}: "}},
                {"type": "text", "text": {"content": commit_message[:100], "link": {"url": commit_url}}},
            ]
        }
    }

    notion_request(f"blocks/{page_id}/children", "PATCH", {"children": [block]})


def extract_project_from_repo(repo: str) -> str:
    """Extract project name from repository."""
    repo_name = repo.split("/")[-1].lower()

    project_map = {
        "expenseiq": "ExpenseIQ",
        "redecomunita": "KPI Dashboard",
        "portfolio-suite": "Portfolio Suite",
    }

    return project_map.get(repo_name, repo_name.title())


def handle_pr_opened(repo: str, pr_number: int) -> None:
    """Handle PR opened event."""
    print(f"[INFO] Processing PR #{pr_number} opened in {repo}")

    database_id = get_env_or_fail("NOTION_DATABASE_ID")
    pr = get_pr_info_from_gh(repo, pr_number)
    project = extract_project_from_repo(repo)

    # Check if card already exists
    existing_card = find_notion_card_by_pr(database_id, pr.url)
    if existing_card:
        print(f"[INFO] Card already exists: {existing_card}")
        return

    # Create new card
    card_id = create_notion_card(database_id, pr, project)
    print(f"[OK] Created Notion card: {card_id}")
    print(f"[OK] Card URL: https://notion.so/{card_id.replace('-', '')}")


def handle_pr_merged(repo: str, pr_number: int) -> None:
    """Handle PR merged event."""
    print(f"[INFO] Processing PR #{pr_number} merged in {repo}")

    database_id = get_env_or_fail("NOTION_DATABASE_ID")
    pr = get_pr_info_from_gh(repo, pr_number)

    # Find existing card
    card_id = find_notion_card_by_pr(database_id, pr.url)
    if not card_id:
        print(f"[WARN] No Notion card found for PR #{pr_number}")
        return

    # Update status
    update_notion_card_status(card_id, "Done", pr.merged_at)
    print(f"[OK] Updated card status to Done: {card_id}")


def handle_pr_closed(repo: str, pr_number: int) -> None:
    """Handle PR closed (without merge) event."""
    print(f"[INFO] Processing PR #{pr_number} closed in {repo}")

    database_id = get_env_or_fail("NOTION_DATABASE_ID")
    pr = get_pr_info_from_gh(repo, pr_number)

    if pr.merged:
        # Actually merged, use merged handler
        handle_pr_merged(repo, pr_number)
        return

    # Find existing card
    card_id = find_notion_card_by_pr(database_id, pr.url)
    if not card_id:
        print(f"[WARN] No Notion card found for PR #{pr_number}")
        return

    # Update status to Cancelled
    update_notion_card_status(card_id, "Cancelled")
    print(f"[OK] Updated card status to Cancelled: {card_id}")


def handle_link_commit(repo: str, commit_sha: str, card_id: str) -> None:
    """Link a commit to an existing Notion card."""
    print(f"[INFO] Linking commit {commit_sha} to card {card_id}")

    # Get commit message
    try:
        result = subprocess.run(
            ["gh", "api", f"repos/{repo}/commits/{commit_sha}", "--jq", ".commit.message"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        commit_message = result.stdout.strip().split("\n")[0]  # First line only
    except Exception:
        commit_message = "Commit"

    add_commit_to_card(card_id, commit_sha, commit_message, repo)
    print(f"[OK] Linked commit to card")


def main():
    parser = argparse.ArgumentParser(description="Notion <-> Git Sync")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # PR opened
    pr_opened = subparsers.add_parser("pr-opened", help="Handle PR opened event")
    pr_opened.add_argument("--repo", required=True, help="Repository (owner/repo)")
    pr_opened.add_argument("--pr", required=True, type=int, help="PR number")

    # PR merged
    pr_merged = subparsers.add_parser("pr-merged", help="Handle PR merged event")
    pr_merged.add_argument("--repo", required=True, help="Repository (owner/repo)")
    pr_merged.add_argument("--pr", required=True, type=int, help="PR number")

    # PR closed
    pr_closed = subparsers.add_parser("pr-closed", help="Handle PR closed event")
    pr_closed.add_argument("--repo", required=True, help="Repository (owner/repo)")
    pr_closed.add_argument("--pr", required=True, type=int, help="PR number")

    # Link commit
    link_commit = subparsers.add_parser("link-commit", help="Link commit to card")
    link_commit.add_argument("--repo", required=True, help="Repository (owner/repo)")
    link_commit.add_argument("--commit", required=True, help="Commit SHA")
    link_commit.add_argument("--card", required=True, help="Notion page ID")

    args = parser.parse_args()

    print("=" * 50)
    print(f"NOTION <-> GIT SYNC - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    print()

    if args.command == "pr-opened":
        handle_pr_opened(args.repo, args.pr)
    elif args.command == "pr-merged":
        handle_pr_merged(args.repo, args.pr)
    elif args.command == "pr-closed":
        handle_pr_closed(args.repo, args.pr)
    elif args.command == "link-commit":
        handle_link_commit(args.repo, args.commit, args.card)

    print()
    print("[OK] Sync complete!")


if __name__ == "__main__":
    main()
