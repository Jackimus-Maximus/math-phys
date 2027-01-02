# CM-001 - revision after the curriculum manager's review

**As of:** 02/01/2027
**Responds to:** [cm-review.md](cm-review.md), the curriculum manager's review, kept as received.

This file records what was done after that review. The first-round files are unchanged:
[review.md](review.md) and [verification.md](verification.md) describe the candidates as first
written, and those files are in commit `288bcec`. Authors and verifiers are not named here; see
[runs.yml](runs.yml).

Every candidate is still `draft`. Nothing is marked verified and no sheet exists under `sheets/`.

This file is the record as it stood before the curriculum manager's final review. What that review
decided, including ma-0005's difficulty and the answer boxes, is in
[final-decisions.md](final-decisions.md).

## Disposition

| Candidate | Slot | Review's ruling | Done |
|-----------|------|-----------------|------|
| ma-0001 | Q1 | Selected, as written | No change |
| ma-0002 | Q2 | Selected, as written | No change |
| ma-0003 | Q3 | Selected, subject to refinement | Revised once; reverified twice |
| ma-0005 | Q4 | Selected, requires revision | Revised once; reverified twice |
| ma-0006 | Q5 | Selected, subject to a hint refinement | Hint 1 revised; reverified twice |
| ma-0004 | Q3 | Deferred until factorisation has been introduced | No change; stays `draft` |
| ma-0007 | Q5 | Retained for future use at difficulty 4, subject to rubric refinement | Difficulty set to 4; rubric refinement not done |
| ma-0008 | Q5 | Retained for future use at difficulty 5 | No change |
| ma-0009 | Q5 | Retained for future use at difficulty 4 | Difficulty set to 4 |

The problem format has no status for "deferred" or "retained": all four stay `draft`, and this table
is the record of why.

## What changed

Each revision was made by the model that wrote the candidate, in a new session, from
[prompts/author-revise.md](prompts/author-revise.md) filled with the review's direction for that
candidate and the points the first verification raised. Each changed only its own file.

### ma-0003

- The statement now has three parts: (a) find $k$; (b) find the value of $E$; (c) "Working from the
  expression for $E$, explain why, with this $k$, $E$ has this value for every permitted value of
  $x$."
- Part (c) is an `explain` answer with three rubric points: that $E$ is shown to equal 6 by any
  valid method; that the argument covers every permitted $x$, which tested values alone do not earn;
  and that the excluded value is treated correctly, without claiming $E = 6$ at $x = 3$.
- Parts (a) and (b) keep their `exact` answers and checks. Difficulty stays 3.

### ma-0005

- The five-line worked argument is gone. The statement gives $A$ and $B$ unsimplified, over the real
  numbers, and a student's claim: once simplified, $A$ has the greater coefficient of $x$; the
  expression with the greater coefficient of $x$ is always greater; so $A$ is greater than $B$ for
  every real $x$.
- Part (a) asks the solver to decide whether each claim is true, justify each decision, give a value
  of $x$ for a false one and say what is wrong with the reasoning. Part (b) asks how $A$ and $B$
  compare across all real $x$, and how the solver knows.
- The rubric points name the fact to be shown and accept "any valid working" or "any valid general
  argument", with examples. The counterexample may be shown by the values of $A$ and $B$ or by the
  sign of their difference.
- The author reassessed difficulty from 3 to 2, kept `scaffolding: partial`, and added `numeric` to
  `representation`.

### ma-0006

- Hint 1 now reads: "Forty counters is a lot. Start with a pile of 4 or 5 instead, and look for
  different ways of splitting it that end with the same piles. Compare the products you get."
- Nothing else changed: the statement, difficulty 5 and both solution methods are as written.

### ma-0007 and ma-0009

- Declared difficulty changed from 5 to 4 by the orchestrator, as the review rules. This matches the
  first-round verifiers' ratings for ma-0009 (4 and 4) and lies between them for ma-0007 (4 and 3).
  No other line changed, and neither was reverified.

## Reverification

As the review asks for future blind solves, the blind stage was given the statement only: no skill
was named ([prompts/verifier-solve-v2.md](prompts/verifier-solve-v2.md)). The skill was revealed
with the whole file in the second stage
([prompts/verifier-review-v2.md](prompts/verifier-review-v2.md)), which also asks the verifier to
separate blocking issues from differences of judgement. Each changed problem had two verifiers, one
from each provider, neither on its author's model. The blind-solve files were hashed before and
after the second stage: none changed. Each verifier's files are in
[reverification/](reverification/).

