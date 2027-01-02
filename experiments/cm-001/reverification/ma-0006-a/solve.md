# reverify-ma-0006-a-r1: blind solve of ma-0006

## Solution by hand

Splitting a pile of n into a and b (a + b = n, a, b >= 1) writes

    1/a + 1/b = (a + b)/(ab) = n/(ab)
              = (size of the pile split) / (product of the sizes of the two new piles).

Multiply over all moves. Every pile that is split appears once in a numerator. Every pile that is
created appears once in a denominator. A pile that is created and later split cancels. What is left
is the starting pile on top and the final piles underneath:

    product = 40 / (product of the final pile sizes).

(Equivalently, P x (product of current pile sizes) is unchanged by every move and starts at 40.)

The final piles have size 1 or 2. If k of them have size 2, then 40 / 2^k = 5/8, so 2^k = 64 and
k = 6. The six 2-piles hold 12 counters, so there are 40 - 12 = 28 piles of size 1.

Number of piles: 28 + 6 = **34**.

Existence: such a game can be played. For example, split one counter off the large pile 28 times,
leaving 12, then split off 2 five times, leaving a sixth pile of 2.

Check of the example: the product telescopes to 40 / (1^28 x 2^6) = 40/64 = 5/8.

## Code check

Exhaustive breadth-first search over every reachable state (multiset of piles, product so far),
from the single pile of 40. It does not use the cancellation argument. It also allows a 2 to be
split into 1 + 1, and it treats any state with all piles of size 1 or 2 as a possible stopping point.

```python
from fractions import Fraction as F
from math import prod

N, target = 40, F(5, 8)

start = ((N,), F(1))
seen, todo = {start}, [start]
while todo:
    piles, p = todo.pop()
    for i, n in enumerate(piles):
        if n < 2 or (i and piles[i-1] == n):
            continue
        rest = piles[:i] + piles[i+1:]
        for a in range(1, n//2 + 1):
            b = n - a
            s = (tuple(sorted(rest + (a, b))), p * (F(1, a) + F(1, b)))
            if s not in seen:
                seen.add(s)
                todo.append(s)

final = [(q, p) for q, p in seen if max(q) <= 2]
hits = [q for q, p in final if p == target]
print("states", len(seen), "distinct multisets", len({q for q, _ in seen}))
print("end states", len(final))
print("hits", [(q.count(1), q.count(2), len(q)) for q in hits])
print("product == N/prod(piles) in every state:", all(p == F(N, prod(q)) for q, p in seen))
```

Run with `uv run python -I`. Output:

```
states 37338 distinct multisets 37338
end states 21
hits [(28, 6, 34)]
product == N/prod(piles) in every state: True
```

There is exactly one end state with product 5/8: 28 ones and 6 twos, 34 piles. The number of states
equals the number of distinct multisets, so the product depends only on the current piles.

## Other approaches

- Invariant: P x (product of pile sizes) = 40 after every move.
- Induction (strong induction on n): fully splitting a pile of n into piles c_1, ..., c_m gives
  product n / (c_1 c_2 ... c_m).
- Try small starting piles, conjecture the formula, then prove it.
- Choose one convenient order of splits (peel off single counters, so the product telescopes
  visibly) and find the number of 2s. This gets the value, but assumes the answer does not depend
  on the choices.

## Assessment of the statement

- One reading, and all the information needed is given.
- "Two smaller piles" means two non-empty piles, so a and b are positive integers and there is no
  division by zero. A pile of 0 is not a meaningful pile.
- A pile of 2 may still be split into 1 + 1 before Priya stops. "Every pile contains either 1 or 2
  counters" allows this, and the answer does not change.
- The product 5/8 is attainable (shown above), so the premise is consistent. It is less than 1,
  which may surprise a solver but is correct.
- "The product of all the numbers written down" is unambiguous.
