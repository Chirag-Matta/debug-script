#!/bin/bash

DATA="/app/data"
BACKUP="/app/backups"
LOG="/app/logs/backup.log"

# wrong variable
mkdir -p $BACKUP_DIR

# wrong tar options
tar -xvf "$DATA" > "$BACKUP/backup.tar.gz"

# missing proper log
echo "Done"
