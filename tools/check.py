#!/usr/bin/env python3
"""Validate the repo's skill graph, problems and sheets, and check every problem's answer by code.

    uv run python tools/check.py

Rules are the ones stated in docs/problem-format.md, docs/verification.md and docs/sheets.md:

  graph     skills/graph.yml: fields, id form, area matches prefix, no duplicates, prerequisites
            exist, no cycles
  problems  problems/<area>/<id>.md: front matter fields and types, no unknown keys, id matches
            file and area, skills in the graph, sections Problem, Hints, Solution, Check in order,
            answer well formed for its kind, and its `check` calculation agrees with its value;
            optional reasoning, representation and scaffolding from their vocabularies; per-part
            skills drawn from the problem's skills; optional Alternative solutions section
  sheets    sheets/<id>.yml: fields, id form, every `id@version` exists, is not newer than the
            problem, and is `verified` when it is the current version

`check` strings are evaluated with sympy (and pint for quantities with units). They are code: they
are written by the repo's agents and reviewed in pull requests like any other code.

Prints `FAIL <path>: <message>` per error and `WARN <path>: <message>` per warning, then a summary
line, `PASS: ...` (exit 0) or `FAIL: ...` (exit 1).
"""
import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent

AREAS = {"maths": "ma", "physics": "ph"}
STATUSES = {"draft", "verified", "retired"}
KINDS = {"numeric", "exact", "expression", "set", "explain"}
REQUIRED = ("id", "version", "title", "area", "skills", "difficulty", "time_minutes", "answer",
            "status", "author", "verified_by", "source")
OPTIONAL = ("reasoning", "representation", "scaffolding")
ALLOWED = set(REQUIRED) | set(OPTIONAL)
REASONING = {"direct_application", "method_selection", "structure_recognition", "model_construction",
             "generalisation", "justification"}
REPRESENTATION = {"numeric", "symbolic", "graphical", "tabular", "geometric", "verbal"}
SCAFFOLDING = {"explicit", "partial", "none"}
SECTIONS = ["Problem", "Hints", "Solution", "Check"]
SECTIONS_WITH_ALTERNATIVES = ["Problem", "Hints", "Solution", "Alternative solutions", "Check"]
SKILL_FIELDS = ("id", "name", "area", "prerequisites", "ac9", "description")
SKILL_ID = re.compile(r"^(ma|ph)\.[a-z0-9]+\.[a-z0-9]+$")
PROBLEM_ID = re.compile(r"^(ma|ph)-\d{4}$")
SHEET_ID = re.compile(r"^sh-\d{4}$")
REF = re.compile(r"^((?:ma|ph)-\d{4})@(\d+)$")
DATE = re.compile(r"^\d{2}/\d{2}/\d{4}$")
DEFAULT_TOLERANCE = 0.01


@dataclass
class Report:
    errors: list = field(default_factory=list)
    warnings: list = field(default_factory=list)

    def fail(self, path, message):
        self.errors.append(f"FAIL {rel(path)}: {message}")

    def warn(self, path, message):
        self.warnings.append(f"WARN {rel(path)}: {message}")


def rel(path):
    try:
        return str(Path(path).relative_to(ROOT))
    except ValueError:
        return str(path)


# ---------------------------------------------------------------- graph

def check_graph(root, report):
    """Return {skill id: skill} for the skills that are well formed."""
    path = root / "skills" / "graph.yml"
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as e:
        report.fail(path, f"unreadable: {e}")
        return {}
    skills = {}
    for i, s in enumerate(data.get("skills") or []):
        sid = s.get("id") if isinstance(s, dict) else None
        where = f"skill {sid or '#' + str(i)}"
        if not isinstance(s, dict):
            report.fail(path, f"{where}: not a mapping")
            continue
        missing = [k for k in SKILL_FIELDS if k not in s]
        if missing:
            report.fail(path, f"{where}: missing {', '.join(missing)}")
            continue
        if not SKILL_ID.match(str(sid)):
            report.fail(path, f"{where}: id must look like ma.alg.linear1")
            continue
        if AREAS.get(s["area"]) != sid.split(".")[0]:
            report.fail(path, f"{where}: area '{s['area']}' does not match the id prefix")
        if sid in skills:
            report.fail(path, f"{where}: duplicate id")
        if not isinstance(s["prerequisites"], list):
            report.fail(path, f"{where}: prerequisites must be a list")
            continue
        skills[sid] = s
    for sid, s in skills.items():
        for p in s["prerequisites"]:
            if p not in skills:
                report.fail(path, f"skill {sid}: unknown prerequisite {p}")
    cycle = find_cycle(skills)
    if cycle:
        report.fail(path, f"prerequisite cycle: {' -> '.join(cycle)}")
    return skills


