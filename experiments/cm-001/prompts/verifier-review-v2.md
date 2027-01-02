# CM-001 verifier brief - stage 2, comparison and review (version 2)

Task id: {TASK}
Candidate: {ID}

Your blind solve is recorded and is not to be changed: do not edit `solve.md` or `solve.json`.
Below is the complete candidate file, with its front matter answer, skills, hints and solution. Its
primary skill is the first in `skills`; you were not told it before solving.

<candidate>
{CANDIDATE}
</candidate>

## What to do

1. Compare your answer with the front matter answer under the rule for its answer kind in
   `docs/problem-format.md` (symbolic equality for `exact`, `expression` and `set`; the rubric for
   `explain`). Check the comparison in code where the kind allows it. Never resolve a disagreement
   by adopting the author's answer: if you now think your own answer was wrong, say so and say why.
2. Run the author's `check` calculation yourself and report what it gives.
3. Review the candidate against step 4 of `docs/verification.md`: one reading; the primary skill
   genuinely assessed; difficulty reflecting reasoning, not workload; the hints a ladder that never
   gives the answer; the solution explaining the central idea; any alternative solutions correct;
   `reasoning`, `representation` and `scaffolding` true to the problem; the title not revealing the
   method. For an `explain` answer, judge whether each rubric point is precise enough to mark
   against, and whether your own blind explanation would earn it.

## What to write

Write two more files in the working directory, and change nothing else:

- `review.md`: the comparison, the author's check as you ran it, and the review, with reasons.
- `review.json`: one JSON object with these keys:
  - `agreement`: `"agree"`, `"disagree"` or `"not comparable"`
  - `agreement_detail`: one or two sentences; where you disagree, where the working diverges
  - `author_check_result`: what the author's `check` gave when you ran it, or why it was not run
  - `solution_correct`: true or false
  - `hints_ok`: true or false
  - `classification_ok`: true or false
  - `title_reveals_method`: true or false
  - `rubric_ok`: true, false or null (null unless the answer kind is `explain`)
  - `primary_skill_assessed`: `"yes"`, `"partly"` or `"no"`, judged against the skill's description
    in `skills/graph.yml`
  - `primary_skill_reason`: one or two sentences
  - `difficulty_after_review`: an integer 1-5
  - `blocking_issues`: a list of strings: the issues, if any, that must be fixed before the problem
    is used; a difference of judgement about a label is an issue, and is blocking only if you would
    not use the problem as it stands
  - `issues`: a list of strings, each one concrete problem with the candidate; empty if none
  - `verdict`: `"PASS"` or `"DISAGREE"` or `"FAIL_REVIEW"`

End your reply with exactly one line: `{TASK}: PASS`, `{TASK}: DISAGREE <where>` or
`{TASK}: FAIL_REVIEW <what>`
