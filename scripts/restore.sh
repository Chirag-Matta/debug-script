#!/bin/bash
set -euo pipefail

ARCHIVE="/app/backups/backup.tar.gz"
TARGET="/app/restore"
LOG="/app/logs/restore.log"

mkdir -p "$(dirname "$LOG")"

if [ ! -f "$ARCHIVE" ]; then
    echo "Error: Archive $ARCHIVE does not exist" >&2
    exit 1
fi

if [ ! -d "$TARGET" ]; then
    mkdir -p "$TARGET"
fi

tar -xzf "$ARCHIVE" -C "$TARGET"

echo "Restore completed successfully" > "$LOG"
