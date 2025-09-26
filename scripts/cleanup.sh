#!/bin/bash
set -euo pipefail

DIR="/app/backups"
LOG="/app/logs/cleanup.log"

mkdir -p "$(dirname "$LOG")"

if [ ! -d "$DIR" ]; then
    echo "Error: Directory $DIR does not exist" | tee "$LOG"
    exit 1
fi

if find "$DIR" -name "*.tar.gz" -mtime +7 -print -delete > "$LOG" 2>&1; then
    if [ -s "$LOG" ]; then
        echo "Cleanup completed - deleted old backups" >> "$LOG"
    else
        echo "Cleanup completed - no old backups found" > "$LOG"
    fi
else
    echo "Error: Cleanup failed" | tee "$LOG"
    exit 1
fi