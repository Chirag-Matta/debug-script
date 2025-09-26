#!/bin/bash
set -euo pipefail

/app/scripts/backup.sh
/app/scripts/restore.sh
/app/scripts/cleanup.sh
