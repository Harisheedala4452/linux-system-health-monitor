#!/usr/bin/env bash
# Run the health monitor; exit code 2 means a threshold was breached.
set -u
cd "$(dirname "$0")/.." || exit 1
mkdir -p outputs
python3 -m health_monitor --config config/thresholds.json --out outputs/health.json
status=$?
cat outputs/health.json
exit "$status"
