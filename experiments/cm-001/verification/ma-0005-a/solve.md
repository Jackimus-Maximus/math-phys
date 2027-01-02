# Blind solve

## (a) Check each line

1. Distributing both multipliers and collecting like terms gives

   $$A=5x+10+(-2)x+(-2)(-3)=(5-2)x+(10+6)=3x+16.$$

   Line 1 is correct.

2. Applying the same steps to $B$ gives

   $$B=3x+12+(-2)x+(-2)(-2)=(3-2)x+(12+4)=x+16.$$

   Line 2 is correct.

3. Subtracting both terms in $B$ gives

   $$A-B=3x+16-x-16=(3-1)x+(16-16)=2x.$$

   Line 3 is correct.

4. Add $B$ to both sides of $A-B=2x$ to get $A=B+2x$. Line 4 is correct.

5. **Line 5 contains the mistake.** Adding $2x$ increases a number only if $2x>0$. For example, take $x=-1$. From the original expressions,

   $$A=5(1)-2(-4)=13,\qquad B=3(3)-2(-3)=15.$$

   Here $2x=-2$, so adding $2x$ to $B$ makes it smaller and $A<B$.

## (b) Compare $A$ and $B$ for every $x$

Since $A-B=2x$ and $2$ is positive, $A-B$ has the same sign as $x$.

- If $x<0$, then $A-B<0$, so $A<B$.
- If $x=0$, then $A-B=0$, so $A=B$.
- If $x>0$, then $A-B>0$, so $A>B$.

These cases cover every real $x$.

## Alternative approach

For the comparison, start by subtracting the original expressions and group the two terms with multiplier $-2$. Their inner difference is $(x-3)-(x-2)=-1$, so

$$\begin{aligned}
A-B &= 5(x+2)-3(x+4)-2\bigl[(x-3)-(x-2)\bigr] \\
    &= 5x+10-3x-12+2 \\
    &= 2x.
\end{aligned}$$

The same sign cases follow. Part (a) still calls for checking the individual lines.

## Independent code check

SymPy takes the two original expressions and solves the three comparisons across the real numbers. The substitutions check one point in each case.

```sh
uv run --no-sync python -c '
from sympy import S, expand, solve_univariate_inequality, solveset, symbols

x = symbols("x", real=True)
A = 5*(x + 2) - 2*(x - 3)
B = 3*(x + 4) - 2*(x - 2)

print("Simplified A, B, A - B:", expand(A), expand(B), expand(A - B))
print("A > B:", solve_univariate_inequality(A > B, x, relational=False))
print("A = B:", solveset(A - B, x, domain=S.Reals))
print("A < B:", solve_univariate_inequality(A < B, x, relational=False))
for value in (-1, 0, 1):
    print(f"x = {value}: A = {A.subs(x, value)}, B = {B.subs(x, value)}")
'
```

Output

```text
Simplified A, B, A - B: 3*x + 16 x + 16 2*x
A > B: Interval.open(0, oo)
A = B: {0}
A < B: Interval.open(-oo, 0)
x = -1: A = 13, B = 15
x = 0: A = 16, B = 16
x = 1: A = 19, B = 17
```

## Statement assessment

The comparisons give the problem one natural classroom reading, with $x$ real. The phrase “any number” leaves that domain implicit. If read as including non-real complex numbers, the usual order comparisons are undefined. The expressions are defined for every real $x$, and the working introduces no exclusions or extraneous solutions. All information needed for the real-number reading is given, and exactly one line is incorrect.

The problem assesses `ma.alg.simplify` directly through the requested checks of distribution, collection of like terms and subtraction with signs. The statement provides the simplification steps, so the student verifies them and independently interprets the sign of the result. Level 2 fits the routine sequence of algebra checks, the counterexample and the three sign cases. Both parts call for explanations, with a line number and a counterexample value embedded in part (a).
