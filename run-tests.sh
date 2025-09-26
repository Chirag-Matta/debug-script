#!/bin/bash

# Define test directory
TEST_DIR=/tests

# Source setup script
source $TEST_DIR/setup-uv-pytest.sh

# Run the pytest runner
bash $TEST_DIR/run-uv-pytest.sh
