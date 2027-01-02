# verify-ma-0004-a: blind solve

## Hand working

**Restrictions.** The denominators are $x-3$, $(x-3)(x+2)$ and $x+2$, so both sides are defined
exactly when $x \ne 3$ and $x \ne -2$.

**Clear denominators.** For such $x$, $(x-3)(x+2) \ne 0$, so multiplying both sides by it gives an
equivalent equation:

$$(2x+1)(x+2) - 35 = 4(x-3)$$
$$2x^2 + 5x + 2 - 35 = 4x - 12$$
$$2x^2 + x - 21 = 0$$
$$(x-3)(2x+7) = 0$$

So $x = 3$ or $x = -\tfrac72$. The value $x = 3$ is excluded (it makes two denominators zero), so it
is extraneous. That leaves $x = -\tfrac72$, which is allowed.

**Check in the original equation**, with $x-3 = -\tfrac{13}{2}$, $x+2 = -\tfrac32$, $2x+1 = -6$:

- Left: $\dfrac{-6}{-13/2} - \dfrac{35}{39/4} = \dfrac{12}{13} - \dfrac{140}{39} = \dfrac{36-140}{39} = -\dfrac{104}{39} = -\dfrac83$
- Right: $\dfrac{4}{-3/2} = -\dfrac83$

**Answer:** $x = -\tfrac72$ only.

## Code

```python
from sympy import *
x=symbols('x')
l=(2*x+1)/(x-3)-35/((x-3)*(x+2)); r=4/(x+2)
print('solveset', solveset(Eq(l,r),x,S.Reals))
print('numerator', factor(together(l-r)), '| uncancelled', factor(expand((2*x+1)*(x+2)-35-4*(x-3))))
for v in (3,-2,Rational(-7,2)):
    print(v,'denoms',v-3,v+2,'lhs',l.subs(x,v),'rhs',r.subs(x,v))
print('lhs-rhs simplified', cancel(l-r), 'limit at 3', limit(l-r,x,3))
```

Output:

```
solveset {-7/2}
numerator (2*x + 7)/(x + 2) | uncancelled (x - 3)*(2*x + 7)
3 denoms 0 5 lhs nan rhs 4/5
-2 denoms -5 0 lhs zoo rhs zoo
-7/2 denoms -13/2 -3/2 lhs -8/3 rhs -8/3
lhs-rhs simplified (2*x + 7)/(x + 2) limit at 3 13/5
```

`nan` and `zoo` are sympy's undefined and complex infinity: the excluded values fail as expected.

Identities used in the alternative approaches:

```python
L=(2*x+1)/(x-3)-35/((x-3)*(x+2))
print('split', simplify(35/((x-3)*(x+2))-(7/(x-3)-7/(x+2))))
print('lhs', factor(L), simplify(L-(2+7/(x+2))))
```

Output:

```
split 0
lhs (2*x + 11)/(x + 2) 0
```

## Other approaches

1. **Combine the left side and cancel.** The left side is
   $\dfrac{2x^2+5x-33}{(x-3)(x+2)} = \dfrac{(x-3)(2x+11)}{(x-3)(x+2)} = \dfrac{2x+11}{x+2}$ for
   $x \ne 3$. Then $2x + 11 = 4$, so $x = -\tfrac72$. The false root never appears, but the
   restriction $x \ne 3$ must still be carried through the cancellation.
2. **Split the product fraction.** Since $(x+2)-(x-3) = 5$,
   $\dfrac{35}{(x-3)(x+2)} = \dfrac{7}{x-3} - \dfrac{7}{x+2}$. The left side becomes
   $\dfrac{2x-6}{x-3} + \dfrac{7}{x+2} = 2 + \dfrac{7}{x+2}$, so $2 = -\dfrac{3}{x+2}$ and
   $x = -\tfrac72$. This needs no quadratic.

## Statement assessment

- One reading. It asks for real $x$ where both sides are defined and equal, so the domain is settled
  by the statement and no information is missing.
- $x = 3$ is an extraneous root of the cleared equation. The phrase "both sides ... are defined"
  prompts the solver to consider restrictions without naming any value.
- The two routes most students would take need a non-monic quadratic factorised
  ($2x^2+x-21$ or $2x^2+5x-33$). No skill in `skills/graph.yml` covers factorising or solving
  quadratics (`ma.alg.simplify` covers common factors only), so this is assumed knowledge outside
  the graph. Approach 2 avoids it but is less obvious.
