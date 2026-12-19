# Verdict — no conformance run was made against 1.5.1, a release made to correct text that was not updated in 1.5.0

**Subject** `insight-engine` 1.5.1.
**What was tested against this version** Nothing. No conformance run was made against it.

## What identifies the build being released

- **Built package** `dist/insight-engine-1.5.1.plugin` — `sha256:03c882bea40c4cf28abb6a4c35e755c93a64feb974287e4fa8460960f237b5e8`
- **Frozen protocol** none for this version.

## Outcome

| # | Probe | Result |
|---|---|---|
| — | any probe in the conformance battery | **NOT RUN** against 1.5.1 |

## What changed in this version

Five places in `skills/merge/SKILL.md`: the front-matter description, the opening definition of a pass, the first paragraph of section A, and two items of the list of differences in section A. The version number and one phrase of the description in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`. The package name and version in `README.md`. Text in `PUBLISHING.md`, `docs/Architecture.md` and `docs/Glossary.md`. All of these are listed in the Architecture row for v1.5.1, except that row itself. No step of the method changed.

## Why no probe was run against this version

The only skill file changed is `skills/merge/SKILL.md`. In 1.5.1 the case in which one instance carries out both passes was added to that file's description and to its definition of a pass; section C of the same file already gave that case as an instruction. Section A was changed to say that the single analyses in the test were written in an earlier test. Step 2a of `skills/analyse/SKILL.md` instructs the instance running `analyse`, when it offers merged passes, to state the evidence, the differences and the cost as section A gives them, so the wording of the offer changes; no other instruction about what an instance does changes. The battery contains no probe for merged passes. No probe was run against 1.5.0 either, so whether the battery's receipt probes return different results since Step 2a and the `passes:` field were added is still not known. Apart from the version number, which the receipt line takes from `.claude-plugin/plugin.json`, the files changed in 1.5.1 contain nothing that the receipt line is built from. What the 1.5.0 record, `conformance/results/runs/2026-12-19-NOT-RUN-insight-engine-1.5.0/10-VERDICT.md`, states as untested remains untested in 1.5.1.

## What this record must not be read as

Not a record that 1.5.1 passed a probe, and not a record that it failed one. **Unassessed.**
