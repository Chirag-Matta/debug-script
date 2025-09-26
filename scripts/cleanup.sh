#!/bin/bash
# BROKEN CLEANUP SCRIPT

DIR="/app/backups"
LOG="/app/logs/cleanup.log"

# wrong find syntax
find "$DIR" -mtime +7 -delete -print > "$LOG"

# missing error handling
echo "clean"
