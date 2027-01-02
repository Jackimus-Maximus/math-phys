# Review of ma-0006

## Answer comparison and author check

The blind answer in `solve.json` is 34, and the front matter gives the exact answer `"34"`. SymPy simplifies their difference to 0, establishing exact agreement. The author's calculation `40 - log(40 / Rational(5, 8), 2)` returns the exact integer 34. The logarithm counts the six pairs, each of which reduces the pile count by one relative to 40 singleton piles.

~~~bash
if test -x .venv/bin/python
then
  verifier_python=.venv/bin/python
else
  verifier_python=python3
fi
"$verifier_python" -B -c '
import json
from pathlib import Path

from sympy import Rational, log, simplify, sympify

blind_answer = sympify(json.loads(Path("solve.json").read_text())["answer"])
front_matter_answer = sympify("34")
author_check = 40 - log(40 / Rational(5, 8), 2)
difference = simplify(blind_answer - front_matter_answer)
assert difference == 0
assert simplify(author_check - front_matter_answer) == 0
print("Blind answer =", blind_answer)
print("Front matter answer =", front_matter_answer)
print("Symbolic difference =", difference)
print("Author check =", author_check)
'
~~~

~~~text
Blind answer = 34
Front matter answer = 34
Symbolic difference = 0
Author check = 34
~~~

## Statement and solutions

The statement has one reading and supplies the starting count, legal move, allowed final sizes and target product. Pile sizes are positive integers, so all reciprocals and cancellations are defined. The product determines a unique integer count of pairs, since the powers of 2 are strictly increasing. The example in the Check section realizes the endpoint using legal moves. It gives 28 singleton piles and six pairs and has recorded product $5/8$. It also reaches the terminal condition for the first time on its final move.

The main solution correctly rewrites each recorded factor as the parent size divided by the product of the child sizes. It explains cancellation by tracking a pile from creation to its later split, leaving the original 40 in the numerator and the final sizes in the denominator. The worked example illustrates this before the solution counts the pairs and singleton piles. In the correct alternative, each move multiplies the product already written and the product of current pile sizes by reciprocal factors, preserving their combined value of 40.

## Hints, skills and classification

The hints progress from comparing small examples to combining the reciprocal terms, tracking where a pile size appears, and identifying the surviving factors. They leave the final calculation and answer to the learner.

The problem assesses `ma.alg.structure` by asking the learner to find the transformation that makes cancellation across the sequence possible. Combining the fractions and cancelling valid factors also exercises `ma.alg.fractions`. Difficulty 5 fits the insight needed to discover the connection between a local split and the entire product.

The learner must recognise the structure and choose a method, so `structure_recognition` and `method_selection` both fit. The problem combines a verbal process, numerical data and symbolic products. The statement gives the move rule without suggesting a transformation, so `scaffolding: none` fits. The title “Splitting piles” describes the action without revealing cancellation or the invariant.

**Verdict**

PASS.
