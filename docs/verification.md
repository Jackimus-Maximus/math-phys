# Verification

A problem reaches the learner only with `status: verified`. LLM-written maths and physics contain
errors - a wrong answer key, a missing unit, a statement that admits two readings - and a wrong
problem teaches the wrong thing and corrupts the record of the learner's progress. Verification
exists to catch those before use.

## A problem is verified when all of these pass

1. **Format.** `uv run python tools/check.py` passes: front matter complete and valid, sections in
   order, skills in the graph.
2. **Code check.** The same run evaluates each answer's `check` calculation and compares it with the
   `value` by answer kind (see [problem-format.md](problem-format.md)): numeric values recomputed
   with units converted by pint, exact and expression answers proven equal with sympy. The verifier
   also writes its own calculation from its blind solve - `tools/check.py` runs the author's
   `check`, so it cannot by itself catch an author who set up the calculation wrongly. `explain`
   answers have no code check; their rubric is reviewed instead.
3. **Independent solve.** `problem-verifier`, a different worker from the author, solves the problem
   from the `## Problem` section alone, before reading the hints, solution or answer. Its answer
   must agree with the front matter answer under that kind's check.
4. **Statement review.** The verifier confirms the statement has one reading, gives every number and
   unit it needs, and matches the stated skills and difficulty.

## When they disagree

- The verifier reports `BLOCKED` with both answers and where they diverge. The author's answer does
  not win by default.
- The orchestrator sends it back to the author with the verifier's working, or - if the two still
  disagree - to the operator.
- A problem is never marked verified on a partial pass.

## Sanity checks worth running

- **Limits and special cases**: does the formula behave at zero, at large values, when a parameter
  is switched off?
- **Orders of magnitude**: is a cyclist's speed in m/s single digits? Is a ball's flight time a few
  seconds?
- **Units**: does every term in the working carry consistent units?
- **Rounding**: does the stated answer round the way the solution says, at the stated significant
  figures?

## Recording the outcome

On a pass, the orchestrator sets `status: verified` and `verified_by: problem-verifier <DD/MM/YYYY>`,
and the pull request's description lists each problem with the checks that passed. A change that
bumps a problem's `version` sends it back to `draft` and through verification again.
