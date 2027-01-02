# CM-001 - verification

**As of:** 02/01/2027. Method: [brief.md](brief.md), "Verification". Verifiers are labelled `a` and
`b`; their models are in [runs.yml](runs.yml).

Each verifier solved from the statement alone, wrote its answer and working to files, and only then
was shown the candidate. The harness hashed the blind-solve files before and after the second stage:
none changed. Each verifier's own files are in [verification/](verification/): `solve.md` and
`solve.json` from the blind stage, `review.md` and `review.json` from the comparison.

Nothing here has been resolved or acted on. No candidate was revised and none is marked verified.

## Outcome

| Candidate | Verifier | Blind answer | Author's answer | Code check | Agreement | Skill assessed | Difficulty: declared, blind, after review | Verdict |
|-----------|----------|--------------|-----------------|------------|-----------|----------------|-------------------------------------------|---------|
| ma-0001 | [a](verification/ma-0001-a/) | `7/6` | `7/6` | ran | agree | yes | 2, 2, 2 | PASS |
| ma-0002 | [a](verification/ma-0002-a/) | `y - 1` | `y - 1` | ran | agree | yes | 2, 2, 2 | PASS |
| ma-0003 | [a](verification/ma-0003-a/) | `(-36, 6)` | `(a) -36; (b) 6` | ran | agree | yes | 3, 3, 3 | PASS |
| ma-0004 | [a](verification/ma-0004-a/) | `x = -7/2` | `['-7/2']` | ran | agree | yes | 3, 3, 3 | PASS |
| ma-0005 | [a](verification/ma-0005-a/) | `(a) Line 5 is the only incorrect line. Adding 2*x makes a number large...` | `(a) rubric; (b) rubric` | ran | agree | yes | 3, 2, 2 | FAIL_REVIEW |
| ma-0006 | [a](verification/ma-0006-a/) | `34` | `34` | ran | agree | yes | 5, 4, 5 | PASS |
| ma-0006 | [b](verification/ma-0006-b/) | `34` | `34` | ran | agree | yes | 5, 5, 5 | PASS |
| ma-0007 | [a](verification/ma-0007-a/) | `65/2` | `65/2` | ran | agree | yes | 5, 4, 4 | PASS |
| ma-0007 | [b](verification/ma-0007-b/) | `65/2` | `65/2` | ran | agree | yes | 5, 3, 3 | FAIL_REVIEW |
| ma-0008 | [a](verification/ma-0008-a/) | `640` | `640` | ran | agree | yes | 5, 5, 5 | PASS |
| ma-0008 | [b](verification/ma-0008-b/) | `640` | `640` | ran | agree | yes | 5, 5, 5 | PASS |
| ma-0009 | [a](verification/ma-0009-a/) | `324` | `324` | ran | agree | yes | 5, 4, 4 | PASS |
| ma-0009 | [b](verification/ma-0009-b/) | `324` | `324` | ran | agree | yes | 5, 4, 4 | FAIL_REVIEW |

Verdicts: 3 FAIL_REVIEW, 10 PASS. Every blind answer agrees with its author's.

## Disagreements preserved for review

None concerns an answer. All concern how a candidate is classified or worded:

- **ma-0005:** FAIL_REVIEW. Difficulty 2 against a declared 3; `scaffolding` and `representation`
  labels; two points about the part (a) rubric; the domain left as "any number".
- **ma-0007:** the two verifiers differ. One passes it at difficulty 4; the other fails the review at
  difficulty 3, against a declared 5.
- **ma-0009:** the two verifiers agree on difficulty 4 against a declared 5; one passes it and one
  fails the review on that ground.
- **ma-0004:** PASS, with the concern that the usual route needs a quadratic factorised, which the
  sheet's assumed knowledge excludes.
- **ma-0006:** PASS from both, with one hint that could mislead.

## Limits of this verification

- One verifier each for Q1 to Q4, as the directive asks; a second opinion exists only for Q5.
- `explain` answers (ma-0005) have no code check. The verifier compared its blind explanation with
  the rubric and checked the algebra the argument rests on.
- Verifiers judged difficulty against the scale in `docs/problem-format.md`, not against any
  learner. No candidate has been attempted by a learner.
- A verifier sees the primary skill before solving, which may hint at the kind of method intended.

