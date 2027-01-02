# CM-001 - candidate review

**As of:** 02/01/2027
**For:** the curriculum manager's first review. Authors are not named here; the mapping is in
[runs.yml](runs.yml) and is meant to be read afterwards.

Every candidate is `draft`, exactly as its author wrote it: no candidate has been revised. Each
passes `tools/check.py` and typesets. The full files, with hints and worked solutions, are in
[problems/maths/](../../problems/maths/). Verification results are in
[verification.md](verification.md).

The notes under each candidate are the orchestrator's, written before it read which model wrote
which candidate. They are observations for the review, not decisions.

## Summary

| Candidate | Slot | Declared difficulty | Verifiers' difficulty | Answer kind | Answers agree | Verdicts |
|-----------|------|---------------------|-----------------------|-------------|---------------|----------|
| [ma-0001](../../problems/maths/ma-0001.md) | Q1 | 2 | 2 | exact | Yes | PASS |
| [ma-0002](../../problems/maths/ma-0002.md) | Q2 | 2 | 2 | expression | Yes | PASS |
| [ma-0003](../../problems/maths/ma-0003.md) | Q3 | 3 | 3 | exact, two parts | Yes | PASS |
| [ma-0004](../../problems/maths/ma-0004.md) | Q3 | 3 | 3 | set | Yes | PASS, with two concerns |
| [ma-0005](../../problems/maths/ma-0005.md) | Q4 | 3 | 2 | explain, two parts | Yes | FAIL_REVIEW |
| [ma-0006](../../problems/maths/ma-0006.md) | Q5 | 5 | 5, 5 | exact | Yes, both | PASS, PASS |
| [ma-0007](../../problems/maths/ma-0007.md) | Q5 | 5 | 4, 3 | exact | Yes, both | PASS, FAIL_REVIEW |
| [ma-0008](../../problems/maths/ma-0008.md) | Q5 | 5 | 5, 5 | exact | Yes, both | PASS, PASS |
| [ma-0009](../../problems/maths/ma-0009.md) | Q5 | 5 | 4, 4 | exact | Yes, both | PASS, FAIL_REVIEW |

"Verifiers' difficulty" is each verifier's rating after it had seen the whole file. Every
FAIL_REVIEW is about declared difficulty, classification or rubric wording; none is about the
mathematics.

## Q1 - signed arithmetic

### ma-0001 - "A signed calculation"

> Without using a calculator, find the exact value of
> $$-3^2 \times \left(-\frac{1}{6}\right) - \left(-\frac{1}{2}\right)^3 \div \left(\frac{1}{4} - \frac{5}{8}\right)$$
> Give your answer as a fraction in simplest form.

- **Answer:** $\frac{7}{6}$.
- **What it tests:** the difference between $-3^2$ and $(-\frac{1}{2})^3$, a negative divisor that has
  to be computed first, and division by a fraction. Four distinct sign decisions in one line.
- **Reasoning demand:** routine. The load is in the signs, not in the size of the numbers.
- **Hints and solution:** the hints point at the two terms and at what each power applies to, without
  giving values. The solution settles sign before size in each term, which is the idea worth
  teaching.
- **Note:** a wrong reading of $-3^2$ as $9$ gives $-\frac{11}{6}$, so that common error is visible
  in the answer.

## Q2 - expression manipulation

### ma-0002 - "Two variables"

> Simplify the expression.
> $$2(3x - 2y - 1) - [3(2x - y - 2) - (2y - 5)]$$

- **Answer:** $y - 1$.
- **What it tests:** distribution, and subtraction of a bracket nested inside a subtracted bracket.
  The $x$ terms cancel completely, which gives a solver a reason to doubt a correct answer and
  recheck.
- **Reasoning demand:** routine; the form of the expression signals the method.
- **Hints and solution:** a three-step ladder from the inner bracket outwards. The solution states
  the central idea (subtracting a bracket changes every sign in it) once and uses it twice.
