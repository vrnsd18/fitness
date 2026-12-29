import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import parse_data
import server

SAMPLE = ROOT / "sample_export"


class ParseTests(unittest.TestCase):
    def test_adds_up_each_day(self):
        days = parse_data.fit_data(SAMPLE)
        self.assertEqual(list(days), ["2026-06-01", "2026-06-02", "2026-06-03"])
        self.assertEqual(days["2026-06-01"], {"steps": 6700, "active_energy_burned_kcal": 420.5})

    def test_finds_files_in_nested_folders_and_keeps_the_fuller_day(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name, steps in (("Takeout", 100), ("Takeout 2", 900)):
                folder = Path(tmp, name, "Google Health", "Physical Activity_GoogleData")
                folder.mkdir(parents=True)
                (folder / "steps_2026-06-01.csv").write_text(f"timestamp,steps\nx,{steps}\n")
            self.assertEqual(parse_data.fit_data(Path(tmp))["2026-06-01"]["steps"], 900)

    def test_an_empty_folder_is_an_error_not_an_empty_file(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(sys, "argv", ["x", tmp]):
            with mock.patch.object(parse_data, "OUTPUT", Path(tmp, "out.json")):
                with self.assertRaises(SystemExit):
                    parse_data.main()
                self.assertFalse(Path(tmp, "out.json").exists())


class ServerTests(unittest.TestCase):
    def test_answers(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "fit_data.json")
            with mock.patch.object(server, "DATA_FILE", path):
                self.assertIn("parse_data.py", server.get_activity("2026-06-01"))
                path.write_text(json.dumps(parse_data.fit_data(SAMPLE)))
                self.assertEqual(server.get_activity("2026-06-02")["steps"], 6000)
                self.assertIn("2026-06-01 to 2026-06-03", server.get_activity("2020-01-01"))


if __name__ == "__main__":
    unittest.main()
