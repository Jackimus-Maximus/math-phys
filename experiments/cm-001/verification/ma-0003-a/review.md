# Verification review for ma-0003

## Answer comparison

Both parts have answer kind `exact`. I read the recorded answer from `solve.json` and compared each component with the corresponding front matter value using the repository's SymPy parser and equality check. In part (a), the recorded and declared values are both $-36$. In part (b), both are $6$. Both symbolic differences simplify to zero.

## Author's checks

I ran the two front matter expressions as supplied, using the same parser as the repository's checker. Part (a) uses the derivative to find the only possible parameter. Part (b) substitutes that parameter in the original expression and simplifies to a constant. The written proof verifies the identity on the original domain.

```sh
.venv/bin/python -B -c 'import json
from pathlib import Path

from sympy import simplify

from tools.check import equal, sympy_parse

blind = sympy_parse(json.loads(Path("solve.json").read_text())["answer"])
parts = (
    ("a", "-36", "solve(diff(5*x/(x - 3) - (2*x + k)/(6 - 2*x), x), k)[0]"),
    ("b", "6", "cancel(5*x/(x - 3) - (2*x + solve(diff(5*x/(x - 3) - (2*x + k)/(6 - 2*x), x), k)[0])/(6 - 2*x))"),
)
for (label, value, check), recorded in zip(parts, blind, strict=True):
    expected = sympy_parse(value)
    result = sympy_parse(check)
    print(f"({label}) blind minus front matter = {simplify(recorded - expected)}")
    print(f"({label}) author check = {result}")
    print(f"({label}) author check minus front matter = {simplify(result - expected)}")
    assert equal(recorded, expected) and equal(result, expected)'
```

Output

```text
(a) blind minus front matter = 0
(a) author check = -36
(a) author check minus front matter = 0
(b) blind minus front matter = 0
(b) author check = 6
(b) author check minus front matter = 0
```

## Review

- **Statement and domain.** The expression and the two parts have one reading and give all the information needed. Both denominators vanish exactly at $x=3$, which the statement excludes. The cancellation in the solution is valid on the entire permitted domain.
- **Primary skill and difficulty.** Recognising the relationship between the denominators, combining the fractions with the correct sign, and cancelling the shared factor on the stated domain directly assess `ma.alg.fractions`. Level 3 fits because the solver must choose how to turn constancy into a condition on an unknown and prove that the resulting value holds everywhere on the domain. The ensuing algebra is elementary.
- **Hints.** The hints progress from noticing the denominators, through combining the fractions and thinking about the whole numerator, to comparing coefficients. The last hint supplies the method and leaves both requested values for the learner to derive.
- **Solution.** The solution explains why a constant quotient requires a fixed multiple of the denominator. Evaluating the resulting identity at $x=0$ and $x=1$ proves uniqueness, and substituting the resulting $k$ and cancelling proves sufficiency for every permitted $x$.
- **Alternative solutions.** Equating the values at $x=0$ and $x=4$ gives a necessary condition, and the subsequent cancellation establishes sufficiency. The split-fraction method correctly isolates the term that varies with $x$ unless $k+36=0$.
- **Classification.** The learner selects a method, recognises structure in the denominators and numerator, and justifies the result on the full domain. This supports `method_selection`, `structure_recognition`, and `justification`. The given expression and the expected algebra support `symbolic`. The statement specifies the goals and domain and leaves the transformation to the learner, consistent with `scaffolding: none`.
- **Title.** “Two fractions” describes the displayed expression and leaves the method open.

Both parts use `exact`, so there is no rubric to assess. The candidate passes the stage 2 comparison and review.