## Per verifier

### ma-0001, verifier a

- **Verdict:** PASS. Both the recorded blind answer and the front matter answer evaluate to 7/6, and their symbolic difference is zero.
- **Code check (blind stage):** SymPy evaluated the original expression with exact arithmetic and returned 7/6.
- **Author's check, as run by the verifier:** 7/6
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Standard order of operations, including grouping and the precedence of an exponent over a leading minus; Sign rules for products and quotients and the effect of an odd exponent on a negative base; Fraction multiplication, division by reciprocals, subtraction using common denominators, and reduction to lowest terms
- **Primary skill assessed:** yes. The calculation directly tests powers, order of operations, and arithmetic with negative integers and fractions. The requested response is the value alone.
- **Difficulty:** blind 2, after review 2. The solver applies standard precedence and fraction arithmetic in several elementary steps. Each next operation follows from the grouping of the expression.
- **Other approaches found:** Combine the outer terms over the grouped divisor, then clear the inner denominators with a common scale factor.
- **Issues raised on review:** none

### ma-0002, verifier a

- **Verdict:** PASS. The blind answer and the front matter answer are both y - 1, and sympy simplifies their difference to 0.
- **Code check (blind stage):** Sympy expanded the original expression to y - 1 with a difference of exactly 0, and direct evaluation agreed at all integer points with x and y from -20 to 20.
- **Author's check, as run by the verifier:** Ran in sympy: the check expands to y - 1, and check - value simplifies to 0.
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Arithmetic with negative integers; The distributive law; Subtracting a bracket changes the sign of every term in it; Nested brackets and order of operations, with square brackets as grouping; Collecting like terms in two variables and constants
- **Primary skill assessed:** yes. The whole task is expanding brackets and collecting like terms, and correct signs through the nested subtraction decide the answer. It does not exercise the common-factor part of the skill's description.
- **Difficulty:** blind 2, after review 2. A routine expand-and-collect task with several elementary steps, including a nested bracket and two subtracted brackets. The technique is clear from the form of the expression, so no method selection or insight is needed.
- **Other approaches found:** Remove all brackets in one pass by distributing the outer minus sign first, then collect like terms; Collect the coefficients of x, y and the constant separately
- **Issues raised on review:** none

### ma-0003, verifier a

- **Verdict:** PASS. The blind answers are symbolically equal to the front matter values in both parts. The differences simplify to zero for k = -36 in part (a) and E = 6 in part (b).
- **Code check (blind stage):** SymPy found the unique k = -36 by differentiating, verified that E is identically 6 on the original domain, and confirmed that x = 3 is the only excluded value.
- **Author's check, as run by the verifier:** Part (a) returned -36 and part (b) returned 6. Both results are symbolically equal to the corresponding front matter values.
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Arithmetic with signed fractions, including subtracting a fraction with a negative denominator; Factoring a constant from a linear expression and collecting like terms; Solving a linear equation in one unknown; Understanding that a constant expression takes the same value at any two permitted inputs
- **Primary skill assessed:** yes. The proof uses a common denominator to combine algebraic fractions and cancels a common factor only where it is nonzero. This is the manipulation and preservation of restrictions described by ma.alg.fractions.
- **Difficulty:** blind 3, after review 3. The algebra is elementary once the solver chooses how to use constancy. The solver must independently identify a way to find k and justify equality throughout the permitted domain.
- **Other approaches found:** Clear the denominators against an unknown constant and compare coefficients.; Equate the values at x = 0 and x = 6 to determine k, then substitute and simplify to prove the identity on the permitted domain.
- **Issues raised on review:** none

### ma-0004, verifier a

