# Blind solve: reverify-ma-0003-a-r1

## Working

The second denominator is a multiple of the first: 6 - 2x = -2(x - 3). Both denominators are zero
only at x = 3, which is the excluded value.

    E = 5x/(x - 3) - (2x + k)/(-2(x - 3))
      = 5x/(x - 3) + (2x + k)/(2(x - 3))
      = (10x + 2x + k)/(2(x - 3))
      = (12x + k)/(2(x - 3))

**(a)** Suppose E = c for every x other than 3. Then 12x + k = 2c(x - 3) = 2cx - 6c for all those x.
Matching the x terms gives 2c = 12, so c = 6; matching the constants gives k = -6c = -36.

**k = -36**

**(b)** E = (12x - 36)/(2(x - 3)) = 12(x - 3)/(2(x - 3)) = 6.

**E = 6**

**(c)** With k = -36, for any x other than 3,

    E = 5x/(x - 3) - (2x - 36)/(6 - 2x)
      = 5x/(x - 3) + (2x - 36)/(2(x - 3))      since 6 - 2x = -2(x - 3)
      = 5x/(x - 3) + (x - 18)/(x - 3)
      = (6x - 18)/(x - 3)
      = 6(x - 3)/(x - 3)
      = 6.

The numerator is always exactly 6 times the denominator. The last step divides top and bottom by
x - 3, which is allowed because x is not 3, so x - 3 is not zero. No other property of x was used, so
E = 6 for every permitted x. (At x = 3 the original expression is undefined, so nothing is claimed
there.)

Hand check at x = 0: 0 - (-36)/6 = 6. At x = 4: 20 - (8 - 36)/(-2) = 20 - 14 = 6.

## Code check

Run with `uv run python -c "..."`:

```python
from sympy import *
x,k=symbols('x k')
E=5*x/(x-3)-(2*x+k)/(6-2*x)
print('E combined:',factor(together(E)))
print('dE/dx:',factor(diff(E,x)))
print('k from dE/dx=0:',solve(numer(together(diff(E,x))),k))
print('k from E(0)=E(1):',solve(E.subs(x,0)-E.subs(x,1),k))
print('E at k=-36:',cancel(E.subs(k,-36)))
print('samples:',[E.subs({k:-36,x:v}) for v in (-7,0,1,Rational(5,2),4,100)])
print('k=36 contrast:',[E.subs({k:36,x:v}) for v in (0,1,4)])
```

Output:

```
E combined: (k + 12*x)/(2*(x - 3))
dE/dx: -(k + 36)/(2*(x - 3)**2)
k from dE/dx=0: [-36]
k from E(0)=E(1): [-36]
E at k=-36: 6
samples: [6, 6, 6, 6, 6, 6]
k=36 contrast: [-6, -12, 42]
```

The derivative is identically zero only for k = -36, so that k is unique, and E is then 6.

## Other approaches

1. **Substitute two values of x.** E(0) = -k/6 and E(1) = -5/2 - (2 + k)/4. Setting them equal gives
   -2k = -30 - 6 - 3k, so k = -36 and E = 6. This relies on the statement's promise that such a k
   exists; it shows k must be -36 but does not prove E is constant, so (c) still needs the algebra.
2. **Split off the constant.** (12x + k)/(2(x - 3)) = 6 + (k + 36)/(2(x - 3)). This varies with x
   unless k + 36 = 0, so k = -36 and E = 6.
3. **Cancellation requirement.** For E to be constant the factor x - 3 must cancel, so 12x + k must
   be zero at x = 3: k = -36.

## Statement assessment

One reading, with all information given. The only excluded value is x = 3, and it is stated. The value
of k exists and is unique, as the statement claims.

Difficulty: 3. Combining the fractions is routine, but the solver must decide unprompted what "the
same for every x" requires of the combined fraction. It is at the upper end of 3, since turning
constancy into a condition on k may be unfamiliar to some learners.
