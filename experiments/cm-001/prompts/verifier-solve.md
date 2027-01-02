# CM-001 verifier brief - stage 1, blind solve

Task id: {TASK}
Candidate: {ID}

You are an independent verifier for a repository of pen-and-paper mathematics problems. Below is
the statement of one candidate problem, and nothing else about it: you have not been given its
answer, hints, solution, metadata or author. You are working in a checkout of the repository that
does not contain the candidate. Do not look for it.

Read `docs/problem-format.md` (the difficulty scale and answer kinds), `docs/verification.md` (the
sanity checks) and `skills/graph.yml` first.

## The statement

The candidate is written for this skill, as its primary skill: `{SKILL}`.

<statement>
{STATEMENT}
</statement>

## What to do

1. Solve the problem fully, by hand, from the statement alone, as a capable student would. If the
   statement asks for an explanation rather than a value, write the explanation you would give.
2. Where the answer is a value or an expression, check it with your own calculation in code
   (`uv run python -c "..."`, sympy is installed): recompute it, prove an identity, or search
   exhaustively. This is your calculation, not a restatement of your hand working. If code cannot
   run in your environment, say so; do not guess its output.
3. Assess the statement: ambiguity, missing information, domain issues (division by zero, excluded
   values, extraneous solutions), and whether it has exactly one reading.
4. Work alone: no sub-agents, no web search. Run no git command.

## What to write

Write two files in the working directory, and change nothing else:

- `solve.md`: your full working, the code you ran and its output, and any other solution approach
  you found.
- `solve.json`: one JSON object with these keys:
  - `answer`: your final answer as plain text (sympy syntax for a value or expression)
  - `code_check`: `"ran"`, `"not applicable"` or `"could not run"`
  - `code_check_summary`: one sentence
  - `ambiguity_or_domain_issues`: a list of strings, empty if none
  - `prerequisite_knowledge`: a list of what a solver must already know
  - `primary_skill_assessed`: `"yes"`, `"partly"` or `"no"`, judged against the skill's description
    in `skills/graph.yml`
  - `primary_skill_reason`: one or two sentences
  - `proposed_difficulty`: an integer 1-5 on the scale in `docs/problem-format.md`
  - `difficulty_rationale`: one or two sentences
  - `alternative_approaches`: a list of strings, empty if none
  - `method_revealed_by_statement`: true or false

End your reply with exactly one line: `{TASK}: SOLVED` or `{TASK}: BLOCKED <reason>`
