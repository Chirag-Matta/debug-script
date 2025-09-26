#!/bin/bash
set -euo pipefail

DATA="/app/data"
BACKUP="/app/backups"
LOG="/app/logs/backup.log"

mkdir -p "$BACKUP"
mkdir -p "$(dirname "$LOG")"

if [ ! -d "$DATA" ]; then
    echo "Error: Data directory $DATA does not exist" >&2
    exit 1
fi

(cd "$DATA" && tar -czf "$BACKUP/backup.tar.gz" .)

echo "Backup completed successfully" > "$LOG"
