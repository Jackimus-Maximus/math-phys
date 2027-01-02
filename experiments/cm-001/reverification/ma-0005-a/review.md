# reverify-ma-0005-a-r1: comparison and review of ma-0005

## Comparison with the blind solve: agree

Both answers are `explain`, so they are compared against the rubric.

| Point | Rubric requirement | Earned by blind solve | Where |
|-------|--------------------|-----------------------|-------|
| a1 | Coefficients 3 and 1, claim true | Yes | Expansions; 3 > 1 |
| a2 | "A > B for all x" false, with x zero or negative | Yes | x = -1 (and x = 0) |
| a3 | A not greater than B there | Yes | 13 < 15; 16 = 16 |
| a4 | General rule false | Yes | Claim 2 |
| a5 | Valid reason beyond a counterexample | Yes | 3x < x when x < 0; coefficient is rate of change, not size |
| b1 | A > B for x > 0 | Yes | |
| b2 | A = B at x = 0 | Yes | |
| b3 | A < B for x < 0 | Yes | |
| b4 | General justification | Yes | A - B = 2x and its sign |

The mathematics is the same: A = 3x + 16, B = x + 16, A - B = 2x.

## Author's check

There is no `check` calculation to run: both parts are `explain`. I instead recomputed the facts in
the `## Check` section and the alternative solution with sympy. All agree:

```
A 3*x + 16 | expected match True
B x + 16 | expected match True
A-B 2*x True
coeffs 3 1
x 1 A 19 B 17
x 0 A 16 B 16
x -1 A 13 B 15
alt x=0 16 16
```

`tools/check.py` and the render preview (step 4 does not include them) were not run: the candidate
file is not in this checkout.

## Review (step 4)

**Reading.** One mathematical reading; nothing missing; no domain issues. The claims are not
numbered in the statement, but the split into three in the hints, solution and rubric is the natural
one.

**Primary skill: partly assessed.** `ma.alg.simplify` is "expand, collect like terms and factorise
out common factors ... with signs handled correctly". The problem needs expansion with negative
multipliers and collection of like terms. That is the routine part, though. Most of the demand, and
rubric points a2 to a5 and b1 to b3, is choosing and interpreting zero and negative values and the
sign of 2x, which is closer to `ma.num.signed` ("explain the sign of a result"). No skill in the
graph describes comparing expressions, so keeping simplify as primary is defensible.

**Skill attribution in part (a).** Part (a) lists only `ma.alg.simplify`, but four of its five
points are about testing values and reasoning about negative numbers. A learner who simplifies
perfectly and then accepts the student's rule would have that failure recorded against simplifying.
Adding `ma.num.signed` to part (a) would fix this. I recommend it but do not block on it.

**Difficulty: I give 3; declared 2.** The expansion is level 2. Part (b) asks for a description over
all reals and a reason it always holds, and the statement does not signal forming A - B or splitting
by the sign of x. That is independent selection of a method (level 3). The partial signals in the
student's words ("simplified") and in "give a value of x" make 2 arguable, so this is not blocking.

**Hints.** A sound ladder from separating the claims to forming A - B; none states a verdict or the
three cases. One small leak: hint 1 ends "a true claim can be followed by a false one", which
suggests the first claim is true and a later one false.

**Solution.** Correct, every step shown, and the central idea (sign of the difference) is explained.
One gap: the reason the general rule fails is given only through the sign of x. The rule can also
fail for positive x when the constants differ (3x against x + 16 at x = 1: 3 < 17). Part (a) does
not say that its argument relies on the constants being equal, although rubric point a5 accepts
"constant terms" as a reason. A learner could come away thinking the rule is safe for all positive
x. The sentence "Both contain + 16" appears only under alternative solutions.

**Alternative solutions.** Correct.

**Classification.** `reasoning: [justification]`, `representation: [symbolic, numeric, verbal]` and
`scaffolding: partial` describe the problem as written.

**Title.** "Comparing two expressions" does not reveal the method.

**Rubric.** Precise enough to mark against, and my blind explanation earns every point. One loose
spot: in a5, the example "the comparison depends on the value of x" could be earned by a bare "it
depends on x", which says little about why the rule fails. Requiring a mention of sign (negative or
zero x) or of the constant terms would tighten it.

## Verdict

PASS. No blocking issues. The issues above are recommended improvements.
