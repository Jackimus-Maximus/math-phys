# Stage 2 review for ma-0006

## Exact-answer comparison

The blind solve and the candidate both give **34 piles**, consisting of 28 singleton piles and six two-counter piles. SymPy simplifies the difference of the two exact answers to zero, as required for the `exact` answer kind.

## Author's check

I ran the front matter expression `40 - log(40 / Rational(5, 8), 2)` unchanged in SymPy. It returned the exact integer `34`. The logarithm computes the number of two-counter piles from the final product of pile sizes, and subtracting that count from 40 counts each two-counter pile once.

```sh
.venv/bin/python -B -c 'import json
from pathlib import Path
from sympy import simplify, sympify

blind_answer = sympify(json.loads(Path("solve.json").read_text())["answer"])
author_answer = sympify("34")
author_check = sympify("40 - log(40 / Rational(5, 8), 2)")

print("Blind answer:", blind_answer)
print("Author answer:", author_answer)
print("Blind answer minus author answer:", simplify(blind_answer - author_answer))
print("Author check:", author_check)
print("Author check minus author answer:", simplify(author_check - author_answer))'
```

Output

```text
Blind answer: 34
Author answer: 34
Blind answer minus author answer: 0
Author check: 34
Author check minus author answer: 0
```

## Statement and teaching review

- **Statement and domain.** The statement has one natural mathematical reading. Each split preserves the count of 40 and produces two positive integer pile sizes. Play stops when every pile has size 1 or 2. Every denominator is positive. The worked check gives a legal sequence that first meets the stopping condition at the claimed ending and yields exactly $5/8$.
- **Primary skill and difficulty.** The problem genuinely assesses `ma.alg.structure`. The unprompted insight is to recognise the size of the old pile in the numerator of the rewritten factor and match it to the same pile's denominator factor from an earlier move. This collapses an unknown sequence of splits to a relationship between the initial and final pile sizes. The structural insight supports difficulty 5. The remaining fraction and integer arithmetic is short.
- **Hints.** The ladder starts with small examples, then prompts the common denominator, then draws attention to where a pile's size recurs, and finally asks which factors survive and how to use the given product. The student still has to derive the equation and find the pile count.
- **Solution.** The worked solution explains why the middle factors cancel by tracking the creation and later splitting of each pile. Its two-move example illustrates the argument. The terminal product $2^k=64$ determines a unique nonnegative integer $k=6$, and counter conservation gives the other 28 piles.
- **Alternative solution.** The running written product and the product of pile sizes change by reciprocal factors, so their product is invariant and remains 40. This proves the same endpoint relation and gives the same count.
- **Classification and title.** Both reasoning tags fit. The solver must choose how to handle the unknown history and recognise the cancellation structure. The problem combines a verbal process, numerical data, and a symbolic reciprocal expression. The statement gives the move rule and leaves the transformation to the solver, so `scaffolding: none` fits. The title “Splitting piles” identifies the setup and leaves the method undisclosed.

**Verdict** PASS.
