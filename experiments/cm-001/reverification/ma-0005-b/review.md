# Verification review for ma-0005

## Answer comparison

Both parts use `explain`, so agreement is judged against the rubric. The blind solve earns every rubric point.

| Rubric point | Evidence in the blind solve |
| --- | --- |
| (a1) Verify the coefficient claim. | Expands both expressions, obtains $3x+16$ and $x+16$, and concludes that the claim is true because $3>1$. |
| (a2) Reject the universal conclusion and name a witness. | Rejects the claim and selects $x=-1$. |
| (a3) Show that the witness actually refutes the conclusion. | Evaluates $A=13$ and $B=15$ at $x=-1$, giving $A<B$. |
| (a4) Reject the general rule separately. | Explicitly says that the general rule is false and uses the same witness. |
| (a5) Explain the error. | Explains that the value depends on $x$ and the constant term as well as the coefficient. In these expressions the constants match and $3x<x$ for negative $x$. |
| (b1) State the positive case. | Gives $A>B$ for $x>0$. |
| (b2) State the zero case. | Gives $A=B=16$ for $x=0$. |
| (b3) State the negative case. | Gives $A<B$ for $x<0$. |
| (b4) Justify the cases for every real $x$. | Derives $A-B=2x$ and uses its sign to prove the three exhaustive cases. |

The rubric separates naming a witness from verifying it and explaining the faulty inference. It specifies the exact order in each case and requires an argument covering all real numbers in part (b). Each point is precise enough to mark.

## Author’s check

The front matter contains no executable `check` field, as expected for `explain`. I ran the calculations listed in the candidate’s Check section using the original expressions. The assertions passed.

```sh
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -c '
import sympy as sp

x = sp.Symbol("x", real=True)
A = 5*(x + 2) - 2*(x - 3)
B = 3*(x + 4) - 2*(x - 2)

expanded_a, expanded_b = sp.expand(A), sp.expand(B)
difference = sp.expand(A - B)
coefficients = (expanded_a.coeff(x), expanded_b.coeff(x))
print("Expanded A:", expanded_a)
print("Expanded B:", expanded_b)
print("A - B:", difference)
print("Coefficients:", coefficients)
assert (expanded_a, expanded_b, difference, coefficients) == (
    3*x + 16, x + 16, 2*x, (3, 1)
)

for value, expected in [(1, (19, 17)), (0, (16, 16)), (-1, (13, 15))]:
    pair = (A.subs(x, value), B.subs(x, value))
    print(f"x = {value}: A = {pair[0]}, B = {pair[1]}")
    assert pair == expected
'
```

```text
Expanded A: 3*x + 16
Expanded B: x + 16
A - B: 2*x
Coefficients: (3, 1)
x = 1: A = 19, B = 17
x = 0: A = 16, B = 16
x = -1: A = 13, B = 15
```

## Statement, hints and solution

- The statement has one reading. The same real $x$ is substituted into both expressions, and the coefficient claim, general rule and conclusion can each be evaluated. The polynomials are defined on all reals, and every required value is supplied or derivable.
- The hints progress from separating the claims to expanding, testing contrasting inputs, considering signs and finally finding the difference. The last hint names the comparison method while leaving the identity and the three cases for the solver.
- The solution correctly expands, refutes the rule and conclusion with one witness, and explains why the sign of $A-B$ proves the ordering over the entire domain. In part (a), the verbal account of the general rule would be clearer if it stated that the equal constants allow the comparison to reduce to multiples of $x$. With different constants, a positive $x$ alone would not make the greater coefficient decisive. This is a clarification of scope. The counterexample and derivation are sound.
- Both alternatives are valid. In part (a), collecting just the $x$ terms establishes the coefficient claim, and evaluating the original forms at zero supplies one witness for both false claims. In part (b), the common constant cancels from the comparison, and comparing $3x$ with $x$ by sign gives all three cases.
- The title “Comparing two expressions” names the task without disclosing expansion, subtraction or the sign argument.

## Skills, difficulty and classification

`ma.alg.simplify` is genuinely assessed. The coefficient verdict requires evidence of expanding and collecting like terms with signs handled correctly, even when the solver collects only the $x$ terms. The full comparison can also use simplification of the difference. Part (b) directly calls for signed reasoning about the ordering or the sign of the difference, supporting the secondary `ma.num.signed` attribution even though signed arithmetic also underpins expansion.

I retain difficulty 3. The statement cues simplification, so the coefficient calculation is routine. For part (b), the solver must independently choose a method that proves the ordering everywhere, such as forming the difference or using the equal constants. Choosing the comparison method independently puts the full problem at level 3 on the repository scale. The candidate’s level 2 is a nonblocking judgement difference.

The symbolic, numeric and verbal representations fit the algebra, the required counterexample and the explanations. Partial scaffolding fits because the student’s claim points to simplification as a first step and leaves the general comparison method open. `justification` is accurate, and the reasoning list omits `method_selection` for part (b). This is a nonblocking metadata issue.

## Verdict

PASS. The blind solve and rubric agree. The difficulty, reasoning label and wording issues do not prevent use.
