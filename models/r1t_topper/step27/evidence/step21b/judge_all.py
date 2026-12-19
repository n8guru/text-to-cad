"""Run the canonical readiness-gate intention judge through the class:vision router on each pack still."""
import json, sys, glob, os
from pathlib import Path
sys.path.insert(0, os.path.expanduser("~/forage-worktrees/pool-slot-1"))
from tools.qc_gate import run_gate as R
from app.generation import readiness_gate as gate
PACK = Path(os.path.expanduser("~/evidence/r1t-task174700-pack"))
judge = R.http_judge(R.ROUTER_URL, "class:vision", timeout=300, key_file=R.ROUTER_KEY_FILE)
arts = []
for png in sorted(PACK.glob("0*.png")):
    cl = json.loads((PACK / (png.stem + ".checklist.json")).read_text())
    art = R.build_intention_artifact(media=png, checklist=cl, producer="claude-sonnet-5-5 (task 174700)",
        judge=judge, judge_model="class:vision", judge_provider="forage-router")
    served = (judge.served[-1] if judge.served else "class:vision")
    art["judge"] = {"model": served, "provider": "forage-router"}
    arts.append(art)
    pv = gate.evaluate({"producer": art["producer"], "intention_qc": [art]}, subjects=[{"url": str(png), "kind": "image"}], resolve_sha256=lambda _u, s=art["subject_sha256"]: s)
    print(png.name, pv["verdict"], served, [ (r["id"], r["raw"][:110]) for r in art["results"]], flush=True)
(PACK / "readiness_all.json").write_text(json.dumps({"producer": "claude-sonnet-5-5 (task 174700)", "intention_qc": arts}, indent=1))