- **Verdict:** PASS. The blind answer x = -7/2 and the front matter set ["-7/2"] each have one element, and sympy confirms they are equal.
- **Code check (blind stage):** sympy's solveset over the reals gives {-7/2}; substitution gives -8/3 on both sides, and x = 3 and x = -2 leave the equation undefined.
- **Author's check, as run by the verifier:** Gives [-7/2], equal to the front matter value; check_answer in tools/check.py reports no failures for it and refuses a wrong value used as a control.
- **Ambiguity and domain:** x = 3 and x = -2 are excluded; clearing denominators gives (x - 3)(2x + 7) = 0, so x = 3 is an extraneous root that must be rejected. The statement handles this correctly by requiring both sides to be defined, so it is not ambiguous.
- **Prerequisite knowledge:** Fraction arithmetic with common denominators; Expanding brackets and collecting like terms with signs; A fraction is undefined when its denominator is zero; Solving a linear equation; Factorising or solving a non-monic quadratic (2x^2 + x - 21 or 2x^2 + 5x - 33) on the usual routes; no skill in skills/graph.yml covers this; The zero-product property, if denominators are cleared
- **Primary skill assessed:** yes. The solution rests on a common denominator and on keeping the restriction x != 3 through clearing or cancelling, which is what the skill describes. The usual routes also need a quadratic factorised, which lies outside that description.
- **Difficulty:** blind 3, after review 3. No method is named, and the solver must choose how to combine or clear the fractions and then reject a root that the algebra produces. The technique itself is standard and the domain wording prompts the check, so it does not reach level 4.
- **Other approaches found:** Combine the left side over (x - 3)(x + 2), factorise the numerator as (x - 3)(2x + 11), cancel to (2x + 11)/(x + 2) for x != 3, then solve 2x + 11 = 4; Write 35/((x - 3)(x + 2)) as 7/(x - 3) - 7/(x + 2), so the left side becomes 2 + 7/(x + 2) and the equation reduces to 2 = -3/(x + 2), with no quadratic
- **Issues raised on review:** 
  - Non-blocking: the solution does not mention that clearing denominators directly gives (x - 3)(2x + 7) = 0 and so the false root x = 3, which is the likeliest learner error.
  - Non-blocking: the hints support only the splitting method, so a learner who clears denominators and reaches 2x^2 + x - 21 = 0 gets no help, and skills/graph.yml has no quadratic skill.

### ma-0005, verifier a

- **Verdict:** FAIL_REVIEW. Both parts are explanations, and the full blind solve earns all eight listed rubric points. It confirms lines 1–4, disproves line 5 with x = -1 and derives all three comparison cases from the sign of 2*x.
- **Code check (blind stage):** SymPy confirmed the simplifications, solved all three comparisons over the reals and checked the values at x = -1, 0 and 1 from the original expressions.
- **Author's check, as run by the verifier:** Neither explain part has an executable check field. I ran the author's prose checks in SymPy using the existing environment's Python, and all assertions passed: A = 3*x + 16, B = x + 16, A - B = 2*x and A - (B + 2*x) = 0. At x = 1, 0 and -1, the (A, B) pairs were (19, 17), (16, 16) and (13, 15), respectively.
- **Ambiguity and domain:** The phrase 'any number' leaves the real-number domain implicit. The usual comparisons are undefined for non-real complex inputs.
- **Prerequisite knowledge:** Signed arithmetic and the signs of positive, zero and negative numbers; The distributive law, collecting like terms and subtracting a bracketed expression; Substituting a value into an algebraic expression and adding the same quantity to both sides of an equation; Comparing two real numbers using the sign of their difference and using one counterexample to disprove a universal claim
- **Primary skill assessed:** yes. Part (a) explicitly requires working that verifies expansion, collection of like terms and subtraction with signs. The displayed algebra guides those checks, while the comparison also requires reasoning about the sign of the simplified difference.
- **Difficulty:** blind 2, after review 2. The displayed method leads through several elementary algebra checks. The solver must also supply a counterexample and justify the three routine sign cases.
- **Other approaches found:** Subtract the original expressions directly and combine the two terms with multiplier -2 before expanding the remaining brackets. This gives 2*x without separately simplifying A and B for the comparison.
- **Issues raised on review:** 
  - The phrase 'any number' leaves the real domain implicit even though the comparison uses the usual real-number order.
  - Difficulty 3 overstates the method selection required because the statement supplies the algebraic method and the remaining sign analysis is routine.
  - The scaffolding label 'partial' understates the support for the primary skill because the full simplification and subtraction steps are displayed.
  - The representation list omits 'numeric' even though part (a) requires a numerical counterexample.
  - The part (a) rubric has no explicit criterion for justifying line 4, even though the prompt asks for every line to be checked.
  - The part (a) rubric requires both numerical values of A and B even when a student uses the verified identity to give a complete counterexample without calculating either value.

### ma-0006, verifier a

