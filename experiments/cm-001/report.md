# CM-001 - completion report

**As of:** 02/01/2027
**For:** the curriculum manager. Authors are not named in this report.
**State:** nine draft candidates and their review package, in a draft pull request. Nothing is
merged, no candidate is marked verified, and no sheet is defined.

## Reading order

1. [candidate-index.md](candidate-index.md) - candidate ids by slot.
2. [review.md](review.md) - each candidate's statement and characteristics, without authors.
3. [verification.md](verification.md) - blind solves, checks and disagreements; each verifier's own
   working is under [verification/](verification/).
4. [brief.md](brief.md) and [prompts/](prompts/) - what was asked, and how.
5. [capabilities.md](capabilities.md) - the models and effort levels confirmed.
6. [runs.yml](runs.yml) and [attribution.md](attribution.md) - telemetry and who wrote what. Read
   these last.

## What was done

- **Skill added:** `ma.alg.fractions` in `skills/graph.yml`, as specified, with `area: maths` and
  `ac9: null` as the graph's format requires. No departure from the specification.
- **Capabilities confirmed:** all four requested configurations were available and were used at high
  effort. No model or effort was substituted.
- **Nine candidates written**, one headless run each, in isolated worktrees of one commit: Q1 one,
  Q2 one, Q3 two, Q4 one, Q5 four. Each author wrote only its own file.
- **Thirteen verifier runs**, two stages each: one per Q1 to Q4 candidate from the other provider
  than its author, and two per Q5 candidate, one from each provider.
- **Telemetry:** 35 invocation records.

## Results

- **Answers:** all 13 blind solves agree with the authors' answers. Every verifier ran its own code
  check.
- **Verdicts:** 10 PASS, 3 FAIL_REVIEW. The three concern declared difficulty, classification labels
  and rubric wording (ma-0005, and one of two verifiers each for ma-0007 and ma-0009).
- **Difficulty:** all four Q5 candidates declare 5. After review the verifiers put ma-0006 and
  ma-0008 at 5, ma-0009 at 4, and ma-0007 at 4 and 3. The Q4 candidate declares 3 and was rated 2.
- **One content concern:** ma-0004 (Q3) is correct, but the usual route to its answer needs a
  quadratic factorised, which the assumed knowledge excludes.
- **Revisions:** none. Every candidate is as its author wrote it, so the review sees original
  output. Revising is left until candidates are selected.

## Checks run

| Check | Result |
|-------|--------|
| `uv run python tools/check.py` | PASS: 20 skills, 10 problems, 0 sheets, 0 warnings |
| `uv run pytest -q` | 71 passed |
| `uv run python tools/render.py --preview ma-0001 ... ma-0009` | PASS: all nine statements typeset |
| Sheet render | Not run: no sheet is defined, as directed |
| Blind-solve files unchanged after the review stage | Confirmed for all 13, by hash |
| Scan of the package for credentials, private paths and learner information | None found |

## Limitations

- **One sample per configuration.** Each model wrote one candidate per slot it was given. The package
  supports reading individual problems; it does not support conclusions about a model's typical
  quality.
- **Claude's effective reasoning effort is not observable** from the CLI's output. High was requested
  for every run; it is confirmed only for the Codex runs.
- **Model identifiers are pinned by name, not by dated snapshot;** neither CLI offers one.
- **Authors for Q1, Q2 and Q4 were chosen by the orchestrator,** since the directive names none.
- **The verifiers are not the same for every candidate.** No verifier runs on its candidate's
  author's model, so the Q5 candidates did not all have the same pair of verifiers.
  [attribution.md](attribution.md) notes one pattern this produced.
- **The blind solve was told the candidate's primary skill,** so that it could judge whether the
  skill is assessed. That may hint at the kind of method intended.
- **Originality was not checked against outside sources.** Authors were told to write original
  problems and had no web access; no search for similar published problems was made.
- **Token counts are each CLI's own** and are not comparable across providers as they stand. Duration
  is wall-clock time with 9 or 13 runs in parallel.
- **The harness is not in the repository.** The prompts are, and [brief.md](brief.md) states the
  controls; the exact CLI flags are below.

## How the runs were made

- Claude: `claude -p --model <id> --effort high --output-format json --setting-sources project
  --strict-mcp-config --permission-mode acceptEdits`, with the file, search and shell tools allowed
  and sub-agents and web tools disallowed. Stage 2 adds `--resume <session>`.
- Codex: `codex exec -m <id> --effort high -s workspace-write --json --no-subagents
  --no-read-memories --web-search disabled --ignore-user-config`. Stage 2 uses
  `codex exec resume <session>`.
- Each prompt was the template in [prompts/](prompts/) with the task id, problem id and, for
  verifiers, the statement or the candidate file filled in, passed on standard input.

## Waiting on the curriculum manager

- Selection of five candidates, one per slot.
- A ruling on each preserved disagreement in [verification.md](verification.md), in particular the
  declared difficulties and whether ma-0004's quadratic route rules it out.
- Any refinements to worker routing.
