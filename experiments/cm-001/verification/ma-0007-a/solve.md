# verify-ma-0007-a - blind solve

## Answer

$\dfrac{65}{2} = 32.5$

## Working

Let the numbers be $x_1, \dots, x_{15}$, all positive, with $\sum x_i = 40$. Let
$T = \sum \dfrac{x_i^2}{x_i+1}$.

**What the reciprocal condition gives.** Replacing each number by its reciprocal gives the same list
in some order. So for any expression $f$, adding $f(1/x)$ over the list adds the same fifteen values
as adding $f(x)$ over the list:

$$\sum f\!\left(\tfrac1{x_i}\right) = \sum f(x_i).$$

In particular $\sum \dfrac1{x_i} = \sum x_i = 40$.

**Apply it to Priya's expression.** Replacing $x$ by $1/x$:

$$\frac{(1/x)^2}{(1/x)+1} = \frac{1}{x^2}\cdot\frac{x}{1+x} = \frac{1}{x(x+1)}.$$

So $T = \sum \dfrac{1}{x_i(x_i+1)}$ as well. Adding the two forms of $T$:

$$\frac{x^2}{x+1} + \frac{1}{x(x+1)} = \frac{x^3+1}{x(x+1)} = \frac{(x+1)(x^2-x+1)}{x(x+1)}
= x - 1 + \frac1x .$$

The cancellation is valid because $x+1>0$. Summing over all fifteen numbers:

$$2T = 40 - 15 + 40 = 65, \qquad T = \frac{65}{2}.$$

No number has to be matched with a *different* number, so the argument is unaffected by repeated
numbers or by numbers equal to 1 (which are their own reciprocals).

**Such a list exists.** Take thirteen 1s together with $t$ and $1/t$, where $t + 1/t = 27$, that is
$t = \frac{27+\sqrt{725}}{2}$. All are positive, the sum is $13 + 27 = 40$, and the list is unchanged
by taking reciprocals. The conditions are consistent.

## Code check

Script run with `uv run python` (a temporary file, since deleted). It proves the identities, then
builds exact lists from pairs $(t, 1/t)$ with $t + 1/t = s$, padded with 1s to fifteen numbers. For
each list it asserts that there are fifteen numbers, that they are positive, that they sum to 40 and
that the list is unchanged by reciprocals, and then adds up $x^2/(x+1)$ directly.

```python
import random
from sympy import *
x=symbols('x',positive=True)
f=lambda t:t**2/(t+1)
print("identity 1:",simplify(f(x)+f(1/x)-(x+1/x-1)))
print("identity 2:",simplify(f(x)-(x-1+1/(x+1))), simplify(1/(x+1)+1/(1/x+1)-1))
def big(s): return (s+sqrt(s*s-4))/2   # larger root of t+1/t=s
def run(sums):
    L=[Integer(1)]*(15-2*len(sums))
    for s in sums:
        t=big(s); L+=[t,radsimp(1/t)]
    assert len(L)==15 and simplify(sum(L)-40)==0
    assert all(N(v)>0 for v in L)
    a=sorted(N(v,30) for v in L); b=sorted(N(1/v,30) for v in L)
    assert all(abs(p-q)<1e-20 for p,q in zip(a,b))
    return simplify(sum(radsimp(f(v)) for v in L))
print("one pair + 13 ones:",run([Integer(27)]))
print("seven equal pairs + one 1:",run([Rational(39,7)]*7))
random.seed(1)
res=set()
for _ in range(30):
    k=random.randint(1,7); extra=Integer(40-15)  # sum of (s-2) over pairs
    w=[random.randint(1,9) for _ in range(k)]
    res.add(run([2+extra*Rational(i,sum(w)) for i in w]))
print("30 random exact lists:",res)
```

Output:

```
identity 1: 0
identity 2: 0 0
one pair + 13 ones: 65/2
seven equal pairs + one 1: 65/2
30 random exact lists: {65/2}
```

The identity proves the general result; the lists are direct confirmation, not an exhaustive search.

## Other approaches

1. **Divide first.** $\dfrac{x^2}{x+1} = x - 1 + \dfrac1{x+1}$, so $T = 40 - 15 + S$ with
   $S = \sum \dfrac1{x_i+1}$. Since $\dfrac1{x+1} + \dfrac1{1/x+1} = \dfrac{1}{x+1} + \dfrac{x}{x+1} = 1$,
   the reciprocal condition gives $2S = 15$, so $T = 25 + \frac{15}{2} = \frac{65}{2}$.
2. **Explicit pairing.** Each value $t \neq 1$ appears as often as $1/t$, so the numbers other than 1
   split into pairs $\{t, 1/t\}$. A pair contributes $t + \frac1t - 1$, which is its sum minus 1, and
   each 1 contributes $\frac12$, which is its value minus $\frac12$. So every number costs $\frac12$ on
   average and $T = 40 - \frac{15}{2}$. Here the leftover 1s must be dealt with separately.
3. **Special case (not a proof).** Assuming the answer does not depend on the list, thirteen 1s with
   $t + 1/t = 27$ give $\frac{13}{2} + 26 = \frac{65}{2}$. This gets the value without justifying it, so
   "explain your reasoning" is what separates it from a full solution.

## Assessment of the statement

- **One reading.** "Exactly the same numbers ..., each appearing the same number of times, although
  possibly in a different order" states equality as lists with repetition. "Not necessarily all
  different" allows repeats, and "for each number $x$ in the original list" with "fifteen results"
  makes clear that repeated numbers are counted each time.
- **Complete.** The count, the sum and the reciprocal condition are all needed and are sufficient.
- **Domain.** All numbers are positive, so $1/x$ exists and $x + 1 \neq 0$.
- **Consistent.** Qualifying lists exist, and they are not unique, but the requested sum is the same
  for all of them.
- **Method.** The reciprocal condition is given as a fact about the list; the statement does not say
  to apply it to Priya's expression, to add two forms of the sum, or to pair terms.

**Difficulty: 4.** The reciprocal symmetry is given, but the solver must decide to carry it over to an
unfamiliar expression and combine it with algebraic-fraction work. A case for 5 exists, since adding
the sum to its reciprocal form is a real insight; I judge 4 because the prominent reciprocal condition
points towards trying $1/x$, and the algebra after that is short.
