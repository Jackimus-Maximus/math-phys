# Problem format

One problem per file: `problems/<area>/<id>.md`, where `<area>` is `maths` or `physics`. The file is
YAML front matter (data the tools and agents query) followed by Markdown sections (what a person
reads). `tools/check.py` enforces this format and runs every answer's `check` (see "Running the
checks" below).

## Example

```markdown
---
id: ph-0001
version: 1
title: Cycling to school
area: physics
skills: [ph.kin.speed, ph.units.convert]
difficulty: 2
time_minutes: 4
reasoning: [direct_application]
representation: [verbal, numeric]
scaffolding: none
answer:
  kind: numeric
  value: 6.67
  unit: m/s
  tolerance: 0.01
  check: 18 km / (45 min)
status: draft
author: problem-author
verified_by: null
source: original
---

## Problem

A cyclist rides 18 km to school in 45 minutes. What is the average speed, in metres per second?

## Hints

1. Average speed is total distance divided by total time.
2. Convert to metres and seconds before dividing.
3. $18\ \text{km} = 18\,000\ \text{m}$ and $45\ \text{min} = 2\,700\ \text{s}$.

## Solution

$$v = \frac{d}{t} = \frac{18\,000\ \text{m}}{2\,700\ \text{s}} = 6.67\ \text{m/s}\ (3\ \text{s.f.})$$

## Check

`18000 / 2700 = 6.666...`, inside 1% of 6.67. Units: m / s = m/s.
```

## Front matter

| Field | Required | Meaning |
|-------|----------|---------|
| `id` | yes | Permanent id: `ma-NNNN` (maths) or `ph-NNNN` (physics), next free number in the area. Never reused or renumbered |
| `version` | yes | Starts at 1. Bumped when the statement, numbers or answer change after the problem has appeared on a sheet. Typo fixes that change no meaning do not bump it |
| `title` | yes | Short and neutral; it is printed on sheets |
| `area` | yes | `maths` or `physics`; matches the folder |
| `skills` | yes | Skill ids from `skills/graph.yml`, the main skill first |
| `difficulty` | yes | 1-5 within its main skill (scale below) |
| `time_minutes` | yes | Approximate time for a learner at that skill's level: a planning and layout figure (working space on sheets), never a deadline shown to the learner |
| `answer` | yes | The final answer in a form code can check, with its `check` calculation (answer kinds below) |
| `status` | yes | `draft`, `verified` or `retired` |
| `author` | yes | The worker definition or person that wrote it |
| `verified_by` | yes | `null` until verified; then the verifier and date, e.g. `problem-verifier 02/01/2027` |
| `source` | yes | `original`, or `adapted from <citation>` - never copied verbatim from a copyrighted source |
| `reasoning` | no | The kinds of reasoning the problem demands, from the vocabulary below |
| `representation` | no | The representations the learner works in, from the vocabulary below |
| `scaffolding` | no | How much of the method the statement gives away: `explicit`, `partial` or `none` |

### Classification

`reasoning`, `representation` and `scaffolding` describe the **problem**, never a learner's
performance. They let the curriculum manager ask for, and the assessment methodology tell apart,
problems that need a technique applied and problems that need it recognised.

| Field | Values |
|-------|--------|
| `reasoning` (list) | `direct_application`, `method_selection`, `structure_recognition`, `model_construction`, `generalisation`, `justification` |
| `representation` (list) | `numeric`, `symbolic`, `graphical`, `tabular`, `geometric`, `verbal` |
| `scaffolding` (one value) | `explicit` (the method is named or the steps set out), `partial` (a first step or structure given), `none` |

Existing problems without these fields stay valid; new problems should carry them.

### Skills: primary, secondary and prerequisite

- The **primary** skill is the first in `skills`: the one the problem is written to assess, and the
  one its difficulty is measured against.
- **Secondary** skills are the others in `skills`: exercised by the problem, and credited only where
  a part is attributed to them (below).
- **Prerequisite** knowledge is not listed: it comes from the skill graph's `prerequisites`, and a
  correct answer is never taken as evidence for it.

In a multipart problem, a part may name the skills it assesses with its own `skills` list, drawn
from the problem's `skills`. Without it, a part counts towards the primary skill only.

### Difficulty scale