def find_cycle(skills):
    state, stack = {}, []

    def visit(n):
        state[n] = "open"
        stack.append(n)
        for p in skills[n]["prerequisites"]:
            if p not in skills:
                continue
            if state.get(p) == "open":
                return stack[stack.index(p):] + [p]
            if p not in state:
                found = visit(p)
                if found:
                    return found
        state[n] = "done"
        stack.pop()
        return None

    for n in skills:
        if n not in state:
            found = visit(n)
            if found:
                return found
    return None


# ---------------------------------------------------------------- answers

def sympy_parse(text, variables=()):
    import sympy
    from sympy.parsing.sympy_parser import parse_expr, standard_transformations
    local = {v: sympy.Symbol(v) for v in variables}
    return parse_expr(str(text), local_dict=local, transformations=standard_transformations)


def equal(a, b):
    import sympy
    try:
        return sympy.simplify(a - b) == 0
    except TypeError:
        return False


def check_answer(ans, problem_area, status, report, path, where="answer", skills=()):
    """Validate one answer mapping and run its check. Returns nothing; reports problems.
    `skills` is the problem's skills list, which a part's own `skills` must be drawn from."""
    if not isinstance(ans, dict):
        report.fail(path, f"{where}: must be a mapping")
        return
    if "parts" in ans:
        parts = ans["parts"]
        if not isinstance(parts, list) or not parts:
            report.fail(path, f"{where}: parts must be a non-empty list")
            return
        for i, part in enumerate(parts):
            label = part.get("label") if isinstance(part, dict) else None
            if not label:
                report.fail(path, f"{where}: part {i + 1} has no label")
                continue
            part_skills = part.get("skills")
            if part_skills is not None:
                if not isinstance(part_skills, list) or not part_skills:
                    report.fail(path, f"{where} part {label}: skills must be a non-empty list")
                else:
                    for s in part_skills:
                        if s not in skills:
                            report.fail(path, f"{where} part {label}: skill {s} is not in the problem's skills")
            check_answer(part, problem_area, status, report, path, f"{where} part {label}", skills)
        return
    kind = ans.get("kind")
    if kind not in KINDS:
        report.fail(path, f"{where}: kind must be one of {', '.join(sorted(KINDS))}")
        return
    if kind == "explain":
        rubric = ans.get("rubric")
        if not isinstance(rubric, list) or not rubric:
            report.fail(path, f"{where}: an explain answer needs a non-empty rubric list")
        return
    if "value" not in ans:
        report.fail(path, f"{where}: missing value")
        return
    check = ans.get("check")
    try:
        if kind == "numeric":
            numeric(ans, problem_area, check, report, path, where)
        elif kind == "exact":
            value = sympy_parse(ans["value"])
            if check is not None and not equal(sympy_parse(check), value):
                report.fail(path, f"{where}: check {check!r} is not equal to value {ans['value']!r}")
        elif kind == "expression":
            variables = ans.get("variables")
            if not isinstance(variables, list) or not variables:
                report.fail(path, f"{where}: an expression answer needs a variables list")
                return
            value = sympy_parse(ans["value"], variables)
            if check is not None and not equal(sympy_parse(check, variables), value):
                report.fail(path, f"{where}: check {check!r} is not equivalent to value {ans['value']!r}")
        elif kind == "set":
            if not isinstance(ans["value"], list):
                report.fail(path, f"{where}: a set answer's value must be a list")
                return
            variables = ans.get("variables") or []
            value = [sympy_parse(v, variables) for v in ans["value"]]
            if check is not None:
                got = sympy_parse(check, variables)
                got = list(got) if hasattr(got, "__iter__") else [got]
                if not same_set(got, value):
                    report.fail(path, f"{where}: check {check!r} gives {got}, value is {ans['value']}")
    except Exception as e:  # a value or check that does not parse
        report.fail(path, f"{where}: cannot evaluate ({type(e).__name__}: {e})")
        return
    if check is None:
        if status == "verified":
            report.fail(path, f"{where}: a verified problem needs a check calculation")
        elif status == "draft":
            report.warn(path, f"{where}: no check calculation yet (required before verification)")


