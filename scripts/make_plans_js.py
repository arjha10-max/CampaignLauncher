#!/usr/bin/env python3
"""Bundle the plans listed in plans/scenarios/scenarios.yaml into the front end's plan picker.

    python scripts/make_plans_js.py

Writes docs/approved_plan.js and frontend/approved_plan.js (window.PLANS). Run it after editing any plan or label.
"""
import json
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent


def bundle():
    entries = yaml.safe_load((ROOT / "plans/scenarios/scenarios.yaml").read_text())
    plans = [{"id": Path(e["file"]).name, "label": e["label"], "group": e["group"], "note": e["note"],
              "yaml": (ROOT / "plans" / e["file"]).read_text()} for e in entries]
    return "window.PLANS = " + json.dumps(plans, indent=1, ensure_ascii=False) + ";\n"


if __name__ == "__main__":
    js = bundle()
    for folder in ("docs", "frontend"):
        (ROOT / folder / "approved_plan.js").write_text(js)
    print(f"wrote {js.count(chr(10))} lines to docs/ and frontend/ approved_plan.js")
