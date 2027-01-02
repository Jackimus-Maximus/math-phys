# CM-001 revision brief

Task id: {TASK}
Problem id: {ID}
Your file: `problems/maths/{ID}.md` - the only file you may change.

You are revising one draft problem in this repository after review. The problem was selected for a
five-question diagnostic sheet, Algebraic Foundations I, subject to the changes below.

## Before revising

Read `agent.md`, `docs/curriculum.md`, `docs/problem-format.md` and `skills/graph.yml`; they are the
contract. Read the problem file. Read nothing under `experiments/`.

## What the reviewer asked for

{DIRECTION}

## Points raised in verification, for you to weigh

{ISSUES}

## Assumed knowledge

The sheet assumes familiarity with: signed numbers and fraction arithmetic; order of operations;
elementary algebraic expressions; distribution, subtraction and common-factor extraction; exponent
laws, fractional exponents and radicals; elementary manipulation of algebraic fractions; elementary
linear equations; factors, multiples and basic divisibility. Do not require advanced polynomial
factorisation, quadratic-solving techniques, simultaneous equations or formal number theory.

## Rules

- Make the changes asked for and whatever else in the file must change to stay consistent with them
  (hints, solution, alternative solutions, check section, front matter). Change nothing else.
- Keep `id`, `version: 1`, `status: draft`, `author: problem-author`, `verified_by: null` and
  `source: original`.
- An `explain` rubric lists what a full answer must show, each point something a marker can see is
  present or absent, worded so that any valid line of reasoning earns it.
- Work alone and from your own knowledge: no sub-agents, no web search.
- Run `uv run python tools/check.py` until it passes, then
  `uv run python tools/render.py --preview {ID}`. If a command cannot run in your environment, say
  so rather than guessing its outcome.
- Run no git command that changes the repository. Write nothing about any learner.

## Result

Reply with: what you changed and why, the checks you ran and their outcome, and anything asked for
that you did not do. End with exactly one verdict line:

`{TASK}: READY {ID}` or `{TASK}: BLOCKED <reason>`
