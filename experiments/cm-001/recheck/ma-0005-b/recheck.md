# CM-001 recheck of ma-0005

**FAIL.** The worked solution, Check section, and rubric pass. I rate the problem 3/5. Part (a)'s signed-number attribution is the blocking issue.

## Mathematics

The two bracket subtractions expand to $-2x+6$ and $-2x+4$. Collecting like terms gives $A=3x+16$ and $B=x+16$, so the student is right about the coefficients. The direct evaluations of the original expressions at $1$, $0$, and $-1$ agree with the worked solution and the Check section. At $-1$, $13<15$. At zero both values are $16$, which also refutes the strict comparison. Both values refute the general rule as well, since the coefficient of $A$ is greater in each case. The alternative coefficient extraction and direct substitution at zero are correct.

For fixed $x$, increasing the coefficient changes the variable term by a positive coefficient gap times $x$. This increases the variable term for positive $x$, leaves it unchanged at zero, and decreases it for negative $x$. The new constant-term example also works. At $x=1$, $3x=3$ and $x+16=17$ even though $3>1$. Equal constants cancel in $A-B$, so the sign of $x$ settles the comparison for this pair.

The identity $A-B=2x$ is valid throughout the real domain. Its positive, zero, and negative sets are respectively $(0,\infty)$, $\{0\}$, and $(-\infty,0)$. Thus every nonpositive real is a counterexample to the strict universal conclusion. The alternative direct comparison of $3x$ with $x$ uses the same cancellation and covers the same cases. The worked solution explains both why the coefficient rule fails and how simplifying the difference gives a proof for every real input. The `explain` parts correctly omit a machine-readable `check` under `docs/problem-format.md`.

## Classification and skill attribution

- **Difficulty 3.** The coefficient claim signals the initial simplification. Part (b) still leaves the learner to choose how to turn the simplified forms into a comparison valid for all real values. Subtraction and a sign argument, direct cancellation and comparison, or a graph with a justified crossing and ordering can do this. This independent choice fits level 3 relative to `ma.alg.simplify`. Hint 5 supplies subtraction when assistance is used, and `scaffolding: partial` fits the statement's initial cue.
- **Reasoning.** `justification` fits the required explanations in both parts. `method_selection` fits the choice of a general comparison argument in part (b). The symbolic, numeric, and verbal representations are all used in the requested work.
- **Part (a).** `ma.alg.simplify` fits the coefficient point. A full-credit response can simplify the expressions, establish equality at zero, reject both universal claims, and explain the rule's flaw using the positive-input comparison of $3x$ and $x+16$. That route supplies no separately assessed signed-number reasoning. The signs handled in expansion are already part of `ma.alg.simplify` in `skills/graph.yml`. Under the per-part credit rule in `docs/problem-format.md` and `docs/assessment.md`, the added tag would credit `ma.num.signed` on that full-credit response. Remove it from part (a).
- **Part (b).** The general comparison applies the simplification of the original expressions and requires the correct ordering in each sign case, with a reason covering all three. Both `ma.alg.simplify` and `ma.num.signed` fit. The signed-number tag also belongs at the problem level because part (b) assesses it.

## Rubric

Each point can be marked from the written response. The method examples leave room for equivalent valid reasoning.

| Point | What the marker can look for |
| --- | --- |
| (a) 1 | Correct evidence for coefficients 3 and 1 and a true verdict on that claim. Collecting just the variable terms is sufficient. |
| (a) 2 | A false verdict on the conclusion and a specific nonpositive real input. |
| (a) 3 | Correct evidence of equality or the reverse strict ordering at that input. Direct evaluation and the sign of the difference both work. |
| (a) 4 | A false verdict on the general rule. The witness for the conclusion can also disprove that rule. |
| (a) 5 | An explanation of how the ordering can fail, such as the effect of a nonpositive input on the variable terms or of different constants on the total. The added exclusion of a bare “depends on $x$” is observable. One valid mechanism suffices. |
| (b) 1 | $A>B$ throughout $x>0$. |
| (b) 2 | $A=B$ at $x=0$. |
| (b) 3 | $A<B$ throughout $x<0$. |
| (b) 4 | A valid argument for the entire domain. A finite list of tested values can illustrate the cases. A sign argument, direct comparison, inequality or justified graph can establish them. |

## Reproduction

The candidate was supplied inline. I used the earlier blind solves as given in the brief and ran an independent calculation from the original expressions for this recheck. Both the repository checker and the render preview require a candidate file in the checkout.