def numeric(ans, area, check, report, path, where):
    value = ans["value"]
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        report.fail(path, f"{where}: a numeric value must be a number")
        return
    if "tolerance" in ans and "abs_tolerance" in ans:
        report.fail(path, f"{where}: give tolerance or abs_tolerance, not both")
        return
    tolerance = ans.get("tolerance", DEFAULT_TOLERANCE)
    if isinstance(tolerance, bool) or not isinstance(tolerance, (int, float)) or not 0 < tolerance < 1:
        report.fail(path, f"{where}: tolerance must be a relative fraction between 0 and 1")
        return
    abs_tolerance = ans.get("abs_tolerance")
    if abs_tolerance is not None and (isinstance(abs_tolerance, bool)
                                      or not isinstance(abs_tolerance, (int, float)) or abs_tolerance <= 0):
        report.fail(path, f"{where}: abs_tolerance must be a positive number, in the answer's unit")
        return
    unit = ans.get("unit")
    if area == "physics" and not unit:
        report.fail(path, f"{where}: a physics numeric answer needs a unit")
        return
    if unit:
        import pint
        ureg = pint.UnitRegistry()
        ureg.parse_units(unit)  # raises on an unknown unit
    if check is None:
        return
    if unit:
        got = ureg.parse_expression(str(check))
        if not hasattr(got, "to"):
            got = ureg.Quantity(got)
        if got.dimensionality != ureg.parse_units(unit).dimensionality:
            report.fail(path, f"{where}: check {check!r} has units of {got.units or 'none'}; "
                              f"expected {unit}")
            return
        got = float(got.to(unit).magnitude)
    else:
        got = float(sympy_parse(check).evalf())
    if abs_tolerance is not None:
        if abs(got - value) > abs_tolerance:
            report.fail(path, f"{where}: check {check!r} gives {got:.6g}, value {value} is outside "
                              f"abs_tolerance {abs_tolerance:g}")
        return
    if got == 0 or value == 0:
        report.fail(path, f"{where}: a relative tolerance is meaningless at zero; give abs_tolerance")
        return
    if abs(got - value) / abs(got) > tolerance:
        report.fail(path, f"{where}: check {check!r} gives {got:.6g}, value {value} is outside "
                          f"{tolerance:.2%}")


def same_set(got, value):
    if len(got) != len(value):
        return False
    remaining = list(value)
    for g in got:
        match = next((v for v in remaining if equal(g, v)), None)
        if match is None:
            return False
        remaining.remove(match)
    return True


# ---------------------------------------------------------------- problems

def split_front_matter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    return text[4:end], text[end + 5:]


def check_problems(root, skills, report):
    """Return {problem id: front matter} for the problems that parsed."""
    problems = {}
    for path in sorted((root / "problems").glob("*/*.md")):
        area = path.parent.name
        raw, body = split_front_matter(path.read_text(encoding="utf-8"))
        if raw is None:
            report.fail(path, "no front matter (the file must start with a --- block)")
            continue
        try:
            fm = yaml.safe_load(raw) or {}
        except yaml.YAMLError as e:
            report.fail(path, f"front matter is not valid YAML: {e}")
            continue
        missing = [k for k in REQUIRED if k not in fm]
        if missing:
            report.fail(path, f"missing {', '.join(missing)}")
            continue
        unknown = sorted(set(fm) - ALLOWED)
        if unknown:
            report.fail(path, f"unknown key(s) {', '.join(unknown)}")
        pid = str(fm["id"])
        if area not in AREAS:
            report.fail(path, f"folder '{area}' is not an area ({', '.join(AREAS)})")
        if not PROBLEM_ID.match(pid):
            report.fail(path, "id must look like ph-0001")
        elif pid.split("-")[0] != AREAS.get(area):
            report.fail(path, f"id {pid} does not match folder {area}")
        if path.stem != pid:
            report.fail(path, f"file name must be {pid}.md")
        if fm["area"] != area:
            report.fail(path, f"area '{fm['area']}' does not match folder {area}")
        if pid in problems:
            report.fail(path, f"duplicate id {pid}")
        if not isinstance(fm["version"], int) or isinstance(fm["version"], bool) or fm["version"] < 1:
            report.fail(path, "version must be a whole number from 1")
        if not isinstance(fm["title"], str) or not fm["title"].strip():
            report.fail(path, "title must be a non-empty string")
        if not isinstance(fm["skills"], list) or not fm["skills"]:
            report.fail(path, "skills must be a non-empty list")
        else:
            for s in fm["skills"]:
                if s not in skills:
                    report.fail(path, f"skill {s} is not in skills/graph.yml")
        if fm["difficulty"] not in (1, 2, 3, 4, 5) or isinstance(fm["difficulty"], bool):
            report.fail(path, "difficulty must be 1-5")
        if not isinstance(fm["time_minutes"], int) or isinstance(fm["time_minutes"], bool) \
                or fm["time_minutes"] < 1:
            report.fail(path, "time_minutes must be a whole number from 1")
        if fm["status"] not in STATUSES:
            report.fail(path, f"status must be one of {', '.join(sorted(STATUSES))}")
        if fm["status"] == "verified" and not fm["verified_by"]:
            report.fail(path, "a verified problem needs verified_by")
        if fm["status"] == "draft" and fm["verified_by"]:
            report.fail(path, "a draft problem has verified_by null")
        if not isinstance(fm["author"], str) or not fm["author"].strip():
            report.fail(path, "author must be a non-empty string")
        source = str(fm["source"])
        if source != "original" and not source.startswith("adapted from "):
            report.fail(path, "source must be 'original' or 'adapted from <citation>'")
        headings = re.findall(r"^## (.+?)\s*$", body, re.M)
        if headings not in (SECTIONS, SECTIONS_WITH_ALTERNATIVES):
            report.fail(path, f"sections must be {', '.join(SECTIONS)} in that order, with an optional "
                              f"Alternative solutions before Check (found {', '.join(headings) or 'none'})")
        check_metadata(fm, report, path)
        check_answer(fm["answer"], fm["area"], fm["status"], report, path,
                     skills=fm["skills"] if isinstance(fm["skills"], list) else ())
        problems[pid] = fm
    return problems


