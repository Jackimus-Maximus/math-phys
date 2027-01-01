# Assessment

How evidence of a learner's progress is recorded, summarised and reported. This document defines
the methodology and the reporting contract only. Every actual record, summary and report is kept
in the organisation's private repo; none is ever committed here.

The methodology is deliberately simple to start with: explicit records, qualitative states and
counts. Numerical mastery scores and formal models wait until there is enough evidence to design
them well.

## Rules

1. **Evidence, not inference.** Every statement about a skill cites the attempts behind it.
2. **Ambiguous is never definitive.** An answer that could not be read is `unread`; assistance that
   was not recorded is `unknown`. Neither counts for or against a skill until it is resolved.
3. **Assistance is recorded, never inferred.** Neither neat handwriting nor a correct answer shows
   that a problem was solved alone; many will be worked together. Assistance comes from the tick
   row on the sheet ([sheets.md](sheets.md)), or is `unknown`. An outcome with `unknown` assistance
   is still reported as the outcome it was, but it never establishes independent competence.
4. **Credit goes where the problem says.** A correct answer is evidence for the problem's primary
   skill - or, where a part names its own `skills`, for those skills instead
   ([problem-format.md](problem-format.md), "Skills"). It is never evidence for every skill listed,
   nor for prerequisites.
5. **Assisted is not failed.** A correct outcome with `hints` or `together` is evidence of
   collaborative learning. It is reported as assisted, never counted as a failure.
6. **Records are proposed, then approved.** Agents write attempt records and propose skill summaries;
   the operator approves changes to the learner profile.

## Attempt record

One record per final answer (per part, where a problem has parts). Stored privately; the fields are
defined here so the ingest, the summaries and the reports agree.

| Field | Values |
|-------|--------|
| `sheet` | Sheet id, e.g. `sh-0001` |
| `problem` | `id@version`, e.g. `ph-0001@1` |
| `part` | Part label, or `null` |
| `date` | DD/MM/YYYY, from the sheet's footer, else the file's date, marked as such |
| `outcome` | `correct`, `partially_correct`, `incorrect`, `incomplete`, `not_attempted`, `unread` |
| `assistance` | `none`, `hints`, `together`, `unknown` |
| `errors` | Error categories observed in the working (list below), or empty |
| `notes` | A short description of the method or the error, when it matters; never a transcription |
| `confidence` | The ingest's confidence in its reading: `high`, `medium`, `low` (low is recorded as `unread`) |
| `source` | The scanned file's sha256 and page |

### Error categories

Start with these; add one when a pattern recurs and does not fit.

| Category | Meaning |
|----------|---------|
| `arithmetic_slip` | A calculation error in an otherwise sound method |
| `sign_error` | A sign lost or reversed |
| `algebraic_manipulation` | An invalid algebraic step (expanding, cancelling, rearranging) |
| `unit_error` | A missing, wrong or unconverted unit |
| `misread_question` | Answered a different question from the one asked |
| `wrong_method` | A method that cannot reach the answer |
| `no_way_in` | Could not find an approach; little or no progress |
| `incomplete_reasoning` | Right answer, but a justification missing or unsound |
| `extraneous_solution` | A solution kept that does not satisfy the original problem |

## Dimensions

Each skill is summarised along five dimensions. What counts as evidence for each:

| Dimension | Meaning | Evidence |
|-----------|---------|----------|
| Fluency | Reliable execution of known techniques | A correct outcome with `assistance: none` on a routine problem (`direct_application` reasoning, or difficulty 1-2) |
| Independence | Finding and carrying out an approach without help | A correct outcome with `assistance: none` on a problem that demands meaningful method selection, structure recognition or model construction (`method_selection`, `structure_recognition` or `model_construction` reasoning) without relevant scaffolding: `scaffolding: none`, or a partial scaffold that does not give away the step being assessed |
| Transfer | Using the skill in unfamiliar contexts | Metadata marks a problem as a **candidate**: difficulty 4-5, or `generalisation` or `model_construction` reasoning. A correct unassisted outcome on a candidate counts as transfer only when the context was genuinely unfamiliar given the learner's earlier problems for the skill - a judgement made against the attempt history and recorded with its reason |
| Retention | Recovering a capability after an interval | A correct unassisted outcome on a **distinct** problem at least three weeks after the capability was previously shown (`emerging` or better) |
| Justification | Explaining or proving reasoning | `explain` answers judged against their rubric; `justification` reasoning |

Fluency, independence, transfer and retention count only outcomes with `assistance: none`. Assisted
and unknown-assistance outcomes are reported beside them, as what they are.

### States

Each dimension of each skill is in exactly one state. A **usable attempt** is one whose outcome is
neither `unread` nor `not_attempted`, whatever its assistance. An **independent success** is a
correct outcome that meets the dimension's evidence rule above.

Classify by testing the states in this order and taking the first that holds:

| Order | State | When |
|-------|-------|------|
| 1 | `demonstrated` | Independent successes on at least two distinct problems |
| 2 | `emerging` | At least one independent success |
| 3 | `developing` | At least two usable attempts, none an independent success |
| 4 | `insufficient_evidence` | Opportunities exist, but fewer than two usable attempts and no independent success |
| 5 | `not_assessed` | No problem has yet given an opportunity |

- **Parts are not problems.** Two parts of one problem count as one problem towards `demonstrated`.
- **Evidence, not mastery.** `demonstrated` says the capability has been shown, not that it is
  mastered. Every state is reported with the counts behind it and a confidence.
- `developing` holds assisted correct outcomes as well as incorrect ones; the report keeps them
  apart.

These thresholds are a starting point, and they change when evidence shows they mislead.

## Progress report

The curriculum manager receives a short report after about every four completed sheets. It contains
skill-level summaries only: never raw answers, handwriting transcriptions, scans or interaction
logs.

**Header:** the period, the sheets included, and data quality (attempts recorded, how many `unread`,
how many with `unknown` assistance).

**Per skill assessed in the period:**

| Item | Content |
|------|---------|
| Opportunities | Problems or parts that assessed the skill |
| Assessable attempts | Attempts excluding `unread` and `not_attempted` |
| Independent correct | Correct with `assistance: none` |
| Assisted correct | Correct with `hints` or `together` |
| Assistance unknown | Correct with `unknown` assistance |
| Incorrect or incomplete | `incorrect`, `partially_correct`, `incomplete` |
| Highest independent difficulty | The highest difficulty solved with `assistance: none`, or `none` |
| Dimensions | The state of each of the five dimensions, with the counts behind it |
| Recurring errors | Error categories seen more than once |
| Recency and retention | Date of the latest evidence; any retention evidence |
| Confidence | `low`, `medium` or `high`, with the reason (volume, assistance known, consistency) |
| Suggested actions | Consolidate, extend, revisit later, or change approach; with the reason |

Skills not assessed in the period are listed by id only, with their last evidence date.
