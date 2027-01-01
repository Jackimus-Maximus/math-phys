# Curriculum

What the problems in this repo are for, the two pathways they follow, and how authors write them.
The curriculum manager sets direction; this document is the public, reusable part of it. Nothing
here describes a particular learner: no background, attainment, dates, goals or assessments.

## Vision

The aim is an independent mathematical thinker: someone who, faced with an unfamiliar problem,
can find a way in. Over time a learner should become increasingly able to:

- recognise mathematical structure beneath the surface of a problem;
- spot useful patterns, symmetries, invariants and transformations;
- select and combine problem-solving strategies;
- build mathematical models of physical situations;
- move between algebraic, numerical, geometric and graphical representations;
- generalise from particular examples;
- construct sound arguments and, gradually, proofs;
- persist through unfamiliar problems and learn from approaches that fail.

Correct answers matter, but they are not the whole point. Applying a technique when told to is a
different capability from recognising, unprompted, that the technique is useful. Transforming
$ab - 12a - 12b = 0$ into $(a - 12)(b - 12) = 144$ takes recognition of structure; expanding
$(a - 12)(b - 12)$ takes only fluency. The problems, their metadata and the assessment methodology
([assessment.md](assessment.md)) are built to tell these apart.

## Principles

1. Problems are the main vehicle for learning.
2. Theory is introduced when it enables or deepens problem solving, not before.
3. Derivation over memorisation.
4. Depth of understanding over breadth of coverage.
5. Unfamiliar contexts are introduced progressively.
6. Multiple approaches and alternative solutions are encouraged.
7. Justification and proof develop gradually.
8. Earlier ideas come back through spaced retrieval, in increasingly demanding applications.
9. Productive struggle and unsuccessful attempts are a normal part of doing mathematics.
10. Curiosity and enjoyment come first; competition results are never the only measure.

## Two pathways

The pathways are distinct but connected. Neither is subordinate to the other.

### Pathway A - competition mathematics

Arithmetic and number sense; algebraic reasoning and structure; number theory; geometry;
combinatorics; inequalities; problem-solving strategies; proof.

Problems increasingly take on the character of AMC, UKMT, AIMO and Olympiad problems, while staying
original and matched to what the learner has shown they can do. This pathway is valuable in its own
right, not as preparation for physics.

### Pathway B - mathematical physics

Units and dimensional reasoning; proportionality and rates; algebraic modelling; functions and
graphs; kinematics; forces and Newtonian mechanics; energy and momentum; vectors; oscillations and
waves; eventually calculus-based physics.

Mathematics is introduced and extended where it reveals the physical relationships.

### Curriculum references

Australian Curriculum (v9) codes are coverage references (`ac9` in the skill graph), filled only
when checked against the authoritative source. They never set the pace or the ceiling.

## Writing problems

### Routine and non-routine

A **routine** problem signals its method: the learner recognises the type and applies the known
technique. A **non-routine** problem does not: the learner has to find the way in - a substitution,
a factorisation, an invariant, a diagram. Both have a place, and the `reasoning` field records which kind of reasoning each
problem demands. A sheet that is all routine builds
fluency but not independence; a sheet that is all non-routine discourages. Say in the brief which
a problem is meant to be, and make the difficulty reflect it (scale in
[problem-format.md](problem-format.md)).

### Structure

Prefer problems where noticing structure pays off over problems that reward grinding: a sum that
telescopes, an expression that factorises, a symmetry that halves the work. Do not give the
structure away in the statement; the hints may point towards it, one step at a time.

### Modelling

In physics, and in applied maths, part of the problem is turning the situation into mathematics:
choosing variables, stating assumptions, writing the relationships. Statements give the situation
and the numbers, and leave the modelling to the learner where the level allows. Assumptions that
are not the learner's to choose (neglect air resistance, take $g = 9.8\ \text{m/s}^2$) are stated
explicitly.

### Scaffolding, withdrawn gradually

Early problems on a skill may be **explicit** (the method is named or the steps are set out) or
**partial** (a first step or a structure is given). As the skill develops, later problems give
**none**. The problem's `scaffolding` field records which. Multi-part problems can withdraw scaffolding within the problem: part (a) sets up the idea,
part (c) needs it used unprompted.

### New ideas

When a problem needs an idea the learner may not have met, introduce it through the problem: an
earlier part, a hint, or the worked solution. Keep explanations short and tied to the problem in
front of the learner; no separate theory sections.

### Justification

Ask for reasons as well as answers, gradually: "show that", "explain why", then short proofs.
Justification questions use the `explain` answer kind with a rubric of the points a full answer
makes.

### Revision and transfer

Bring earlier skills back, spaced out, in harder or less familiar settings: the same idea in a new
context is the best test of whether it was understood. A sheet may include a problem from an
earlier skill for this reason.

### Worked solutions

A solution shows every step, and for a non-routine problem it also explains the key idea: why this
substitution, why this factorisation, what made it a good way in. A sequence of correct
calculations without that is not enough. Where a problem has a notably different second approach,
add it under `## Alternative solutions`.

## Sheets

A sheet has five problems by default (four to six) with a deliberate mix: routine consolidation, at least one
problem that needs independent method selection, and, where it fits, one meaningful extension.
Not every problem should be hard; consolidation and exploration both have value. The sheet format
is [sheets.md](sheets.md).
