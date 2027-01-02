#!/usr/bin/env python3
"""Render a sheet to an A4 PDF for pen-and-paper work, laid out as docs/sheets.md specifies.

    uv run python tools/render.py sheets/sh-0001.yml           # -> build/sh-0001.pdf
    uv run python tools/render.py sheets/sh-0001.yml --draft   # allows draft problems; marked DRAFT
    uv run python tools/render.py --preview ph-0001 ma-0002    # -> build/preview.pdf; marked DRAFT

Before rendering a sheet, the whole repo must pass tools/check.py (with --draft, only the rule that a
sheet uses verified problems is relaxed). Every `id@version` must be the problem's current version:
an older wording cannot be rebuilt from the working tree, so the renderer refuses rather than
print the wrong text.

Problem statements are Markdown with LaTeX maths between $...$ and $$...$$. Text is passed to Typst
as string literals (so no Markdown or Typst markup in it is interpreted by accident); maths is set
by the mitex package, which supports a large subset of LaTeX - an unsupported macro fails the
render loudly. `**bold**`, `_italic_`, backticks and `\\$` (a literal dollar) are understood.

Layout (docs/sheets.md): header with title, sheet id, page n of m, and a QR code encoding
`<sheet-id>/<n>`; per problem an unbreakable block with its `[id@version]` label, the statement,
working space sized from time_minutes, one answer box per final answer, and the assistance row;
a date line in the footer. Rendered PDFs go to build/ and are never committed.

Prints `PASS: ...` and exits 0, or `STOP: ...` and exits 1.
"""
import argparse
import importlib.util
import re
import sys
import tempfile
from pathlib import Path

import segno
import typst
import yaml

ROOT = Path(__file__).resolve().parent.parent
MITEX = "@preview/mitex:0.2.7"
CM_PER_MINUTE = 1.2
MIN_WORK_CM, MAX_WORK_CM = 4.0, 15.0
ANSWER_BOX_CM, EXPLAIN_BOX_CM = 1.6, 5.0


class RenderError(Exception):
    pass


