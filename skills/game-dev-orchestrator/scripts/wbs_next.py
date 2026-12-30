#!/usr/bin/env python3
"""Validate a CSV task dependency graph and suggest executable next cards, without changing it."""
import argparse,csv,json,re,sys
from pathlib import Path
STATUSES={"DRAFT","READY","IN_PROGRESS","REVIEW","PASS","REWORK","BLOCKED","DEFERRED"}
def check(rows):
    items={};errors=[]
    for row in rows:
        x=(row.get("id") or "").strip()
        if not x:errors.append("Missing task ID");continue
        if x in items: errors.append("Duplicate task ID: "+x);continue
        row=dict(row);row["status"]=(row.get("status") or "").strip().upper()
        row["deps"]=[s.strip() for s in re.split(r"[;,|]",row.get("dependencies") or "") if s.strip()]
        if row["status"] not in STATUSES:errors.append("Invalid status: "+x)
        if row["status"]=="PASS" and not (row.get("evidence") or "").strip():errors.append("PASS lacks evidence: "+x)
        items[x]=row
    for x,row in items.items():
        for dep in row["deps"]:
            if dep==x:errors.append("Self dependency: "+x)
            elif dep not in items:errors.append(f"Missing dependency: {x} -> {dep}")
    seen=set();active=set()
    def visit(x):
        if x in active:errors.append("Cycle involving: "+x);return
        if x in seen or x not in items:return
        active.add(x)
        for dep in items[x]["deps"]:visit(dep)
        active.remove(x);seen.add(x)
    for x in items:visit(x)
    if errors:return {"errors":list(dict.fromkeys(errors)),"ready":[],"waiting":[]}
    ready=[];waiting=[]
    for x,r in items.items():
        if r["status"] not in ("READY","REWORK"):continue
        not_done=[dep for dep in r["deps"] if items[dep]["status"]!="PASS"]
        rec={"id":x,"title":r.get("task_title",""),"priority":r.get("priority",""),"dependencies":r["deps"]}
        if not_done:rec["waiting_for"]=not_done;waiting.append(rec)
        else:ready.append(rec)
    ready.sort(key=lambda r:({"P0":0,"P1":1,"P2":2}.get(r["priority"],9),r["id"]))
    return {"errors":[],"ready":ready,"waiting":waiting,"pass_count":sum(r["status"]=="PASS" for r in items.values()),"task_count":len(items),"note":"Candidates only. Check scope, tool and resource access and approval before acting. A status is not a verified artifact."}
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("wbs_csv",type=Path);a=ap.parse_args()
    with a.wbs_csv.open(encoding="utf-8-sig",newline="") as f:r=check(list(csv.DictReader(f)))
    print(json.dumps(r,ensure_ascii=False,indent=2))
    sys.exit(1 if r["errors"] else 0)
