# Blind solve

## (a) The student’s claims

Expand the brackets and collect like terms.

$$
\begin{aligned}
A &= 5x+10-2x+6=3x+16,\\
B &= 3x+12-2x+4=x+16.
\end{aligned}
$$

The first claim is true because the coefficient of $x$ in $A$ is $3$ and the coefficient in $B$ is $1$.

The general rule about the greater coefficient is false, and so is the claim that $A>B$ for every real $x$. The same example refutes both. At $x=-1$, $A=13$ and $B=15$, so $A<B$. The coefficient tells us how much the expression increases when $x$ increases by $1$. The value at a given $x$ also depends on the constant term and on $x$ itself. Here the constant terms are equal, and at a negative $x$ the term $3x$ is more negative than $x$.

## (b) The comparison for every real $x$

Subtract to see which expression is larger.

$$
A-B=(3x+16)-(x+16)=2x.
$$

Since $2$ is positive, $2x$ has the same sign as $x$, including being zero at $x=0$. Therefore

- $A<B$ when $x<0$.
- $A=B=16$ when $x=0$.
- $A>B$ when $x>0$.

Every real number satisfies exactly one of these three cases.

## Alternative solution

Plot both simplified expressions as straight lines through $(0,16)$. The line for $A$ has gradient $3$ and the line for $B$ has gradient $1$. Starting from their common point, for any positive horizontal distance $d$ to the right, $A$ rises by $3d$ and $B$ rises by $d$, so $A$ is higher. For the same distance to the left, $A$ falls by $3d$ and $B$ falls by $d$, so $A$ is lower. The common point gives equality at $x=0$.

## Code check

SymPy starts with the original bracketed expressions and solves each comparison over the real numbers.

```sh
PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python -c '
import sympy as sp

x = sp.Symbol("x", real=True)
A = 5*(x + 2) - 2*(x - 3)
B = 3*(x + 4) - 2*(x - 2)
print("Expanded:", sp.expand(A), sp.expand(B))
print("Coefficients of x:", sp.Poly(A, x).nth(1), sp.Poly(B, x).nth(1))
print("Original values at x = -1:", A.subs(x, -1), B.subs(x, -1))
print("A < B:", sp.solve_univariate_inequality(A < B, x, relational=False))
print("A = B:", sp.solveset(A - B, x, domain=sp.S.Reals))
print("Original values at x = 0:", A.subs(x, 0), B.subs(x, 0))
print("A > B:", sp.solve_univariate_inequality(A > B, x, relational=False))
'
```

```text
Expanded: 3*x + 16 x + 16
Coefficients of x: 3 1
Original values at x = -1: 13 15
A < B: Interval.open(-oo, 0)
A = B: {0}
Original values at x = 0: 16 16
A > B: Interval.open(0, oo)
```


## Statement review

The statement has one reading. Both expressions are evaluated at the same real $x$, and the quoted rule is a claim to test. All necessary information is given. The expressions are defined for every real $x$, and the working uses identities and sign comparisons that introduce no restrictions or extraneous cases. Substitution into the original expressions at $x=0$ gives $A=5(2)-2(-3)=16$ and $B=3(4)-2(-2)=16$.

The statement cues simplification. Solving the full comparison requires choosing a way to use the simplified forms, such as using the sign of the difference after the equal constants cancel.
