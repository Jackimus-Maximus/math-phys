# Problem format

One problem per file: `problems/<area>/<id>.md`, where `<area>` is `maths` or `physics`. The file is
YAML front matter (data the tools and agents query) followed by Markdown sections (what a person
reads). The validator that enforces this format comes with the repo tools (pull request 3b); until
then, this document is the contract.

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
answer:
  kind: numeric
  value: 6.67
  unit: m/s
  tolerance: 0.01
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
| `time_minutes` | yes | Expected time for a learner at that skill's level |
| `answer` | yes | The final answer in a form code can check (answer kinds below) |
| `status` | yes | `draft`, `verified` or `retired` |
| `author` | yes | The worker definition or person that wrote it |
| `verified_by` | yes | `null` until verified; then the verifier and date, e.g. `problem-verifier 02/01/2027` |
| `source` | yes | `original`, or `adapted from <citation>` - never copied verbatim from a copyrighted source |

### Difficulty scale

| Level | Meaning |
|-------|---------|
| 1 | One step, direct use of the skill |
| 2 | Two or three steps, or one conversion before the main step |
| 3 | Multi-step within the skill; the method must be chosen |
| 4 | Combines skills, or sets the skill in an unfamiliar context |
| 5 | Extension: needs insight beyond the routine method |

## Answer kinds

Every problem's final answer is checkable by code, except `explain`.

| `kind` | Fields | Checked by |
|--------|--------|------------|
| `numeric` | `value`, `unit` (physics: required; maths: omit), `tolerance` (relative, default `0.01`), optional `sig_figs` | Recomputing the value; units by dimensional analysis |
| `exact` | `value` as a string: integer, fraction `3/4`, surd `2*sqrt(3)`, or multiple of pi | Symbolic equality (sympy) |
| `expression` | `value` as a string in sympy syntax, `variables` list | Symbolic equivalence: simplify(answer - value) == 0 |
| `set` | `value` as a list, e.g. solutions of an equation | Set equality, each element as `exact` |
| `explain` | `rubric`: list of points a full answer makes | Judged against the rubric by the marker; used sparingly |

Several final answers (parts a, b, c) use `parts`: a list of answers, each with a `label` and its
own kind. Each part is then checked and recorded on its own.

## Sections

In this order, with these headings:

| Section | Holds |
|---------|-------|
| `## Problem` | The statement as printed. Self-contained; numbers and units given explicitly; parts labelled (a), (b), (c) |
| `## Hints` | A numbered ladder, from a nudge to almost the method. Never the answer |
| `## Solution` | The worked solution, every step shown, ending in the final answer with its unit and rounding |
| `## Check` | How the answer was checked: the calculation or symbolic identity, dimensional analysis, and any sanity check (a limit, an order of magnitude) |

Keep theory out of the statement. Where a new idea is needed, the hints and the worked solution
introduce it.
