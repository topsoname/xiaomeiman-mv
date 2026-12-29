"""Regression tests for scene timing. Run with python -m unittest discover -s tests."""
from decimal import Decimal
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import render


class TimelineTests(unittest.TestCase):
    def test_boundaries(self):
        rows = render.shots()
        self.assertEqual(rows[0]["start"], 0)
        self.assertEqual(rows[-1]["stop"], 12_852)
        self.assertEqual(sum(r["stop"] - r["start"] for r in rows), render.LENGTH)
        self.assertEqual(render.FPS, 60)

    def test_chapter_times(self):
        times = [item["t"] for item in render.chapters()]
        self.assertEqual(len(times), 12)
        self.assertEqual(times[0], 0)
        self.assertEqual(times, sorted(set(times)))
        self.assertLess(times[-1], render.LENGTH / render.FPS)

    def check_concat(self, first, stop):
        rows = render.shots()
        with tempfile.TemporaryDirectory() as folder:
            tmp = Path(folder)
            parts = [(max(first, r["start"]), min(stop, r["stop"]), tmp / f"{i:04d}.mp4")
                     for i, r in enumerate(rows) if first < r["stop"] and stop > r["start"]]
            with patch.object(render, "ffmpeg", return_value=["ffmpeg"]), \
                    patch.object(render.subprocess, "run") as encoder:
                render.concatenate(parts, first, stop, tmp / "fx.wav", tmp / "out.mp4", tmp)
            args = encoder.call_args.args[0]
            trim = f"atrim=start_sample={first * 800}"
            if stop < render.LENGTH:
                trim += f":end_sample={stop * 800}"
            self.assertIn(trim + ",asetpts=PTS-STARTPTS", args)
            records = (tmp / "parts.ffconcat").read_text(encoding="ascii").splitlines()
            durations = [Decimal(line.split()[1]) for line in records if line.startswith("duration ")]
            self.assertEqual(len(durations), len(parts))
            elapsed = 0
            for duration, (_, end, _) in zip(durations, parts):
                elapsed += int(duration * 1_000_000)
                self.assertEqual(elapsed, round((end - first) * 1_000_000 / render.FPS))

    def test_full_movie(self):
        self.check_concat(0, render.LENGTH)

    def test_off_grid_excerpt(self):
        self.check_concat(104, 11789)

    def test_single_frame(self):
        self.check_concat(11818, 11819)


if __name__ == "__main__":
    unittest.main()
