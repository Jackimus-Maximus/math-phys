# verify-ma-0009-a: comparison and review

**Verdict: PASS**, with two minor points that do not block.

## Comparison

| | Answer |
|---|---|
| Blind solve | 324 |
| Front matter (`exact`) | `"324"` |

Sympy gives `simplify(mine - value) == 0`: the answers agree. The routes agree too. My
$(p - s)(r - q)$ is the author's $(a - d)(c - b)$ with the letters renamed. We differ only in the
last step: I bounded the sum of the two differences by 36, and the author splits into cases by
whether a difference is 19.

## Author's check

`Max((20-1)*(19-2), (20-2)*(19-1))` evaluates to `324`, equal to the declared value.

This check starts from the two final products, so it confirms the arithmetic but not the reduction
to four cards or the factorisation. My stage 1 code covers those independently: a symbolic identity
on a general row of 20, and an exhaustive search over the four cards.

## Solution, step by step

I tested each claim in code over all ordered choices of four distinct cards.

| Claim | Result |
|---|---|
| $ac + bd - ab - cd = a(c-b) - d(c-b) = (a-d)(c-b)$ | Identity holds |
| If one gap is 19, the other is at most 17, so the increase is at most 323 | Largest other gap 17, largest increase 323 |
| Otherwise the increase is at most 324 | Largest increase 324 |
| 20, 1, 19, 2 in positions 5, 6, 15, 16 attains it | 58 before, 382 after, gain 324 |

The case argument is complete. It uses the sizes of the gaps, so it also covers rows where both
differences are negative, and it then checks that the signs work in the example. The solution says
why the inner products survive the reversal and why a common factor appears, so it explains the
idea and does not only calculate.

## Review

- **One reading:** yes. The middle ten are positions 6 to 15, the other cards are fixed, and there
  are 19 neighbouring pairs. Nothing is missing.
- **Primary skill:** genuinely assessed. The solver must find the unchanged products and the hidden
  factorisation unprompted, which is what `ma.alg.structure` describes.
- **Hints:** a proper ladder: inner products, naming the four cards, grouping for a common factor,
  then the trade-off between the gaps. None states the factorised form or the answer. Hint 4 steers
  the solver away from stopping at 323 without giving the alternative.
- **Classification:** `structure_recognition` is right and the statement does not signal it.
  `model_construction` fits the move from a worded situation to letters, and `method_selection` fits
  because no method is named. The representations and `scaffolding: none` are accurate.
- **Title:** "A row of cards" is neutral.
- **Difficulty:** declared 5; I stay at 4. The algebra is short, and noticing that inner pairs are
  kept is fairly accessible once a solver looks at what changes. The declared 5 does rest on
  reasoning and not workload, and the scale's "structural transformation" supports it, so this is a
  one-level difference of judgement.
- **Alternative solutions:** none given; the section is optional. The sum bound in `solve.md` would
  be a suitable one.

## Not checked

I did not run `tools/check.py` or the render preview on the candidate, because its file is not in
this checkout. The format and typesetting checks still need to be run where the file exists.
