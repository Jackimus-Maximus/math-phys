# reverify-ma-0006-a-r1: comparison and review of ma-0006

## Comparison

| | Answer |
|---|---|
| Blind solve (`solve.json`) | 34 |
| Front matter (`kind: exact`) | "34" |

They agree under sympy equality, checked with `equal` and `sympy_parse` from `tools/check.py`.

## The author's check

`40 - log(40 / Rational(5, 8), 2)` evaluates to `34`, which equals the value. `check_answer` from
`tools/check.py`, run on the answer block, reported no failure or warning.

The check assumes the cancellation result, so on its own it does not test that result. The
exhaustive search in my blind solve does: it covers all 37338 reachable states and finds only 28
ones and 6 twos at product 5/8.

Not run: the whole-repository `tools/check.py` run and `tools/render.py --preview ma-0006`. The
candidate file is not in this checkout and I was to add only the review files. Those two steps of
`docs/verification.md` still need to be done where the file is.

## Review (step 4)

- **One reading.** Yes. "Two smaller piles" means non-empty piles, so there is no division by zero.
  Splitting a 2 into 1 + 1 is allowed and does not change the answer. All numbers are given.
- **Primary skill (`ma.alg.structure`).** Assessed. The solver has to see, without being told, that
  each number is (old size)/(product of new sizes) and that the product cancels. An answer alone
  cannot show that the solver proved independence from the order of splitting: someone could assume
  it, pick one order and still get 34. The structure is still needed to do that efficiently.
- **Secondary skill (`ma.alg.fractions`).** Correct: 1/a + 1/b must be combined.
- **Difficulty 5.** Agreed. It needs a non-routine structural insight, and the arithmetic afterwards
  is short. It matches my blind rating. 12 minutes is plausible.
- **Hints.** A sound ladder: experiment, single fraction, where an intermediate size appears,
  compare what is left. None gives the answer. The examples behind hint 1 work: a pile of 4 taken to
  {1,1,2} gives 2 both ways, and a pile of 5 taken to {1,2,2} gives 5/4 both ways.
- **Solution.** Correct. It explains why to look for something common to every move, and accounts
  for the starting, intermediate and final piles. The example 40 -> 15 + 25 -> 7 + 8 checks out.
- **Alternative solution.** Correct. W x S is unchanged by each move and starts at 40. It is the
  same underlying fact as the main solution, proved as an invariant.
- **Check section.** Correct. The two stages have 28 and 5 splits, with products 40/12 and 12/64,
  giving 5/8 in total.
- **Classification.** `structure_recognition` and `method_selection` fit, and the statement does not
  signal the structure. `verbal, numeric, symbolic` and `scaffolding: none` are accurate.
- **Title.** "Splitting piles" does not reveal the method.

## Verdict

PASS. No blocking issues and no issues to fix.

## Process note

The stage 1 brief said to run no git command. While preparing this review I ran one
`git status --short`, to confirm which files I had added. It is read-only, changed nothing and
showed only `solve.json` and `solve.md` as untracked. It did not expose the candidate or affect the
blind solve, which was already recorded.
