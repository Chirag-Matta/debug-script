#!/bin/bash
# BROKEN RESTORE SCRIPT

ARCHIVE="/app/backups/backup.tar.gz"
TARGET="/app/restore"
LOG="/app/logs/restore.log"

# wrong test
if [ -f "$TARGET" ]; then
  mkdir "$TARGET"
fi

# wrong tar direction
tar -czf "$ARCHIVE" "$TARGET"

echo "restored" > log.txt
