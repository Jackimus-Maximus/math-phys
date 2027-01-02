# Review of ma-0008 — Card circle

**PASS.** The recorded blind answer and the candidate's exact value both equal **640**. Their symbolic difference simplifies to zero. The author's check also evaluates to 640. The independent blind search scored all 2,880 alternating orders with card 1 fixed directly from the arc counts. It found 24 orders attaining this maximum.

## Exact comparison and author's check

I ran the following command in the working directory.

~~~sh
.venv/bin/python -B -c '
import json
from sympy import sympify, simplify, symbols, expand
with open("solve.json") as f:
    blind = sympify(json.load(f)["answer"])
value = sympify("640")
check = sympify("(1+3+5+7+9)*(2+4+6+8+10) - (1*10+3*8+5*6+7*4+9*2)")
print("blind minus value =", simplify(blind - value))
print("author check =", check)
print("check minus value =", simplify(check - value))
a, b = symbols("a b")
print("square identity residual =", expand((a+b-11)**2-(a-11)**2-(b-11)**2+121-2*a*b))
'
~~~

Output

~~~text
blind minus value = 0
author check = 640
check minus value = 0
square identity residual = 0
~~~

The check evaluates the proposed pairing. The proof below establishes why that pairing is optimal, and the blind search checks the maximum independently of the pairing argument. The answer is an exact integer, so no tolerance or explanation rubric applies.

## Mathematical review

- **Statement.** Each unordered pair scores once if an arc has zero or two intervening cards. This means a separation of one or three steps in either direction. All labels and the alternation rule are specified. Different arrangements can tie, but the requested maximum is unique. There are no domain or unit issues.
- **Main solution.** From any odd card, four even cards score and the fifth lies five steps away. This accounts for all 20 scoring pairs exactly once. The solution explains why adding the five missing products gives the fixed total $25\cdot30=750$, so minimising the omitted sum maximises the score. Opposite positions give a bijection between odd and even slots, proving that any pairing is feasible. Swapping two evens paired in increasing order with increasing odds reduces the omitted sum by $(b-a)(d-c)>0$. A minimum exists among finitely many orders, so it must use decreasing evens. Their products sum to 110, giving $750-110=640$.
- **Alternative solution.** The square identity expands correctly. Across all pairs the subtracted squares sum to $\sum_{k=1}^{10}(k-11)^2=385$. Thus twice the omitted sum is the sum of five nonnegative squares plus $5\cdot121-385=220$. Pairing each odd $a$ with $11-a$ uses every even exactly once and makes all five squares zero. This attains the lower bound of 110.

## Teaching and classification

- **Hints.** The first asks the learner to inspect one card's partners. The second suggests comparing with all odd-even products. The third proposes a swap while leaving its effect, the optimal ordering and the score for the learner to derive. The hints increase in specificity without giving the answer.
- **Primary skill and difficulty.** The task directly assesses `ma.alg.structure`. Recognising the five missing products turns a circular optimisation into a pairing problem. Proving the best pairing requires a second insight, such as factoring the change under a swap. This unprompted structural transformation warrants level 5.
- **Reasoning and representation.** Method selection and structure recognition describe the central work. The learner interprets a verbal rule, reasons about numerical products and uses symbolic relationships to justify a general comparison.
- **Scaffolding and title.** The statement gives no method or first step. The hints are separate, so the classification of no scaffolding fits. “Card circle” names only the setting.
