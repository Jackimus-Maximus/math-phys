# Sheets

A sheet is an ordered set of verified problems, rendered to a PDF the learner writes on with a pen
on an iPad. The completed PDF comes back through a shared iCloud folder and is read by the
organisation's ingest, which transcribes and marks each answer. This document fixes what the ingest
relies on, so the renderer (pull request 3c) and the ingest can be built against the same contract.

## Sheet definition

`sheets/<sheet-id>.yml`:

```yaml
id: sh-0001
title: Speed and unit conversion
created: 01/01/2027
problems:
  - ph-0001@1
  - ph-0002@1
  - ma-0004@2
```

| Field | Meaning |
|-------|---------|
| `id` | Permanent: `sh-NNNN`, next free number. Never reused |
| `title` | Printed in the page header |
| `created` | DD/MM/YYYY |
| `problems` | Ordered `id@version` references. Every referenced problem must be `verified` at that version (`tools/check.py` enforces it) |

A sheet is never edited after it has been given to the learner; a changed set of problems is a new
sheet. Rendered PDFs are not committed: the definition and the problem files reproduce them.

## Layout the ingest relies on

| Element | Rule |
|---------|------|
| Page | A4 portrait, white background, generous margins so the pen does not hit the edge |
| Header on every page | Sheet id, title, `page n of m`, and a QR code encoding `<sheet-id>/<n>` |
| Problem block | Starts with its label in a fixed form, `[ph-0001@1]`, then the statement |
| Working space | Below the statement, sized from `time_minutes`; a problem never splits across pages |
| Answer box | One ruled box per final answer (per part, where the problem has `parts`), labelled with the part, at the foot of the problem block |
| Assistance row | Under each problem's answer box: `Help:  [ ] none   [ ] hints   [ ] together`, ticked by the learner or the operator when the problem is finished. One row per problem, covering all its parts |
| Footer | A blank line for the date, written by the learner |

The assistance row exists because assistance cannot be inferred from the writing
([assessment.md](assessment.md), rule 3). A row left blank, or with more than one tick, is
recorded as `unknown`.

The printed labels and the QR code are what let the ingest map handwriting to problems without
guessing. If either is unreadable on a page, the ingest records that page as `unread` for the
operator to resolve; it never infers which problem an answer belongs to.

## What comes back

The completed PDF, with the learner's writing on the same pages. The ingest:

1. Reads each page's QR code and problem labels.
2. Transcribes the working and the answer box per problem, and reads the assistance row.
3. Checks each answer against the problem's `answer` by its kind.
4. Writes an attempt record per final answer in the organisation's private repo, with the fields in
   [assessment.md](assessment.md), referencing
   `sheet-id`, `id@version`, the page and the source file's sha256.

Nothing from a completed sheet is ever committed to this repo.