- **Verdict:** PASS. The blind answer 34 is symbolically equal to the front matter value, and the blind working follows the same telescoping argument.
- **Code check (blind stage):** An exhaustive memoised search of all split histories from 40 counters found that the only end state with product 5/8 is 28 piles of 1 and 6 piles of 2, i.e. 34 piles.
- **Author's check, as run by the verifier:** 40 - log(40 / Rational(5, 8), 2) evaluates to 34, equal to the front matter value; check_answer gave no errors or warnings.
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Adding unit fractions with a common denominator: 1/a + 1/b = (a+b)/(ab); Multiplying fractions and cancelling common factors; Recognising 64 as 2^6; Setting up a simple count of counters and piles (40 - 2*6 = 28 ones)
- **Primary skill assessed:** yes. The solver must spot, without being told, that 1/a + 1/b = n/(ab) with n the pile being split, so the product over all moves telescopes to 40 divided by the product of the final pile sizes. This is recognising and using structure as the skill describes.
- **Difficulty:** blind 4, after review 5. The method is not signalled and needs a fraction rewrite combined with a telescoping or invariant argument and a counting step in an unfamiliar context. It is borderline 5, but small-case experiments make the pattern discoverable.
- **Other approaches found:** Invariant: (product of written numbers) x (product of current pile sizes) is always 40; Strong induction: fully processing a pile of n gives product n / (product of its final pile sizes); Experiment with small piles to conjecture path independence, then apply it (needs proof to be complete); Choose a convenient splitting order and compute the telescoping product (assumes path independence)
- **Issues raised on review:** 
  - Minor, not blocking: hint 1 says to split a small pile in different ways and compare the products, but the products differ when the final piles differ (pile of 4 gives 4, 2 or 1). It should say to split down to all ones, or to compare splits that end with the same piles.

### ma-0006, verifier b

- **Verdict:** PASS. The blind answer and the author's exact answer are both 34. SymPy simplifies their difference to zero.
- **Code check (blind stage):** An exhaustive search of legal splits using exact rational arithmetic found that the only terminal configuration with product 5/8 has 28 singleton piles and 6 two-counter piles, for a total of 34.
- **Author's check, as run by the verifier:** 34
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Add and multiply fractions and cancel common nonzero factors.; Evaluate small powers of 2 and recognise that they strictly increase.; Use conservation of the total number of counters to count the singletons.
- **Primary skill assessed:** yes. The solver must recognise the unprompted rewrite of each reciprocal sum as a ratio of successive pile-size products and use telescoping to simplify the full product.
- **Difficulty:** blind 5, after review 5. The main demand is the non-routine insight that each local split factor can be written as the ratio of two whole-configuration products. Once that structure is recognised, the calculation is elementary.
- **Other approaches found:** Induct on the splits of a single pile, combining the products for its two child piles to get the starting size divided by the product of its final descendant sizes.
- **Issues raised on review:** none

### ma-0007, verifier a

- **Verdict:** PASS. Both answers are 65/2, confirmed equal in sympy. The routes differ only in whether x is separated out before or after the reciprocal property is used.
- **Code check (blind stage):** Sympy proved x^2/(x+1) + (1/x)^2/((1/x)+1) = x + 1/x - 1, and direct summation over 32 exact fifteen-number lists meeting every condition gave 65/2 each time.
- **Author's check, as run by the verifier:** 40 - 15/2 evaluated in sympy gives 65/2, equal to the front matter value. tools/check.py was not run on the candidate because its file is not in this checkout.
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Reciprocals, and that 1 is its own reciprocal; Adding and simplifying algebraic fractions, including a fraction within a fraction; Either factorising x^3 + 1 (or an equivalent division), or rewriting x^2/(x+1) as x - 1 + 1/(x+1); A sum does not depend on the order of its terms
- **Primary skill assessed:** yes. The solution depends on seeing, without being told, that the reciprocal symmetry of the list can be applied to the sum of x^2/(x+1) so that paired terms simplify. Algebraic fractions are needed too, but only to carry out that idea.
- **Difficulty:** blind 4, after review 4. The solver must transfer a given symmetry of the list to an unfamiliar expression and integrate it with algebraic fractions. It is close to 5, but the prominent reciprocal condition points towards trying 1/x and the remaining algebra is short.
- **Other approaches found:** Write x^2/(x+1) = x - 1 + 1/(x+1), then use 1/(x+1) + 1/(1/x+1) = 1 to show the sum of 1/(x+1) is 15/2, giving 40 - 15 + 15/2; Split the list into explicit pairs {t, 1/t} plus leftover 1s: each pair contributes its sum minus 1 and each 1 contributes 1/2, giving 40 - 15/2; Special case only, not a proof: thirteen 1s with t + 1/t = 27 gives 13/2 + 26 = 65/2
- **Issues raised on review:** 
  - Non-blocking: difficulty is declared 5 but I judge it 4, because the prominent reciprocal condition invites trying 1/x and the steps after that are short. 5 is defensible, so this is a one-level difference of judgement.
  - Non-blocking: the statement asks for an explanation but reasoning omits justification. One convenient list gives 65/2 without a general argument, and the exact answer kind checks only the value.

