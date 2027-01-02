# CM-001 - completion report

**As of:** 02/01/2027
**For:** the curriculum manager. Authors are not named in this report.
**State:** the curriculum manager has approved the selection, content and layout, and the operator
has approved release preparation. Five problems are verified and `sheets/sh-0001.yml` is defined.
The pull request is ready for the operator's final review; it is not merged.

The sections below are in reverse order of time. Each describes the state when it was written; this
line and the "Final disposition" section are current.

## Final disposition

The curriculum manager's final disposition is [cm-final-disposition.md](cm-final-disposition.md), as
received; what was done is at the end of [final-decisions.md](final-decisions.md).

- **Approved by the curriculum manager:** selection, difficulty progression, mathematical content
  and the four-page layout with its explanation answer boxes.
- **Correction made:** `ma.num.signed` removed from part (a) of ma-0005, accepting the recheck's
  objection; kept on part (b) and at problem level. A marking note records that signed-number
  reasoning shown in part (a) is supplementary evidence. Statement, solution, rubric and difficulty
  unchanged. No new solve was run for this metadata-only correction.
- **Release preparation, done on the operator's approval:** the five selected problems are marked
  verified; the definition is [sheets/sh-0001.yml](../../sheets/sh-0001.yml); the learner-ready PDF
  renders without the draft flag, four pages. The basis for each problem's verification, and what
  it did not cover, is in [final-decisions.md](final-decisions.md).
- **Not done:** the pull request is not merged and the sheet is not released; both are the
  operator's decision. The four unselected candidates stay `draft`.

## After the curriculum manager's final review

The final review is [cm-final-review.md](cm-final-review.md), as received; the decisions and what
was done are in [final-decisions.md](final-decisions.md).

- **Sheet:** the selection and order of `sh-0001` are approved by the curriculum manager.
- **ma-0005:** difficulty 3, `method_selection` added, `ma.num.signed` added to part (a), the
  solution and one rubric point improved as directed. Every earlier difficulty assessment is kept
  in the record.
- **ma-0003:** a marking note records that part (c) is the strongest evidence of the skill.
- **Recheck of ma-0005:** two checkers; both find the solution correct, the rubric markable and
  difficulty 3. One passes it. The other fails it on one point, preserved and not resolved: part
  (a) can earn full marks without showing any signed-number reasoning, so listing `ma.num.signed`
  there may credit a skill the answer did not show.
- **Renderer:** an `explain` answer now gets a 5 cm box, taken out of the working space. The ingest
  contract is unchanged. Four new tests.
- **Draft PDF:** not committed; given to the operator to upload.
- **Not done, by direction:** nothing is marked verified, the sheet is not in `sheets/`, and the
  pull request is not ready to merge. Those follow the layout review and the operator's approval.

## After the curriculum manager's review

The review is [cm-review.md](cm-review.md), as received. What was done in response is in
[revision.md](revision.md); the sections below this one describe the first round and are unchanged
apart from the checks table.

- **Selection applied:** ma-0001, ma-0002, ma-0003, ma-0005, ma-0006. ma-0004 deferred; ma-0007,
  ma-0008 and ma-0009 retained, with ma-0007 and ma-0009 now declaring difficulty 4.
- **Revisions:** one each of ma-0003 (three parts, with an explanation rubric), ma-0005 (the worked
  argument removed; the real numbers specified; rubric reworded) and ma-0006 (hint 1), each by the
  model that wrote it.
- **Reverification:** two verifiers per changed problem, blind stage given the statement only. Six
  of six PASS, all answers agree, no blocking issue.
- **Open point at that time, since ruled:** ma-0005 declared difficulty 2 after its author's
  reassessment; both verifiers rated the revised problem 3. Other
  non-blocking points are listed in [revision.md](revision.md).
- **Proposed sheet:** [proposed-sheet.yml](../../sheets/sh-0001.yml) (since promoted to `sheets/sh-0001.yml`), outside `sheets/` because its
  problems are draft. Its draft preview renders: four pages, marked DRAFT.
- **Original outputs preserved:** the nine files as first written are in commit `288bcec`; the
  first-round review, verification files and telemetry are unchanged, and round 2 telemetry is
  appended to [runs.yml](runs.yml).
- **Not done:** no problem is marked verified; the sheet is not released; ma-0007's rubric
  refinement waits until it is used; the rendered PDF is not in the repository, because rendered
  PDFs are not committed ([docs/sheets.md](../../docs/sheets.md)) - the command in
  [revision.md](revision.md) reproduces it.
- **Verifier prompts:** no change was needed to `docs/verification.md` or the verifier definition,
  which already have the blind solve read the statement alone. The experiment's own first prompt
  named the skill; version 2 does not.
- **Found on the way, since changed:** the renderer gave an explanation part the same two-line
  answer box as a value.

## Reading order

0. [cm-final-disposition.md](cm-final-disposition.md), [cm-final-review.md](cm-final-review.md) and
   [final-decisions.md](final-decisions.md) - the final disposition, the final review and the decisions; then [cm-review.md](cm-review.md) and [revision.md](revision.md) - the
   first review, and what followed it.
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
- **Telemetry:** 35 invocation records in the first round; 15 after the first review; 2 after the final one.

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

Current results, after the final review:

| Check | Result |
|-------|--------|
| `uv run python tools/check.py` | PASS: 20 skills, 10 problems, 1 sheet, 0 warnings |
| `uv run pytest -q` | 75 passed |
| `uv run python tools/render.py sheets/sh-0001.yml` | PASS: four pages, no DRAFT mark |
| `uv run python tools/render.py --preview ma-0004 ma-0007 ma-0008 ma-0009` | PASS: the four unselected statements typeset |
| Blind-solve files unchanged after the review stage | Confirmed by hash for all 13 first-round and all 6 reverification runs |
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

## Waiting on

- **The operator:** final review of this pull request, and the decisions to merge it and to release
  the sheet.
- **The curriculum manager:** nothing further for this sheet. No second sheet is to be commissioned
  until it has reviewed the first sheet's assessment evidence.
