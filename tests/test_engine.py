import copy
import json
import unittest
from pathlib import Path
from engine import analyze
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures"/"example.json").read_text())
class SpecialistTests(unittest.TestCase):
    def test_rejects_insufficient(self):
        r=analyze(FIXTURE); self.assertTrue(r["conserved"]); self.assertEqual(r["balances"],{"alice":60,"bob":40})
        self.assertEqual(r["findings"][0]["violation"],"insufficient_balance")
    def test_replay(self):
        d=copy.deepcopy(FIXTURE); d["events"].append(d["events"][0])
        self.assertEqual(analyze(d)["findings"][-1]["violation"],"duplicate_event")
    def test_invalid(self):
        d=copy.deepcopy(FIXTURE); d["events"][0]["amount"]=True
        with self.assertRaises(ValueError): analyze(d)
