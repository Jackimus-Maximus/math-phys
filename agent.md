# agent.md - math-phys

Orientation for every agent working in this repo. `CLAUDE.md` is an adapter that imports this file.
Agents working for the Jackimus-Maximus organisation also follow the organisation's own orientation,
which is private and lives outside this repo; where the two conflict, the organisation's wins.

## What this repo is

Maths and physics problems for one learner, written to be solved with pen and paper. The emphasis
is problem solving with minimal theory: a problem teaches by being worked, and its worked solution
carries whatever explanation is needed.

| Path | Holds |
|------|-------|
| [docs/curriculum.md](docs/curriculum.md) | What the problems are for: vision, the two pathways, principles, and how to write problems and compose sheets |
| [docs/problem-format.md](docs/problem-format.md) | The problem file format: front matter, sections, answer kinds, ids and versions |
| [docs/verification.md](docs/verification.md) | How a problem becomes `verified`: code check, independent solve, review |
| [docs/assessment.md](docs/assessment.md) | How progress is evidenced and reported: attempt record fields, dimensions, states, the report contract. Records themselves are never kept here |
| [docs/sheets.md](docs/sheets.md) | The problem sheet format the learner writes on, and what the ingest relies on |
| `skills/graph.yml` | The skill graph: skills, prerequisites, curriculum links |
| `problems/<area>/` | One file per problem, `<id>.md`; areas `maths` and `physics` |
| `sheets/` | Sheet definitions (`<sheet-id>.yml`); rendered PDFs are not committed |
| `experiments/<id>/` | Review packages for authorship experiments: the brief, confirmed models, candidates shown without their authors, verification results and run telemetry |
| `.claude/agents/` | Worker definitions: `problem-author`, `problem-verifier` |
| `tools/check.py`, `tools/render.py`, `tests/` | The validator and answer checker, the sheet renderer (Typst), and their tests; dependencies in `pyproject.toml` (uv) |

## Public repo: no learner data, ever

This repo is public. It holds content only.

- Never commit a name, age, school, result, score, attempt, transcription, scan, or any remark about
  how the learner is doing - not in files, commit messages, pull request text or branch names.
- Refer to "the learner" in text. Problems and skills are referred to by id; the link from those
  ids to the learner's results lives only in the organisation's private repo.
- A problem may be written because the learner found something hard. The problem is committed; the
  reason is not.

## How work flows

1. **The orchestrator briefs a worker** with a goal, the skill ids, the target difficulty and the
   allowed paths (brief template in the organisation's workspace), following the curriculum
   manager's direction and [docs/curriculum.md](docs/curriculum.md).
2. **`problem-author`** writes problems with status `draft`: statement, hints, worked solution,
   machine-checkable answer.
3. **`problem-verifier`**, a separate worker, solves each problem from its statement alone, runs
   the code check and reports agreement or disagreement. An author never verifies its own problem.
4. **The orchestrator reviews** the verdicts, sets `status: verified` on the problems that passed
   both checks, and opens a pull request. Disagreements go back to the author or to the operator;
   the author's answer does not win by default.
5. **The operator merges, or directs an agent to.** An agent merges a pull request only when the
   operator, in the session, has just told it to merge that pull request by number; otherwise it
   reports the pull request ready.

## Working rules

- **Discuss, plan, then build.** Build only what was agreed; do not expand scope.
- **Branches and pull requests only.** Never push to `main`; never force push.
- **A statement change after a problem has been used bumps its `version`** (see the format doc).
  Attempts refer to `id@version`, so an old attempt always points at the wording the learner saw.
- **Ids are permanent.** Never reuse or renumber an id; retire a problem with `status: retired`.
- **Run the checks before a pull request:** `uv run python tools/check.py` and `uv run pytest -q`
  must pass, and the pull request says so.
- **Docs are part of every change.** A change to a format or rule updates the doc that states it in
  the same pull request.
- **Report faithfully.** Say what was checked and how; a check not run is reported as not run.

## Conventions

- Australian English: colour, organise, metre. Dates DD/MM/YYYY.
- SI units throughout, written with a space: `9.8 m/s^2`, `18 km`. Physics answers state their unit.
- Mathematics in Markdown uses LaTeX between `$...$` (inline) and `$$...$$` (display); it must
  typeset in the renderer (`tools/render.py --preview <id>`). A literal dollar sign is `\$`.
- Straight quotes, single hyphens. No emojis.
