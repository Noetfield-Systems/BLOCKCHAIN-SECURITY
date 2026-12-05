import unittest,copy,json
from pathlib import Path
from workbench import evaluate
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures/workbench.json").read_text())
class WorkbenchTests(unittest.TestCase):
    def test_regressions(self):
        r=evaluate(FIXTURE); self.assertEqual(r["regressions"],["supply"]); self.assertEqual(r["remediated"],["claim"]); self.assertEqual(r["missing"],["vesting"])
    def test_no_empty_scope(self):
        d=copy.deepcopy(FIXTURE); d["required"]=[]
        with self.assertRaises(ValueError): evaluate(d)
    def test_duplicate_evidence(self):
        d=copy.deepcopy(FIXTURE); d["candidate"]*=2
        with self.assertRaises(ValueError): evaluate(d)
