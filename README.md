# Linux System Health Monitor

Dependency-free Python + Bash tool that collects CPU load, memory, and disk
usage on Linux (from `/proc` and `shutil.disk_usage`), evaluates them against
configurable thresholds, and writes a JSON health report.

## Run
```bash
python3 -m health_monitor --config config/thresholds.json --out outputs/health.json
# or
bash scripts/check_health.sh
```
Exit code is `0` when healthy and `2` when any threshold is breached, so it
can be used in cron/scripts.

## Thresholds (`config/thresholds.json`)
```json
{"max_load_1m": 4.0, "max_memory_used_pct": 90.0, "max_disk_used_pct": 90.0, "disk_path": "/"}
```

## Test
```bash
python3 -m unittest discover -s tests -v
```
Tests use mocked/sample `/proc` content, so they pass on any OS.

## Skills demonstrated
Python, Bash, Linux `/proc` parsing, threshold/alert logic, JSON reporting,
exit codes for automation, unit testing with mocks/fixtures.

## Status (Dec 28, 2026)
Local demo project with synthetic data; not deployed anywhere. Unit tests verified locally Dec 28, 2026: 6/6 pass (`python3 -m unittest discover -s tests -v`). GitHub Actions CI workflow (`.github/workflows/ci.yml`) added Dec 28; first GitHub run pending push.
