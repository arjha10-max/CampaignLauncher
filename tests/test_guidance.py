"""Every warning and error must come with plain-English guidance: meaning, causes, next steps, who to contact."""
import copy, subprocess, sys
from pathlib import Path
import pytest, yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build

ENTRIES = build.GUIDANCE["findings"]
SCENARIOS = yaml.safe_load((ROOT / "plans/scenarios/scenarios.yaml").read_text())
APPROVED = build.load_plan(ROOT / "plans/2026-12_rebuild.yaml")


def scenario_plans():
    return [build.load_plan(ROOT / "plans" / s["file"]) for s in SCENARIOS]


def mutated(fn):
    p = copy.deepcopy(APPROVED); fn(p); return p


def _dup_concept(p):
    a = p["meta"]["campaigns"][1]["adsets"][0]; a["ads"].append(dict(a["ads"][0], name="extra"))


# plans that trigger the errors no scenario covers, so every guidance entry meets a real message
EXTRA_PLANS = [
    mutated(lambda p: p["meta"]["campaigns"][0].update(monthly_budget=0)),
    mutated(lambda p: p["meta"]["campaigns"][1]["adsets"][0].update(monthly_budget=1000)),
    mutated(_dup_concept),
    mutated(lambda p: p["google"]["campaigns"][0]["ad_groups"][0]["rsa"].update(headlines=["One", "Two"])),
    mutated(lambda p: p["google"]["campaigns"][0]["ad_groups"][0]["rsa"]["descriptions"].__setitem__(0, "x" * 91)),
]


def all_findings():
    for p in scenario_plans() + EXTRA_PLANS:
        e, w = build.validate(p)
        yield e, w


@pytest.mark.parametrize("g", ENTRIES + list(build.GUIDANCE["fallback"].values()), ids=lambda g: g["id"])
def test_every_entry_is_complete(g):
    for key in ("title", "effect", "meaning", "contact"):
        assert g[key].strip(), key
    assert len(g["causes"]) >= 1 and len(g["steps"]) >= 1
    if "severity" in g:
        assert g["severity"] in ("error", "warning")


def test_no_finding_falls_back_to_generic_guidance():
    fallbacks = {g["id"] for g in build.GUIDANCE["fallback"].values()}
    for e, w in all_findings():
        for grp in build.explain(e, w):
            assert grp["g"]["id"] not in fallbacks, grp["items"]


def test_every_guidance_entry_is_matched_by_a_real_finding():
    used = set()
    for e, w in all_findings():
        used |= {grp["g"]["id"] for grp in build.explain(e, w)}
    unused = {g["id"] for g in ENTRIES} - used
    assert not unused, f"guidance entries no finding ever triggers (message changed?): {unused}"


def test_unknown_findings_get_a_safe_fallback():
    (grp,) = build.explain(["something new and unexpected"], [])
    assert grp["g"]["id"] == "fallback_error" and grp["items"] == ["something new and unexpected"]


def test_same_kind_of_finding_is_grouped_and_errors_come_first():
    e, w = build.validate(build.load_plan(ROOT / "plans/scenarios/03_missing_creative.yaml"))
    groups = build.explain(e, w)
    assert len(groups) == 1 and len(groups[0]["items"]) == 3
    e, w = build.validate(build.load_plan(ROOT / "plans/scenarios/10_forecast_outside_target.yaml"))
    assert [g["severity"] for g in build.explain(e, w)] == ["error", "warning"]


def _summary(name, tmp_path):
    subprocess.run([sys.executable, str(ROOT / "build.py"), str(ROOT / "plans" / name), "--out", str(tmp_path)], capture_output=True)
    return (tmp_path / "launch_summary.md").read_text()


def test_summary_explains_each_finding_for_a_blocked_plan(tmp_path):
    s = _summary("scenarios/07_over_the_cap.yaml", tmp_path)
    assert "## What to do next" in s
    assert "### A platform is planned above its approved budget (1 error)" in s
    assert "### Total spend is above the monthly cap (1 error)" in s
    assert "- **Who to contact:** Strategy lead to fix the plan." in s


def test_clean_launch_summary_has_no_next_steps_section(tmp_path):
    assert "What to do next" not in _summary("scenarios/02_clean_launch.yaml", tmp_path)
