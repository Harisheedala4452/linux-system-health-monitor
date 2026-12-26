import unittest
from unittest.mock import patch
from health_monitor.collectors import parse_meminfo, memory_usage, parse_loadavg, collect
from health_monitor.evaluate import evaluate, DEFAULT_THRESHOLDS

MEMINFO = """MemTotal:       16384000 kB
MemFree:         2048000 kB
MemAvailable:    8192000 kB
Buffers:          512000 kB
"""

class CollectorsTest(unittest.TestCase):
    def test_parse_meminfo_and_usage(self):
        usage = memory_usage(parse_meminfo(MEMINFO))
        self.assertEqual(usage["total_kb"], 16384000)
        self.assertEqual(usage["used_pct"], 50.0)
    def test_parse_loadavg(self):
        self.assertEqual(parse_loadavg("1.50 1.00 0.50 2/345 6789"),
                         {"load_1m": 1.5, "load_5m": 1.0, "load_15m": 0.5})
    def test_collect_with_mocked_files(self):
        # Mock open() so no real /proc access is needed.
        from io import StringIO
        def fake_open(path, *a, **k):
            return StringIO(MEMINFO if "meminfo" in str(path) else "0.10 0.20 0.30 1/100 1")
        with patch("builtins.open", side_effect=fake_open):
            metrics = collect(disk_path="/")
        self.assertEqual(metrics["memory"]["used_pct"], 50.0)
        self.assertEqual(metrics["load"]["load_1m"], 0.10)
        self.assertIn("used_pct", metrics["disk"])

class EvaluateTest(unittest.TestCase):
    def test_healthy(self):
        metrics = {"load": {"load_1m": 1.0}, "memory": {"used_pct": 50.0},
                   "disk": {"used_pct": 60.0}}
        self.assertTrue(evaluate(metrics, DEFAULT_THRESHOLDS)["healthy"])
    def test_alerts(self):
        metrics = {"load": {"load_1m": 99.0}, "memory": {"used_pct": 99.0},
                   "disk": {"used_pct": 99.0}}
        result = evaluate(metrics, DEFAULT_THRESHOLDS)
        self.assertFalse(result["healthy"])
        self.assertEqual(len(result["alerts"]), 3)
    def test_missing_metrics_no_crash(self):
        self.assertTrue(evaluate({}, DEFAULT_THRESHOLDS)["healthy"])

if __name__ == "__main__":
    unittest.main()
