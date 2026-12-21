"""Offline structure and scanner contract checks; fixtures also support agent smoke tests."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

catalog = load("catalog", "scripts/check-playbook.py")
gate = load("gate", ".skill-gate/gate.py")

class PlaybookCheck(unittest.TestCase):
    def test_release_metadata(self):
        self.assertEqual(catalog.check(), [])

    def test_fixture_targets_are_routable_and_ordered(self):
        ordered = [name for stage, name in catalog.roster() if stage not in {"Support", "Entry"}]
        fixtures = json.loads(catalog.read(ROOT, "tests/fixtures/routing.json"))
        for case in fixtures:
            with self.subTest(case=case["input"]):
                selected = case["skills"]
                self.assertEqual(len(selected), len(set(selected)))
                self.assertEqual(selected, [name for name in ordered if name in selected])
                self.assertFalse(set(selected) & set(case.get("exclude", [])))
                self.assertTrue(case["expect"])

    def test_scanner_reports_are_fail_closed(self):
        for code, report, valid in [
            (0, {"issues": []}, True), (1, {"issues": [{"severity": "HIGH"}]}, True),
            (0, {}, False), (0, [], False), (0, {"issues": [None]}, False),
            (2, {"issues": []}, False),
        ]:
            with self.subTest(code=code, report=report):
                def fake(args, **kwargs):
                    Path(args[args.index("--output") + 1]).write_text(json.dumps(report), encoding="utf-8")
                    return type("Result", (), {"returncode": code})()
                with patch.object(gate.subprocess, "run", fake):
                    parsed, error = gate.scan("mock-scanner", ROOT)
                self.assertEqual(error is None, valid)
                if valid:
                    self.assertEqual(parsed, report)

    def test_real_findings_block(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(
            gate, "scan", return_value=({"issues": [{"id": "TEST", "severity": "HIGH"}]}, None)
        ):
            self.assertEqual(gate.check("mock-scanner", Path(directory), set())[0], "blocked")
