# CM-001 - final curriculum decisions

**As of:** 02/01/2027
**Responds to:** [cm-final-review.md](cm-final-review.md), the curriculum manager's final review,
kept as received. Earlier records are unchanged: the first round in [review.md](review.md) and
[verification.md](verification.md), the first review in [cm-review.md](cm-review.md), and the work
that followed it in [revision.md](revision.md). Authors and checkers are not named here.

Every problem is still `draft`. The sheet is not released, and nothing is marked verified: that
waits for the final layout to be reviewed and the operator's approval of formal release.

## Decisions

| Decision | Source | State |
|----------|--------|-------|
| The sheet `sh-0001`, Algebraic Foundations I, is ma-0001, ma-0002, ma-0003, ma-0005, ma-0006, in that order | Final review | Approved by the curriculum manager; [proposed-sheet.yml](../../sheets/sh-0001.yml) (since promoted to `sheets/sh-0001.yml`) unchanged |
| ma-0001, ma-0002: as written | First review | No change since first written |
| ma-0003: three parts, with an explanation rubric; difficulty 3 | First review | Done in revision 1 |
| ma-0003: part (c) is the strongest evidence of the skill; correct answers to (a) and (b) alone do not show it | Final review, item 5 | Recorded in the problem file as a marking note, and here |
| ma-0005: difficulty 3 | Final review, item 1 | Set |
| ma-0005: `reasoning` includes `method_selection` | Final review, item 2 | Set |
| ma-0005: part (a) assesses `ma.num.signed` as well as `ma.alg.simplify` | Final review, item 3 | Set, then reversed by the final disposition after a checker's objection; see the end of this file |
| ma-0005: the solution explains that different constant terms can reverse the comparison for positive $x$; the rubric refuses a bare "it depends on $x$" | Final review, item 4 | Done |
| ma-0006: hint 1 compares splittings that end with the same piles; difficulty 5 | First review | Done in revision 1 |
| ma-0004: deferred until factorisation has been introduced | First review | No change; `draft` |
| ma-0007: retained at difficulty 4, subject to a rubric refinement | First review | Difficulty set; refinement not yet made |
| ma-0008: retained at difficulty 5 | First review | No change |
| ma-0009: retained at difficulty 4 | First review | Difficulty set |
| Explanation answers get adequate writing space | Final review, item 6 | Renderer changed, below |
| Blind solves are given the statement only; the skill is revealed at review | First review | In the version 2 verifier prompts |
| The rendered draft PDF is not committed | Final review | Not committed; given to the operator |

## ma-0005: the difficulty record

The experimental record keeps every assessment, as the final review asks:

| Stage | Difficulty | By |
|-------|------------|----|
| As first written | 3 | Author |
| First verification, of the original | 2 | One verifier |
| After revision 1 | 2 | Author, reassessing |
| Reverification of revision 1 | 3 and 3 | Two verifiers, each before seeing the file |
| Final review | 3 | Curriculum manager; now in the file |
| Recheck | 3 and 3 | Two checkers |

## What changed in this round

The changes were made by the orchestrator, not by an author run, as the final review says a further
round of authorship is not required.

- **ma-0005 front matter:** `difficulty: 3`; `reasoning: [justification, method_selection]`; part
  (a) `skills: [ma.alg.simplify, ma.num.signed]`.
- **ma-0005 rubric, part (a), last point:** the example "the comparison depends on the value of $x$"
  is replaced by "the constant terms also decide which expression is greater", and the point now
  ends: "Saying only that the comparison depends on x, without saying how or why, does not earn this
  point."
- **ma-0005 solution:** the paragraph on the general rule gives two reasons it fails. The first is
  the sign of $x$. The second is new: comparing $3x$ with $x + 16$ at $x = 1$ gives 3 against 17, so
  different constant terms can reverse the comparison even when $x$ is positive; with $A$ and $B$
  that does not happen only because both constants are 16. The check section gains a line for the
  example.
- **ma-0005 statement:** unchanged.
- **ma-0003:** a marking note at the end of the check section. Nothing else changed.

## Recheck

The statement of ma-0005 did not change, so the two blind solves in
[revision.md](revision.md) stand. Two checkers, one from each provider and neither on the author's
model, were given the whole file and the list of changes
([prompts/recheck.md](prompts/recheck.md)). Their files are in [recheck/](recheck/).

| Checker | Solution correct | Rubric markable | Metadata right | Difficulty | Verdict |
|---------|------------------|-----------------|----------------|------------|---------|
| [a](recheck/ma-0005-a/) | Yes | Yes | Yes | 3 | PASS |
| [b](recheck/ma-0005-b/) | Yes | Yes | No | 3 | FAIL |

**Disagreement preserved.** Checker b fails the recheck on one point, which it marks as blocking:
part (a) credits `ma.num.signed`, but its rubric allows full credit to an answer that uses $x = 0$
as the counterexample and the constant terms as the reason, which shows no reasoning about negative
numbers. Checker a judged the same listing correct. The listing is the final review's item 3 and
has been applied as directed. The objection is the same kind of point as item 5 for ma-0003: a
correct answer to the part does not by itself show the second skill. It has not been resolved; two
ways to meet it, if the curriculum manager wishes, are a marking note like the one on ma-0003, or
requiring a negative counterexample in the statement.

The marking note added to ma-0003 was not separately rechecked: it changes no mathematics, answer or
rubric.

## Renderer

A minimal change, in `tools/render.py`, with tests, and stated in
[docs/sheets.md](../../docs/sheets.md):

- The answer box for an `explain` answer is 5 cm high; every other answer box stays 1.6 cm.
- The extra height comes out of the problem's working space, which never goes below its existing
  4 cm minimum. An explanation is written in its box, so the space is moved, not added, and a
  problem block still fits on one page.
