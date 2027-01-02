# verify-ma-0002-a: comparison and review

## Comparison

- Blind answer: `y - 1`
- Front matter answer: `y - 1` (kind `expression`)
- Rule: `simplify(check - value) == 0`. In sympy, blind answer minus front matter value gives `0`.

The answers agree.

## Author's check

`2*(3*x - 2*y - 1) - (3*(2*x - y - 2) - (2*y - 5))` expands to `y - 1`, and its difference from
`value` simplifies to `0`. The check is a faithful transcription of the statement: the same
coefficients, signs and grouping.

Output of my run (`uv run python -c "..."`):

```
author check: y - 1
check - value: 0
mine - value: 0
inner line: 0 0
outer line: 0
collect line: 0
```

The last three lines are the differences between each line of the worked solution and the expression
it should equal. I did not run `tools/check.py` or the renderer: the candidate file is not in this
checkout.

## Review against step 4 of docs/verification.md

- **One reading:** yes. Square brackets are ordinary grouping, and there are no excluded values or
  missing information.
- **Primary skill:** genuinely assessed. The task is expanding and collecting with signs handled
  correctly. It does not exercise factorising out a common factor, which one problem need not do.
- **Difficulty:** 2 is right, and matches my blind proposal. It is a routine application with several
  elementary steps and no choice of method.
- **Hints:** a ladder that never gives the answer. Hint 1 says where to start, hint 2 gives the
  expansion and points at the sign change as a question, and hint 3 sets out the remaining steps.
- **Solution:** every line is correct. It states the central idea, that subtracting a bracket adds
  its opposite and so changes every sign, and uses it at both subtractions.
- **Alternative solutions:** none given; the section is optional and no notably different method is
  missing.
- **Classification:** `direct_application` and `symbolic` fit. `scaffolding: none` also fits: the
  statement names no technique and sets out no steps. My blind solve recorded
  `method_revealed_by_statement: true` because the form of the expression makes the technique
  obvious. That is a feature of a routine task, covered by `direct_application`, and not scaffolding
  given by the statement.
- **Title:** "Two variables" is neutral and does not reveal the method.

## Optional remark, not an issue

The `## Check` section records only the symbolic identity. A substitution would give a check the
learner can do by hand: at x = 1, y = 2 the original expression gives 1, and so does y - 1.

## Verdict

PASS