def load_check():
    spec = importlib.util.spec_from_file_location("check", ROOT / "tools" / "check.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check = load_check()


# ---------------------------------------------------------------- Markdown -> Typst

def tstr(text):
    """A Typst string literal."""
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def traw(latex):
    """A Typst raw literal carrying LaTeX for mitex, whitespace collapsed."""
    latex = " ".join(latex.split())
    if "`" in latex:
        raise RenderError(f"a backtick in maths cannot be passed to mitex: {latex!r}")
    return "`" + latex + "`"


DOLLAR = "\x00DOLLAR\x00"
TOKEN = re.compile(r"\$\$(.+?)\$\$|\$(.+?)\$|\*\*(.+?)\*\*|(?<![\w*])_([^_\n]+?)_(?!\w)|`([^`\n]+)`", re.S)


def inline(text):
    """Convert one run of Markdown (no paragraph breaks) to Typst markup built from code calls."""
    text = text.replace("\\$", DOLLAR)
    out, pos = [], 0

    def plain(s):
        if "$" in s:
            raise RenderError(f"unbalanced $ in the statement near {s.strip()[:40]!r} (write \\$ for a dollar sign)")
        if s:
            out.append("#" + tstr(s.replace(DOLLAR, "$")))

    for m in TOKEN.finditer(text):
        plain(text[pos:m.start()])
        display, math, bold, italic, code = m.groups()
        if display is not None:
            out.append(f"#mitex({traw(display)})")
        elif math is not None:
            out.append(f"#mi({traw(math)})")
        elif bold is not None:
            out.append(f"#strong({tstr(bold)})")
        elif italic is not None:
            out.append(f"#emph({tstr(italic)})")
        else:
            out.append(f"#raw({tstr(code)})")
        pos = m.end()
    plain(text[pos:])
    return "".join(out)


LINE_START = re.compile(r"^(- |\d+\. |\([a-z]\) |\([ivx]+\) )")


def markdown(md):
    """Convert a statement's Markdown to Typst markup: paragraphs, list and part lines, inline."""
    blocks = []
    for para in re.split(r"\n\s*\n", md.strip()):
        lines = [line.strip() for line in para.splitlines() if line.strip()]
        joined = []
        for line in lines:
            if line.startswith("- "):
                line = "• " + line[2:]
            if joined:
                joined.append("\n" if LINE_START.match(line) or line.startswith("• ") else " ")
            joined.append(line)
        # a newline marks a forced line break; everything else is one run
        runs = "".join(joined).split("\n")
        blocks.append(" #linebreak() ".join(inline(run) for run in runs))
    return "\n\n".join(blocks)


# ---------------------------------------------------------------- problems and sheets

def problem_file(root, pid):
    area = {"ma": "maths", "ph": "physics"}.get(pid.split("-")[0])
    if not area:
        raise RenderError(f"{pid}: not a problem id")
    return root / "problems" / area / f"{pid}.md"


def statement_of(body):
    m = re.search(r"^## Problem\s*$(.*?)^## ", body, re.M | re.S)
    if not m:
        raise RenderError("no ## Problem section")
    return m.group(1).strip()


def load_problem(root, pid):
    path = problem_file(root, pid)
    if not path.exists():
        raise RenderError(f"{pid}: no such problem")
    raw, body = check.split_front_matter(path.read_text(encoding="utf-8"))
    fm = yaml.safe_load(raw)
    return fm, statement_of(body)


def answer_labels(fm):
    parts = (fm.get("answer") or {}).get("parts")
    if parts:
        return [str(p.get("label", "")) for p in parts]
    return [""]


def answer_boxes(fm):
    """[(label, height in cm)] - one box per final answer. An `explain` answer is written in its
    box, so it gets a taller one."""
    answer = fm.get("answer") or {}
    parts = answer.get("parts") or [answer]
    heights = [EXPLAIN_BOX_CM if p.get("kind") == "explain" else ANSWER_BOX_CM for p in parts]
    return list(zip(answer_labels(fm), heights))


def work_height(fm):
    """Working space from time_minutes, less the extra height of any explanation boxes (an
    explanation is written in its box, not above it), and never below the minimum."""
    minutes = fm.get("time_minutes") or 5
    extra = sum(h - ANSWER_BOX_CM for _, h in answer_boxes(fm))
    return max(MIN_WORK_CM, min(MAX_WORK_CM, minutes * CM_PER_MINUTE) - extra)


def validate_repo(root, draft):
    report, *_ = check.run(root)
    errors = report.errors
    if draft:
        errors = [e for e in errors if "verified problems only" not in e]
    if errors:
        raise RenderError("tools/check.py reports errors:\n  " + "\n  ".join(errors))


def resolve(root, refs, draft):
    """[(fm, statement, label)] for the refs, refusing an old version or an unverified problem."""
    problems = []
    for ref in refs:
        m = check.REF.match(str(ref))
        if not m:
            raise RenderError(f"{ref!r} must look like ph-0001@1")
        pid, version = m.group(1), int(m.group(2))
        fm, statement = load_problem(root, pid)
        if version != fm["version"]:
            raise RenderError(f"{ref}: the problem is now at version {fm['version']}; an older wording "
                              "cannot be rendered from the working tree")
        if fm["status"] != "verified" and not draft:
            raise RenderError(f"{ref}: status is {fm['status']}; only verified problems go on a sheet "
                              "(--draft for a marked preview)")
        problems.append((fm, statement, f"[{pid}@{version}]"))
    return problems


# ---------------------------------------------------------------- Typst document

PREAMBLE = """#import "{mitex}": mi, mitex
#let sheet-id = {sheet_id}
#let sheet-title = {title}
#let draft = {draft}
#set text(size: 11pt)
#set page(
  paper: "a4",
  margin: (top: 3.4cm, bottom: 2.2cm, x: 2cm),
  header: context {{
    let n = counter(page).get().first()
    let m = counter(page).final().first()
    grid(
      columns: (1fr, auto),
      align: (left + horizon, right + horizon),
      [
        #text(weight: "bold", size: 13pt)[#sheet-title] \\
        #raw(sheet-id) #h(0.8em) page #n of #m
        #if draft [ #h(0.8em) #text(fill: red, weight: "bold")[DRAFT - not for the learner] ]
      ],
      image("qr-" + str(n) + ".svg", width: 2.2cm),
    )
  }},
  footer: [Date: #box(width: 5cm, height: 0.8em, stroke: (bottom: 0.5pt))],
)
#let checkbox = box(width: 0.9em, height: 0.9em, stroke: 0.7pt, baseline: 0.1em)
#let problem-block(label, title, work, answers, body) = block(breakable: false, width: 100%, below: 0.9cm)[
  #text(weight: "bold")[#raw(label) #h(0.6em) #title]
  #v(0.25cm)
  #body
  #v(work)
  #for (a, h) in answers [
    #rect(width: 100%, height: h, inset: 4pt, stroke: 0.7pt)[#text(size: 9pt)[Answer #a]]
    #v(0.1cm)
  ]
  Help: #h(0.5em) #checkbox none #h(1.2em) #checkbox hints #h(1.2em) #checkbox together
  #v(0.2cm)
  #line(length: 100%, stroke: 0.4pt + gray)
]
"""


def qr_payloads(sheet_id, pages):
    return [f"{sheet_id}/{n}" for n in range(1, pages + 1)]


def document(sheet_id, title, problems, draft):
    parts = [PREAMBLE.format(mitex=MITEX, sheet_id=tstr(sheet_id), title=tstr(title),
                             draft="true" if draft else "false")]
    for fm, statement, label in problems:
        answers = "(" + ", ".join(f"({tstr(a)}, {h:.1f}cm)" for a, h in answer_boxes(fm)) + ",)"
        parts.append(f"#problem-block({tstr(label)}, {tstr(str(fm['title']))}, {work_height(fm):.1f}cm, "
                     f"{answers})[\n{markdown(statement)}\n]\n")
    return "\n".join(parts)


def render(sheet_id, title, problems, draft, output):
    """Compile the sheet to `output`. Every problem block fits on one page, so the page count is at
    most the number of problems: a QR image is written for each possible page."""
    source = document(sheet_id, title, problems, draft)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "main.typ").write_text(source, encoding="utf-8")
        for n, payload in enumerate(qr_payloads(sheet_id, len(problems) + 1), start=1):
            segno.make(payload, error="m").save(str(tmp / f"qr-{n}.svg"), kind="svg", scale=4, border=1)
        try:
            pdf = typst.compile(str(tmp / "main.typ"))
        except typst.TypstError as e:
            raise RenderError(f"typst: {e}") from e
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(pdf)
    return output