def check_metadata(fm, report, path):
    """The optional classification fields: they describe the problem, never a learner."""
    for key, vocab in (("reasoning", REASONING), ("representation", REPRESENTATION)):
        if key not in fm:
            continue
        values = fm[key]
        if not isinstance(values, list) or not values:
            report.fail(path, f"{key} must be a non-empty list")
            continue
        for v in values:
            if v not in vocab:
                report.fail(path, f"{key} value {v!r} is not one of {', '.join(sorted(vocab))}")
        if len(set(map(str, values))) != len(values):
            report.fail(path, f"{key} lists a value twice")
    if "scaffolding" in fm and fm["scaffolding"] not in SCAFFOLDING:
        report.fail(path, f"scaffolding must be one of {', '.join(sorted(SCAFFOLDING))}")


# ---------------------------------------------------------------- sheets

def check_sheets(root, problems, report):
    count = 0
    for path in sorted((root / "sheets").glob("*.yml")):
        count += 1
        try:
            sheet = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as e:
            report.fail(path, f"not valid YAML: {e}")
            continue
        missing = [k for k in ("id", "title", "created", "problems") if k not in sheet]
        if missing:
            report.fail(path, f"missing {', '.join(missing)}")
            continue
        sid = str(sheet["id"])
        if not SHEET_ID.match(sid):
            report.fail(path, "id must look like sh-0001")
        if path.stem != sid:
            report.fail(path, f"file name must be {sid}.yml")
        if not DATE.match(str(sheet["created"])):
            report.fail(path, "created must be DD/MM/YYYY")
        refs = sheet["problems"]
        if not isinstance(refs, list) or not refs:
            report.fail(path, "problems must be a non-empty list")
            continue
        for ref in refs:
            m = REF.match(str(ref))
            if not m:
                report.fail(path, f"{ref!r} must look like ph-0001@1")
                continue
            pid, version = m.group(1), int(m.group(2))
            fm = problems.get(pid)
            if fm is None:
                report.fail(path, f"{ref}: no such problem")
            elif version > fm["version"]:
                report.fail(path, f"{ref}: the problem is at version {fm['version']}")
            elif version < fm["version"]:
                report.warn(path, f"{ref}: superseded by version {fm['version']} (fine for a sheet already given)")
            elif fm["status"] != "verified":
                report.fail(path, f"{ref}: status is {fm['status']}; a sheet may use verified problems only")
    return count


# ---------------------------------------------------------------- main

def run(root):
    report = Report()
    skills = check_graph(root, report)
    problems = check_problems(root, skills, report)
    sheets = check_sheets(root, problems, report)
    return report, len(skills), len(problems), sheets


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args()
    report, n_skills, n_problems, n_sheets = run(args.root.resolve())
    for line in report.errors + report.warnings:
        print(line)
    counts = f"{n_skills} skills, {n_problems} problems, {n_sheets} sheets"
    if report.errors:
        print(f"FAIL: {len(report.errors)} error(s), {len(report.warnings)} warning(s) in {counts}")
        sys.exit(1)
    print(f"PASS: {counts}; {len(report.warnings)} warning(s)")


if __name__ == "__main__":
    main()
