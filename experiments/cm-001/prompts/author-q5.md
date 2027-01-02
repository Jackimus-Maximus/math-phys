# CM-001 author brief - slot Q5

Task id: {TASK}
Problem id: {ID}
Your file: `problems/maths/{ID}.md` - the only file you may create or change.

You are commissioned to write **one original mathematics problem** for this repository, for a
five-question diagnostic sheet called Algebraic Foundations I. You are working in a checkout of the
repository.

## Before writing

Read `agent.md`, `docs/curriculum.md`, `docs/problem-format.md` and `skills/graph.yml`. They are the
contract and this brief does not restate them. `.claude/agents/problem-author.md` describes the
author's process; follow it as a document, with the id above instead of "the next free id".

## The slot

- Name: structural reasoning
- Primary skill: `ma.alg.structure`
- Difficulty: 4 or 5 (choose, and declare the one the problem has)
- Kind: non-routine

Construct an original, non-routine problem in the style of the Australian Mathematics Competition,
where recognising the underlying mathematical structure produces an elegant solution. The
underlying mathematics must be elementary, but the approach should require genuine independent
insight. The problem rewards recognising structure, not tedious calculation.

Do not reveal the intended transformation or method in the statement or the title.

## Assumed knowledge

The sheet assumes familiarity with:

- signed numbers and fraction arithmetic;
- order of operations;
- elementary algebraic expressions;
- distribution, subtraction and common-factor extraction;
- exponent laws, fractional exponents and radicals;
- elementary manipulation of algebraic fractions;
- elementary linear equations;
- factors, multiples and basic divisibility.

Do not require advanced polynomial factorisation, quadratic-solving techniques, simultaneous
equations or formal number theory. The sheet assesses reasoning with mathematics already met, not
new content.

## Requirements

- Reasoning demand matters more than computational workload.
- The problem is original, clear and self-contained, for pen and paper. Do not reproduce or adapt a
  problem from a textbook or a competition paper; set `source: original`.
- The title is short and neutral and does not reveal the method.
- Hints run from a gentle nudge towards a useful method, and never disclose the answer.
- The worked solution explains the central mathematical idea, not only the calculations.
- Prefer an exact answer where practical. The answer is machine-checkable with a `check`
  calculation, unless the slot asks for an `explain` answer.
- Set `status: draft`, `author: problem-author`, `verified_by: null`, `version: 1`, and the
  `reasoning`, `representation` and `scaffolding` fields to describe the problem as written.

## Rules

- Work alone and from your own knowledge: no sub-agents, no web search.
- Run `uv run python tools/check.py` until it passes, then
  `uv run python tools/render.py --preview {ID}` to confirm the statement typesets. If a command
  cannot run in your environment, say so in your result rather than guessing its outcome.
- Do not run any git command that changes the repository: no commit, no branch, no push.
- Write nothing about any learner.

## Result

Reply with: the file written, the checks you ran and their outcome, and anything you could not do.
End with exactly one verdict line:

`{TASK}: READY {ID}` or `{TASK}: BLOCKED <reason>`
