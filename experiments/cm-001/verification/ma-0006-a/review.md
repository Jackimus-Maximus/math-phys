# verify-ma-0006-a: comparison and review of ma-0006

`solve.md` and `solve.json` are unchanged from the blind solve.

## 1. Comparison

Answer kind `exact`. Blind answer `34`; front matter value `"34"`. Symbolically equal under
`tools/check.py`'s `equal`. **Agree.** The method also matches: 40 / (product of final pile sizes),
so 2^k = 64, k = 6, and 28 + 6 = 34.

## 2. The author's check

`40 - log(40 / Rational(5, 8), 2)`, parsed with the checker's `sympy_parse`, gives `34`. It equals
both the front matter value and the blind answer. `check_answer` on this answer block, with status
`draft`, gave no errors and no warnings.

The check assumes the telescoping identity, so it is not independent evidence for the method. The
exhaustive search in `solve.md`, which does not assume it, is: the only end state with product 5/8
is 28 ones and 6 twos.

## 3. Review (step 4 of docs/verification.md)

- **One reading:** yes. Both new piles are non-empty, all numbers are given, and the order of the
  splits does not affect the answer.
- **Primary skill:** genuinely assessed. The unsignalled step is seeing (a+b)/(ab) as old size over
  new sizes and cancelling across moves. The secondary skill `ma.alg.fractions` is also exercised.
- **Difficulty:** my blind rating was 4, borderline 5. On review I accept 5. The scale names
  "structural transformation" and "non-routine insight" at level 5, and the whole problem rests on
  an unsignalled transformation that leads to an invariant. The workload is very small, so the
  rating rests on the reasoning alone.
- **Hints:** a sound ladder (experiment, single fraction, follow one pile, compare with 5/8). None
  gives the answer or k. One minor weakness in hint 1: "split it in different ways, and compare the
  products" gives different products when the final piles differ (pile of 4: 4, 2 or 1; pile of 5:
  5, 5/2 or 5/4). The pattern shows only if the learner compares splits ending in the same piles,
  for example all ones. Suggested wording: "split it in different ways until every pile has 1
  counter", or "compare splits that end with the same piles". Not blocking.
- **Solution:** correct, and explains the central idea and why following individual moves is
  unnecessary. The 15 + 25, 7 + 8 example is correct.
- **Alternative solution:** correct. W x S is invariant at 40, so S = 64.
- **Check section:** correct. The construction exists, with stage products 40/12 and 12/64, total
  5/8 (verified in code).
- **Classification:** `structure_recognition` and `method_selection` fit, and the statement does
  not signal the structure. `verbal, numeric, symbolic` and `scaffolding: none` are true.
- **Title:** "Splitting piles" is neutral and reveals no method.
- **Rubric:** not applicable (`exact`).

Not run: `tools/check.py` on the whole file and the render preview (step 1), because the candidate
is not in this checkout. Only its answer block was run through the checker.

## Code run

With `uv run python -B -c`, importing `tools/check.py`. Output:

```
author check parsed: 34
simplified: 34
equal to author value 34: True
equal to blind answer 34: True | check == blind 34: True
checker errors: [] warnings: []
stage 1: 10/3 True | stage 2: 3/16 True | total: 5/8 True
example 40->15+25, 15->7+8: True
pile 4 [('4', 0), ('2', 1), ('1', 2)]
pile 5 [('5', 0), ('5/2', 1), ('5/4', 2)]
```

(The pile lines list (product, number of final 2-piles).)

## Verdict

**PASS**
