#!/bin/bash
set -euo pipefail


if ! command -v pytest &> /dev/null; then
    echo "Installing pytest..."
    apt-get update && apt-get install -y python3 python3-pip
    pip3 install pytest==7.4.3  
fi

cd /app
python3 -m pytest tests/ -v