### ma-0007, verifier b

- **Verdict:** FAIL_REVIEW. The blind answer and the exact front matter answer are both 65/2. SymPy simplified their difference to 0.
- **Code check (blind stage):** SymPy constructed three different admissible lists and evaluated the original expression exactly to 65/2 in each case.
- **Author's check, as run by the verifier:** 65/2
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Reciprocals and the self-reciprocal value 1; Rewriting and simplifying algebraic fractions; Adding terms and recognizing that rearranging a list preserves its sum; Exact fraction arithmetic
- **Primary skill assessed:** yes. The solver must connect the reciprocal symmetry to the algebraic expression and find a transformation that uses it. The statement leaves that transformation to the solver.
- **Difficulty:** blind 3, after review 3. The solver independently selects a familiar symmetry technique. Once selected, it leads to elementary fraction manipulation and arithmetic.
- **Other approaches found:** Pair each occurrence of x other than 1 with an occurrence of 1/x, simplify the pair's contribution to x + 1/x - 1, and count each 1 separately at 1/2.
- **Issues raised on review:** 
  - The declared difficulty is 5, but choosing a familiar reciprocal symmetry technique followed by elementary algebra fits level 3.
  - The sample check calls t the positive number satisfying t + 1/t = 27, although there are two positive reciprocal solutions. Specifying t > 1 makes the choice unique.

### ma-0008, verifier a

- **Verdict:** PASS. The blind answer 640 equals the front matter value 640 (symbolic difference 0). Both workings subtract the minimum sum of opposite products, 110, from 750.
- **Code check (blind stage):** An exhaustive search of all 2880 alternating arrangements with card 1 fixed, scored directly from the statement's rule, gives a maximum of 640, attained exactly when every opposite pair adds to 11.
- **Author's check, as run by the verifier:** Evaluated with sympy, the check gives 640, equal to the value.
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Odd and even numbers, and positions round a circle; Expanding a product of two sums: the sum of all products xy equals (sum of x)(sum of y); Finding the pairing that minimises a sum of products, by an exchange argument or by using squares
- **Primary skill assessed:** yes. The decisive step is to recognise, unprompted, that the 20 scoring products are all the odd-even products except the opposite ones, so the total is (1+3+5+7+9)(2+4+6+8+10) minus five products. The minimum-pairing argument that follows is a second idea not named in the skill's description.
- **Difficulty:** blind 5, after review 5. The solver must find a non-routine restructuring (count the missing opposite pairs and factorise the full sum) with no signal from the statement, then justify a minimum pairing. The arithmetic is light.
- **Other approaches found:** Minimise the opposite products by an exchange argument: swapping to put larger odd cards opposite smaller even cards reduces the sum by (b - a)(d - c).; Minimise the opposite products through squares: the sum of (x + y)^2 is 385 + 2*(sum of xy), and is least when every opposite pair adds to 11.; Group by odd card: each odd card x contributes x*(30 - y), where y is the even card opposite.
- **Issues raised on review:** none

### ma-0008, verifier b

