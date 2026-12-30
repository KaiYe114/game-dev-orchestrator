#!/usr/bin/env python3
"""Check a user-specified root for known game project markers. Read-only, no recursive scan."""
import argparse,json,shutil
from pathlib import Path
def safe_read(root,p,limit=512000):
    if not p.is_file() or p.is_symlink() or p.stat().st_size>limit or not p.resolve().is_relative_to(root): return ""
    try: return p.read_text(encoding="utf-8",errors="replace")
    except OSError: return ""
def json_small(root,p):
    try:
        v=json.loads(safe_read(root,p))
        return v if isinstance(v,dict) else {}
    except ValueError: return {}
def inspect(root):
    root=Path(root).resolve(strict=True)
    if not root.is_dir(): raise ValueError("Specify a project folder")
    found=[]
    def add(engine,evidence,version=None):
        found.append(dict(engine=engine,evidence=evidence,version=version))
    files=[p for p in root.iterdir() if p.is_file() and not p.is_symlink()]
    for p in files:
        if p.suffix.lower()==".uproject":
            add("unreal",p.name,json_small(root,p).get("EngineAssociation"))
        elif p.suffix.lower() in (".rbxl",".rbxlx"):
            add("roblox",p.name)
        elif p.name.endswith(".project.json"):
            data=json_small(root,p)
            if isinstance(data.get("tree"),dict): add("roblox",p.name)
    p=root/"ProjectSettings"/"ProjectVersion.txt"
    v=safe_read(root,p,4096)
    if v and (root/"Assets").is_dir():
        ver=next((l.split(":",1)[1].strip() for l in v.splitlines() if l.startswith("m_EditorVersion:")),None)
        add("unity","ProjectSettings/ProjectVersion.txt + Assets",ver)
    p=root/"project.godot"
    g=safe_read(root,p)
    if g:
        import re
        v=re.search(r'config/features\s*=\s*PackedStringArray\("([^"]+)"',g)
        add("godot","project.godot",v.group(1) if v else None)
    pkg=json_small(root,root/"package.json")
    cc=pkg.get("creator")
    if isinstance(cc,dict) or ((root/"assets").is_dir() and (root/"settings"/"v2"/"packages"/"project.json").is_file()):
        add("cocos","package.json creator or settings/v2/packages/project.json",str(cc.get("version")) if isinstance(cc,dict) and cc.get("version") else None)
    deps=set()
    for field in ("dependencies","devDependencies"):
        if isinstance(pkg.get(field),dict):deps.update(pkg[field])
    known=sorted(deps.intersection({"phaser","pixi.js","three","@babylonjs/core","@react-three/fiber"}))
    if known: add("web","package.json dependencies: "+", ".join(known))
    engines=sorted({m["engine"] for m in found})
    return {"project_root":str(root),"matches":found,"candidate_engine":engines[0] if len(engines)==1 else None,"ambiguous":len(engines)>1,"path_commands_present":{c:bool(shutil.which(c)) for c in ("blender","godot","godot4","UnrealEditor","rojo","node","python","ffmpeg")},"note":"Marker detection only; no engine was run. Multiple/zero matches require scope clarification. Commands found in PATH do not prove availability or MCP access."}
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("project_root",type=Path);a=ap.parse_args()
    try: print(json.dumps(inspect(a.project_root),ensure_ascii=False,indent=2))
    except (ValueError,OSError) as exc: ap.error(str(exc))
