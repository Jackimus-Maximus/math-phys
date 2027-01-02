# verify-ma-0007-a - comparison and review

## Verdict: PASS

The answers agree, the author's check reproduces the value, and the solution is correct. Two
non-blocking points are listed under "Issues": the difficulty rating and a missing `justification` tag.

## Comparison

- Blind answer: `65/2`. Front matter answer: `65/2` (`exact`).
- Rule for `exact`: symbolic equality. `simplify(65/2 - 65/2) == 0` is `True`.
- The routes differ slightly. My main route applied $x \to 1/x$ to Priya's expression itself and added
  the two forms of the total. The author first takes out $x$, leaving $\frac{x}{x+1}$, and applies the
  reciprocal property to that. My first alternative is nearly the author's route, with
  $x - 1 + \frac{1}{x+1}$ in place of $x - \frac{x}{x+1}$; these are equal.

## The author's check

I evaluated `40 - 15/2` in sympy: it gives `65/2`, equal to `value`. This recomputes only the last line
of the solution, so the support for the setup comes from my own stage 1 calculation and the step
checks below.

I did not run `tools/check.py` or `tools/render.py --preview` on the candidate, because its file is not
in this checkout and I was told to write nothing else. The format and typesetting checks (step 1 of
`docs/verification.md`) are therefore not covered here.

## Step checks run in sympy

| Claim | Result |
|---|---|
| Step 1: $\frac{x^2}{x+1} = x - \frac{x}{x+1}$ | difference 0 |
| Step 2: $\frac{x}{x+1}$ at $\frac1x$ equals $\frac{1}{x+1}$ | difference 0 |
| Step 3: $\frac{x}{x+1} + \frac{1}{x+1}$ | 1 |
| Alternative: pair total is $x + \frac1x - 1$ | difference 0 |
| A 1 contributes $\frac12$ | $\frac12$ |
| Hint 1 list $2, \frac12, 1$ | results $\frac43, \frac16, \frac12$, total 2, list sum $\frac72$ |
| Check section list, $t + \frac1t = 27$ and thirteen 1s | total $\frac{65}{2}$ |

## Review

- **One reading.** Yes. Repeats are handled explicitly, and "fifteen results" settles that repeated
  numbers count each time. Positivity rules out $x = 0$ and $x = -1$. Lists meeting the conditions exist.
- **Primary skill.** Genuinely assessed. The algebra is short; the problem turns on noticing, unprompted,
  that the reciprocal symmetry can be applied to a sum. `ma.alg.fractions` is a fair secondary skill.
- **Hints.** A sound ladder: a small experiment, the rewriting, the effect of $x \to \frac1x$, then adding
  the two forms. None states the answer. Hint 1's example has a difference of $\frac32$ for three numbers,
  so a learner may guess "minus a half for each number" from it. That is a useful conjecture, and it
  still has to be explained.
- **Solution.** Correct and complete. It opens with why the numbers cannot be found and what to aim for
  instead, justifies the division by $x+1$, and explains why $A$ has two forms, which is the central idea.
- **Alternative solution.** Correct. It treats the 1s separately, as it must.
- **Check section.** Correct, including that $t + \frac1t$ takes every value from 2 upwards.
- **Title.** "Fifteen numbers" is neutral and does not reveal the method.
- **Classification.** `structure_recognition` and `method_selection` both apply. The reciprocal property is
  stated as a condition on the list, but nothing says to use it on the sum, so `scaffolding: none` and
  `structure_recognition` are fair. `representation` is right.

## Difficulty

Declared 5; I keep my blind rating of 4. Having read the solution, I see no demand I had not already
weighed: the condition is prominent and unusual enough to invite trying $\frac1x$, and the steps after that
are short. But 5 is defensible. Finding two forms of one unknown sum and adding them is a non-routine
structural idea, and the rating does not rest on workload. This is a one-level difference of judgement,
so I do not treat it as a failure.

## Issues (non-blocking)

1. Difficulty: 5 declared, 4 in my judgement. For the curriculum manager to settle.
2. The statement asks the learner to "explain your reasoning", but `reasoning` omits `justification`.
   This matters a little because one convenient list, such as thirteen 1s with $t + \frac1t = 27$, gives
   $\frac{65}{2}$ with no general argument, and the `exact` answer kind checks only the value. Adding
   `justification` would tell the marker to look at the explanation.
