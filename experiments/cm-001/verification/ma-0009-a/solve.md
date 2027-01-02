# verify-ma-0009-a: blind solve

## Working by hand

Call the row $a_1, a_2, \dots, a_{20}$. The middle ten cards are $a_6, \dots, a_{15}$, with five
cards on each side.

**What changes.** Reversing the block $a_6, \dots, a_{15}$ keeps every neighbouring pair inside the
block (the pairs appear in the opposite order, and $xy = yx$). Pairs wholly outside the block are
untouched. Only the two pairs at the ends of the block change. Write

$$p = a_5,\quad q = a_6,\quad r = a_{15},\quad s = a_{16}.$$

- Before: the end pairs contribute $pq + rs$.
- After: the block starts with $r$ and ends with $q$, so they contribute $pr + qs$.

**Increase.**

$$pr + qs - pq - rs = p(r - q) - s(r - q) = (p - s)(r - q).$$

**Maximise.** $p, q, r, s$ are four different numbers from 1 to 20, and any four can be placed in
those positions. For a positive product both brackets have the same sign. If both are negative,
swapping $p$ with $s$ and $q$ with $r$ gives the same product with both positive, so take
$p > s$ and $r > q$. Then

$$(p - s) + (r - q) = (p + r) - (s + q) \le (20 + 19) - (1 + 2) = 36.$$

Two positive numbers with sum at most 36 have product at most $18 \times 18 = 324$.

**Attained.** $p = 20,\ s = 2,\ r = 19,\ q = 1$ gives $(20 - 2)(19 - 1) = 18 \times 18 = 324$.
(The tempting choice $(20 - 1)(19 - 2) = 19 \times 17 = 323$ is one less.)

**Answer: 324.**

## Code check

Run with `uv run python -c "..."`:

```python
import random
from itertools import permutations
import sympy as S
score=lambda a:sum(x*y for x,y in zip(a,a[1:]))
def inc(a,k):
    n=len(a); b=a[:k]+a[k:n-k][::-1]+a[n-k:]
    return score(b)-score(a)
# identity on a fully symbolic row of 20, middle ten = positions 6..15
a=list(S.symbols('a1:21'))
print('identity:',S.expand(inc(a,5)-(a[4]-a[15])*(a[14]-a[5])))
# exhaustive over the four cards that matter
best=max((p-s)*(r-q) for p,q,r,s in permutations(range(1,21),4))
print('max:',best,[t for t in permutations(range(1,21),4) if (t[0]-t[3])*(t[2]-t[1])==best])
# explicit full row, scored directly
p,q,r,s=20,1,19,2
rest=[x for x in range(1,21) if x not in (p,q,r,s)]
row=rest[:4]+[p,q]+rest[4:12]+[r,s]+rest[12:]
new=row[:5]+row[5:15][::-1]+row[15:]
print(row,score(row)); print(new,score(new),score(new)-score(row))
# smaller analogue, every row: 8 cards, middle 4 reversed; expected (8-2)*(7-1)=36
print('n=8:',max(inc(list(t),2) for t in permutations(range(1,9))))
# random rows of 20 never exceed the maximum
random.seed(1)
print('random max:',max(inc(random.sample(range(1,21),20),5) for _ in range(200000)))
```

Output:

```text
identity: 0
max: 324 [(1, 20, 2, 19), (2, 19, 1, 20), (19, 2, 20, 1), (20, 1, 19, 2)]
[3, 4, 5, 6, 20, 1, 7, 8, 9, 10, 11, 12, 13, 14, 19, 2, 15, 16, 17, 18] 2159
[3, 4, 5, 6, 20, 19, 14, 13, 12, 11, 10, 9, 8, 7, 1, 2, 15, 16, 17, 18] 2483 324
n=8: 36
random max: 324
```

The identity is proved for a general row, and the search over every ordered choice of $(p, q, r, s)$
is exhaustive, so together they prove the maximum is 324.

## Other approaches

- **Case check instead of a sum bound.** Once the increase is $(p - s)(r - q)$, argue that the large
  numbers in the brackets should be 20 and 19 and the small ones 1 and 2 (raising a large number or
  lowering a small one only widens a bracket), then compare the two pairings:
  $19 \times 17 = 323$ and $18 \times 18 = 324$.
- **Without factorising.** Use $pr + qs - pq - rs$ directly and try extreme values. This can reach
  324 but leaves the maximum unjustified, and it is easy to stop at 323.

## Assessment of the statement

- One reading. Twenty cards have a well-defined middle ten (positions 6 to 15); "leaving the other
  cards in place" fixes the rest; 19 neighbouring pairs is correct.
- "Numbered 1 to 20" means each number is used once. This matters to the answer and is the standard
  reading.
- No domain issues: no division, roots or excluded values. The maximum is positive and attained.
- The statement does not hint that only the end pairs matter, or that the change factorises.
- There is a natural near miss, 323, from pairing 20 with 1. A marker should expect it.
