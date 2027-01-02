# verify-ma-0004-a: comparison and review

**Verdict: PASS**, with two optional, non-blocking suggestions.

## Comparison

| | Answer |
|---|---|
| Blind solve | $x = -\tfrac72$ |
| Front matter (`set`) | `["-7/2"]` |

Each set has one element and sympy gives a difference of 0, so they agree. The blind answer is
unchanged.

## The author's check

`solve((2*x + 1)/(x - 3) - 35/((x - 3)*(x + 2)) - 4/(x + 2), x)` gives `[-7/2]`.

- It uses the statement's own expressions, and sympy drops the excluded value $x = 3$.
- Passed through `check_answer` in `tools/check.py`, the candidate's answer gives no failures. As a
  control, the wrong value `["-7/2", "3"]` is refused.
- My first attempt called the lower-level `same_set` with an unparsed string and returned `False`.
  That was my misuse of the function, not a fault in the candidate; `check_answer` parses the value
  first.

**Not run:** `tools/check.py` on the whole file and `tools/render.py --preview`. Both need the
candidate in the checkout, and this task allows no other files. Front matter validation and
typesetting are therefore not confirmed here.

## Solution

Each step was checked in sympy, with every difference equal to 0:

- $2x+1 = 2(x-3)+7$
- left side $= 2+\frac{7}{x-3}-\frac{35}{(x-3)(x+2)} = 2+\frac{7(x+2)-35}{(x-3)(x+2)}$
- $7(x+2)-35 = 7(x-3)$
- left side $= 2+\frac{7}{x+2}$ for $x \ne 3$
- $2(x+2)+7=4$ gives $x=-\tfrac72$

The restrictions are stated first, kept through the cancellation and checked at the end. The claim
that every step is reversible on the original domain is right. The solution gives the central idea
(split off a multiple of $x-3$) and says why it helps: it avoids expanding products of variable
expressions.

**Alternative solution:** correct. With $t=x-3$ the cleared equation is $(2t+7)(t+5)-35=4t$, which
reduces to $t(2t+13)=0$. Dividing by $t$ is justified by $t\ne0$, and $t=-\tfrac{13}{2}$ gives
$x=-\tfrac72$.

**Check section:** both sides evaluate to $-\tfrac83$, as stated.

## Review against step 4 of docs/verification.md

- **One reading:** yes. "Defined and equal" fixes the domain, and nothing is missing.
- **Primary skill:** genuinely assessed. Common denominators, cancellation of a whole factor and
  preserved restrictions are all needed.
- **Quadratics:** in stage 1 I noted that the usual routes need a non-monic quadratic factorised,
  which no skill in the graph covers. Both of the author's methods avoid that, so the problem can be
  solved within the graph.
- **Difficulty:** 3 is right, and matches my blind proposal. The demand is in choosing a method and
  handling the restriction, not in the amount of calculation.
- **Hints:** a proper ladder, from restrictions, to the split, to the common denominator. None gives
  the answer.
- **`reasoning`:** `method_selection` fits. `structure_recognition` is reasonable: the split is not
  signalled, and it is what avoids the quadratic. A learner who can factorise quadratics could
  manage without it.
- **`representation: [symbolic]`, `scaffolding: none`:** both true. The word "defined" prompts a
  domain check but gives no method or excluded value.
- **Title:** "Equal values" does not reveal the method.
- **Rubric:** not applicable.

## Suggestions (non-blocking)

1. The solution never shows the false root. Clearing denominators directly gives
   $2x^2+x-21=(x-3)(2x+7)=0$, which produces $x=3$. That is the likeliest first attempt and the
   likeliest error, so a sentence on why $3$ is rejected would help.
2. The hints support only the splitting method. A learner who clears denominators and meets
   $2x^2+x-21=0$ gets no help from that point, and the graph has no quadratic skill to fall back on.
   Hint 2 could say that splitting avoids the quadratic.
