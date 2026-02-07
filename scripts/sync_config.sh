#!/bin/bash

# Configuration
REPO_DIR="$(dirname "$0")/.."
HOME_DIR="$HOME"

# Directories to sync
CURSOR_HOME="$HOME_DIR/.cursor"
CLAUDE_HOME="$HOME_DIR/.claude"

REPO_CURSOR="$REPO_DIR/.cursor"
REPO_CLAUDE="$REPO_DIR/.claude"

# Source of Truth: HOME ("Active State")
# Backup Target: REPO ("Version Control")

function backup() {
    echo "📦 Backing up configuration from HOME to REPO..."

    # 1. .cursorrules
    if [ -f "$HOME_DIR/.cursorrules" ]; then
        echo "  - Backing up .cursorrules..."
        cp "$HOME_DIR/.cursorrules" "$REPO_DIR/.cursorrules"
    else
        echo "  - No ~/.cursorrules found to backup."
    fi

    # 2. .cursor structure
    echo "  - Backing up .cursor..."
    mkdir -p "$REPO_CURSOR"
    
    # Sync skills
    if [ -d "$CURSOR_HOME/skills" ]; then
        echo "    - Syncing skills to .cursor/skills..."
        mkdir -p "$REPO_CURSOR/skills"
        rsync -av --delete --exclude 'node_modules' "$CURSOR_HOME/skills/" "$REPO_CURSOR/skills/"
    fi
    
    # Sync agents (if exists)
    if [ -d "$CURSOR_HOME/agents" ]; then
        echo "    - Syncing agents to .cursor/agents..."
        mkdir -p "$REPO_CURSOR/agents"
        rsync -av --delete "$CURSOR_HOME/agents/" "$REPO_CURSOR/agents/"
    fi

    # 3. .claude structure
    echo "  - Backing up .claude..."
    mkdir -p "$REPO_CLAUDE"
    # We want to exclude cache, history, bin, etc which are local runtime artifacts
    rsync -av --delete \
        --exclude 'cache' \
        --exclude 'file-history' \
        --exclude 'logs' \
        --exclude 'debug' \
        --exclude 'server' \
        --exclude '*.sock' \
        "$CLAUDE_HOME/" "$REPO_CLAUDE/"

    echo "✅ Backup OK."
}

function restore() {
    echo "🔄 Restoring configuration from REPO to HOME..."

    # 1. .cursorrules
    if [ -f "$REPO_DIR/.cursorrules" ]; then
        echo "  - Restoring .cursorrules..."
        cp "$REPO_DIR/.cursorrules" "$HOME_DIR/.cursorrules"
    else
        echo "  ⚠️  No .cursorrules in repo to restore."
    fi

    # 2. .cursor structure
    echo "  - Restoring .cursor..."
    mkdir -p "$CURSOR_HOME"
    
    if [ -d "$REPO_CURSOR/skills" ]; then
        echo "    - Restoring skills..."
        rsync -av "$REPO_CURSOR/skills/" "$CURSOR_HOME/skills/"
    fi
    
    if [ -d "$REPO_CURSOR/agents" ]; then
        echo "    - Restoring agents..."
        rsync -av "$REPO_CURSOR/agents/" "$CURSOR_HOME/agents/"
    fi

    # 3. .claude structure
    echo "  - Restoring .claude..."
    mkdir -p "$CLAUDE_HOME"
    rsync -av "$REPO_CLAUDE/" "$CLAUDE_HOME/"

    echo "✅ Restore OK."
}

case "$1" in
    backup)
        backup
        ;;
    restore)
        restore
        ;;
    *)
        echo "Usage: $0 {backup|restore}"
        exit 1
        ;;
esac
