# Verdict — 1.5.0 adds merged passes in an arrangement that has not been tested

**Subject** `insight-engine` 1.5.0.
**What was tested against this version** Nothing. No conformance run was made against it. The reasons
are below, under "Why no probe was run against this version".

## What identifies the build being released

- **Built package** `dist/insight-engine-1.5.0.plugin` — `sha256:103428850e63ad1cf78879c4df808417997fcbaebc95acea2841de728cd66479`
- **Frozen protocol** — a protocol fixed before a run and not changed afterwards — none for this
  version. The test whose result is given as the evidence for this release was run on 19 December
  2026 in a Claude session, on single analyses written on 18 and 19 December 2026. Its instructions
  were written before the runs, but no protocol was frozen with a hash. Its records were delivered as
  files to the author of this repository and are not in this repository or in the Portable Edition,
  the other edition of this software, held in the `Insight-Engine-Portable` repository.

## Outcome

| # | Probe | Result |
|---|---|---|
| — | any probe in the conformance battery, the fixed set of tests this software is checked against | **NOT RUN** against 1.5.0 |
| — | ten-case merge test, outside the battery: analyses merged from two finished analyses, compared with single analyses that instances running **1.4.0** made | Merged analyses contained a mean of 7.65 more material and correct findings than single analyses; in all ten cases each merged analysis contained more than each single analysis; p below 0.001 |

## What changed in this version

A new skill, `skills/merge/SKILL.md`, and a new Step 2a in `skills/analyse/SKILL.md`. Both are
described in the Architecture row for v1.5.0. A `passes:` field is added to the receipt, and the
manifest description was rewritten and shortened to stay within the 500-character limit.

## Why no probe was run against this version

The battery contains no probe for merged passes. This release also changes every full run, including
one in which merged passes are declined. At Step 2a the engine puts a new question to the operator
before Step 3, unless the operator has already said that merged passes are always or never wanted,
and the engine writes the new `passes:` field in every receipt. The battery's receipt probes, which the
Architecture row for v1.1.0 names, and the receipt checker in the Portable Edition, which the row for
v1.2.1 describes, read the receipt line, and they may therefore return different results against
1.5.0. None of them was run, so whether they do is not known.

The evidence for the change comes from a test outside the battery, made with single analyses that
instances running 1.4.0 wrote. In that test, each single analysis was finished, with every gate
question deferred, before a further instance merged two of them. Under this release the work is
arranged differently, in four ways:

- the merge comes before the gate, so that the operator is asked the gate questions once;
- each instance stops after Step 6, rather than writing a complete analysis;
- the instance that started the passes carries out the merge, and that instance has carried out
  Steps 1 and 2;
- where subagents cannot be started, one instance makes both passes, one after the other.

The test measured how many more material and correct findings an analysis merged from two finished
analyses contained than a single analysis. It did not measure how many more an analysis merged under
this release contains. For that reason none of the four differences has been tested.

## What this record must not be read as

Not a claim that an analysis made from merged passes under this release contains more material and
correct findings than an analysis made from one pass. Whether it does has not been tested. Not a
record that 1.5.0 passed a probe, and not a record that it failed one. **Unassessed.**

## Where the evidence is

The records of the merge test are held by the author of this repository as files: the merge
instruction; the rater instruction; the key, which states for each merged analysis the case and the
two single analyses it was made from; the label map, which states for each case which letter was
given to which analysis; the figures with each analysis identified as single or merged; the ten rater
reports; and the 20 merged analyses. The 20 single analyses are held with the records of the earlier
ten-case test in the same series. None of these records is published here, so this release does not
meet the rule in `PUBLISHING.md` step 5 that a release ships with the records that are the evidence
for its claims.
