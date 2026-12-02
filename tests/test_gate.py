import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "repeat-charge-note" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "repeat-charge-note" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_repeat_charge_note", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'records': 'Cloud Mail repeated charge 12 on 2026-03-01 and 12 on 2026-03-02.',
 'anchor': 'repeated charge',
 'fact': 'Cloud Mail',
 'draft': 'Cloud Mail shows a repeated charge of 12 and a third charge of 30.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("number" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