| Candidate | Verifier | Code check | Agreement | Skills named when blind, chief first | Primary skill assessed | Difficulty: declared, blind, after review | Blocking issues | Verdict |
|-----------|----------|------------|-----------|--------------------------------------|------------------------|-------------------------------------------|-----------------|---------|
| ma-0003 | [a](reverification/ma-0003-a/) | ran | agree | `ma.alg.fractions`, `ma.alg.structure`, `ma.alg.simplify` | yes | 3, 3, 3 | 0 | PASS |
| ma-0003 | [b](reverification/ma-0003-b/) | ran | agree | `ma.alg.fractions`, `ma.alg.structure` | yes | 3, 3, 3 | 0 | PASS |
| ma-0005 | [a](reverification/ma-0005-a/) | ran | agree | `ma.alg.simplify`, `ma.num.signed` | partly | 2, 3, 3 | 0 | PASS |
| ma-0005 | [b](reverification/ma-0005-b/) | ran | agree | `ma.alg.simplify`, `ma.alg.structure` | yes | 2, 3, 3 | 0 | PASS |
| ma-0006 | [a](reverification/ma-0006-a/) | ran | agree | `ma.alg.structure`, `ma.alg.fractions`, `ma.num.fractions`, `ma.alg.model` | yes | 5, 5, 5 | 0 | PASS |
| ma-0006 | [b](reverification/ma-0006-b/) | ran | agree | `ma.alg.structure`, `ma.alg.fractions` | yes | 5, 5, 5 | 0 | PASS |

Six of six PASS, all answers agree, and no verifier marked any issue as blocking. Without being
told, every verifier named the candidate's declared primary skill as the one chiefly assessed.

## Open points for the curriculum manager

None blocks use of the problem in the verifiers' judgement. None has been acted on.

- **ma-0005, difficulty.** The author reassessed it to 2. Both verifiers, independently and before
  seeing the file, rated the revised problem 3, because part (b) leaves the method for a comparison
  over all real $x$ to the solver. One suggests adding `method_selection` to `reasoning`. The file
  still declares 2.
- **ma-0005, part (a) skills.** One verifier notes that part (a) lists only `ma.alg.simplify` while
  four of its five rubric points concern testing values and reasoning about negative numbers, and
  recommends adding `ma.num.signed` to that part.
- **ma-0005, the explanation of why the rule fails.** Both verifiers note that the solution puts the
  failure down to negative $x$ alone. The rule can also fail for positive $x$ when the constant terms
  differ, which the rubric accepts as a reason but the solution does not say.
- **ma-0005, smaller points.** A rubric example ("the comparison depends on the value of $x$") could
  be earned by a bare assertion; hint 1 partly signals the pattern of true and false claims; the
  statement does not say how many claims the student makes.
- **ma-0003.** One verifier notes that parts (a) and (b) can be found by substituting two values of
  $x$, which shows little work with algebraic fractions, so part (c) is the secure evidence for the
  skill.
- **ma-0007.** The justification rubric refinement the review mentions has not been made; it waits
  until the problem is to be used.

## Proposed sheet

[proposed-sheet.yml](../../sheets/sh-0001.yml) (since promoted to `sheets/sh-0001.yml`): `sh-0001`, Algebraic Foundations I, in slot order -
ma-0001, ma-0002, ma-0003, ma-0005, ma-0006, each at version 1.

- It is kept in this folder, not in `sheets/`, because a sheet may reference verified problems only
  ([docs/sheets.md](../../docs/sheets.md)) and `tools/check.py` fails otherwise. It moves to
  `sheets/sh-0001.yml` unchanged once the five problems are verified.
- Draft preview: `uv run python tools/render.py experiments/cm-001/proposed-sheet.yml --draft`
  renders `build/sh-0001.pdf`: four pages, every page marked "DRAFT - not for the learner". Pages:
  ma-0001 and ma-0002; ma-0003; ma-0005; ma-0006. All five statements typeset correctly.
- **Layout point:** the renderer gives every answer, including an `explain` part, the same ruled box
  of about two lines. The explanations for ma-0003 (c) and ma-0005 (a) and (b) will not fit in it
  and would go in the working space above. Whether explanation parts need a larger box is a
  renderer question outside this experiment.
- Difficulty profile as declared: 2, 2, 3, 2, 5. With ma-0005 at the verifiers' 3 it would be
  2, 2, 3, 3, 5.

## Per verifier

### ma-0003, verifier a

