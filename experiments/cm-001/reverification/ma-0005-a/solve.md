# reverify-ma-0005-a-r1: blind solve of ma-0005

## Working

Simplify (the minus sign multiplies both terms in the second bracket):

- A = 5(x + 2) - 2(x - 3) = 5x + 10 - 2x + 6 = 3x + 16
- B = 3(x + 4) - 2(x - 2) = 3x + 12 - 2x + 4 = x + 16

### (a) The student's claims

**Claim 1: after simplifying, A has the greater coefficient of x.** True. The coefficient is 3 in A
and 1 in B, and 3 > 1.

**Claim 2: the expression with the greater coefficient of x is always greater.** False. At x = -1,
A = 13 and B = 15, so A has the greater coefficient but is smaller. The coefficient of x says how
fast an expression changes as x increases, not how large it is at a given x. Multiplying a negative
x by a larger positive number gives a smaller (more negative) result: 3x < x when x < 0. The
constant terms also affect which expression is greater (they happen to be equal here).

**Claim 3: A > B for every real x.** False. At x = -1, 13 < 15. At x = 0, A = B = 16, so A is not
greater there either. It rests on claim 2, which is false.

### (b) Comparison for all real x

A - B = (3x + 16) - (x + 16) = 2x.

The sign of A - B is the sign of 2x, which is the sign of x:

- x < 0: 2x < 0, so A < B
- x = 0: 2x = 0, so A = B (both 16)
- x > 0: 2x > 0, so A > B

This is always correct because A - B = 2x is an identity (true for every real x), 2 is positive, and
every real number is exactly one of negative, zero or positive. So the three cases cover everything
with no overlap. Testing individual values would not prove it.

## Code check

Command:

```bash
uv run python -c "
from sympy import symbols, expand, S, solveset, Eq, Interval, oo, Rational
x=symbols('x', real=True)
A=5*(x+2)-2*(x-3); B=3*(x+4)-2*(x-2)
a,b,d=expand(A),expand(B),expand(A-B)
print('A =',a,'| B =',b,'| A-B =',d)
print('coeffs', a.coeff(x), b.coeff(x))
print('A>B:', solveset(A-B>0,x,S.Reals))
print('A=B:', solveset(Eq(A,B),x,S.Reals))
print('A<B:', solveset(A-B<0,x,S.Reals))
for v in [-10,-1,Rational(-1,1000),0,Rational(1,1000),1]:
    print(v, A.subs(x,v), B.subs(x,v))
"
```

Output:

```
A = 3*x + 16 | B = x + 16 | A-B = 2*x
coeffs 3 1
A>B: Interval.open(0, oo)
A=B: {0}
A<B: Interval.open(-oo, 0)
-10 -14 6
-1 13 15
-1/1000 15997/1000 15999/1000
0 16 16
1/1000 16003/1000 16001/1000
1 19 17
```

## Other approaches

- Graphs: y = 3x + 16 and y = x + 16 are straight lines with the same y-intercept (0, 16). The
  steeper line is below the other to the left of the y-axis and above it to the right.
- Common part: A = (x + 16) + 2x = B + 2x, so A is B plus 2x, and the sign of 2x decides.
- Inequalities: solve 3x + 16 > x + 16 (gives x > 0), and likewise for = and <, using only
  reversible steps.

## Statement assessment

- No domain issues: both expressions are defined for all real x, and nothing is divided, squared or
  rooted.
- No missing information.
- One reading for the mathematics. A small point: the statement does not say how many claims the
  student makes. The natural split is three (coefficient comparison, general rule, conclusion). A
  solver might merge the first two or treat "once both are simplified" as not being a claim. This
  does not change the mathematical answer, but a marking rubric should not depend on a particular
  numbering.
- Claim 2 is worded generally ("the expression with the greater coefficient"). A counterexample from
  this A and B disproves it.
- Method: the student's words mention simplifying, and (a) asks for a value of x as a
  counterexample. The decisive step in (b), examining the sign of A - B, is not given.
