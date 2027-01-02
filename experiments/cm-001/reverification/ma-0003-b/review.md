# Comparison and review

## Agreement with the blind solve

The blind answers $k=-36$ and $E=6$ agree with the front matter for parts (a) and (b). For each exact answer, SymPy simplified the difference between the blind answer and the front matter value to zero. The blind explanation also meets all three rubric points in part (c).

## Author's checks

The following command runs both front matter expressions as written and compares their results with the stated exact values. It also reads the blind values from solve.json for the symbolic comparison.

```bash
.venv/bin/python -B -c '
import json
import re
from pathlib import Path

from sympy import cancel, diff, simplify, solve, symbols, sympify

x, k = symbols("x k")
blind_answer = json.loads(Path("solve.json").read_text())["answer"]
blind_a, blind_b = re.match(
    r"\(a\) k = ([^.]+)\. \(b\) E = ([^.]+)\.", blind_answer
).groups()
author_values = {"a": "-36", "b": "6"}
author_checks = {
    "a": solve(diff(5*x/(x - 3) - (2*x + k)/(6 - 2*x), x), k)[0],
    "b": cancel(5*x/(x - 3) - (2*x + solve(diff(5*x/(x - 3) - (2*x + k)/(6 - 2*x), x), k)[0])/(6 - 2*x)),
}
blind_values = {"a": blind_a, "b": blind_b}

for part in ("a", "b"):
    expected = sympify(author_values[part])
    blind_difference = simplify(sympify(blind_values[part]) - expected)
    check_difference = simplify(author_checks[part] - expected)
    print(
        f"{part}: blind minus front matter = {blind_difference}, "
        f"author check = {author_checks[part]}, "
        f"author check minus front matter = {check_difference}"
    )
    assert blind_difference == check_difference == 0
'
```

Output

```text
a: blind minus front matter = 0, author check = -36, author check minus front matter = 0
b: blind minus front matter = 0, author check = 6, author check minus front matter = 0
```

Part (c) has answer kind explain, so its comparison uses the rubric.

## Part (c) rubric

| Point | Marking criterion | Evidence in the blind explanation |
| --- | --- | --- |
| 1 | Require a valid derivation of $E=6$ from the expression with $k=-36$, with correct treatment of the subtraction and denominators. | It derives $6-2x=-2(x-3)$, handles the sign, and reduces the substituted expression to $12(x-3)/(2(x-3))=6$. |
| 2 | Require reasoning that covers the entire permitted domain. Evaluations at particular points need an argument connecting them to all other points. | The proof in part (c) takes arbitrary $x\ne3$. The two evaluations in part (a) establish necessity for the choice of $k$, and the identity in part (c) establishes sufficiency. |
| 3 | Require the learner to justify any division or cancellation using the exclusion of $x=3$ and to preserve that exclusion. | It states explicitly that $x-3$ is nonzero for every permitted $x$ and uses that fact to justify cancellation. Its conclusion applies only on the stated domain. |

Each point gives the marker a concrete criterion, and the blind explanation earns all three.

## Candidate review

- **Statement and domain.** The tasks have one reading under the usual school-algebra convention. Both denominators vanish exactly at $x=3$, which the statement explicitly excludes. The given information determines a unique $k$ and a unique constant value of $E$.
- **Primary skill.** Algebraic fractions are genuinely assessed. The worked solution combines algebraic fractions using a common denominator and justifies cancellation on the stated domain. Even a solver who finds the two values by evaluation must justify the resulting identity for every permitted $x$ in part (c).
- **Difficulty.** Level 3 fits. The solver chooses how to use the denominator relationship and how to turn constancy into a condition on $k$. The subsequent arithmetic is elementary.
- **Hints.** The sequence moves from noticing the denominator relationship to combining the fractions, recognizing the need for proportionality of the whole numerator and denominator, and comparing coefficients. It leaves both requested values for the learner to determine.
- **Worked solution.** The explanation identifies the central idea that a constant quotient corresponds to a numerator that is the same fixed multiple of the denominator throughout the domain. The two legal substitutions justify the coefficient equations, and the cancellation in part (c) establishes that the derived $k$ works everywhere required.
- **Alternative solutions.** Evaluating at $x=0$ and $x=4$ gives the correct necessary choice and constant, followed by a general cancellation argument. Splitting into $6+(k+36)/(2(x-3))$ also correctly establishes necessity and sufficiency, with the original restriction intact.
- **Classification and title.** Method selection, structure recognition and justification are all required by the symbolic task. The statement gives the goal and the domain without suggesting a transformation, so the scaffolding label of none fits. The title “Two fractions” describes the displayed expression and leaves the method open.

The candidate passes this review.
