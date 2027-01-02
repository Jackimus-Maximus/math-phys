# verify-ma-0006-a: blind solve of ma-0006

## Solution

Splitting a pile of n counters into piles of a and b (so n = a + b) writes

    1/a + 1/b = (a + b)/(ab) = n/(ab).

So each move contributes the size of the pile destroyed, divided by the sizes of the two piles
created.

Multiply over all the moves. Every pile that ever exists, other than the starting pile and the final
piles, is created once (its size goes into a denominator) and split once (its size goes into a
numerator), so it cancels. Only the starting pile (numerator, 40) and the final piles
(denominator) remain:

    product = 40 / (product of the final pile sizes).

Equivalently, (product written so far) x (product of current pile sizes) is invariant: a move
multiplies it by (n/(ab)) x (ab/n) = 1. It starts at 40.

Let there be k final piles of 2. The other final piles have size 1, so the product of final sizes is
2^k. Then 40/2^k = 5/8, so 2^k = 64 and k = 6.

The 2-piles hold 12 counters, leaving 28 piles of 1. Total: 28 + 6 = **34 piles**.

Sanity checks: 0 <= 2k = 12 <= 40, so the configuration is possible (split freely down to six 2s and
twenty-eight 1s). It takes 33 moves. No denominator is zero, since both new piles are non-empty.

## Code check

Exhaustive memoised search over every split history from 40 counters, including stopping or not
stopping at each 2-pile. It does not use the telescoping argument.

```python
from fractions import Fraction as F
from functools import lru_cache
import sys
sys.setrecursionlimit(10000)

# every (product of written numbers, ones, twos) reachable from a pile of n, over all split histories
@lru_cache(None)
def out(n):
    s = set()
    if n == 1: s.add((F(1), 1, 0))
    if n == 2: s.add((F(1), 0, 1))
    for a in range(1, n//2 + 1):
        b = n - a
        w = F(1, a) + F(1, b)
        for p, o, t in out(a):
            for q, u, v in out(b):
                s.add((w*p*q, o+u, t+v))
    return frozenset(s)

res = out(40)
print('distinct end states:', len(res))
hits = sorted((o, t, o+t) for p, o, t in res if p == F(5, 8))
print('(ones, twos, piles) with product 5/8:', hits)
print('product determined by number of twos:', all(p == F(40, 2**t) for p, o, t in res))
```

Run with `uv run python -c`. Output:

```
distinct end states: 21
(ones, twos, piles) with product 5/8: [(28, 6, 34)]
product determined by number of twos: True
```

## Statement assessment

- One reading. "Splits it into two smaller piles" forces both new piles to be non-empty, so a and b
  are positive integers.
- A 2-pile may be left or split into 1 + 1. The stopping condition allows either, and the given
  product fixes how many 2-piles remain.
- The order of moves and the choice of splits are unspecified, correctly so: the answer does not
  depend on them.
- The data are consistent: 5/8 = 40/2^6 with 6 <= 20. No extraneous solutions.

## Other approaches

- Invariant form: show that (product written) x (product of pile sizes) stays 40.
- Strong induction on n: the product of the numbers from fully processing a pile of n is
  n / (product of its final pile sizes).
- Experiment with small piles, conjecture that the product depends only on the final piles, then
  apply it. This needs the conjecture proved to be complete.
- Pick a convenient splitting order (peel piles off one at a time) and compute the telescoping
  product directly. This assumes, without proof, that the order does not matter.

## Classification

- Primary skill (ma.alg.structure): yes. The solver must combine 1/a + 1/b into (a+b)/(ab), see that
  a + b is the size of the pile just split, and cancel across moves, none of which is signalled.
- Difficulty: 4 (borderline 5). It integrates fraction structure, an invariant or telescoping
  argument, powers of 2 and a counting step in an unfamiliar context. The insight is substantial but
  can be found by trying small cases.