- **Verdict:** PASS. The recorded blind answer and the front matter value are both 640, and their symbolic difference simplifies to zero. Independent exhaustive scoring also gave a maximum of 640.
- **Code check (blind stage):** Direct scoring of all 2880 alternating orders with card 1 fixed gave a maximum of 640 in 24 orders.
- **Author's check, as run by the verifier:** 640
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Odd and even numbers and how parity alternates around a circle; Counting steps and intervening positions in a circular order; Integer arithmetic and the distributive law, including factoring a difference of products; The product of two positive differences is positive
- **Primary skill assessed:** yes. The solver must recognise that the scoring pairs form all odd-even pairs except the five opposite pairs. Factoring the full sum and the change under a swap uses the unprompted symmetry and algebraic structure described in ma.alg.structure.
- **Difficulty:** blind 5, after review 5. The key insight is to turn a maximum over 20 interacting products into a minimum over five omitted products. The solver must then prove which pairing is optimal and show that an alternating circle realises it.
- **Other approaches found:** Bound the sum of opposite products by expanding the sum of squared deviations of the five opposite pair sums from 11.
- **Issues raised on review:** none

### ma-0009, verifier a

- **Verdict:** PASS. My blind answer 324 and the front matter value 324 are symbolically equal. Both solutions reduce the increase to the same product of two differences over the four cards at the block's ends.
- **Code check (blind stage):** Sympy proved that the increase equals (a5 - a16)*(a15 - a6) for a general row of 20, and an exhaustive search over all ordered choices of those four cards gave a maximum of 324, confirmed by scoring an explicit full row.
- **Author's check, as run by the verifier:** Ran in sympy: gives 324, equal to the declared value.
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Representing unknown card values with letters; Expanding and collecting like terms, with signs handled correctly; Factorising by grouping: pr + qs - pq - rs = (p - s)(r - q); Multiplication is commutative, so reversing a block keeps its internal products; For a fixed sum, a product of two positive numbers is greatest when they are equal (or comparing the two candidate pairings directly)
- **Primary skill assessed:** yes. The solver must see, without being told, that only the two end pairs change and that the change factorises as (p - s)(r - q). Both are uses of symmetry and hidden factorisation, as the skill describes.
- **Difficulty:** blind 4, after review 4. The algebra is short, but the solver must introduce the variables, spot the invariance inside the reversed block, factorise by grouping and then optimise over distinct integers, in an unfamiliar setting with no method signalled. It could be argued up to 5 for the structural insight.
- **Other approaches found:** After factorising, argue that the cards used must be 20, 19, 2 and 1, then compare the two pairings 19*17 = 323 and 18*18 = 324 instead of using a sum bound; Work with pr + qs - pq - rs unfactorised and try extreme values; this can reach 324 but does not justify the maximum
- **Issues raised on review:** 
  - Minor, not blocking: the front matter check only compares the two final candidate products, so it takes the factorisation and the choice of cards 20, 19, 2, 1 for granted. An error in the reduction would not be caught by it; my stage 1 calculation covers that gap for this version.
  - Minor, not blocking: difficulty is declared 5 and I place it at 4. The declared level does rest on reasoning rather than workload, and 5 is defensible on the scale's wording.

### ma-0009, verifier b

- **Verdict:** FAIL_REVIEW. The blind answer and the front matter exact value are both 324. SymPy simplified their difference to zero.
- **Code check (blind stage):** Computing all 19 adjacent products before and after reversal for each of the 116,280 ordered assignments of the four boundary cards gave a maximum increase of 324.
- **Author's check, as run by the verifier:** 324
- **Ambiguity and domain:** none found
- **Prerequisite knowledge:** Integer arithmetic and ordering, including signed differences; Commutativity of multiplication; Collecting terms and factoring out common factors using the distributive law; Nonnegativity of squares and basic inequalities
- **Primary skill assessed:** yes. The solver must recognize that reversing the block preserves its internal adjacent products and then factor the signed score change into two differences. The statement leaves both structural steps for the solver to discover.
- **Difficulty:** blind 4, after review 4. The solver transfers symmetry and factorization to a card reversal and then has to prove a sharp bound on the product of two differences that use distinct cards. Finding an arrangement that attains the bound completes the optimization.
- **Other approaches found:** Split the upper-bound argument according to whether either absolute difference is 19, which would use both endpoint cards and limit the other difference to 17.
- **Issues raised on review:** 
  - The declared difficulty is 5. Level 4 better fits the transfer of familiar symmetry and common-factor reasoning to a card reversal, followed by an elementary sharp bound and a construction that attains it.
