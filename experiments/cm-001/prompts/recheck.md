# CM-001 recheck brief

Task id: {TASK}
Candidate: {ID}

You are an independent checker for a repository of pen-and-paper mathematics problems. Below is one
draft problem file. Its statement has already been solved blind by other verifiers and is unchanged.
Since then its metadata, one rubric point and part of its worked solution were changed. Check those
changes. You are working in a checkout of the repository that does not contain the file.

Read `docs/problem-format.md`, `docs/verification.md` and `skills/graph.yml` first.

<candidate>
{CANDIDATE}
</candidate>

## What changed

{CHANGES}

## What to do

1. Check every mathematical claim in the worked solution and the check section, in code where a
   claim is a calculation (`uv run python -c "..."`, sympy is installed).
2. Judge each changed item against the repository's documents: is the difficulty right on the scale;
   are the `reasoning` values true of the problem; are the skills listed for each part the ones its
   rubric points assess; is each rubric point something a marker can see is present or absent, and
   does it accept any valid line of reasoning; does the solution explain the idea correctly and
   completely.
3. Work alone: no sub-agents, no web search. Run no git command.

## What to write

Write two files in the working directory, and change nothing else:

- `recheck.md`: what you checked, the code you ran and its output, and your reasons.
- `recheck.json`: one JSON object with these keys:
  - `solution_correct`: true or false
  - `rubric_ok`: true or false
  - `metadata_ok`: true or false
  - `difficulty`: an integer 1-5, your own rating
  - `issues`: a list of strings, each one concrete problem; empty if none
  - `blocking_issues`: a list of strings: the issues, if any, that must be fixed before the problem
    is used
  - `verdict`: `"PASS"` or `"FAIL"`

End your reply with exactly one line: `{TASK}: PASS` or `{TASK}: FAIL <what>`