Difficulty measures the reasoning a problem demands, relative to its main skill. Computational
workload is not difficulty: a long but routine calculation is still level 1 or 2.

| Level | Meaning |
|-------|---------|
| 1 | Direct application of an indicated technique |
| 2 | Routine application involving several elementary steps |
| 3 | Independent selection of a known technique: the method is not signalled |
| 4 | Transfer into an unfamiliar context, or integration of several skills |
| 5 | Non-routine insight, structural transformation or creative reasoning |

[curriculum.md](curriculum.md) explains routine and non-routine problems and how scaffolding is
withdrawn.

## Answer kinds

Every problem's final answer is checkable by code, except `explain`.

| `kind` | Fields | Checked by |
|--------|--------|------------|
| `numeric` | `value`, `unit` (physics: required; maths: omit), `tolerance` (relative, default `0.01`) or `abs_tolerance` (absolute, in the answer's unit; required when the answer is zero), optional `sig_figs`, `check` | `check` evaluated with pint (with a unit) or sympy (without), converted to `unit`, within `tolerance` of `value` (or within `abs_tolerance`) |
| `exact` | `value` as a string: integer, fraction `3/4`, surd `2*sqrt(3)`, or multiple of pi; `check` | Symbolic equality of `check` and `value` (sympy) |
| `expression` | `value` as a string in sympy syntax, `variables` list, `check` | Symbolic equivalence: simplify(check - value) == 0 |
| `set` | `value` as a list, e.g. solutions of an equation; optional `variables`; `check` | `check` evaluates to the same elements, each compared as `exact` |
| `explain` | `rubric`: list of points a full answer makes | No code check; judged against the rubric by the marker; used sparingly |

Several final answers (parts a, b, c) use `parts`: a list of answers, each with a `label`, its own
kind and its own `check`, and optionally its own `skills` (see "Skills" above). Each part is then
checked and recorded on its own.

A relative tolerance means nothing at or near zero: an answer of zero, or one whose size is small
compared with the quantities in the problem, uses `abs_tolerance` instead.

### The `check` calculation

`check` is the calculation that produces the answer, written from the statement's own numbers, so
code can recompute it rather than trust the typed `value`:

| Kind | Example `check` |
|------|-----------------|
| `numeric` with a unit | `18 km / (45 min)` - a pint expression; converted to `unit` |
| `numeric` without a unit | `3/4 * 120` - a sympy expression |
| `exact` | `1/2 + 1/4` |
| `expression` | `(x + 1)*(x + 2)` against `value: x**2 + 3*x + 2` |
| `set` | `solve(x**2 - 4, x)` against `value: ["2", "-2"]` |

A `verified` problem must have a `check` on every answer except `explain`; a `draft` without one is
a warning. A `check` is code: it is evaluated by sympy or pint, and reviewed like any other code.

## Running the checks

```bash
uv sync                           # once, and after pyproject.toml changes
uv run python tools/check.py      # graph, problems, sheets and every check; PASS or FAIL
uv run pytest -q                  # the checker's own tests
```

## Maths in statements

Statements are Markdown with LaTeX maths between `$...$` and `$$...$$`. The renderer sets the maths
with the mitex package, which covers common LaTeX notation; an unsupported macro makes the render
fail rather than print something wrong. Check a problem typesets with
`uv run python tools/render.py --preview <id>`. Write a literal dollar sign as `\$`. Within a
statement, lines starting `(a)`, `(i)`, `1.` or `- ` begin on a new line.

## Sections

In this order, with these headings (`## Alternative solutions` is the only optional one):

| Section | Holds |
|---------|-------|
| `## Problem` | The statement as printed. Self-contained; numbers and units given explicitly; parts labelled (a), (b), (c) |
| `## Hints` | A numbered ladder, from a nudge to almost the method. Never the answer |
| `## Solution` | The worked solution, every step shown, ending in the final answer with its unit and rounding. For a non-routine problem it also explains the key idea - why the approach works - not only the calculations |
| `## Alternative solutions` | Optional. Other good ways in - a second method, a more elegant route - each worked briefly. Encouraged where a problem has a notably different approach |
| `## Check` | How the answer was checked: the calculation or symbolic identity, dimensional analysis, and any sanity check (a limit, an order of magnitude) |

Keep theory out of the statement. Where a new idea is needed, the hints and the worked solution
introduce it.
