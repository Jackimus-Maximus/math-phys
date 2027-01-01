"""Failure matrix for tools/check.py: each case is a fault the checker must report, or a neighbour it
must pass. A wrong answer key reaching the learner is the silent failure this guards against.

    uv run pytest -q
"""
import copy
import importlib.util
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("check", REPO / "tools" / "check.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

GRAPH = {"skills": [
    {"id": "ma.num.fractions", "name": "Fractions", "area": "maths", "prerequisites": [],
     "ac9": None, "description": "d"},
    {"id": "ph.kin.speed", "name": "Speed", "area": "physics", "prerequisites": ["ma.num.fractions"],
     "ac9": None, "description": "d"},
]}
PHYSICS = {"id": "ph-0001", "version": 1, "title": "Cycling", "area": "physics",
           "skills": ["ph.kin.speed"], "difficulty": 2, "time_minutes": 4,
           "answer": {"kind": "numeric", "value": 6.67, "unit": "m/s", "tolerance": 0.01,
                      "check": "18 km / (45 min)"},
           "status": "draft", "author": "test", "verified_by": None, "source": "original"}
MATHS = dict(PHYSICS, id="ma-0001", area="maths", skills=["ma.num.fractions"],
             answer={"kind": "exact", "value": "3/4", "check": "1/2 + 1/4"})
BODY = "\n## Problem\n\nP\n\n## Hints\n\n1. H\n\n## Solution\n\nS\n\n## Check\n\nC\n"


def write_problem(root, fm, body=BODY, name=None):
    folder = root / "problems" / fm.get("area", "physics")
    folder.mkdir(parents=True, exist_ok=True)
    text = "---\n" + yaml.safe_dump(fm, sort_keys=False) + "---\n" + body
    (folder / f"{name or fm['id']}.md").write_text(text, encoding="utf-8")


def repo(tmp_path, problems=(), graph=None, sheets=()):
    (tmp_path / "skills").mkdir()
    (tmp_path / "skills" / "graph.yml").write_text(yaml.safe_dump(graph or GRAPH), encoding="utf-8")
    for item in problems:
        fm, kwargs = item if isinstance(item, tuple) else (item, {})
        write_problem(tmp_path, fm, **kwargs)
    if sheets:
        (tmp_path / "sheets").mkdir()
        for s in sheets:
            (tmp_path / "sheets" / f"{s['id']}.yml").write_text(yaml.safe_dump(s), encoding="utf-8")
    report, *_ = check.run(tmp_path)
    return report


def edit(base, **changes):
    fm = copy.deepcopy(base)
    for key, value in changes.items():
        if key.startswith("answer__"):
            fm["answer"][key[8:]] = value
        elif value is DROP:
            fm.pop(key)
        else:
            fm[key] = value
    return fm


DROP = object()

# (case id, problems, expected substring in an error) - every case must report its fault
ERRORS = [
    ("missing_field", [edit(PHYSICS, title=DROP)], "missing title"),
    ("unknown_key", [edit(PHYSICS, dificulty=2)], "unknown key"),
    ("id_other_area", [edit(PHYSICS, id="ma-0009")], "does not match folder"),
    ("file_name_differs", [(PHYSICS, {"name": "ph-0002"})], "file name must be"),
    ("version_zero", [edit(PHYSICS, version=0)], "version must be"),
    ("skill_not_in_graph", [edit(PHYSICS, skills=["ph.kin.warp"])], "not in skills/graph.yml"),
    ("difficulty_six", [edit(PHYSICS, difficulty=6)], "difficulty must be"),
    ("status_unknown", [edit(PHYSICS, status="done")], "status must be"),
    ("verified_without_verifier", [edit(PHYSICS, status="verified")], "needs verified_by"),
    ("draft_with_verifier", [edit(PHYSICS, verified_by="v 01/01/2027")], "verified_by null"),
    ("source_copied", [edit(PHYSICS, source="copied")], "source must be"),
    ("sections_out_of_order", [(PHYSICS, {"body": BODY.replace("## Hints", "## Solution2")})],
     "sections must be"),
    ("numeric_wrong_value", [edit(PHYSICS, answer__value=7.5)], "outside"),
    ("numeric_physics_no_unit", [edit(PHYSICS, answer__unit=None)], "needs a unit"),
    ("numeric_unknown_unit", [edit(PHYSICS, answer__unit="furlongz")], "cannot evaluate"),
    ("numeric_check_has_no_unit", [edit(PHYSICS, answer__check="18000/2700")], "has units of"),
    ("numeric_check_wrong_units", [edit(PHYSICS, answer__check="18 km * 45 min")], "has units of"),
    ("numeric_tolerance_not_fraction", [edit(PHYSICS, answer__tolerance=2)], "tolerance"),
    ("exact_wrong", [edit(MATHS, answer__check="1/2 + 1/3")], "not equal"),
    ("expression_wrong", [edit(MATHS, answer={"kind": "expression", "value": "x**2 + 3*x + 2",
                                              "variables": ["x"], "check": "(x+1)*(x+3)"})],
     "not equivalent"),
    ("expression_no_variables", [edit(MATHS, answer={"kind": "expression", "value": "x + 1",
                                                     "check": "1 + x"})], "variables list"),
    ("set_wrong", [edit(MATHS, answer={"kind": "set", "value": ["2", "3"], "variables": ["x"],
                                       "check": "solve(x**2 - 4, x)"})], "gives"),
    ("explain_no_rubric", [edit(MATHS, answer={"kind": "explain"})], "rubric"),
    ("part_wrong", [edit(MATHS, answer={"parts": [
        {"label": "a", "kind": "exact", "value": "1/2", "check": "1/4 + 1/4"},
        {"label": "b", "kind": "exact", "value": "2", "check": "1 + 2"}]})], "part b"),
    ("verified_without_check", [edit(PHYSICS, status="verified", verified_by="v 01/01/2027",
                                     answer__check=None)], "needs a check"),
    ("check_does_not_parse", [edit(MATHS, answer__check="1/(")], "cannot evaluate"),
    ("reasoning_unknown_value", [edit(MATHS, reasoning=["guessing"])], "reasoning value"),
    ("reasoning_not_a_list", [edit(MATHS, reasoning="method_selection")], "reasoning must be"),
    ("reasoning_repeated", [edit(MATHS, reasoning=["justification", "justification"])], "twice"),
    ("representation_unknown_value", [edit(MATHS, representation=["musical"])], "representation value"),
    ("scaffolding_unknown_value", [edit(MATHS, scaffolding="lots")], "scaffolding must be"),
    ("part_skill_not_in_problem", [edit(MATHS, answer={"parts": [
        {"label": "a", "skills": ["ph.kin.speed"], "kind": "exact", "value": "1/2", "check": "1/4 + 1/4"}]})],
     "not in the problem's skills"),
    ("zero_answer_relative_tolerance", [edit(MATHS, answer={"kind": "numeric", "value": 0,
                                                            "check": "2 - 2"})], "give abs_tolerance"),
    ("abs_tolerance_exceeded", [edit(MATHS, answer={"kind": "numeric", "value": 0.02, "abs_tolerance": 0.001,
                                                    "check": "0"})], "outside abs_tolerance"),
    ("both_tolerances", [edit(PHYSICS, answer__abs_tolerance=0.1)], "not both"),
    ("alternatives_after_check", [(PHYSICS, {"body": BODY + "\n## Alternative solutions\n\nA\n"})],
     "sections must be"),
]


@pytest.mark.parametrize("problems, expected", [c[1:] for c in ERRORS], ids=[c[0] for c in ERRORS])
def test_reports_fault(tmp_path, problems, expected):
    # a check of None means "no check": drop the key rather than write a null
    for p in problems:
        fm = p[0] if isinstance(p, tuple) else p
        if isinstance(fm.get("answer"), dict) and fm["answer"].get("check", 0) is None:
            fm["answer"].pop("check")
        if isinstance(fm.get("answer"), dict) and fm["answer"].get("unit", 0) is None:
            fm["answer"].pop("unit")
    report = repo(tmp_path, problems)
    assert any(expected in e for e in report.errors), report.errors


PASSES = [
    ("numeric_with_units", [PHYSICS]),
    ("exact", [MATHS]),
    ("expression", [edit(MATHS, answer={"kind": "expression", "value": "x**2 + 3*x + 2",
                                        "variables": ["x"], "check": "(x+1)*(x+2)"})]),
    ("set", [edit(MATHS, answer={"kind": "set", "value": ["2", "-2"], "variables": ["x"],
                                 "check": "solve(x**2 - 4, x)"})]),
    ("explain_with_rubric", [edit(MATHS, answer={"kind": "explain", "rubric": ["states F = ma"]})]),
    ("maths_numeric_no_unit", [edit(MATHS, answer={"kind": "numeric", "value": 0.75,
                                                   "check": "3/4"})]),
    ("metadata_from_vocabularies", [edit(MATHS, reasoning=["structure_recognition", "method_selection"],
                                         representation=["symbolic"], scaffolding="none")]),
    ("part_skills_from_problem", [edit(MATHS, skills=["ma.num.fractions"], answer={"parts": [
        {"label": "a", "skills": ["ma.num.fractions"], "kind": "exact", "value": "1/2", "check": "1/4 + 1/4"}]})]),
    ("zero_answer_abs_tolerance", [edit(PHYSICS, answer={"kind": "numeric", "value": 0, "unit": "m/s",
                                                         "abs_tolerance": 0.01, "check": "5 m/s - 18 km/h"})]),
    ("alternative_solutions_section", [(PHYSICS, {"body": BODY.replace(
        "## Check", "## Alternative solutions\n\nA\n\n## Check")})]),
]


@pytest.mark.parametrize("problems", [c[1] for c in PASSES], ids=[c[0] for c in PASSES])
def test_passes(tmp_path, problems):
    report = repo(tmp_path, problems)
    assert report.errors == []


def test_draft_without_check_warns_not_fails(tmp_path):
    fm = edit(PHYSICS)
    fm["answer"].pop("check")
    report = repo(tmp_path, [fm])
    assert report.errors == []
    assert any("no check calculation yet" in w for w in report.warnings)


GRAPH_CASES = [
    ("cycle", [("ma.num.fractions", ["ph.kin.speed"])], "prerequisite cycle"),
    ("unknown_prerequisite", [("ma.num.fractions", ["ma.num.missing"])], "unknown prerequisite"),
]


@pytest.mark.parametrize("changes, expected", [c[1:] for c in GRAPH_CASES], ids=[c[0] for c in GRAPH_CASES])
def test_graph_faults(tmp_path, changes, expected):
    graph = copy.deepcopy(GRAPH)
    for sid, prereqs in changes:
        next(s for s in graph["skills"] if s["id"] == sid)["prerequisites"] = prereqs
    report = repo(tmp_path, graph=graph)
    assert any(expected in e for e in report.errors), report.errors


def test_graph_area_must_match_prefix(tmp_path):
    graph = copy.deepcopy(GRAPH)
    graph["skills"][0]["area"] = "physics"
    report = repo(tmp_path, graph=graph)
    assert any("does not match the id prefix" in e for e in report.errors)


VERIFIED = edit(PHYSICS, status="verified", verified_by="problem-verifier 01/01/2027")
SHEET_CASES = [
    ("ref_to_draft", [PHYSICS], "ph-0001@1", "verified problems only", "errors"),
    ("ref_to_future_version", [VERIFIED], "ph-0001@2", "is at version", "errors"),
    ("ref_to_missing_problem", [VERIFIED], "ph-0042@1", "no such problem", "errors"),
    ("ref_superseded", [edit(VERIFIED, version=2)], "ph-0001@1", "superseded", "warnings"),
]


@pytest.mark.parametrize("problems, ref, expected, where", [c[1:] for c in SHEET_CASES],
                         ids=[c[0] for c in SHEET_CASES])
def test_sheet_refs(tmp_path, problems, ref, expected, where):
    sheet = {"id": "sh-0001", "title": "T", "created": "01/01/2027", "problems": [ref]}
    report = repo(tmp_path, problems, sheets=[sheet])
    assert any(expected in line for line in getattr(report, where)), (report.errors, report.warnings)


def test_sheet_of_verified_problems_passes(tmp_path):
    sheet = {"id": "sh-0001", "title": "T", "created": "01/01/2027", "problems": ["ph-0001@1"]}
    report = repo(tmp_path, [VERIFIED], sheets=[sheet])
    assert report.errors == [] and report.warnings == []


def test_this_repo_passes():
    report, *_ = check.run(REPO)
    assert report.errors == []