- **Note:** the verifier observed that it does not exercise the common-factor part of the skill's
  description. That seems acceptable for a difficulty 2 slot asking for distribution, subtraction
  and collection.

## Q3 - algebraic fractions (two candidates)

### ma-0003 - "Two fractions"

> In the expression below, $k$ is a fixed number and $x$ may be any number except $3$.
> $$E = \frac{5x}{x-3} - \frac{2x+k}{6-2x}$$
> For one particular choice of $k$, the value of $E$ is the same for every permitted value of $x$.
> (a) Find this value of $k$.
> (b) For this $k$, find the value of $E$, and show that $E$ has this value for every permitted $x$.

- **Answer:** (a) $k = -36$; (b) $E = 6$.
- **What it tests:** seeing that $6 - 2x = -2(x - 3)$, putting the two fractions over one
  denominator with the signs right, and cancelling a whole factor with the restriction $x \neq 3$
  stated. All three parts of the skill's description are used.
- **Reasoning demand:** the method for finding $k$ is not signalled. Part (b) asks for a short
  justification, and the statement says so.
- **Hints and solution:** four hints, ending at "the numerator must be the same multiple of $x - 3$
  for every $x$". The solution names the key idea first. Two alternative solutions: testing two
  values of $x$ (with the point that this shows only what $k$ must be), and splitting the fraction.
- **Notes:** stays inside linear algebra throughout. The `check` uses a derivative to find $k$; that
  is the checker's route only and the file says so. Part (b)'s "show that" is not captured by the
  `exact` answer kind, so the justification would be marked by eye.

### ma-0004 - "Equal values"

> Find all real numbers $x$ for which both sides of the following equation are defined and equal.
> $$\frac{2x+1}{x-3}-\frac{35}{(x-3)(x+2)}=\frac{4}{x+2}$$

- **Answer:** $x = -\frac{7}{2}$ only.
- **What it tests:** common denominators, cancelling $x - 3$ validly, and keeping the restrictions
  $x \neq 3$, $x \neq -2$. The numbers are built so that the false root $x = 3$ appears if
  denominators are cleared carelessly.
- **Reasoning demand:** the intended route rewrites $2x + 1$ as $2(x - 3) + 7$ so that no quadratic
  appears. That step has to be spotted.
- **Hints and solution:** three hints, all towards the intended route. The solution is correct and
  notes that each step is reversible on the domain.
- **Concern (orchestrator and verifier, independently):** the route most solvers would take, clearing
  denominators, gives $2x^2 + x - 21 = 0$, that is $(x - 3)(2x + 7) = 0$. That needs a non-monic
  quadratic factorised, which the directive's assumed knowledge excludes and no skill in the graph
  covers. A solver on that route gets no help from the hints, and the solution does not mention the
  false root $x = 3$, which is the likeliest error. The candidate's own alternative solution also
  passes through a quadratic, though one that factorises by a common factor.
- **Second point:** this is an equation to solve, so part of what it measures is equation solving
  with an extraneous root, not only manipulation of fractions.

## Q4 - algebraic justification

### ma-0005 - "Comparing two expressions"

> Let $A = 5(x + 2) - 2(x - 3)$ and $B = 3(x + 4) - 2(x - 2)$, where $x$ can be any number.
> A student claims that $A$ is always greater than $B$, and gives this argument.
> 1. $A = 5x + 10 - 2x + 6 = 3x + 16$.
> 2. $B = 3x + 12 - 2x + 4 = x + 16$.
> 3. So $A - B = (3x + 16) - (x + 16) = 2x$.
> 4. This means that $A = B + 2x$: adding $2x$ to $B$ gives $A$.
> 5. Adding $2x$ to a number makes it larger, so $A$ is greater than $B$ for every number $x$.
>
> Exactly one of the five lines contains a mistake.
> (a) Check each line, showing your working for the algebra. Which line contains the mistake?
> Explain what is wrong with it, and support your explanation with a value of $x$.
> (b) Write a correct statement of how $A$ and $B$ compare that covers every number $x$, and explain
> why it is true.

