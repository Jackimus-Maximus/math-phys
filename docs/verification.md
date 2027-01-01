# Verification

A problem reaches the learner only with `status: verified`. LLM-written maths and physics contain
errors - a wrong answer key, a missing unit, a statement that admits two readings - and a wrong
problem teaches the wrong thing and corrupts the record of the learner's progress. Verification
exists to catch those before use.

## A problem is verified when all of these pass

1. **Format.** `uv run python tools/check.py` passes: front matter complete and valid, sections in
   order, skills in the graph; and `uv run python tools/render.py --preview <id>` typesets the
   statement.
2. **Code check.** The same run evaluates each answer's `check` calculation and compares it with the
   `value` by answer kind (see [problem-format.md](problem-format.md)): numeric values recomputed
   with units converted by pint, exact and expression answers proven equal with sympy. The verifier
   also writes its own calculation from its blind solve - `tools/check.py` runs the author's
   `check`, so it cannot by itself catch an author who set up the calculation wrongly. `explain`
   answers have no code check; their rubric is reviewed instead.
3. **Independent solve.** `problem-verifier`, a different worker from the author, solves the problem
   from the `## Problem` section alone, before reading the hints, solution or answer. Its answer
   must agree with the front matter answer under that kind's check.
4. **Statement review.** The verifier confirms that:
   - the statement, and any diagram, has one reading and gives every number and unit it needs;
   - physical assumptions that are not the learner's to choose are stated explicitly (neglect air
     resistance, the value of $g$);
   - the problem genuinely assesses its declared main skill (the first in `skills`), not only a
     skill it touches on the way;
   - the declared difficulty reflects the reasoning demanded, not the amount of calculation (scale
     in [problem-format.md](problem-format.md));
   - the worked solution explains the central idea, and for a non-routine problem why the approach
     is useful, rather than only listing calculations; any `## Alternative solutions` are correct;
   - `reasoning`, `representation` and `scaffolding`, where given, describe the problem as written
     (a problem labelled `structure_recognition` must not signal the structure in its statement).

## When they disagree

- The verifier reports `BLOCKED` with both answers and where they diverge. The author's answer does
  not win by default.
- The orchestrator sends it back to the author with the verifier's working, or - if the two still
  disagree - to the operator.
- A problem is never marked verified on a partial pass.

## Sanity checks worth running

- **Domains and extraneous solutions**: does the working divide by something that could be zero,
  square both sides, or take a logarithm or square root? Check every solution in the original
  equation, and that the answer respects the statement's domain (lengths positive, counts whole).
- **Limits and special cases**: does the formula behave at zero, at large values, when a parameter
  is switched off?
- **Orders of magnitude**: is a cyclist's speed in m/s single digits? Is a ball's flight time a few
  seconds?
- **Units**: does every term in the working carry consistent units?
- **Rounding**: does the stated answer round the way the solution says, at the stated significant
  figures?
- **Tolerances**: is the tolerance right for how the answer will be written? An answer at or near
  zero uses `abs_tolerance` (a relative tolerance is meaningless there; `tools/check.py` refuses a
  zero answer without one).

## Recording the outcome

On a pass, the orchestrator sets `status: verified` and `verified_by: problem-verifier <DD/MM/YYYY>`,
and the pull request's description lists each problem with the checks that passed. A change that
bumps a problem's `version` sends it back to `draft` and through verification again.