- **Verdict:** PASS. Parts (a) -36 and (b) 6 are symbolically equal to the author's values, and my blind explanation for (c) earns all three rubric points.
- **Blind answer:** (a) k = -36; (b) E = 6; (c) since 6 - 2*x = -2*(x - 3), with k = -36 E = (12*x - 36)/(2*(x - 3)) = 12*(x - 3)/(2*(x - 3)) = 6, where cancelling x - 3 is valid for every x except 3 because x - 3 is then non-zero
- **Code check (blind stage):** Sympy gives E = (12*x + k)/(2*(x - 3)) with derivative -(k + 36)/(2*(x - 3)**2), which is identically zero only for k = -36, and E then cancels to 6.
- **Ambiguity and domain:** none found
- **Primary skill assessed (judged after the skill was revealed):** yes. The problem needs a common denominator with a sign change, a valid cancellation and the restriction x != 3, which is what ma.alg.fractions describes. Parts (a) and (b) can be found by substituting two values, but (c) needs a general argument from the expression.
- **Difficulty:** blind 3, after review 3. Combining the fractions is routine once 6 - 2x = -2(x - 3) is seen, but the statement does not signal the method and the solver must decide what being constant requires of the combined fraction. It sits at the upper end of 3, as that condition may be unfamiliar to some learners.
- **Rubric judged markable:** True
- **Issues raised, none marked blocking:**
  - Parts (a) and (b) count towards ma.alg.fractions even when found by substituting two values of x, which shows little algebraic-fraction work; the marker should read the working, and (c) is the secure evidence for the skill.

### ma-0003, verifier b

- **Verdict:** PASS. Symbolic comparison confirms that the blind answers k = -36 and E = 6 equal the front matter values. The blind explanation earns all three points of the rubric for part (c).
- **Blind answer:** (a) k = -36. (b) E = 6. (c) For x != 3, the original terms combine to (12*x - 36)/(2*(x - 3)) = 6 because the factor x - 3 is nonzero.
- **Code check (blind stage):** SymPy found k = -36 by setting the derivative at x = 0 to zero, evaluated E there as 6, verified the resulting rational identity, and confirmed that the original denominators exclude only x = 3.
- **Ambiguity and domain:** none found
- **Primary skill assessed (judged after the skill was revealed):** yes. The worked solution combines algebraic fractions using a common denominator and cancels a common factor while carrying the original restriction x != 3. Part (c) requires a domain-wide justification even if the first two parts are solved by evaluating particular inputs.
- **Difficulty:** blind 3, after review 3. The solver must independently choose how to combine the algebraic fractions and use their structure to impose constancy. The arithmetic and algebra are elementary once that method is chosen.
- **Rubric judged markable:** True
- **Issues raised, none marked blocking:** none

### ma-0005, verifier a

- **Verdict:** PASS. The blind solve reaches the same results (A = 3x + 16, B = x + 16, A - B = 2x; coefficient claim true, rule and conclusion false; A <, =, > B for x <, =, > 0) and earns all nine rubric points.
- **Blind answer:** A = 3*x + 16, B = x + 16, A - B = 2*x. (a) Claim 'A has the greater coefficient of x' is true (3 > 1). Claim 'the expression with the greater coefficient of x is always greater' is false (x = -1 gives A = 13, B = 15). Claim 'A > B for every real x' is false (x = -1: 13 < 15; x = 0: A = B = 16). The coefficient gives the rate of change, not which value is larger; for negative x a larger coefficient gives a smaller term. (b) A < B for x < 0, A = B for x = 0, A > B for x > 0, because A - B = 2*x identically and has the sign of x.
- **Code check (blind stage):** Sympy confirmed A = 3x + 16, B = x + 16, A - B = 2x, solution sets A > B on (0, oo), A = B at {0}, A < B on (-oo, 0), and the sampled values including the counterexamples.
- **Ambiguity and domain:** Minor: the statement does not say how many claims the student makes; the natural split is three (coefficient comparison, general rule, conclusion), but a solver could merge or omit the first. The mathematical answer is unaffected.
- **Primary skill assessed (judged after the skill was revealed):** partly. Expanding and collecting with negative multipliers is required, but it is the routine part; most of the demand and most rubric points concern zero and negative values and the sign of 2x, which is closer to ma.num.signed.
- **Difficulty:** blind 3, after review 3. The simplification is routine, but the solver must choose without being told to examine the sign of A - B, cover negative, zero and positive x, and explain why the coefficient argument fails. No non-routine insight is needed.
- **Rubric judged markable:** True
- **Issues raised, none marked blocking:**
  - Part (a) lists only ma.alg.simplify, but rubric points 2-5 are about testing values and reasoning about negative numbers; a learner who simplifies correctly but accepts the rule would be recorded as failing at simplifying. Recommend adding ma.num.signed to part (a).
  - Declared difficulty 2; I judge 3, because part (b) needs an unsignalled choice of method (sign of A - B) and a general justification over all reals.
  - The solution explains why the general rule fails only through the sign of x and does not say that this relies on the constants being equal; the rule can also fail for positive x (3x against x + 16 at x = 1), and rubric point a5 accepts constant terms as a reason.
  - Rubric point a5's example 'the comparison depends on the value of x' could be earned by a bare 'it depends on x'; tighten it to require the sign of x or the constant terms.
  - Hint 1's 'a true claim can be followed by a false one' partly signals the pattern of verdicts.

