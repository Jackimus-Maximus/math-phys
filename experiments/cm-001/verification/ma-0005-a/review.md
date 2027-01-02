# Review of ma-0005

## Comparison with the front matter

Both parts use the `explain` answer kind, so the comparison is against the rubrics. The full blind working in `solve.md` earns all eight listed points.

| Point | Evidence in the blind solve |
|---|---|
| (a) Algebra | Distributes the multipliers, collects terms and subtracts, obtaining $A=3x+16$, $B=x+16$ and $A-B=2x$. |
| (a) Faulty line | Identifies line 5 as the sole error and confirms line 4 by adding $B$ to both sides of line 3. |
| (a) Why the claim fails | Explains that the increase requires $2x>0$, gives a negative instance and establishes in part (b) that the increment is zero at $x=0$. |
| (a) Counterexample | Substitutes $x=-1$ into the original expressions and finds $A=13$ and $B=15$. |
| (b) Positive case | Shows $A>B$ for $x>0$ and exhausts the other cases, establishing that this happens only for $x>0$. |
| (b) Zero case | Shows $A=B$ at $x=0$. |
| (b) Negative case | Shows $A<B$ for $x<0$. |
| (b) General reason | Uses the sign of $A-B=2x$ and the positivity of the multiplier $2$ for every real $x$. |

Each listed point gives a marker an observable criterion. Part (a) has two alignment problems. The prompt asks the learner to check each line, and the rubric has no criterion for justifying line 4 as the result of adding $B$ to both sides of line 3. The counterexample point requires numerical values of both $A$ and $B$, although taking $x=-1$ and showing $A=B-2$ from the verified identity also disproves the claim and satisfies the prompt. Award credit for either valid demonstration. The four points for part (b) cover the requested explanation.

## Author's check

The front matter has no executable `check` field for either explanation. I ran the identities and substitutions from the author's prose Check section in SymPy. The command uses the existing environment's Python because `uv run --no-sync` failed to initialize its cache in the read-only workspace.

```sh
.venv/bin/python -B -c '
from sympy import expand, symbols

x = symbols("x", real=True)
A = 5*(x + 2) - 2*(x - 3)
B = 3*(x + 4) - 2*(x - 2)
identities = (expand(A), expand(B), expand(A - B), expand(A - (B + 2*x)))
assert identities == (3*x + 16, x + 16, 2*x, 0)
print("A, B, A - B, A - (B + 2*x):", *identities, sep=" | ")
for value, expected in ((1, (19, 17)), (0, (16, 16)), (-1, (13, 15))):
    pair = (A.subs(x, value), B.subs(x, value))
    assert pair == expected
    print(f"x = {value}: A = {pair[0]}, B = {pair[1]}")
'
```

```text
A, B, A - B, A - (B + 2*x): | 3*x + 16 | x + 16 | 2*x | 0
x = 1: A = 19, B = 17
x = 0: A = 16, B = 16
x = -1: A = 13, B = 15
```

All assertions passed. The identity residual of zero confirms line 4. The zero and negative substitutions each refute line 5.

## Candidate review

- **Statement and domain.** The inequalities give the problem one natural school-algebra reading, with $x$ real. “Any number” leaves that domain implicit. The usual order comparisons are undefined for non-real complex inputs, so state that $x$ is real. On the real domain, the expressions require no exclusions and the statement supplies all necessary information.
- **Primary skill.** Part (a) asks for working that verifies distribution, collection of like terms and subtraction with correct signs. This directly assesses `ma.alg.simplify`. Part (b) also assesses signed-number reasoning through the sign of $2x$.
- **Difficulty.** Use level 2. The argument already displays the simplification and the difference to interpret. Verifying the steps, finding a counterexample and giving a complete sign analysis are routine. Level 3 requires independent technique selection.
- **Hints.** The ladder moves from distinguishing calculations and reasons, to checking expansions and universal claims, to varying trial values and finally interpreting the difference. It leaves the faulty line, counterexample and sign cases for the learner.
- **Solution and alternatives.** The solution is correct for real $x$. It explains why the sign of the difference determines the ordering and treats all three cases. Testing $x=0$ refutes line 5, and the alternative correctly requires the algebra to establish lines 1–4 in general. Dropping the common $+16$ preserves the comparison and gives a correct second approach to part (b).
- **Classification.** `justification` fits the requested explanations. The symbolic and verbal tags fit, and the required numerical counterexample also uses the `numeric` representation. Use `explicit` scaffolding for the primary skill because the statement sets out all the expansion, collection and subtraction steps and shows how the difference is used for comparison. The learner supplies the missing sign analysis.
- **Title.** “Comparing two expressions” describes the task without revealing a method.

**Verdict** `FAIL_REVIEW`. The mathematical answers agree. The candidate needs revisions to the domain wording, difficulty, classification and part (a) rubric before verification.
