# Blind solve

## Hand solution

Write the original list as $x_1,\ldots,x_{15}$. For each positive $x$,
$$
\frac{x^2}{x+1}=x-\frac{x}{x+1}.
$$
So it suffices to find the total of the fractions being subtracted. Let
$T=\sum_{i=1}^{15}x_i/(x_i+1)$. The list of reciprocals has the same
entries with the same multiplicities. Applying the same function to
that list therefore gives the same total. In particular,
$$
T=\sum_{i=1}^{15}\frac{1/x_i}{1/x_i+1}
 =\sum_{i=1}^{15}\frac{1}{x_i+1}.
$$
Adding these two expressions for $T$ gives
$$
2T=\sum_{i=1}^{15}\left(\frac{x_i}{x_i+1}+\frac{1}{x_i+1}\right)=15.
$$
Thus Priya's fifteen results sum to
$$
\sum_{i=1}^{15}\frac{x_i^2}{x_i+1}=40-\frac{15}{2}=\boxed{\frac{65}{2}}.
$$

## Alternative solution

For each entry $x\ne1$, match it with one occurrence of $1/x$. Equal
multiplicities make this possible even when entries repeat. Leave the
ones as singletons. The contribution from a reciprocal pair is
$$
\frac{x^2}{x+1}+\frac{(1/x)^2}{1/x+1}
=\frac{x^3+1}{x(x+1)}
=x+\frac1x-1,
$$
using $x^3+1=(x+1)(x^2-x+1)$. Each pair thus contributes its original
sum minus $1$, and each singleton $1$ contributes $1/2$, its original
value minus $1/2$. Every entry accounts for a deduction of $1/2$,
giving the same total $40-15/2=65/2$.

## Independent code check

I constructed three lists from different combinations of ones and pairs
$(2,1/2)$. In each case I filled the last two slots with the roots of
$t^2-st+1$, where $s$ is the amount needed to bring the sum to $40$.
The roots have sum $s$ and product $1$. The code checks the complete
lists against the original conditions and evaluates Priya's expression
directly on every entry using exact arithmetic.

```sh
UV_OFFLINE=1 uv run --no-sync python -B -c 'from collections import Counter

from sympy import Integer, Rational, simplify, solve, symbols

t = symbols("t")
for copies in (0, 1, 6):
    ones = 13 - 2 * copies
    fixed = [Integer(1)] * ones + [Integer(2), Rational(1, 2)] * copies
    remaining = 40 - sum(fixed)
    values = fixed + solve(t**2 - remaining*t + 1, t)

    assert len(values) == 15
    assert all(x.is_positive for x in values)
    assert simplify(sum(values)) == 40
    assert Counter(values) == Counter(simplify(1/x) for x in values)

    total = simplify(sum(x**2/(x + 1) for x in values))
    print(f"Entries equal to 1 = {ones}, copies of (2, 1/2) = {copies}, total = {total}")
    assert total == Rational(65, 2)'
```

Output

```text
Entries equal to 1 = 13, copies of (2, 1/2) = 0, total = 65/2
Entries equal to 1 = 11, copies of (2, 1/2) = 1, total = 65/2
Entries equal to 1 = 1, copies of (2, 1/2) = 6, total = 65/2
```

## Statement assessment

The statement has one reading and gives enough information to determine
the total. It specifies equality of the two lists up to rearrangement,
including repetition. Positivity ensures that the reciprocal and each
denominator used in the working are defined. The value $1$ is allowed
and is its own reciprocal. An odd list must contain at least one $1$
because all other entries pair off. The calculation uses no step that
introduces extraneous solutions. The lists in the code check establish
that the conditions are consistent. As a magnitude check, each result
lies strictly between $0$ and its original entry, so the answer must
lie between $0$ and $40$. The answer is exact and has no units.

The task assesses algebraic structure. The solver needs to find a way
to use the given reciprocal symmetry in the expression, either by
rewriting the fraction and comparing totals or by combining reciprocal
pairs. The statement gives the reciprocal property as data. It leaves
the algebraic transformation and the use of that property to the
solver.

I propose level 3. The solver independently selects a standard
symmetry technique, and the remaining fraction manipulation and
arithmetic are elementary.
