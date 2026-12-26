"""Threshold evaluation: pure function, easy to unit test."""

DEFAULT_THRESHOLDS = {"max_load_1m": 4.0, "max_memory_used_pct": 90.0,
                      "max_disk_used_pct": 90.0, "disk_path": "/"}

def evaluate(metrics, thresholds):
    alerts = []
    load = (metrics.get("load") or {}).get("load_1m")
    if load is not None and load > thresholds["max_load_1m"]:
        alerts.append(f"Load 1m {load} exceeds {thresholds['max_load_1m']}")
    mem = (metrics.get("memory") or {}).get("used_pct")
    if mem is not None and mem > thresholds["max_memory_used_pct"]:
        alerts.append(f"Memory used {mem}% exceeds {thresholds['max_memory_used_pct']}%")
    disk = (metrics.get("disk") or {}).get("used_pct")
    if disk is not None and disk > thresholds["max_disk_used_pct"]:
        alerts.append(f"Disk used {disk}% exceeds {thresholds['max_disk_used_pct']}%")
    return {"healthy": not alerts, "alerts": alerts}
