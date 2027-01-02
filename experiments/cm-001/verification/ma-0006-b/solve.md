# Blind solve for ma-0006

## Hand solution

Let $P$ be the product of the sizes of all the current piles. When a pile of size $a+b$ splits into piles of sizes $a$ and $b$, the other piles contribute the same factors to $P$ before and after the move. So the number written down is

$$
\frac{1}{a}+\frac{1}{b}
=\frac{a+b}{ab}
=\frac{P_{\mathrm{before}}}{P_{\mathrm{after}}}.
$$

In the product over all the moves, each intermediate product of pile sizes occurs once in the numerator and once in the denominator. The initial product of pile sizes is $40$, so

$$
\frac58=\frac{40}{P_{\mathrm{final}}}
\qquad\Longrightarrow\qquad
P_{\mathrm{final}}=40\cdot\frac85=64.
$$

If there are $t$ piles of size 2 at the end, then $P_{\mathrm{final}}=2^t$, since every other pile contributes a factor of 1. Because $64=2^6$ and the nonnegative integer powers of 2 strictly increase, $t=6$ is the only possibility. Those piles contain 12 counters, leaving $40-12=28$ piles of size 1. The final number of piles is **34**.

This ending is attainable. Split off one counter at a time until the remaining large pile has 12 counters. Then split off piles of size 2 until the last pile of size 4 splits into two piles of size 2. At that point every pile has size 1 or 2 for the first time. The product of the recorded numbers for this sequence is $40/2^6=5/8$.

## Alternative derivation by induction on the splits

For any pile of size $n$, let $L$ be the product of the sizes of the final piles descended from it. The product of the recorded factors from splitting that pile and its descendants is $n/L$. If the pile is never split, then $L=n$ and the empty product is 1. If the first split produces piles of sizes $a$ and $b$, let $L_a$ and $L_b$ be the corresponding products of final sizes. Applying the claim to the two smaller piles gives

$$
\left(\frac1a+\frac1b\right)\frac{a}{L_a}\frac{b}{L_b}
=\frac{a+b}{L_aL_b}=\frac{n}{L}.
$$

Applying this to the initial pile gives the same equation for the final product of pile sizes.

## Independent code check

The search stores each reachable sorted pile configuration together with the running product. It tries each distinct pile size and each unordered positive split, multiplying the running product by the original reciprocal sum in exact rational arithmetic. It stops expanding a state when all piles have size 1 or 2.

```sh
UV_NO_CACHE=1 UV_PYTHON_DOWNLOADS=never uv run --no-project python -c 'from fractions import Fraction

target = Fraction(5, 8)
pending = [((40,), Fraction(1))]
seen = set(pending)
matches = set()

while pending:
    piles, product = pending.pop()
    if piles[-1] <= 2:
        if product == target:
            matches.add((piles.count(1), piles.count(2), len(piles)))
        continue

    for index, size in enumerate(piles):
        if index > 0 and piles[index - 1] == size:
            continue
        for a in range(1, size // 2 + 1):
            b = size - a
            new_piles = tuple(sorted(piles[:index] + piles[index + 1:] + (a, b)))
            factor = Fraction(1, a) + Fraction(1, b)
            state = (new_piles, product * factor)
            if state not in seen:
                seen.add(state)
                pending.append(state)

print("Reachable states:", len(seen))
print("Matches (ones, twos, total piles):", sorted(matches))'
```

Output

```text
Reachable states: 37337
Matches (ones, twos, total piles): [(28, 6, 34)]
```

## Statement assessment

The statement has one natural mathematical reading. A pile contains a positive integer number of counters, a split conserves their number, and the stated stopping condition determines which configurations are final. Every denominator is positive. The only possible count of size-2 piles is an integer in the allowed range, and the explicit splitting sequence establishes existence.

The problem assesses algebraic structure. The solver has to recognise that the sum of reciprocals encodes a ratio of successive products and that these ratios telescope. The statement gives the move rule and the target product without revealing this transformation. I propose difficulty 5 because recognising that structure is a non-routine step, after which the arithmetic is short.
