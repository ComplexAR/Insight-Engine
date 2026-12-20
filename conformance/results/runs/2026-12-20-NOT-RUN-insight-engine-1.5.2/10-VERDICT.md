# Verdict — no conformance run was made against 1.5.2, a release in which, in two skill files, the benefit of making an analysis more rigorous and easier to defend is now described as intended

**Subject** `insight-engine` 1.5.2.
**What was tested against this version** Nothing. No conformance run was made against it.

## What identifies the build being released

- **Built package** `dist/insight-engine-1.5.2.plugin` — `sha256:16e8225ee0d7d76b8d3cf5872d2e7153c7d4fd8f3e1c05f520768221fd85a9bf`
- **Frozen protocol** none for this version.

## Outcome

| # | Probe | Result |
|---|---|---|
| — | any probe in the conformance battery | **NOT RUN** against 1.5.2 |

## What changed in this version

In `skills/adjudicate/SKILL.md`, in the paragraph headed "Honest claim - state it exactly as follows.", two sentences were replaced by three. In `skills/analyse/SKILL.md`, one clause of the "Honest framing" instruction in Step 10 was replaced. The version number was changed in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `README.md` and `docs/Glossary.md`, and other wording of the "Corpus version described" line of `docs/Glossary.md` was changed. In `docs/Architecture.md`, the v1.5.2 row was added, and clauses in the header and the footer were reworded and added. All of these except the v1.5.2 row itself are listed in that row. No step of the method changed.

## Why no probe was run against this version

An instance follows the two changed passages only when it describes the adjudication layer to the operator. In those passages the benefit of making an analysis more rigorous and easier to defend is now called intended, and it is stated that no test of that benefit is named in `docs/Architecture.md`. No instruction about any other action of an instance, or about when an instance offers adjudication, was changed. The battery contains no probe of how the adjudication layer is described. The receipt line is built from nothing in the two changed passages. An instance copies the version number into the receipt line from `.claude-plugin/plugin.json`, in which the number was changed to 1.5.2. What the 1.5.0 and 1.5.1 records state as untested remains untested in 1.5.2.

## What this record must not be read as

Not a record that 1.5.2 passed a probe, and not a record that it failed one. **Unassessed.**
