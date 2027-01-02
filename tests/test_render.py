"""Tests for tools/render.py: the Markdown -> Typst conversion, the refusals that keep a wrong or
unverified problem off a sheet, and one end-to-end render.

    uv run pytest -q tests/test_render.py

The end-to-end test needs the mitex Typst package, fetched from the Typst registry on first use and
cached after; it is skipped, with the reason, if the fetch fails.
"""
import importlib.util
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("render", REPO / "tools" / "render.py")
render = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render)

GRAPH = {"skills": [{"id": "ma.alg.structure", "name": "S", "area": "maths", "prerequisites": [],
                     "ac9": None, "description": "d"}]}
BODY = "\n## Problem\n\n{statement}\n\n## Hints\n\n1. H\n\n## Solution\n\nS\n\n## Check\n\nC\n"


def problem(pid="ma-0001", version=1, status="verified", statement="Find $x$.", parts=None, minutes=5):
    answer = {"kind": "exact", "value": "1", "check": "1"}
    if parts:
        answer = {"parts": [{"label": p, "kind": "exact", "value": "1", "check": "1"} for p in parts]}
    return ({"id": pid, "version": version, "title": f"Title {pid}", "area": "maths",
             "skills": ["ma.alg.structure"], "difficulty": 3, "time_minutes": minutes, "answer": answer,
             "status": status, "author": "test",
             "verified_by": "problem-verifier 01/01/2027" if status == "verified" else None,
             "source": "original"}, statement)


def make_repo(tmp_path, problems, refs):
    (tmp_path / "skills").mkdir()
    (tmp_path / "skills" / "graph.yml").write_text(yaml.safe_dump(GRAPH), encoding="utf-8")
    (tmp_path / "problems" / "maths").mkdir(parents=True)
    for fm, statement in problems:
        text = "---\n" + yaml.safe_dump(fm, sort_keys=False) + "---\n" + BODY.format(statement=statement)
        (tmp_path / "problems" / "maths" / f"{fm['id']}.md").write_text(text, encoding="utf-8")
    (tmp_path / "sheets").mkdir()
    sheet = tmp_path / "sheets" / "sh-0001.yml"
    sheet.write_text(yaml.safe_dump({"id": "sh-0001", "title": "Structure", "created": "01/01/2027",
                                     "problems": refs}), encoding="utf-8")
    return sheet


# ---------------------------------------------------------------- conversion

CONVERSIONS = [
    ("inline_maths", "Solve $x^2 = 4$.", ['#"Solve "', "#mi(`x^2 = 4`)", '#"."']),
    ("display_maths", "Then $$(a-12)(b-12)=144$$", ["#mitex(`(a-12)(b-12)=144`)"]),
    ("bold_and_italic", "**Note** and _this_", ['#strong("Note")', '#emph("this")']),
    ("quotes_and_backslash", 'He said "go" \\ now', ['#"He said \\"go\\" \\\\ now"']),
    ("escaped_dollar", "It costs \\$5.", ['#"It costs $5."']),
    ("typst_markup_is_literal", "A #hash, a [bracket] and = sign", ['#"A #hash, a [bracket] and = sign"']),
]


@pytest.mark.parametrize("text, expected", [c[1:] for c in CONVERSIONS], ids=[c[0] for c in CONVERSIONS])
def test_inline_conversion(text, expected):
    out = render.inline(text)
    for piece in expected:
        assert piece in out, out


def test_part_lines_break():
    out = render.markdown("Consider:\n(a) the first\n(b) the second")
    assert out.count("#linebreak()") == 2


def test_unbalanced_dollar_refused():
    with pytest.raises(render.RenderError, match="unbalanced"):
        render.inline("costs $5 each")


def test_backtick_in_maths_refused():
    with pytest.raises(render.RenderError, match="backtick"):
        render.inline("$a`b$")


def test_qr_payload_per_page():
    assert render.qr_payloads("sh-0007", 3) == ["sh-0007/1", "sh-0007/2", "sh-0007/3"]


