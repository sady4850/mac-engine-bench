import json
import tempfile
import unittest
from pathlib import Path

from chart import best_rows
from measurement_dates import measurement_label


class MeasurementDates(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def run_file(self, path, stamp, speed=1):
        target = self.folder / path
        target.parent.mkdir(parents=True, exist_ok=True)
        rows = [{"group": group, "prompt_tokens": speed, "ttft_s": 1, "decode_tok_s": speed}
                for group in ("prefill 1K", "prefill 8K", "code", "prose")]
        target.write_text(json.dumps({"meta": {"utc": stamp}, "rows": rows}))
        return {"engine": "test", "draft": "None", "file": path}

    def test_only_winning_runs_and_pooled_starts(self):
        old = self.run_file("engine-1/a.json", "2026-12-08T12:00:00Z", 100)
        slower = self.run_file("engine-2/b.json", "2027-01-05T12:00:00Z")
        winner = self.run_file("engine-2-23g/a.json", "2026-12-30T10:00:00Z", 4)
        second = self.run_file("engine-2-23g/a_run2.json", "2027-01-01T22:09:43+00:00", 4)
        winner["files"] = [winner.pop("file"), second["file"]]
        rows = best_rows(self.folder, [old, slower, winner])
        spec = {"timezone": "Europe/Kaliningrad", "date": "Measured 8 Dec 2026"}
        self.assertEqual(measurement_label(self.folder, spec, rows), "Measured 30 Dec 2026 – 2 Jan 2027")

    def test_recompute_after_removing_either_endpoint(self):
        rows = [self.run_file(f"{day}.json", f"2026-12-{day:02}T00:00:00Z") for day in (8, 17, 30)]
        self.assertEqual(measurement_label(self.folder, {}, rows[1:]), "Measured 17–30 Dec 2026")
        self.assertEqual(measurement_label(self.folder, {}, rows[:2]), "Measured 8–17 Dec 2026")

    def test_missing_invalid_and_documented_dates(self):
        rows = [self.run_file("old.json", None), self.run_file("bad.json", "unknown")]
        self.assertEqual(measurement_label(self.folder, {}, rows), "")
        spec = {"legacy_dates": {"old.json": "2026-12-10"}}
        self.assertEqual(measurement_label(self.folder, spec, rows), "Dated runs 10 Dec 2026")
        self.assertEqual(measurement_label(self.folder, spec, rows[:1]), "Measured 10 Dec 2026")
