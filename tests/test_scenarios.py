"""Scenario tests: every plan in the front-end dropdown must do exactly what its label says."""
import subprocess, sys
from pathlib import Path
import pytest, yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import build
import make_plans_js

SCENARIOS = yaml.safe_load((ROOT / "plans/scenarios/scenarios.yaml").read_text())
BY_FILE = {s["file"]: s for s in SCENARIOS}


def plan(name):
    return build.load_plan(ROOT / "plans" / name)


def ids():
    return [Path(s["file"]).stem for s in SCENARIOS]


@pytest.mark.parametrize("s", SCENARIOS, ids=ids())
def test_expected_error_and_warning_counts(s):
    errors, warnings = build.validate(plan(s["file"]))
    assert (len(errors), len(warnings)) == (s["errors"], s["warnings"]), (errors, warnings)


@pytest.mark.parametrize("s", SCENARIOS, ids=ids())
def test_cli_blocks_on_errors_and_writes_files_otherwise(s, tmp_path):
    r = subprocess.run([sys.executable, str(ROOT / "build.py"), str(ROOT / "plans" / s["file"]), "--out", str(tmp_path)],
                       capture_output=True, text=True)
    written = sorted(p.name for p in tmp_path.iterdir())
    if s["errors"]:
        assert r.returncode == 1
        assert written == ["launch_summary.md"], "a blocked plan must write no launch files"
    else:
        assert r.returncode == 0
        assert written == ["google_ads_editor.csv", "launch_summary.md", "meta_bulk_import.csv"]


def _paused(p):
    g = [r for r in build.google_rows(p) if r["Campaign Type"] and r["Campaign Status"] == "Paused"]
    ad_groups = [r for r in build.google_rows(p) if r["Ad Group"] and not r["Keyword"] and r["Ad Group Status"] == "Paused"]
    m = [r["Ad Name"] for r in build.meta_rows(p) if r["Ad Status"] == "PAUSED"]
    return g, ad_groups, m


def test_clean_launch_pauses_nothing_and_survives_the_brand_stress_test():
    p = plan("scenarios/02_clean_launch.yaml")
    g, ag, m = _paused(p)
    assert (g, ag, m) == ([], [], [])
    f = build.forecast(p)
    assert 250 <= f["base"]["cpa"] <= 280 and f["stress_brand"]["cpa"] <= 280
    assert round(f["base"]["spend"]) == 120000  # fully allocated, matches the cap


def test_missing_creative_pauses_exactly_those_three_ads():
    _, _, m = _paused(plan("scenarios/03_missing_creative.yaml"))
    assert sorted(m) == ["Retargeting_Second_Creative", "Static_Agents_vs_Manual", "UGC_Founder_v3_NewHook"]


def test_unfilled_placeholders_pause_the_two_ad_groups_that_use_them():
    warnings = build.validate(plan("scenarios/04_unfilled_placeholders.yaml"))[1]
    assert sorted(w.split(":")[0] for w in warnings) == ["google/Search_Brand_US/Brand_Core", "google/Search_NonBrand_US/Alternatives_Competitor"]


def test_unverified_uk_gate_builds_paused_with_no_budget_and_keeps_the_cap_allocated():
    p = plan("scenarios/05_unverified_uk_gate.yaml")
    uk = [r for r in build.google_rows(p) if r["Campaign"].startswith("GOOG_Search_NonBrand_UK") and r["Campaign Type"]][0]
    assert uk["Campaign Status"] == "Paused" and uk["Campaign Daily Budget"] == ""
    assert round(build.forecast(p)["base"]["spend"]) == 120000


def test_weak_brand_stress_test_forecasts_fine_but_breaks_the_ceiling_under_stress():
    p = plan("scenarios/06_weak_brand_stress_test.yaml")
    f = build.forecast(p)
    assert 250 <= f["base"]["cpa"] <= 280 < f["stress_brand"]["cpa"]
    assert f["haircut_label"] == "Brand 50% non-incremental"


def test_over_the_cap_reports_both_limits():
    errors = build.validate(plan("scenarios/07_over_the_cap.yaml"))[0]
    assert any("exceeds platform split" in e for e in errors) and any("exceeds monthly cap" in e for e in errors)


def test_shared_budget_is_the_only_error():
    errors = build.validate(plan("scenarios/08_shared_budget.yaml"))[0]
    assert len(errors) == 1 and "shared budgets" in errors[0]


def test_long_headline_is_the_only_error():
    errors = build.validate(plan("scenarios/09_headline_too_long.yaml"))[0]
    assert len(errors) == 1 and "headline over 30" in errors[0]


def test_forecast_outside_target_is_the_error():
    errors = build.validate(plan("scenarios/10_forecast_outside_target.yaml"))[0]
    assert len(errors) == 1 and "outside" in errors[0]


def test_every_scenario_file_is_listed_in_the_dropdown_registry():
    on_disk = {f"scenarios/{p.name}" for p in (ROOT / "plans/scenarios").glob("*.yaml") if p.name != "scenarios.yaml"}
    assert on_disk | {"2026-12_rebuild.yaml"} == set(BY_FILE)


def test_front_end_plan_picker_is_in_sync_with_the_plans():
    expected = make_plans_js.bundle()
    assert (ROOT / "docs/approved_plan.js").read_text() == expected, "run: python scripts/make_plans_js.py"
    assert (ROOT / "frontend/approved_plan.js").read_text() == expected
    for folder in ("docs", "frontend"):
        assert (ROOT / folder / "guidance.js").read_text() == make_plans_js.guidance_js(), "run: python scripts/make_plans_js.py"
    for folder in ("docs", "frontend"):
        html = (ROOT / folder / "index.html").read_text()
        assert html == make_plans_js.stamped_index(folder, expected), f"{folder}/index.html script versions are stale: run python scripts/make_plans_js.py"
    for f in ("index.html", "core.js"):
        assert (ROOT / "docs" / f).read_text() == (ROOT / "frontend" / f).read_text(), f"docs/ and frontend/ {f} differ"
