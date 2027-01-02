# Blind solve for ma-0008

## Hand solution

Starting from any odd card, the even cards are 1, 3, 5, 7 and 9 steps clockwise away. The cards at 1 and 9 steps are its neighbours. Those at 3 and 7 steps have exactly two intervening cards on one arc. So the only even card it misses is the one five steps away, which I'll call its opposite. No two cards of the same parity score.

Adding the products for **all** odd-even pairs gives a fixed total of
$$
(1+3+5+7+9)(2+4+6+8+10)=25\cdot30=750.
$$
Each pair occurs once in this expansion. The score is therefore $750-P$, where $P$ is the sum of the five opposite products. We want $P$ as small as possible.

Suppose two odds $a<b$ have opposite evens $x<y$, respectively. Swapping those evens preserves alternation and leaves the other three opposite pairs alone. The decrease in $P$ is
$$
(ax+by)-(ay+bx)=(b-a)(y-x)>0.
$$
Thus in a minimum, as the odds increase, their opposite evens must decrease. This forces
$$
P=1\cdot10+3\cdot8+5\cdot6+7\cdot4+9\cdot2
=10+24+30+28+18=110.
$$
For example, the clockwise order
$$
1,\ 2,\ 3,\ 4,\ 5,\ 10,\ 9,\ 8,\ 7,\ 6
$$
alternates even across the join from 6 to 1 and has exactly these opposite pairs. Hence the greatest possible score is $\boxed{750-110=640}$.

## Alternative proof using squares

Every card occurs in one opposite pair, so the five pair sums total $55$ and have mean $11$. For each such pair $(a,b)$, expand the square of the difference between its sum and the mean. Summing gives
$$
0\leq\sum_{\text{opposite pairs}}(a+b-11)^2
=385+2P-22\cdot55+5\cdot121
=2P-220,
$$
where $385=1^2+2^2+\cdots+10^2$. Thus $P\geq110$, with equality precisely when each opposite pair sums to 11. The displayed circle achieves equality, giving the same maximum of $640$.

## Independent code check

Fixing card 1 in the first position removes rotations without affecting the score. The other odds and all evens can be permuted independently, giving $4!\cdot5!=2880$ orders including reflections. For each pair of positions $i<j$, the two arcs contain $j-i-1$ and $9-(j-i)$ intervening cards. The search scores each unordered pair directly from these counts.

~~~sh
UV_NO_PROJECT=1 UV_NO_CACHE=1 UV_OFFLINE=1 UV_PYTHON_DOWNLOADS=never uv run python -c "
from itertools import permutations, combinations

pairs = [(i, j) for i, j in combinations(range(10), 2)
         if j-i-1 in (0, 2) or 9-(j-i) in (0, 2)]
scores = []
for odds in permutations((3, 5, 7, 9)):
    for evens in permutations((2, 4, 6, 8, 10)):
        cards = [0] * 10
        cards[::2] = (1,) + odds
        cards[1::2] = evens
        scores.append(sum(cards[i]*cards[j] for i, j in pairs))
print(len(pairs), len(scores), max(scores), scores.count(max(scores)))
"
~~~

Output

~~~text
20 2880 640 24
~~~

There were 20 scoring pairs per order and 2880 orders tested. The maximum was 640, attained 24 times. This count also agrees with the hand solution. Once card 1 is fixed, the other four odds can appear in any order and each even is then forced by its opposite.

## Statement review

The statement has one natural reading. A pair is unordered and scores once if either arc qualifies. The circular order alone determines the intervening cards, so spacing is irrelevant. All ten labels and the alternation constraint are specified. The domain is finite and nonempty, and the maximum is an exact integer. Multiple achieving orders do not affect the requested value. There are no missing data, unit, rounding or domain issues.