- Nothing the ingest relies on changes: one ruled box per final answer, labelled with its part, at
  the foot of the problem block; the labels, QR codes, assistance row and page layout are as they
  were.
- Not changed: box height does not vary with the length of the rubric, and there is no per-problem
  override. Both were left out as broader than asked.

On the proposed sheet this affects ma-0003 (c) and ma-0005 (a) and (b). The sheet is still four
pages: ma-0001 and ma-0002; ma-0003; ma-0005; ma-0006.

## Checks

| Check | Result |
|-------|--------|
| `uv run python tools/check.py` | PASS: 20 skills, 10 problems, 0 sheets, 0 warnings |
| `uv run pytest -q` | 75 passed (71 before; four new renderer tests) |
| `uv run python tools/render.py --preview ma-0001 ... ma-0009` | PASS |
| `uv run python tools/render.py experiments/cm-001/proposed-sheet.yml --draft` | PASS: four pages, marked DRAFT; pages 2 and 3 inspected for the new boxes |
| Final sheet render, without `--draft` | Not run: the problems are not verified |

## What remains

1. The curriculum manager reviews the final layout from the draft PDF the operator uploads, and
   rules on the `ma.num.signed` objection if it wishes.
2. The operator approves formal release.
3. Then, and not before: the five problems are marked `verified`, the definition moves to
   `sheets/sh-0001.yml`, the sheet is rendered without `--draft`, and the pull request is reported
   ready to merge.

## Final disposition

Added after the curriculum manager's final disposition, [cm-final-disposition.md](cm-final-disposition.md),
kept as received. The sections above are the record as it stood before it.

- **Approved by the curriculum manager:** the problem selection, the difficulty progression, the
  mathematical content and the four-page layout, including the explanation answer boxes, after a
  visual review of all four pages of the draft PDF.
- **One correction, made:** `ma.num.signed` is removed from part (a) of ma-0005. It stays on part
  (b) and in the problem's own `skills`. The statement, solution, rubric and difficulty 3 are
  unchanged.
- **Rationale, and the disagreement it settles.** In the recheck above, checker b objected that part
  (a)'s rubric gives full credit to an answer that uses $x = 0$ as the counterexample and the
  constant terms as the reason, which shows no reasoning about negative numbers; checker a judged
  the listing correct. The final review had asked for the listing; the curriculum manager has now
  accepted the objection. A part should list a skill only if a full-credit answer to it must show
  that skill. Otherwise a correct answer would be recorded as evidence of something it did not
  demonstrate - the same principle as the marking note on ma-0003.
- **Supplementary evidence.** ma-0005 now carries a marking note: part (a) counts towards
  simplifying only; where the working for part (a) does reason correctly about negative numbers,
  that is recorded as supplementary evidence of signed-number skill.
- **No new solve.** The correction changes metadata and adds a marking note. No independent
  mathematical solve or recheck was run for it, as the disposition says none is required.
- **Renderer:** further changes are deferred until practical testing of the sheet in use shows a
  need.
- **Unselected candidates:** ma-0004, ma-0007, ma-0008 and ma-0009 stay `draft`, with all
  experimental evidence kept.
- **Next sheet:** none is to be commissioned until the curriculum manager has reviewed this sheet's
  assessment evidence.

### Release preparation

The operator approved release preparation on 02/01/2027. Done:

1. **Formal verification.** ma-0001, ma-0002, ma-0003, ma-0005 and ma-0006 are `status: verified`,
   `verified_by: problem-verifier 02/01/2027`. The basis for each, against
   [docs/verification.md](../../docs/verification.md):

   | Problem | Format and typeset | Code check | Independent solve | Statement review |
   |---------|--------------------|------------|-------------------|------------------|
   | ma-0001 | PASS | Author's check and the verifier's own calculation agree | One blind solve, agrees | PASS, no issues |
   | ma-0002 | PASS | Author's check and the verifier's own calculation agree | One blind solve, agrees | PASS, no issues |
   | ma-0003 | PASS | Parts (a), (b): both agree. Part (c) is `explain`: rubric reviewed | Three blind solves (one of the original, two of the revision), all agree | PASS from both reverifiers, no blocking issue |
   | ma-0005 | PASS | `explain` answers: no code check; the algebra they rest on was checked in code | Three blind solves (one of the original, two of the revised statement), all agree | PASS from both reverifiers; the recheck's one objection was accepted and corrected by the final disposition |
   | ma-0006 | PASS | Author's check and each verifier's own calculation agree | Four blind solves (the statement never changed), all agree | PASS from all four |

   What the verification did not cover, stated plainly: the final changes to ma-0005 (the solution's
   second reason, one rubric point, metadata) were reviewed by two checkers with the file in view,
   not by a new blind solve, since the statement did not change; the last metadata correction to
   ma-0005 and the marking notes on ma-0003 and ma-0005 were reviewed by the curriculum manager and
   not by a verifier run.
2. **Sheet promoted.** The definition is now [sheets/sh-0001.yml](../../sheets/sh-0001.yml),
   with the same five references in the same order.
3. **Validation and tests.** `uv run python tools/check.py`: PASS, 20 skills, 10 problems, 1 sheet,
   0 warnings. `uv run pytest -q`: 75 passed.
4. **Learner-ready render.** `uv run python tools/render.py sheets/sh-0001.yml` (no draft flag):
   PASS, four pages, no DRAFT mark. The PDF is not committed; the command reproduces it.
5. **Ready.** Pull request 9 is reported to the operator as ready for final review.

Not done, and not the agents' to decide: merging the pull request and giving the sheet to the
learner. ma-0004, ma-0007, ma-0008 and ma-0009 remain `draft`.
