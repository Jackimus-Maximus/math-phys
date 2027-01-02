# verify-ma-0002-a: blind solve

## Working

Simplify $2(3x - 2y - 1) - [3(2x - y - 2) - (2y - 5)]$.

First product:

$$2(3x - 2y - 1) = 6x - 4y - 2$$

Inside the square bracket, work from the inner brackets outwards:

$$3(2x - y - 2) - (2y - 5) = 6x - 3y - 6 - 2y + 5 = 6x - 5y - 1$$

Subtract the whole bracket, changing the sign of every term:

$$6x - 4y - 2 - (6x - 5y - 1) = 6x - 4y - 2 - 6x + 5y + 1$$

Collect like terms:

- x: $6x - 6x = 0$
- y: $-4y + 5y = y$
- constants: $-2 + 1 = -1$

**Answer: $y - 1$**

Spot check by hand at $x = 1, y = 2$: $2(3 - 4 - 1) - [3(2 - 2 - 2) - (4 - 5)] = -4 - [-6 + 1] = -4 + 5 = 1$,
and $y - 1 = 1$.

## Code check

Run with `uv run python -c "..."`:

```python
from sympy import *
x,y=symbols('x y')
e=2*(3*x-2*y-1)-(3*(2*x-y-2)-(2*y-5))
print(expand(e), simplify(e-(y-1)))
print(all(2*(3*a-2*b-1)-(3*(2*a-b-2)-(2*b-5))==b-1 for a in range(-20,21) for b in range(-20,21)))
```

Output:

```
y - 1 0
True
```

The difference from `y - 1` is identically zero, and the two agree at every integer point with
x and y from -20 to 20.

## Statement assessment

One reading: the square brackets are ordinary grouping. The expression is a polynomial, so there are
no excluded values. Nothing is missing. The x terms cancel, which a learner may find surprising, but
this is not an ambiguity.

## Other approaches

1. Remove all brackets in one pass, distributing the outer minus sign first:
   $6x - 4y - 2 - 6x + 3y + 6 + 2y - 5 = y - 1$.
2. Collect coefficients separately: x: $6 - 6 = 0$; y: $-4 + 3 + 2 = 1$; constant: $-2 + 6 - 5 = -1$.