An initial run printed the expansion and three numerical cases, then raised `AttributeError: Attribute 'FiniteSet' was not installed on SymPy registry S`. The successful command imports `FiniteSet` directly and evaluates the original bracketed expressions numerically before comparing them with the symbolic forms.

```sh
uv run --no-sync python -c 'from sympy import FiniteSet, Interval, S, expand, oo, simplify, solveset, solve_univariate_inequality, symbols

x = symbols("x", real=True)
A = 5*(x + 2) - 2*(x - 3)
B = 3*(x + 4) - 2*(x - 2)
negative_terms = (expand(-2*(x - 3)), expand(-2*(x - 2)))
assert negative_terms == (-2*x + 6, -2*x + 4)
print("Subtracted terms:", *negative_terms)

a, b = expand(A), expand(B)
difference = simplify(A - B)
assert (a, b, difference) == (3*x + 16, x + 16, 2*x)
assert expand((3*x + 16) - (x + 16)) == difference
assert simplify(A - (B + 2*x)) == 0
print("A:", a, "| B:", b, "| A - B:", difference)

a_terms = (expand(5*(x + 2)).coeff(x)*x, negative_terms[0].coeff(x)*x)
b_terms = (expand(3*(x + 4)).coeff(x)*x, negative_terms[1].coeff(x)*x)
assert (a_terms, b_terms) == ((5*x, -2*x), (3*x, -2*x))
assert (sum(a_terms), sum(b_terms)) == (3*x, x)
assert (a.coeff(x), b.coeff(x), a.subs(x, 0), b.subs(x, 0)) == (3, 1, 16, 16)
print("x terms:", a_terms, b_terms, "| coefficients:", a.coeff(x), b.coeff(x))

for t, expected in [(1, (19, 17, 2)), (0, (16, 16, 0)), (-1, (13, 15, -2))]:
    original_a = 5*(t + 2) - 2*(t - 3)
    original_b = 3*(t + 4) - 2*(t - 2)
    actual = (original_a, original_b, original_a - original_b)
    assert actual == expected
    assert (a.subs(x, t), b.subs(x, t), difference.subs(x, t)) == actual
    print(f"x = {t}: A = {actual[0]}, B = {actual[1]}, A - B = {actual[2]}")

greater = solve_univariate_inequality(difference > 0, x, relational=False)
equal = solveset(difference, x, domain=S.Reals)
less = solve_univariate_inequality(difference < 0, x, relational=False)
assert (greater, equal, less) == (Interval.open(0, oo), FiniteSet(0), Interval.open(-oo, 0))
assert (greater | equal | less) == S.Reals
assert (equal | less) == Interval(-oo, 0)
assert simplify(difference - (3*x - x)) == 0
print("A > B:", greater, "| A = B:", equal, "| A < B:", less)

gap = symbols("gap", positive=True)
positive_x = symbols("positive_x", positive=True)
negative_x = symbols("negative_x", negative=True)
assert (gap*positive_x).is_positive
assert (gap*negative_x).is_negative
assert (gap*S.Zero).is_zero
assert (3*(-1), -1) == (-3, -1) and -3 < -1
print("Positive coefficient gap times positive, zero, negative x has signs +, 0, -.")
print("At x = -1: 3x = -3 < -1 = x.")

first, second = 3*x, x + 16
assert first.coeff(x) > second.coeff(x)
first_at_one, second_at_one = first.subs(x, 1), second.subs(x, 1)
assert (first_at_one, second_at_one) == (3, 17) and first_at_one < second_at_one
print("At x = 1: 3x = 3 < 17 = x + 16.")'
```

Output, exit status 0

```text
Subtracted terms: 6 - 2*x 4 - 2*x
A: 3*x + 16 | B: x + 16 | A - B: 2*x
x terms: (5*x, -2*x) (3*x, -2*x) | coefficients: 3 1
x = 1: A = 19, B = 17, A - B = 2
x = 0: A = 16, B = 16, A - B = 0
x = -1: A = 13, B = 15, A - B = -2
A > B: Interval.open(0, oo) | A = B: {0} | A < B: Interval.open(-oo, 0)
Positive coefficient gap times positive, zero, negative x has signs +, 0, -.
At x = -1: 3x = -3 < -1 = x.
At x = 1: 3x = 3 < 17 = x + 16.
```