# ---------------------------------------------------------------- refusals

def test_draft_problem_refused_without_draft(tmp_path):
    sheet = make_repo(tmp_path, [problem(status="draft")], ["ma-0001@1"])
    with pytest.raises(render.RenderError, match="verified"):
        render.render_sheet(tmp_path, sheet)


def test_resolve_refuses_draft_itself(tmp_path):
    # check.py's sheet rule also rejects a draft reference; this pins the renderer's own guard,
    # which is what stands between a draft and a PDF if the two ever disagree
    make_repo(tmp_path, [problem(status="draft")], ["ma-0001@1"])
    with pytest.raises(render.RenderError, match="only verified problems"):
        render.resolve(tmp_path, ["ma-0001@1"], draft=False)
    assert render.resolve(tmp_path, ["ma-0001@1"], draft=True)


def test_old_version_refused(tmp_path):
    sheet = make_repo(tmp_path, [problem(version=2)], ["ma-0001@1"])
    with pytest.raises(render.RenderError, match="version 2|superseded|now at version"):
        render.render_sheet(tmp_path, sheet, draft=True)


def test_repo_errors_refused(tmp_path):
    fm, statement = problem()
    fm["difficulty"] = 9
    sheet = make_repo(tmp_path, [(fm, statement)], ["ma-0001@1"])
    with pytest.raises(render.RenderError, match="difficulty"):
        render.render_sheet(tmp_path, sheet)


# ---------------------------------------------------------------- answer boxes

def explain_problem(kinds, minutes):
    fm, _ = problem(minutes=minutes)
    fm["answer"] = {"parts": [{"label": chr(97 + i), "kind": k, **({"rubric": ["r"]} if k == "explain"
                               else {"value": "1", "check": "1"})} for i, k in enumerate(kinds)]}
    return fm


def test_explain_answer_gets_a_taller_box():
    fm = explain_problem(["exact", "explain"], minutes=10)
    assert render.answer_boxes(fm) == [("a", render.ANSWER_BOX_CM), ("b", render.EXPLAIN_BOX_CM)]
    assert render.answer_boxes(problem()[0]) == [("", render.ANSWER_BOX_CM)]


def test_explain_box_comes_out_of_the_working_space():
    extra = render.EXPLAIN_BOX_CM - render.ANSWER_BOX_CM
    assert render.work_height(explain_problem(["explain"], minutes=10)) == pytest.approx(12.0 - extra)
    assert render.work_height(problem(minutes=10)[0]) == pytest.approx(12.0)


def test_working_space_keeps_its_minimum():
    assert render.work_height(explain_problem(["explain", "explain"], minutes=5)) == render.MIN_WORK_CM


def test_one_box_per_answer_with_its_height():
    fm = explain_problem(["exact", "explain"], minutes=10)
    source = render.document("sh-0001", "T", [(fm, "Explain.", "[ma-0001@1]")], draft=False)
    assert '(("a", 1.6cm), ("b", 5.0cm),)' in source


# ---------------------------------------------------------------- end to end

def test_renders_a_sheet(tmp_path):
    problems = [
        problem("ma-0001", statement="Find all integer pairs with $ab - 12a - 12b = 0$."),
        problem("ma-0002", statement="Show that\n$$\\frac{1}{n} - \\frac{1}{n+1} = \\frac{1}{n(n+1)}$$",
                minutes=12),
        problem("ma-0003", statement="A sequence:\n(a) find the 5th term\n(b) find the 50th term",
                parts=["(a)", "(b)"], minutes=10),
        problem("ma-0004", statement="**Extension.** Generalise, with \\$ amounts.", minutes=12),
    ]
    sheet = make_repo(tmp_path, problems, [f"ma-000{i}@1" for i in range(1, 5)])
    try:
        out = render.render_sheet(tmp_path, sheet)
    except render.RenderError as e:
        if "download" in str(e).lower() or "network" in str(e).lower():
            pytest.skip(f"mitex package unavailable: {e}")
        raise
    assert out.read_bytes()[:5] == b"%PDF-"
