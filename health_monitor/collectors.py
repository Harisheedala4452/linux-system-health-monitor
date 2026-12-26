"""Collectors for Linux system metrics. Parsers are pure functions for testing."""
import os, shutil

def parse_meminfo(text):
    """Parse /proc/meminfo content into {key: kB int}."""
    values = {}
    for line in text.splitlines():
        if ":" in line:
            key, rest = line.split(":", 1)
            parts = rest.split()
            if parts and parts[0].isdigit():
                values[key.strip()] = int(parts[0])
    return values

def memory_usage(meminfo):
    total = meminfo.get("MemTotal", 0)
    available = meminfo.get("MemAvailable", meminfo.get("MemFree", 0))
    used = max(total - available, 0)
    return {
        "total_kb": total,
        "available_kb": available,
        "used_kb": used,
        "used_pct": round(100 * used / total, 2) if total else None,
    }

def parse_loadavg(text):
    parts = text.split()
    return {"load_1m": float(parts[0]), "load_5m": float(parts[1]),
            "load_15m": float(parts[2])}

def disk_usage(path="/"):
    usage = shutil.disk_usage(path)
    return {"path": path, "total_bytes": usage.total, "used_bytes": usage.used,
            "free_bytes": usage.free,
            "used_pct": round(100 * usage.used / usage.total, 2) if usage.total else None}

def collect(disk_path="/", meminfo_path="/proc/meminfo", loadavg_path="/proc/loadavg"):
    """Collect live metrics; falls back gracefully off Linux."""
    result = {"cpu_count": os.cpu_count()}
    try:
        with open(meminfo_path, encoding="utf-8") as f:
            result["memory"] = memory_usage(parse_meminfo(f.read()))
    except OSError:
        result["memory"] = None
    try:
        with open(loadavg_path, encoding="utf-8") as f:
            result["load"] = parse_loadavg(f.read())
    except (OSError, ValueError, IndexError):
        try:
            load = os.getloadavg()
            result["load"] = {"load_1m": load[0], "load_5m": load[1], "load_15m": load[2]}
        except OSError:
            result["load"] = None
    result["disk"] = disk_usage(disk_path)
    return result
