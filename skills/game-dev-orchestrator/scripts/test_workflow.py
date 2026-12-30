import json,tempfile,unittest
from pathlib import Path
from inspect_project import inspect
from wbs_next import check
def task(id, deps="",status="READY",evidence=""): return dict(id=id,dependencies=deps,status=status,evidence=evidence,priority="P0")
class TestWorkflow(unittest.TestCase):
    def test_ue(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);(p/"Game.uproject").write_text(json.dumps(dict(EngineAssociation="5.9"))); self.assertEqual(inspect(p)["candidate_engine"],"unreal")
    def test_roblox(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);(p/"default.project.json").write_text(json.dumps(dict(tree={"$className":"DataModel"})));self.assertEqual(inspect(p)["candidate_engine"],"roblox")
    def test_cocos(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);(p/"package.json").write_text(json.dumps(dict(creator={"version":"3.8.8"})));self.assertEqual(inspect(p)["candidate_engine"],"cocos")
    def test_ambiguous(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);(p/"Game.uproject").write_text("{}");(p/"other.rbxl").write_bytes(b""); self.assertTrue(inspect(p)["ambiguous"]);self.assertIsNone(inspect(p)["candidate_engine"])
    def test_ready_gating(self):
        r=check([task("A"),task("B","A")]);self.assertEqual([a["id"] for a in r["ready"]],["A"]);self.assertEqual(r["waiting"][0]["waiting_for"],["A"])
    def test_pass_unlock(self):
        r=check([task("A",status="PASS",evidence="verified video"),task("B","A")]);self.assertEqual([a["id"] for a in r["ready"]],["B"])
    def test_missing_evidence(self): self.assertTrue(check([task("A",status="PASS")])["errors"])
    def test_cycle(self): self.assertTrue(check([task("A","B"),task("B","A")])["errors"])
    def test_missing_dependency(self):self.assertTrue(check([task("A","missing")])["errors"])
if __name__=="__main__":unittest.main(verbosity=2)
