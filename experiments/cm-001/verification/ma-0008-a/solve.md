# verify-ma-0008-a: blind solve

## Working by hand

Number the positions round the circle 0 to 9, with odd cards in even positions and even cards in
odd positions.

**Which pairs score.** Neighbours are 1 step apart. Cards with exactly two cards between them are 3
steps apart. Both distances are odd, so every scoring pair is one odd card and one even card. From
any odd card, the even cards are 1, 3, 5, 7 or 9 steps clockwise, that is at distances 1, 3, 5, 3, 1.
So an odd card scores with every even card except the one directly opposite (5 steps away).

**Rewrite the total.** All 25 odd-even products together add to

(1 + 3 + 5 + 7 + 9)(2 + 4 + 6 + 8 + 10) = 25 * 30 = 750.

The opposite position always holds a card of the other parity, so the five opposite pairs match each
odd card with a different even card. Therefore

total score = 750 - (sum of the products of the five opposite pairs).

**Minimise the opposite products.** Let the opposite pairs be (x, y), x odd and y even. Across the
five pairs,

sum of (x + y)^2 = sum of x^2 + sum of y^2 + 2 * (sum of xy) = 385 + 2 * (sum of xy),

as 1^2 + ... + 10^2 = 385. So the sum of xy is least when the sum of (x + y)^2 is least. The five sums
x + y add to 55, so their mean is 11, and the sum of their squares is at least 5 * 11^2 = 605, with
equality exactly when every opposite pair adds to 11. Hence

sum of xy >= (605 - 385)/2 = 110.

Equality holds for the pairs (1, 10), (3, 8), (5, 6), (7, 4), (9, 2):
10 + 24 + 30 + 28 + 18 = 110.

**It can be arranged.** Put 1, 3, 5, 7, 9 in alternate positions and each partner opposite. Clockwise:
1, 4, 3, 2, 5, 10, 7, 8, 9, 6. Parities alternate and every opposite pair adds to 11.

Greatest total = 750 - 110 = **640**.

## Code check

An exhaustive search, scoring straight from the statement's rule (number of cards on each arc is 0
or 2), with card 1 fixed to remove rotations. It also asserts the identity
`total = 750 - opposite products` for every arrangement.

```python
from itertools import permutations
best=-1;n=0;arr=[];lo=10**9
for o in permutations([3,5,7,9]):
  for e in permutations([2,4,6,8,10]):
    c=[0]*10; c[0::2]=(1,)+o; c[1::2]=e
    s=0
    for i in range(10):
      for j in range(i+1,10):
        between={j-i-1, 10-(j-i)-1}   # cards on each arc
        if 0 in between or 2 in between: s+=c[i]*c[j]
    assert s==750-sum(c[i]*c[i+5] for i in range(5))
    n+=1; lo=min(lo,s)
    if s>best: best=s;arr=[]
    if s==best: arr.append(c)
print('arrangements',n,'max',best,'min',lo,'number attaining max',len(arr))
print('example',arr[0])
print('opposite sums in all maximisers',{a[i]+a[i+5] for a in arr for i in range(5)})
```

Output:

```
arrangements 2880 max 640 min 560 number attaining max 24
example [1, 4, 3, 2, 5, 10, 7, 8, 9, 6]
opposite sums in all maximisers {11}
```

## Other approaches

- **Exchange argument for the minimum.** If odd cards a < b are opposite even cards c < d
  respectively, swapping the evens changes the sum of products by (ad + bc) - (ac + bd) =
  -(b - a)(d - c) < 0. So at the minimum the largest odd is opposite the smallest even, and so on.
- **Group by card.** An odd card x contributes x(30 - y), where y is the even card opposite. Adding
  over the odd cards gives 750 - (sum of xy) directly.

## Assessment of the statement

- One reading found. "Exactly two cards lie between them along one of the arcs" is precise: the
  other arc then holds six cards. No pair satisfies both conditions, so no pair could be counted
  twice.
- Each card is used once, as "ten cards numbered 1 to 10" implies. No domain issues.
- The statement does not hint at the complement (all odd-even products less the opposite ones).
- The structural step is the main idea, but a full solution also needs a minimum-pairing argument
  (exchange or squares), which no skill in the graph names.
