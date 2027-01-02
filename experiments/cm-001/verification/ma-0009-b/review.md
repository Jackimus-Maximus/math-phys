# Review of ma-0009

## Exact answer and code check

The blind answer agrees with the front matter value of $324$. Under the rule for an `exact` answer, SymPy simplifies their difference to zero. The author's check also gives $324$, and its difference from the front matter value is zero.

```sh
.venv/bin/python -B -c 'import json
from pathlib import Path

from sympy import simplify, sympify

blind_answer = sympify(json.loads(Path("solve.json").read_text())["answer"])
author_answer = sympify("324")
author_check = sympify("Max((20-1)*(19-2), (20-2)*(19-1))")

print("Blind value minus front matter value:", simplify(blind_answer - author_answer))
print("Author check:", author_check)
print("Author check minus front matter value:", simplify(author_check - author_answer))'
```

Output

```text
Blind value minus front matter value: 0
Author check: 324
Author check minus front matter value: 0
```

## Statement, skill, and classification

The statement has one reading. The numbering specifies twenty distinct cards, the middle ten are exactly positions 6 through 15, and the scoring and reversal rules specify the signed gain for every starting row. The score is a unitless integer.

The problem assesses `ma.alg.structure` directly. A solver has to see that commutativity preserves the products inside the reversed block, then use the common factor created by the two boundary changes. The reasoning tags fit. The solver selects how to compare the scores, recognises the symmetry and common factor, and models the score change with the four boundary values. The problem is verbal, the model is symbolic, and the sharp bound and answer are numeric. The statement gives no first step or transformation, so `scaffolding: none` is accurate. The title “A row of cards” gives the setting without suggesting the method.

## Hints and solution

The hints progress from following one internal pair, to identifying the two boundary changes, to looking for a common factor, to examining the largest possible gap. They leave the bounds, the attaining placement, and the final answer for the learner.

The solution explains why the internal products survive and why the two outer neighbours give opposite changes with a common factor of $c-b$. Its case split is complete. If either gap has magnitude 19, the other has magnitude at most 17 because cards 1 and 20 are already used. Otherwise both magnitudes are at most 18. The stated placement uses four distinct cards and gives two positive differences of 18, so it attains the upper bound. Directly checking the two affected products gives $382-58=324$. The candidate includes no alternative solution section. An explanatory rubric is inapplicable to this exact answer.

## Difficulty and verdict

Level 4 remains the best fit. The unprompted step is to transfer familiar symmetry and common-factor reasoning to the reversal of a row. Once the product of differences is visible, the maximum follows from checking the single exceptional gap and exhibiting an attaining placement. The declared level 5 overstates the reasoning demand.

**Verdict** `FAIL_REVIEW` on the declared difficulty.
