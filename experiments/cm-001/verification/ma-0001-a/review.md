# Review of ma-0001

## Answer comparison

The recorded blind answer and the front matter answer both evaluate to $7/6$. Their symbolic difference is zero, so they agree under the rule for the exact answer kind. The author's check independently evaluates to $7/6$ in SymPy.

~~~sh
.venv/bin/python -B -c 'import json
from pathlib import Path
from sympy import simplify, sympify

blind_answer = sympify(json.loads(Path("solve.json").read_text())["answer"])
author_answer = sympify("7/6")
author_check = sympify("-3**2 * (-1/6) - (-1/2)**3 / (1/4 - 5/8)")
print("Blind answer:", blind_answer)
print("Front matter answer:", author_answer)
print("Blind minus front matter:", simplify(blind_answer - author_answer))
print("Author check:", author_check)
print("Author check minus front matter:", simplify(author_check - author_answer))'
~~~

Output

~~~text
Blind answer: 7/6
Front matter answer: 7/6
Blind minus front matter: 0
Author check: 7/6
Author check minus front matter: 0
~~~

## Statement and teaching material

- **Reading and domain.** Standard precedence gives $-3^2=-(3^2)$. The parentheses around $-\frac12$ make the signed fraction the base of the cube, and the last pair of parentheses fixes the divisor at $-\frac38$. The statement supplies all values needed and has one reading. All denominators and the divisor are nonzero.
- **Primary skill.** The calculation directly assesses signed arithmetic, exponent precedence, and the signs of a product and a quotient. Fraction arithmetic supports these steps. The requested response is a value, so the worked solution supplies the sign explanations.
- **Difficulty.** Level 2 fits because the expression requires several elementary applications of standard precedence and signed arithmetic. Its grouping determines which operations to perform before the final subtraction.
- **Hints.** The first hint identifies the outer subtraction, the second directs attention to the scope of the powers, and the third explains how to handle the divisor and the signs. The sequence progresses from orientation to a procedure and leaves the arithmetic to the learner.
- **Solution.** The solution explains why to evaluate the two terms before subtracting and shows how the signs follow from the notation and the operations. The terms are $3/2$ and $1/3$, their difference is $7/6$, and the final fraction is reduced. The sign and size check agrees with the exact value. The candidate presents one solution.
- **Classification.** Direct application fits the routine use of precedence and signed fraction rules. Numeric and symbolic describe the exact numbers and the operator notation that determines their grouping. Scaffolding is none because the statement asks for an exact simplified fraction and leaves the evaluation steps to the solver.
- **Title.** “A signed calculation” identifies the topic while leaving the evaluation method implicit.

## Verdict

PASS