def render_sheet(root, sheet_path, draft=False, output=None):
    sheet = yaml.safe_load(Path(sheet_path).read_text(encoding="utf-8")) or {}
    validate_repo(root, draft)
    problems = resolve(root, sheet.get("problems") or [], draft)
    sid = str(sheet["id"])
    return render(sid, str(sheet["title"]), problems, draft, output or root / "build" / f"{sid}.pdf")


def render_preview(root, ids, output=None):
    refs = []
    for pid in ids:
        fm, _ = load_problem(root, pid)
        refs.append(f"{pid}@{fm['version']}")
    problems = resolve(root, refs, draft=True)
    return render("preview", "Preview", problems, True, output or root / "build" / "preview.pdf")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("sheet", nargs="?", type=Path, help="sheets/<id>.yml")
    parser.add_argument("--draft", action="store_true", help="allow draft problems; the sheet is marked DRAFT")
    parser.add_argument("--preview", nargs="+", metavar="ID", help="render these problems as a marked preview")
    parser.add_argument("-o", "--output", type=Path, help="output PDF path (default build/<id>.pdf)")
    args = parser.parse_args()
    if bool(args.sheet) == bool(args.preview):
        parser.error("give a sheet file or --preview IDs, not both")
    try:
        if args.preview:
            out = render_preview(ROOT, args.preview, args.output)
        else:
            out = render_sheet(ROOT, args.sheet, args.draft, args.output)
    except RenderError as e:
        print(f"STOP: {e}")
        sys.exit(1)
    print(f"PASS: rendered {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")


if __name__ == "__main__":
    main()
