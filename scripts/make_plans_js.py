#!/usr/bin/env python3
"""Bundle the plans listed in plans/scenarios/scenarios.yaml into the front end's plan picker.

    python scripts/make_plans_js.py

Writes approved_plan.js (window.PLANS) and guidance.js (window.GUIDANCE, from guidance/findings.yaml) into docs/ and frontend/, and stamps a version on the script tags in both
index.html files. Run it after editing any plan, label, or core.js.
"""
import hashlib, json, re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent


def bundle():
    entries = yaml.safe_load((ROOT / "plans/scenarios/scenarios.yaml").read_text())
    plans = [{"id": Path(e["file"]).name, "label": e["label"], "group": e["group"], "note": e["note"],
              "yaml": (ROOT / "plans" / e["file"]).read_text()} for e in entries]
    return "window.PLANS = " + json.dumps(plans, indent=1, ensure_ascii=False) + ";\n"


def guidance_js():
    data = yaml.safe_load((ROOT / "guidance/findings.yaml").read_text(encoding="utf-8"))
    return "window.GUIDANCE = " + json.dumps(data, indent=1, ensure_ascii=False) + ";\n"


def stamp(html, folder_files):
    """Add ?v=<hash of the file> to each local script tag, so a changed file is never served from an old browser cache."""
    for name, content in folder_files.items():
        v = hashlib.sha1(content.encode()).hexdigest()[:8]
        html = re.sub(rf'src="{re.escape(name)}(\?v=[0-9a-f]+)?"', f'src="{name}?v={v}"', html)
    return html


def stamped_index(folder, plans_js):
    files = {"approved_plan.js": plans_js, "guidance.js": guidance_js(), "core.js": (ROOT / folder / "core.js").read_text()}
    return stamp((ROOT / folder / "index.html").read_text(), files)


if __name__ == "__main__":
    js = bundle()
    for folder in ("docs", "frontend"):
        (ROOT / folder / "approved_plan.js").write_text(js)
        (ROOT / folder / "guidance.js").write_text(guidance_js())
        (ROOT / folder / "index.html").write_text(stamped_index(folder, js))
    print("wrote approved_plan.js and guidance.js and stamped script versions in docs/ and frontend/")
