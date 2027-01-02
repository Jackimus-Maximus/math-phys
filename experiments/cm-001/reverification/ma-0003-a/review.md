# Stage 2 review: reverify-ma-0003-a-r1 (ma-0003)

**Verdict: PASS.** The blind solve was not changed.

## Comparison

| Part | Kind | Blind answer | Author's value | Result |
|------|------|--------------|----------------|--------|
| a | exact | -36 | -36 | equal (sympy, difference simplifies to 0) |
| b | exact | 6 | 6 | equal (sympy, difference simplifies to 0) |
| c | explain | single fraction, cancel x - 3 as it is non-zero | rubric, 3 points | earns all three |

My blind (c) against the rubric:

1. It derives E = 6 from the expression with k = -36, using 6 - 2x = -2(x - 3) and the correct sign.
2. It keeps x general and says that no other property of x is used.
3. It says x - 3 is not zero because x is not 3, and claims nothing at x = 3.

## Author's check

Evaluated directly in sympy, part a gives `-36` and part b gives `6`. I also passed the answers to
`check_answer` in `tools/check.py` as a verified problem: no errors or warnings. As a control, the
same call with the wrong values 36 and 5 failed on both parts.

I did not run the whole of `tools/check.py` on the candidate file or render the statement, because
the candidate is not in this checkout and only the review files may be written. The format and
typesetting checks are therefore still to be run.

## Solution

Each step was checked in sympy:

- E = (12x + k)/(2(x - 3)) is an identity.
- Matching 12x + k with 2c(x - 3) gives c = 6, k = -36 only. Using x = 0 and then x = 1 to justify the
  matching is sound, as both values are permitted.
- Part (c) proves that k = -36 works, separately from the argument that k must be -36.
- Two-value alternative: E(0) = -k/6 and E(4) = 24 + k/2, giving k = -36. It correctly says this does
  not settle (c).
- Split alternative: E = 6 + (k + 36)/(2(x - 3)) is an identity, and the conclusion follows.
- The identity and spot values in the Check section are correct.

The central idea (the whole numerator is a fixed multiple of the whole denominator) is stated first
and explained.

## Review

- **One reading:** yes. k is fixed, the domain is stated, and both denominators vanish only at x = 3.
- **Primary skill:** yes. `ma.alg.fractions` covers common denominators, valid cancellation and
  restrictions. Two-value substitution can answer (a) and (b) with only numerical fractions, but (c)
  needs a general argument from the expression and care over x = 3.
- **Difficulty:** 3 stands, as in the blind solve. The method is not signalled, and the algebra is
  short.
- **Hints:** a ladder from the denominators, to one fraction, to when it cancels, to comparing terms.
  Hint 4 is nearly the method, which the format allows. None gives k or E.
- **Classification:** `method_selection`, `structure_recognition` and `justification` all fit.
  `symbolic` fits. Scaffolding `none` fits: no part names a method or first step.
- **Title:** "Two fractions" is neutral.
- **Rubric:** precise enough to mark against. Point 1 accepts any valid method, point 2 says what does
  not earn it, and point 3 says when the non-zero condition must be stated. Cancelling without
  mentioning x - 3 is not zero loses point 3 only.

## Issues

One, not blocking: parts (a) and (b) count towards `ma.alg.fractions` even when found by substituting
two values, which shows little algebraic-fraction work. Whoever marks an attempt should read the
working for those parts; (c) is the secure evidence for the skill.
