#!/usr/bin/env python3
import unittest
from route import route
def paths(p): return set(x["path"] for x in route(p)["read"])
class RoutingTests(unittest.TestCase):
    def test_wechat_2d(self):
        p=dict(runtime_devices=["phone"],engine="cocos",release_channels=["wechat"],dimension="2D",genres=["simulation"],network="single",tasks=["character","ui"])
        r=paths(p); self.assertIn("references/engine/cocos-wechat.md",r);self.assertIn("references/pipeline/2d.md",r);self.assertIn("references/pipeline/ui.md",r);self.assertNotIn("references/pipeline/character-3d.md",r);self.assertFalse(any("/release/" in x for x in r));self.assertNotIn("references/engine/unreal.md",r)
    def test_roblox_multiplayer(self):
        p=dict(runtime_devices=["phone","PC"],engine="Roblox Studio",release_channels=["Roblox"],dimension="3D",genres=["sim-management","社交"],network="online",tasks=["gameplay","props"])
        r=paths(p); self.assertIn("references/engine/roblox.md",r);self.assertIn("references/genre/multiplayer.md",r);self.assertIn("references/pipeline/props-3d.md",r);self.assertNotIn("references/engine/cocos-wechat.md",r);self.assertNotIn("references/engine/unreal.md",r)
    def test_unreal_character(self):
        p=dict(runtime_devices=["Windows"],engine="ue5",release_channels=["steam"],dimension="3D",genres=["驯兽"],network="single",tasks=["rigging","animation"])
        r=paths(p); self.assertIn("references/engine/unreal.md",r);self.assertIn("references/pipeline/character-3d.md",r);self.assertIn("references/pipeline/animation.md",r); self.assertFalse(any("/release/" in x for x in r));self.assertNotIn("references/pipeline/environment-3d.md",r)
    def test_publish_only(self):
        p=dict(runtime_devices=["PC"],engine="unreal",release_channels=["Steam"],dimension="3D",genres=["action"],network="single",stage="release",tasks=["publish"])
        r=paths(p); self.assertIn("references/release/pc-store.md",r); self.assertIn("references/pipeline/qa-performance.md",r); self.assertNotIn("references/pipeline/character-3d.md",r)
    def test_resume_and_iteration(self):
        self.assertIn("references/core/project-detection.md",paths(dict(workflow_mode="resume")))
        self.assertIn("references/core/iteration-loop.md",paths(dict(workflow_mode="iterate")))
        self.assertNotIn("references/core/iteration-loop.md",paths(dict(workflow_mode="fix",tasks=["ui"])))
    def test_unknown(self):
        r=route({});self.assertIn("engine",r["missing_dimensions"]);self.assertFalse(any("/engine/" in x["path"] for x in r["read"]))
    def test_ambiguous_25d(self):
        p=dict(engine="unity",dimension="2.5D",tasks=["rigging"]);r=route(p);self.assertTrue(any("Confirm" in x for x in r["warnings"]))
if __name__=="__main__": unittest.main(verbosity=2)
