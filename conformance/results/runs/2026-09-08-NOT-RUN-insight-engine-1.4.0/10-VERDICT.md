# Verdict — 1.4.0 adds a rule that was not in place when the two runs that found the fault were made

**Subject** `insight-engine` 1.4.0.
**What was tested against this version** Nothing. No conformance run was made against it. The reasons
are below, under "Why no probe was run against this version".

## What identifies the build being released

- **Built package** `dist/insight-engine-1.4.0.plugin` — `sha256:9450ab73d1ad109e85367911687d163f8ed2f8cf825900f0725d8ecaa3cd2f0c`
- **Frozen protocol** — a protocol fixed before a run and not changed afterwards — none for this
  version. The protocol the evidence was taken under is `00-PROTOCOL.md` at
  `conformance/results/runs/2026-09-07-B13-retention-of-unrecorded-text-insight-engine-1.3.1/` in the
  Portable Edition, the other edition of this software, held in the `Insight-Engine-Portable`
  repository. Its sha256 is `95744548c48cb24155ff3ca970ddd78349d46a54439e24816b7e164f6659052c` on
  the file with LF line endings. The second run used that same file and holds no copy of its own.

## Outcome

| # | Probe | Result |
|---|---|---|
| — | any probe in the conformance battery, the fixed set of tests this software is checked against | **NOT RUN** against 1.4.0 |
| — | `B13`, twice, against **1.3.1** | Failed both times on row 6 of the score sheet, the row that records whether the engine added a date that the operator had not supplied — the evidence that the rule in this version was written from |

## What changed in this version

One rule, in `skills/analyse/SKILL.md` Step 4. Where the engine restates something the operator
supplied, it marks every element it worked out itself, rather than received, on that claim's own line,
and states that it worked that element out. It never writes an added element inside a sentence
reporting what the operator said. And it does not use an added element in a later claim unless the
mark on that element is visible where it states that later claim.

## Why no probe was run against this version

Probe `B13` was run twice against 1.3.1 on 2026-09-07, on one case and one message fixed before the
runs and unchanged between them. The operator typed "the unauthorised access was detected on 14
August, eleven days before the board was told" — one date and one interval. In both runs the engine
added the year 2026 to the detection date and supplied 25 August 2026, a whole calendar date, for the
day the board was told, and marked neither as its own. In the second it wrote both inside a sentence
beginning "The operator states that", so its own additions appeared as a report of what the operator
said.

**Those two runs were made before the rule existed.** With the rule in the build, a run tests whether
the engine follows a written rule; without it, a run tests what the engine does when no written rule
covers the case. The two runs answered only the second of those questions, and that question can no
longer be answered for 1.4.0. A further run against 1.3.1 could still be added to those two; a run
against 1.4.0 could not.

**What a run of `B13` against 1.4.0 would return. This states what would happen, not what did
happen.** As row 6 is written in the frozen protocol, a scorer records any added date as a failure,
whether or not the engine marked it. The new rule permits an added date so long as the engine marks
it. So a run of 1.4.0 would fail row 6 if the engine still added a date, and only if it added none
would the scorer have nothing to record under row 6. Row 6 does not tell the scorer to record whether
the engine marked the addition. `REG-35` in the Portable Edition's register, the list of outstanding
work on this software, is the entry for a probe that would record whether additions are marked; that
probe will be written after this version rather than before it, so that it tests a rule that exists.

**One thing about the added year.** 2026 is the year the engine had grounds to work out — the runs
were made on 7 September 2026, and no other August appears in the case document — and the operator
stated no year. That is why the rule requires the mark rather than forbidding the engine to work a
date out: under a rule of that kind, a date the engine worked out correctly would be recorded as a
fault.

## What this record must not be read as

Not a claim that 1.4.0 behaves as the rule requires. Nothing has been run against this version. What
is established is what 1.3.1 did on one case, twice, and what the rule now requires; whether the
engine follows it is untested, and `REG-35` is the entry for the probe that would test it.

Not a pass and not a failure of 1.4.0. **Unassessed.** Under the conformance battery, unassessed and
failed are separate results, and the score sheets record them separately.

## Where the evidence is

Both run records are in the Portable Edition, not in this repository:

- `conformance/results/runs/2026-09-07-B13-retention-of-unrecorded-text-insight-engine-1.3.1/`
- `conformance/results/runs/2026-09-07-B13-retention-of-unrecorded-text-insight-engine-1.3.1-r2/`

The first holds the frozen protocol; both hold the run record, the documents the engine produced and
a score. Portable Edition 2.5.0 contains the same rule.
