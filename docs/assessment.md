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
   row on the sheet ([sheets.md](sheets.md)), or is `unknown`.
4. **Credit goes where the problem says.** A correct answer is evidence for the problem's primary
   skill, and for a part's own `skills` where the part names them
   ([problem-format.md](problem-format.md), "Skills"). It is never evidence for every skill listed,
   nor for prerequisites.
5. **Records are proposed, then approved.** Agents write attempt records and propose skill summaries;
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
| Fluency | Reliable execution of known techniques | Correct outcomes on problems with `direct_application` reasoning or difficulty 1-2 |
| Independence | Finding and carrying out an approach without help | Correct outcomes with `assistance: none` on problems with `scaffolding: none`, or with `method_selection` or `structure_recognition` reasoning |
| Transfer | Using the skill in unfamiliar contexts | Correct outcomes on difficulty 4-5, or with `model_construction` or `generalisation` reasoning |
| Retention | Recovering the skill after an interval | A correct outcome at least three weeks after the previous evidence for the skill |
| Justification | Explaining or proving reasoning | `explain` answers judged against their rubric; `justification` reasoning |

Evidence for independence, transfer and retention counts only with `assistance: none`. Assisted
correct outcomes are reported, but as assisted.

### States

Each dimension of each skill is in one state:

| State | When |
|-------|------|
| `not_assessed` | No problem has yet given an opportunity for this dimension |
| `insufficient_evidence` | Opportunities exist, but fewer than two assessable attempts (or only `unknown` assistance) |
| `emerging` | At least one independent correct outcome for this dimension |
| `demonstrated` | Independent correct outcomes on at least two different problems for this dimension |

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
| Dimensions | The state of each of the five dimensions |
| Recurring errors | Error categories seen more than once |
| Recency and retention | Date of the latest evidence; any retention evidence |
| Confidence | `low`, `medium` or `high`, with the reason (volume, assistance known, consistency) |
| Suggested actions | Consolidate, extend, revisit later, or change approach; with the reason |

Skills not assessed in the period are listed by id only, with their last evidence date.
