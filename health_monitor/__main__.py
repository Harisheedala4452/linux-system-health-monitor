import argparse, json, sys
from datetime import datetime, timezone
from pathlib import Path
from .collectors import collect
from .evaluate import DEFAULT_THRESHOLDS, evaluate

def main(argv=None):
    ap = argparse.ArgumentParser(description="Linux system health monitor")
    ap.add_argument("--config", default="config/thresholds.json")
    ap.add_argument("--out", default="outputs/health.json")
    args = ap.parse_args(argv)
    thresholds = dict(DEFAULT_THRESHOLDS)
    cfg = Path(args.config)
    if cfg.exists():
        thresholds.update(json.loads(cfg.read_text(encoding="utf-8")))
    metrics = collect(disk_path=thresholds.get("disk_path", "/"))
    result = evaluate(metrics, thresholds)
    report = {"timestamp_utc": datetime.now(timezone.utc).isoformat(),
              "metrics": metrics, "thresholds": thresholds, **result}
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if result["healthy"] else 2

if __name__ == "__main__":
    sys.exit(main())
