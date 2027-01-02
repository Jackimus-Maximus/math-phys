# Blind solution

## Hand working

For every permitted $x$, the denominator $6-2x$ is $-2(x-3)$. The minus sign in front of the second fraction therefore becomes a plus sign when we use the common denominator $2(x-3)$.
$$
E=\frac{10x}{2(x-3)}+\frac{2x+k}{2(x-3)}
 =\frac{12x+k}{2(x-3)}
 =6+\frac{k+36}{2(x-3)}.
$$
The last step uses $12x+k=12(x-3)+(k+36)$.

**(a)** If $E$ is constant, it must have the same value at $x=2$ and $x=4$. The expression above gives
$$
6-\frac{k+36}{2}=6+\frac{k+36}{2}.
$$
Thus $k+36=0$, so the only possible choice is $\boxed{k=-36}$.

**(b)** With $k=-36$, the numerator of the combined fraction is $12x-36=12(x-3)$. Since $x-3\ne0$ for every permitted $x$, cancellation gives
$$
E=\frac{12(x-3)}{2(x-3)}=\boxed{6}
\qquad\text{for every } x\ne3.
$$

## Other approaches

- **Compare coefficients.** Suppose the constant is $C$. Multiplying the original equation $E=C$ by $2(x-3)$ gives $12x+k=2Cx-6C$ for all $x\ne3$. Two linear expressions that agree at every permitted value have equal coefficients. Thus $12=2C$ and $k=-6C$, giving $C=6$ and $k=-36$. With these values the identity holds, and division by $2(x-3)$ gives the result throughout the original domain.
- **Evaluate first in the original expression.** At $x=0$ the expression is $-k/6$, and at $x=6$ it is $12+k/6$. Constancy makes these equal, giving $k=-36$ and the common value $6$. To verify this globally, substitute in the original expression. The second fraction becomes $-(x-18)/(x-3)$, so subtracting it from $5x/(x-3)$ gives $(6x-18)/(x-3)=6$ for $x\ne3$.

## Independent code check

A constant must have derivative zero at every permitted real $x$. SymPy differentiates the original expression and solves for the parameter that makes the derivative numerator zero. It then substitutes the resulting parameter into the original expression, evaluates at $x=0$, and checks the difference from that value symbolically. The original denominators are checked separately for zeros.

```sh
uv run --no-sync --offline python -c '
from sympy import S, cancel, fraction, solve, solveset, symbols

x, k = symbols("x k", real=True)
denominator1, denominator2 = x - 3, 6 - 2*x
expression = 5*x/denominator1 - (2*x + k)/denominator2

derivative_numerator, _ = fraction(cancel(expression.diff(x)))
choices = solve(derivative_numerator, k)
assert len(choices) == 1
specialized = expression.subs(k, choices[0])
constant = specialized.subs(x, 0)
residual = cancel(specialized - constant)
excluded = solveset(denominator1 * denominator2, x, domain=S.Reals)
assert residual == 0 and excluded == {3}
print(f"k = {choices[0]}, E = {constant}")
print(f"E minus the constant simplifies to {residual}")
print(f"Excluded values in the original expression: {excluded}")
'
```

Output

```text
k = -36, E = 6
E minus the constant simplifies to 0
Excluded values in the original expression: {3}
```

## Statement review

The statement has one reading and supplies all the information needed. Both denominators vanish exactly at $x=3$, which is explicitly excluded. Cancellation is valid everywhere in the stated domain, and the simplified value does not make the original expression defined at $x=3$. No step introduces an extraneous choice of $k$.

The common denominator, cancellation and preservation of the restriction directly assess `ma.alg.fractions`. Level 3 fits because the solver must choose how to turn constancy into an equation for $k$ and an identity in $x$. The two parts specify the outcomes and leave the method open.
