# verify-ma-0008-a: comparison and review

## Comparison

- Blind answer: 640. Front matter answer: `"640"`, kind `exact`. Symbolic difference in sympy is 0:
  they **agree**.
- The blind answer also has independent support: the stage 1 exhaustive search over 2880
  arrangements, scored from the statement's rule, gave a maximum of 640.

## Author's check

`(1+3+5+7+9)*(2+4+6+8+10) - (1*10+3*8+5*6+7*4+9*2)` evaluated with sympy gives **640**, equal to
`value`. The check assumes the minimum pairing rather than finding it. I therefore ran all 120
pairings of odds with evens: the least sum is 110, attained only by 1-10, 3-8, 5-6, 7-4, 9-2 (the
next is 114).

`tools/check.py` and `tools/render.py --preview` were not run: the candidate is not in this
checkout, and the brief allows no other files to be added.

## Review (docs/verification.md, step 4)

- **One reading: yes.** "Exactly two cards lie between them along one of the arcs" is precise, no pair
  meets both conditions, and nothing needed is missing.
- **Primary skill: assessed.** The decisive step is to see, unprompted, that the scoring products are
  all the odd-even products less five, and that the full set factorises as 25 * 30. This fits "spot a
  symmetry or a common factor that simplifies the problem". The minimum pairing is a second idea
  outside the skill's description, but it does not displace the first.
- **Difficulty 5: fair.** It rests on a non-routine restructuring and an extremal argument; the
  arithmetic is light. My blind proposal was also 5.
- **Hints: a sound ladder.** Hint 1 directs attention to one odd card, hint 2 suggests the comparison
  with all odd-even products, and hint 3 gives the exchange idea. None states 750, 110, the pairing
  or the answer.
- **Solution: correct.** The parity and distance argument is right, and it says why any pairing can
  be arranged, so the bound is attained. The exchange identity (ac + bd) - (ad + bc) = (b - a)(d - c)
  was confirmed in sympy, and the argument forces a unique minimum pairing. The central idea
  (subtract the opposite products from a fixed total) is explained, not only calculated.
- **Alternative solution: correct.** The identity
  2ab = (a + b - 11)^2 - (a - 11)^2 - (b - 11)^2 + 121 was confirmed in sympy. Summed over the five
  pairs, it gives a minimum of 110. The claim that the subtracted squares have a fixed total holds,
  as each card is in exactly one opposite pair.
- **Classification: true to the problem.** `method_selection` and `structure_recognition` both apply,
  and the statement does not signal the structure. `scaffolding: none` is right. The
  representations listed are the ones used.
- **Title: neutral.** "Card circle" describes the setting only.
- **Rubric:** not applicable (`exact` answer).

## Verdict

PASS. No issues found.
