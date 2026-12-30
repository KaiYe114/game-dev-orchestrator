#!/usr/bin/env python3
"""Read an explicit project profile and recommend reference files; no network or writes."""
import argparse
import json
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
CORE=["references/core/mentor-flow.md","references/core/intake.md","references/core/stages.md","references/core/work-management.md","references/core/prompt-recipes.md"]
ENGINE={"ue":"unreal","ue5":"unreal","unreal":"unreal","unreal engine":"unreal","虚幻引擎":"unreal","roblox":"roblox","roblox studio":"roblox","cocos":"cocos-wechat","cocos creator":"cocos-wechat","unity":"unity","godot":"godot","web":"web","browser":"web","custom":"custom"}
RELEASE={"微信":"wechat","微信小游戏":"wechat","wechat":"wechat","wechat mini game":"wechat","roblox":"roblox","steam":"pc-store","pc":"pc-store","local pc":"pc-store","epic games store":"pc-store","windows":"pc-store","app store":"mobile-web","google play":"mobile-web","web":"mobile-web","ios":"mobile-web","android":"mobile-web","console":"mobile-web"}
GENRE={"动作":"action","action":"action","射击":"action","shooter":"action","肉鸽":"action","roguelike":"action","roguelite":"action","赛车":"action","racing":"action","platformer":"action","模拟经营":"sim-management","simulation":"sim-management","management":"sim-management","casual":"sim-management","休闲":"sim-management","社交":"sim-management","social":"sim-management","rpg":"survival-rpg","survival":"survival-rpg","生存":"survival-rpg","探索":"survival-rpg","exploration":"survival-rpg","驯兽":"survival-rpg","creature collecting":"survival-rpg","collection":"survival-rpg","养成":"survival-rpg","puzzle":"puzzle-strategy","解谜":"puzzle-strategy","strategy":"puzzle-strategy","策略":"puzzle-strategy","card":"puzzle-strategy","卡牌":"puzzle-strategy","tower defense":"puzzle-strategy","塔防":"puzzle-strategy"}
TASK={"art":"art-direction","美术":"art-direction","character":"character-3d","character-3d":"character-3d","人物建模":"character-3d","rigging":"character-3d","骨骼绑定":"character-3d","skinning":"character-3d","蒙皮":"character-3d","props":"props-3d","道具":"props-3d","environment":"environment-3d","场景":"environment-3d","map":"environment-3d","2d":"2d","2d assets":"2d","animation":"animation","动作":"animation","ui":"ui","ux":"ui","ui/ux":"ui","audio":"audio-vfx","vfx":"audio-vfx","音效":"audio-vfx","特效":"audio-vfx","narrative":"narrative","剧情":"narrative","economy":"economy","数值":"economy","qa":"qa-performance","performance":"qa-performance","测试":"qa-performance","性能":"qa-performance","analytics":"analytics-liveops","liveops":"analytics-liveops","运营":"analytics-liveops"}
def norm(x): return str(x).strip().lower()
def vals(v): return v if isinstance(v,list) else ([v] if v else [])
def route(p):
    selected={}; warnings=[]; missing=[]
    def add(path,reason):
        if not (BASE/path).is_file(): raise RuntimeError("Broken reference: "+path)
        selected.setdefault(path,[]).append(reason)
    for r in CORE: add(r,"core")
    e=norm(p.get("engine",""))
    if e not in ("","unknown","未知"):
        name=ENGINE.get(e,"custom");add("references/engine/"+name+".md","engine: "+e)
        if name=="custom": warnings.append("Unknown engine; verify official docs and capabilities before execution.")
    else: missing.append("engine")
    tasks=[norm(t) for t in vals(p.get("tasks"))]
    mode=norm(p.get("workflow_mode",""))
    if mode in ("resume","existing","接手","续作"): add("references/core/project-detection.md","existing project")
    if mode in ("iterate","continuous","持续优化","持续试玩") or any(t in ("iterate","playtest","持续优化","持续试玩") for t in tasks): add("references/core/iteration-loop.md","bounded iteration")
    stage=norm(p.get("stage",""))
    release_task=any(t in ("release","publish","发布","上线","上架","package","打包") for t in tasks) or stage in ("release","上线","发布","beta")
    channels=vals(p.get("release_channels"))
    if not channels: missing.append("release_channels")
    if release_task:
        for c in channels:
            ch=norm(c)
            if ch in RELEASE: add("references/release/"+RELEASE[ch]+".md","channel: "+ch)
            else: warnings.append("Unknown release channel: "+ch+"; consult official channel docs.")
    if not tasks or any(t in ("gameplay","design","玩法","策划","prototype","原型") for t in tasks):
        add("references/genre/design-loop.md","design/prototype")
        for g in vals(p.get("genres")):
            g=norm(g)
            if g in GENRE: add("references/genre/"+GENRE[g]+".md","genre: "+g)
            else: warnings.append("Unmapped genre: "+g+"; use general loop and verify needs.")
    d=norm(p.get("dimension",""))
    if d in ("","unknown","未知"): missing.append("dimension")
    if not p.get("runtime_devices"): missing.append("runtime_devices")
    if not p.get("genres"): missing.append("genres")
    n=norm(p.get("network",""))
    if n in ("","unknown","未知"): missing.append("network")
    elif n in ("online","multiplayer","co-op","coop","pvp","pve online","多人在线","联机","合作联机","竞技"):
        if not tasks or any(t in ("network","gameplay","design","联机","玩法","qa","测试","release","发布") for t in tasks): add("references/genre/multiplayer.md","network: "+n)
    for t in tasks:
        if t in TASK:
            card=TASK[t]
            if d in ("2d","2.5d") and card in ("character-3d","props-3d","environment-3d"):
                if t in ("rigging","骨骼绑定","skinning","蒙皮","character-3d") or d=="2.5d":
                    warnings.append("Confirm whether this task actually needs 3D or 2D skeleton/geometry: "+t)
                if d=="2d": card="2d"
                else: add("references/pipeline/2d.md","2.5D component; confirm 3D requirement")
            if card=="2d" and d=="3d": warnings.append("2D task in 3D project may be valid (UI/concept); use only relevant sections.")
            add("references/pipeline/"+card+".md","task: "+t)
        elif t in ("release","publish","发布","上线","上架","package","打包"):
            add("references/pipeline/qa-performance.md","release gate")
            add("references/core/quality.md","rights and approval")
        elif t in ("gameplay","design","玩法","策划","prototype","原型","network","联机","iterate","playtest","持续优化","持续试玩"):
            pass
        elif t in ("cases","案例","research cases"):
            add("references/core/cases.md","explicit case research")
        else: warnings.append("Unmapped task: "+t+"; use index and confirm scope.")
    return {"reference_root":"game-dev-orchestrator","read": [{"path":k,"reason":v} for k,v in selected.items()], "missing_dimensions":missing, "warnings":warnings, "note":"Read only the relevant sections; advisory paths, not a permission grant or completion record."}
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("profile",type=Path);a=ap.parse_args()
    p=json.loads(a.profile.read_text(encoding="utf-8"))
    if not isinstance(p,dict): ap.error("profile must be a JSON object")
    print(json.dumps(route(p),ensure_ascii=False,indent=2))
