# CM-001 - notes that depend on who wrote what

Read after [review.md](review.md). The mapping itself is in [runs.yml](runs.yml). These are
observations from one candidate per configuration, not findings about the models.

| Candidate | Slot | Author |
|-----------|------|--------|
| ma-0001 | Q1 | `claude-sonnet-5-6` |
| ma-0002 | Q2 | `gpt-6.2-sol` |
| ma-0003 | Q3 | `claude-sonnet-5-6` |
| ma-0004 | Q3 | `gpt-6.2-sol` |
| ma-0005 | Q4 | `claude-opus-5-6` |
| ma-0006 | Q5 | `claude-opus-5-6` |
| ma-0007 | Q5 | `claude-sonnet-5-6` |
| ma-0008 | Q5 | `gpt-6.2-sol` |
| ma-0009 | Q5 | `gpt-6.3-astra` |

All at high effort, as requested.

## Observations

- **All three FAIL_REVIEW verdicts came from one verifier model, `gpt-6.2-sol`,** which did 6 of the
  13 verifier tasks. Each time it treated a difference of one or two difficulty levels as a failed
  review, where the other verifier models recorded a similar difference as a non-blocking issue. The
  verdict column therefore reflects the verifier as well as the candidate; the difficulty ratings
  are the more comparable figure.
- **Surface overlap runs within a provider.** The two Claude Q5 candidates both use the name Priya
  and the number 40. The two OpenAI Q5 candidates are both about rearranging numbered cards and
  scoring products of pairs, and both turn on a factorisation of the same shape: a difference of
  two sums of products written as a product of two differences. No author saw another's work.
- **Length and support differ by provider in this sample.** The Claude candidates have longer hint
  ladders and solutions that explain why the idea works before using it; the OpenAI candidates are
  shorter, with terser hints. Output tokens per author run show the same difference
  ([runs.yml](runs.yml)), though the two CLIs count tokens differently.
- **Q3:** the Claude candidate (ma-0003) stays within linear algebra; the OpenAI candidate (ma-0004)
  is the one whose usual route needs a quadratic.
- **Declared difficulty:** every Q5 author declared 5. The two candidates the verifiers also put at
  5 are ma-0006 (`claude-opus-5-6`) and ma-0008 (`gpt-6.2-sol`).
- **Duration:** author runs took 34 to 144 seconds, with nine running at once. There is too little
  here to compare speed.

## After the review

- Each revision was made by the candidate's own author model: ma-0003 by `claude-sonnet-5-6`,
  ma-0005 and ma-0006 by `claude-opus-5-6`.
- Reverifiers: the Claude model that did not write the candidate, and `gpt-6.2-sol`, for each of the
  three.
- **On `gpt-6.2-sol` as a verifier:** in the reverification it passed all three problems. It again
  rated one declared difficulty a level away from the author's (ma-0005, as the Claude verifier
  also did) and this time recorded it as a non-blocking issue. The version 2 review prompt says that
  a difference of judgement about a label is blocking only if the verifier would not use the problem
  as it stands; the first prompt gave no such guidance. That points to the first round's three
  FAIL_REVIEW verdicts coming from how the verdict was defined as much as from the model, but it is
  three problems and one changed prompt, not a controlled comparison.

## After the final review

- The final changes to ma-0005 and the marking note on ma-0003 were made by the orchestrator
  (`claude-fable-5-2`), not by an author run.
- Recheckers of ma-0005: `claude-sonnet-5-6` (PASS) and `gpt-6.2-sol` (FAIL, on the part (a) skill
  listing). This is again `gpt-6.2-sol` alone returning a failing verdict, and again on
  classification, not mathematics. Unlike the first round's difficulty differences, the point is a
  specific one that the other checker did not consider, and it was marked blocking under a prompt
  that defines the term.