- **Answer:** line 5; $2x$ is not positive for every $x$. $A > B$ for $x > 0$, $A = B$ at $x = 0$,
  $A < B$ for $x < 0$.
- **What it tests:** the invalid step is a reason, not a calculation: the algebra is all correct, so
  a solver who only hunts for a sign slip finds nothing. That is a good fit for "plausible but
  invalid".
- **Rubric:** four points for each part, each observable in a written answer.
- **Disagreement preserved (verifier, FAIL_REVIEW):**
  - Declared difficulty 3; the verifier rates it 2, because the numbered argument lays out the
    method and the remaining sign analysis is routine.
  - `scaffolding: partial` understates the support given; `representation` omits `numeric` although
    a numerical counterexample is required.
  - Part (a)'s rubric has no point for justifying line 4, though the statement asks for every line
    to be checked; and it requires the values of both $A$ and $B$ at the counterexample, which a
    complete answer using $A - B = 2x$ would not need.
  - "Any number" leaves the real numbers implicit.
- **Orchestrator's note:** the error lies in reasoning about signs more than in simplifying, so the
  primary skill `ma.alg.simplify` is assessed mainly through the line-by-line check in part (a).
  Whether that is the intended reading of the slot is a question for the review.

## Q5 - structural reasoning (four candidates)

### ma-0006 - "Splitting piles"

> Priya starts with a single pile of 40 counters. In each move, Priya chooses one pile, splits it
> into two smaller piles, and writes down the number
> $$\frac{1}{a} + \frac{1}{b}$$
> where $a$ and $b$ are the numbers of counters in the two new piles.
> After a number of moves, every pile contains either 1 or 2 counters, and Priya stops. The product
> of all the numbers written down is $\frac{5}{8}$.
> How many piles are there at the end?

- **Answer:** 34.
- **Structure to recognise:** $\frac{1}{a} + \frac{1}{b} = \frac{a + b}{ab}$ is "old pile over the
  product of the new piles", so the product of everything written down collapses to 40 over the
  product of the final pile sizes, whatever the order of splitting.
- **Reasoning demand:** the statement gives no sign of the method, and the order of moves is
  unknown, which itself suggests looking for something that does not depend on it. Arithmetic is
  light: $64 = 2^6$, then a count.
- **Hints and solution:** four hints from "try a pile of 4 or 5" to "decide which sizes are left
  after the cancelling". The solution explains why the cancellation happens, and the alternative
  recasts it as a quantity that never changes. The check section shows the ending can be reached.
- **Verifiers:** both PASS and both rate it 5 after review (one rated it 4 when blind). One minor
  point: hint 1 invites comparing products from different splittings, but those differ when the
  final piles differ, so the hint could mislead unless it says to split down to the same piles.
- **Secondary skill:** `ma.alg.fractions`.

### ma-0007 - "Fifteen numbers"

> A list contains fifteen positive numbers, not necessarily all different. Their sum is $40$.
> If every number in the list is replaced by its reciprocal, the new list contains exactly the same
> numbers as the original list, each appearing the same number of times, although possibly in a
> different order.
> For each number $x$ in the original list, Priya calculates
> $$\frac{x^2}{x+1}.$$
> What is the sum of Priya's fifteen results? Give an exact answer and explain your reasoning.

- **Answer:** $\frac{65}{2}$.
- **Structure to recognise:** $\frac{x^2}{x+1} = x - \frac{x}{x+1}$, and under $x \to \frac{1}{x}$
  the fraction $\frac{x}{x+1}$ becomes $\frac{1}{x+1}$; the two add to 1, so the fifteen fractions
  sum to $\frac{15}{2}$ whatever the numbers are.
