# Hand solution

Let $P$ be the product of the numbers written so far, and let $Q$ be the product of the current pile sizes. Initially $P=1$, since no numbers have been written, and $Q=40$.

When Priya splits a pile of size $a+b$ into piles of sizes $a$ and $b$, she multiplies $P$ by

$$
\frac{1}{a}+\frac{1}{b}=\frac{a+b}{ab}.
$$

In $Q$, the factor $a+b$ is replaced by the two factors $a$ and $b$, so $Q$ is multiplied by $\frac{ab}{a+b}$. These two multipliers are reciprocals, so $PQ$ stays equal to 40 through every move.

At the end $P=\frac58$, so

$$
Q=40\div\frac58=64.
$$

If there are $t$ piles of size 2, then $Q=2^t$, since every other pile contributes a factor of 1. The powers of 2 are strictly increasing, and $64=2^6$, so there are exactly six piles of size 2. They use 12 counters, leaving 28 in singleton piles. The total is **34 piles**.

This outcome is attainable. Split off one counter at a time from the original pile until the remaining pile has size 12. Then split off two counters at a time until the remainder also has size 2. This gives 28 singleton piles and six pairs, and the invariant gives a recorded product of $40/64=5/8$.

## Statement assessment

The statement gives a clear rule for a move and a clear condition for the terminal piles. Pile sizes are positive integers because counters are indivisible and each split produces two piles. All denominators are therefore positive, and each algebraic step preserves equivalence. The construction reaches the required product and stops the first time every pile has size 1 or 2. The answer is an exact integer and lies between the minimum of 20 and the maximum of 40 terminal piles.

## Independent code check

The search computes exact products directly from the stated reciprocal sums. For each starting size it considers every unordered first split and combines every possible terminal result on the two sides. It also includes the option to stop when the starting pile has size 1 or 2. The order in which moves on the two sides are interleaved has no effect on the product or pile count, so the search covers every terminal result.

### Command

~~~bash
uv run --no-project python -c '
from fractions import Fraction
from functools import cache

@cache
def terminal_states(size):
    states = {(1, Fraction(1))} if size <= 2 else set()
    for left in range(1, size // 2 + 1):
        right = size - left
        factor = Fraction(1, left) + Fraction(1, right)
        for left_count, left_product in terminal_states(left):
            for right_count, right_product in terminal_states(right):
                states.add((
                    left_count + right_count,
                    factor * left_product * right_product,
                ))
    return frozenset(states)

states = terminal_states(40)
matches = sorted(count for count, product in states if product == Fraction(5, 8))
print("Distinct terminal states =", len(states))
print("Pile counts with product 5/8 =", matches)
'
~~~

### Output

~~~text
Distinct terminal states = 21
Pile counts with product 5/8 = [34]
~~~

## Alternative solution

First show by induction that fully splitting a pile of size $n$ into singleton piles always gives a recorded product of $n$. For $n=1$ the product is 1 because there are no moves. If the first split gives piles $a$ and $b$, the subsequent splits of those piles contribute products $a$ and $b$ by induction. The overall product is therefore $(1/a+1/b)ab=a+b=n$.

Now continue Priya's sequence by splitting each of her $t$ remaining pairs into singles. Each extra move writes $1+1=2$. The completed product must be 40, so $(5/8)2^t=40$. This again gives $t=6$ and $40-6=34$ piles at Priya's stopping point.
