# Recheck of ma-0005 (task recheck-ma-0005-a)

Verdict: **PASS**. No issues, none blocking.

Read: `docs/problem-format.md`, `docs/verification.md`, `skills/graph.yml`; also
`docs/curriculum.md`, `docs/assessment.md` and the skill handling in `tools/check.py`.
Not run: `tools/check.py` and the render preview (the candidate file is not in this checkout).
The statement was not re-solved blind (the brief says that is done and it is unchanged).

## Code run

```
uv run python -c "
from sympy import symbols, expand, solve
x=symbols('x', real=True)
A=5*(x+2)-2*(x-3); B=3*(x+4)-2*(x-2)
print('A',expand(A),'B',expand(B),'A-B',expand(A-B))
print('coef', expand(A).coeff(x), expand(B).coeff(x))
for v in [1,0,-1]:
    print(v, A.subs(x,v), B.subs(x,v), 3*v, v+16)
print(solve(A-B>0,x), solve(A-B<0,x), solve(A-B,x))
print('3x vs x+16 crossover', solve(3*x-(x+16),x))
print(5*2, -2*-3, 3*4, -2*-2, 5*(0+2)-2*(0-3), 3*(0+4)-2*(0-2))
"
```

Output (columns in the loop: x, A, B, 3x, x+16):

```
A 3*x + 16 B x + 16 A-B 2*x
coef 3 1
1 19 17 3 17
0 16 16 0 16
-1 13 15 -3 15
0 < x x < 0 [0]
3x vs x+16 crossover [8]
10 6 12 4 16 16
```

## Worked solution and check section

All mathematical claims hold.

- Expansions, coefficients 3 and 1, `A - B = 2x`, and the three sign cases are correct.
- Values at x = 1, 0, -1 are as stated. A is not greater than B exactly when x <= 0, so "any x
  that is zero or negative will do" is right. At x = 0 and x = -1 both the conclusion and the
  general rule are contradicted.
- First reason (more lots of x is a greater amount only for positive x; -3 < -1): correct.
- Second reason: at x = 1, 3x = 3 and x + 16 = 17, so the greater coefficient gives the smaller
  value at a positive x (true for all x < 8). For A and B the constants are both 16 and cancel, so
  only the sign of x matters for this pair. The solution says this, so the two reasons are not
  confused.
- The alternative solutions are correct.
- The solution is complete: it decides all three claims, gives the values, says what is wrong with
  the reasoning, and justifies part (b) for every real x.

## Changed items

**Difficulty 3.** Correct on the scale. The algebra is routine, but part (b) asks for an argument
covering every real x without signalling that one should take the difference and ask about its
sign. That is "independent selection of a known technique". My rating: 3.

**`reasoning: [justification, method_selection]`.** Both true. Justification is asked for in both
parts. The statement mentions simplifying but does not name a method for the all-x argument
(difference, comparing 3x with x, inequality or graphs). `scaffolding: partial` remains consistent.

**Part (a) skills gain `ma.num.signed`.** Correct. Points 2, 3 and 5 assess choosing and evaluating
at a zero or negative x and explaining the sign behaviour. Point 1 assesses `ma.alg.simplify`.
`ma.num.signed` is also a prerequisite of the primary skill, and the format document says
prerequisite knowledge is not listed. I read that as applying to background knowledge. Here the
sign reasoning is what the rubric points assess, so listing it as a secondary skill is right.
Part (b) lists both skills, which also matches its points.

**Rubric, last point of part (a).** A marker can see whether it is present. The added sentence
excludes the empty answer "it depends on x" while "it depends on whether x is positive or negative"
still says how and earns the point. The examples are each true, and "for example" leaves other
valid reasons open. "The constant terms also decide" is a sound reason why the *general rule* fails,
matching the solution's second reason. The other points of part (a) still require a zero or negative
value for the student's conclusion, so an answer that relies on constants alone must still show
where A is not greater than B.

**Solution paragraph and check line.** Correct, as above.

## Minor note (not counted as an issue)

"That does not happen with A and B only because their constant terms are both 16" means "for this
pair, the reason is simply that the constants are equal". It should not be read as saying equal
constants are the only way to avoid a reversal at positive x. No change needed.