- **Reasoning demand:** the numbers cannot be found, so the solver must work with the two facts
  given. Two separate ideas are needed (split the fraction; use the symmetry).
- **Hints and solution:** four hints; the solution opens by saying the list cannot be determined and
  why that matters. An alternative pairs each number with its reciprocal.
- **Disagreement preserved:** declared 5. One verifier rates it 4 and passes it; the other rates it
  3 and fails the review on that ground, arguing that the prominent reciprocal condition points to
  the technique. The second also notes the sample list in the check section should say $t > 1$ to
  fix one of two reciprocal values.
- **Other points:** the statement asks the solver to explain, but the answer kind checks only the
  value and `reasoning` does not list `justification`. The condition on the list is long to state.
- **Secondary skill:** `ma.alg.fractions`.

### ma-0008 - "Card circle"

> Ten cards numbered $1$ to $10$ are arranged in a circle so that odd and even numbers alternate.
> A pair of cards scores the product of its two numbers if the cards are neighbours or if exactly
> two cards lie between them along one of the arcs of the circle. What is the greatest possible
> total score?

- **Answer:** 640.
- **Structure to recognise:** every scoring pair is one odd and one even card, and each odd card
  scores with every even card except the one opposite. So the total is
  $(1+3+5+7+9)(2+4+6+8+10) = 750$ less the five opposite products, and the question becomes making
  those five as small as possible.
- **Reasoning demand:** two ideas: the complement count with the factorised total, then a pairing
  argument. Nothing in the statement signals either.
- **Hints and solution:** three hints. The solution is correct and compact; it proves the pairing by
  a swap, $(ac + bd) - (ad + bc) = (b - a)(d - c)$, and gives a second proof by squares.
- **Verifiers:** both PASS, both rate it 5, no issues raised. One noted when blind that the
  minimum-pairing step is a second idea outside the skill's description.
- **Orchestrator's notes:** the shortest statement of the four and the least support: three terse
  hints, and a solution that states the key idea without first saying why one would look for it.
  The scoring rule ("exactly two cards lie between them along one of the arcs") needs a careful
  read, though both verifiers found one reading. Of the four it leans most on competition
  experience.

### ma-0009 - "A row of cards"

> Twenty cards numbered $1$ to $20$ are arranged in a row. To score the row, multiply the numbers on
> each pair of neighbouring cards and add the $19$ products.
> The middle ten cards are then put in reverse order, leaving the other cards in place.
> Over all possible starting rows, what is the greatest possible increase in the score?

- **Answer:** 324.
- **Structure to recognise:** reversing a block keeps every product inside it, so only the two
  products at its ends change, and the change factorises:
  $ac + bd - ab - cd = (a - d)(c - b)$. Then the largest product of two differences on four distinct
  cards is $18 \times 18$, not $19 \times 17$.
- **Reasoning demand:** an invariance, a factorisation by grouping, then a small optimisation with a
  trap (the largest single difference is not the best choice).
- **Hints and solution:** four hints; hint 2 names the four positions and introduces letters, which
  is most of the set-up. The solution is correct and shows the bound is reached.
- **Disagreement preserved:** declared 5; both verifiers rate it 4, one passing it and one failing
  the review on that ground.
- **Other point:** the `check` only compares the two final products, so it would not catch an error
  in the reduction. Both verifiers checked the result by their own calculation.

## Across the Q5 candidates

- All four are correct, have one reading, and hide their method in statement and title.
- Declared difficulty is 5 for all four. After review the verifiers put two at 5 (ma-0006, ma-0008)
  and two at 3 to 4 (ma-0007, ma-0009).
- Two are set in a card arrangement and two use the same name and the number 40. No candidate was
  seen by any other author; the overlap is recorded as an observation about the authors, to be read
  with [runs.yml](runs.yml).
- Support for the solver varies: ma-0006 and ma-0007 have the fullest hint ladders and the most
  explanatory solutions; ma-0008 has the least.
