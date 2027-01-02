# Blind solve for ma-0009

## Hand solution

The middle ten cards occupy positions 6 through 15. Write $a,b,c,d$ for the cards at positions $5,6,15,16$, respectively.

Reversing the block preserves every neighbouring pair inside it, with the two cards in each pair exchanging order. Their products stay the same by commutativity. Pairs wholly outside the block also stay the same. The two products across the ends of the block change from $ab$ and $cd$ to $ac$ and $bd$. The increase is therefore
$$
\Delta = ac+bd-ab-cd = (a-d)(c-b).
$$

Set $x=|a-d|$ and $y=|c-b|$. In each of the two pairs $(a,d)$ and $(c,b)$, take the larger card and subtract the smaller card. The two larger cards are distinct, so their sum is at most $20+19$. The two smaller cards are distinct, so their sum is at least $1+2$. Thus
$$
x+y \le (20+19)-(1+2)=36.
$$
Since $(x-y)^2\ge 0$, we have $4xy\le (x+y)^2$. Consequently,
$$
\Delta \le xy\le \frac{36^2}{4}=324.
$$

Put $a=19,\ b=2,\ c=20,\ d=1$ and fill the remaining positions with the other sixteen cards in any order. Then $a-d=18$ and $c-b=18$, so the bound is attained. The greatest possible increase is $\boxed{324}$.

## Alternative upper bound

After factoring the increase, consider whether either absolute difference equals 19. If neither does, both are at most 18, giving an upper bound of $18^2=324$. If a difference is 19, that pair uses cards 1 and 20. The other pair must come from 2 through 19, so its difference is at most 17 and the increase is at most $19\cdot17=323$. The same placement above attains 324.

## Code check

The program enumerates all ordered assignments of four distinct cards to positions \(5,6,15,16\). Each assignment extends to a full row by filling the open positions in increasing order. The choice of filling does not affect the score difference, since the other products cancel as shown above. The program computes both scores from all 19 products, using an actual slice reversal and the original scoring rule.

```sh
uv run --no-sync python -c 'from itertools import pairwise, permutations

def score(row):
    return sum(left * right for left, right in pairwise(row))

cards = tuple(range(1, 21))
boundary_indices = (4, 5, 14, 15)
best_gain = float("-inf")
cases = 0
for boundary_cards in permutations(cards, len(boundary_indices)):
    fixed = dict(zip(boundary_indices, boundary_cards))
    remaining = iter(card for card in cards if card not in boundary_cards)
    row = tuple(fixed[i] if i in fixed else next(remaining)
                for i in range(len(cards)))
    reversed_row = row[:5] + row[5:15][::-1] + row[15:]
    before, after = score(row), score(reversed_row)
    gain = after - before
    cases += 1
    if gain > best_gain:
        best_gain = gain
        best_row, best_before, best_after = row, before, after

print(f"Boundary assignments checked: {cases}")
print(f"Greatest increase: {best_gain}")
print(f"Starting row: {best_row}")
print(f"Scores before and after: {best_before}, {best_after}")'
```

Output

```text
Boundary assignments checked: 116280
Greatest increase: 324
Starting row: (3, 4, 5, 6, 1, 20, 7, 8, 9, 10, 11, 12, 13, 14, 2, 19, 15, 16, 17, 18)
Scores before and after: 2195, 2519
```

## Statement assessment

The statement has one reading. The middle ten positions are exactly 6 through 15, and the numbered cards are all distinct. The increase is the score after reversal minus the starting score. Every row is a permutation of the stated cards, and the construction for equality uses four distinct cards and extends to such a row. Reversing a second time restores the original score, consistent with the two boundary products being exchanged back. The arithmetic is exact, with no domain restrictions beyond the stated card values and no units or rounding.