### ma-0005, verifier b

- **Verdict:** PASS. The blind solve earns all five rubric points in part (a) and all four in part (b). It verifies the coefficient claim, refutes the rule and conclusion at x = -1, and proves the three cases from A - B = 2*x.
- **Blind answer:** (a) A = 3*x + 16 and B = x + 16. The coefficient claim is true because 3 > 1. Both the general rule and its conclusion about A and B are false. At x = -1, A = 13 < 15 = B. A coefficient gives the change per unit of x. The value also depends on the constant term and on x, and here the larger coefficient produces a more negative term when x < 0. (b) A < B for x < 0, A = B = 16 for x = 0, and A > B for x > 0, because A - B = 2*x has the same sign as x.
- **Code check (blind stage):** SymPy expanded the original expressions, checked their coefficients and the counterexample at x = -1, and independently solved the three comparisons over the reals.
- **Ambiguity and domain:** none found
- **Primary skill assessed (judged after the skill was revealed):** yes. Part (a) explicitly credits deriving the coefficients by expanding and collecting signed x terms. Simplifying the difference also gives a direct proof for part (b).
- **Difficulty:** blind 3, after review 3. The statement cues expansion and collection of like terms. A solver must independently choose how to use the simplified forms to justify the comparison over all real x, for example by comparing the sign of the difference after the equal constants cancel.
- **Rubric judged markable:** True
- **Issues raised, none marked blocking:**
  - The declared difficulty is 2. Part (b) supports level 3 because the statement leaves the method for proving the comparison over all real x to the solver.
  - The reasoning list omits method_selection, which part (b) requires for the general comparison.
  - The explanation of the general rule in part (a) leaves the equal-constant condition implicit when attributing the error to expecting positive x. Different constants can change the comparison even at positive x.

### ma-0006, verifier a

- **Verdict:** PASS. The blind answer 34 equals the front matter value "34" under sympy equality.
- **Blind answer:** 34
- **Code check (blind stage):** An exhaustive search of all 37338 reachable states from 40 counters found exactly one end state with product 5/8 (28 ones and 6 twos, 34 piles) and confirmed product = 40/(product of pile sizes) in every state.
- **Ambiguity and domain:** none found
- **Primary skill assessed (judged after the skill was revealed):** yes. The solver must find, unprompted, that 1/a + 1/b is (old size)/(product of new sizes) and that the product cancels, which is recognising and using structure without being told the transformation.
- **Difficulty:** blind 5, after review 5. The solver must see unprompted that each number is (parent size)/(product of child sizes), so the whole product collapses to 40/(product of final sizes) whatever choices were made. This is a non-routine structural insight, although the calculation after it is very short.
- **Rubric:** not applicable
- **Issues raised, none marked blocking:** none

### ma-0006, verifier b

- **Verdict:** PASS. The blind answer and the front matter answer both equal 34. SymPy simplified their difference to 0 under the exact answer rule.
- **Blind answer:** 34
- **Code check (blind stage):** An exhaustive search using exact fractions found 34 to be the only terminal pile count with a recorded product of 5/8.
- **Ambiguity and domain:** none found
- **Primary skill assessed (judged after the skill was revealed):** yes. The solver must recognise that each reciprocal sum is the parent size divided by the product of the child sizes. This reveals cancellation across all moves and reduces the problem to the final pile sizes.
- **Difficulty:** blind 5, after review 5. The main insight is to connect each reciprocal sum to the change in the product of the current pile sizes, revealing an invariant across all moves. The statement leaves this structural transformation to the solver.
- **Rubric:** not applicable
- **Issues raised, none marked blocking:** none
