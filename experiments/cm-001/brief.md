# CM-001 - authorship experiment brief

**As of:** 02/01/2027
**Serves:** the curriculum manager's directive CM-001: candidates for a five-question diagnostic
sheet, Algebraic Foundations I, written as a first controlled comparison of problem authorship
across Claude and Codex workers.
**Status:** reviewed by the curriculum manager ([cm-review.md](cm-review.md)); three candidates
revised and reverified ([revision.md](revision.md)); five verified and the sheet defined
([final-decisions.md](final-decisions.md)). The four unselected candidates are `draft`.

This file is the reusable specification. What was run is in [runs.yml](runs.yml); the candidates are
presented without their authors in [review.md](review.md).

## Slots

Nine candidates for five slots. The curriculum manager selects five.

| Slot | Primary skill | Difficulty | Candidates | Intent |
|------|---------------|------------|------------|--------|
| Q1 | `ma.num.signed` | 1-2 | 1 | A short calculation on signs, fractions and order of operations |
| Q2 | `ma.alg.simplify` | 2 | 1 | Distribution, subtraction and collection of terms |
| Q3 | `ma.alg.fractions` | 2-3 | 2 | Valid cancellation, equivalence or common denominators |
| Q4 | `ma.alg.simplify` | 3 | 1 | A plausible but invalid argument; find and explain the error; `explain` answer with a rubric |
| Q5 | `ma.alg.structure` | 4-5 | 4 | A non-routine, competition-style problem where recognising structure gives an elegant solution |

The assumed knowledge, the requirements and the rules given to authors are in the author briefs,
[prompts/](prompts/): one per slot, identical for every author of that slot apart from the task id
and the problem id.

## Authors

| Slot | Requested configurations, all at high reasoning effort |
|------|--------------------------------------------------------|
| Q3 | Claude Sonnet 5.6; GPT-6.2 Sol |
| Q5 | Claude Sonnet 5.6; Claude Opus 5.6; GPT-6.2 Sol; GPT-6.3 Astra |
| Q1, Q2, Q4 | Not specified by the directive; chosen by the orchestrator and recorded in [runs.yml](runs.yml) |

Which author wrote which candidate is recorded only in [runs.yml](runs.yml). Within Q3 and within
Q5 the problem ids were assigned to authors at random, and the orchestrator reviewed the candidates
before reading the assignment.

## Controls

- One headless CLI invocation per author, each in its own detached git worktree of the same commit,
  with no shared conversation and no sight of any other candidate.
- The same tools for every worker: file read and write, search, and a shell. No sub-agents and no
  web search. User-level configuration, memories and hooks are not loaded.
- Context is the repository itself: each brief names the same documents to read.
- Ids and file paths are allocated by the orchestrator before the run, one file per author.
- The author's file is kept exactly as written. Any later revision is a separate commit and is
  counted in [runs.yml](runs.yml).
- No reference problem statements were supplied.

## Verification

[docs/verification.md](../../docs/verification.md) applies. Each verifier run has two stages in one
session:

1. **Blind solve** ([prompts/verifier-solve.md](prompts/verifier-solve.md)). The verifier works in a
   worktree that does not contain the candidate and is given only the text of its `## Problem`
   section and its primary skill. It writes its answer, working, code check and assessment to
   files.
2. **Comparison and review** ([prompts/verifier-review.md](prompts/verifier-review.md)). The same
   session is then given the whole candidate file. The harness checks that the stage 1 files were
   not changed afterwards.

Q1 to Q4 candidates have one verifier each, from the other provider than the author. Q5 candidates
have two each, one Claude and one Codex, neither on the author's model.

After the curriculum manager's review, the blind stage is given the statement alone, with no skill
named; the skill is revealed in the second stage. The version 2 prompts
([prompts/verifier-solve-v2.md](prompts/verifier-solve-v2.md),
[prompts/verifier-review-v2.md](prompts/verifier-review-v2.md)) were used for the reverification in
[revision.md](revision.md) and are the ones to reuse.

## Telemetry

One record per invocation in [runs.yml](runs.yml): task, requested and actual model, requested and
effective effort, CLI version, prompt hash, repository commit, duration, token usage, failures and
outcome. A field the CLI does not report is recorded as not observable, never estimated.
