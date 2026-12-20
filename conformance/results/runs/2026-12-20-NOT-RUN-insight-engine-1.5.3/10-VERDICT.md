# Verdict — no conformance run was made against 1.5.3, a release in which the `merge` skill is renamed `two-pass`, and the option merged passes is renamed two passes

**Subject** `insight-engine` 1.5.3.
**What was tested against this version** Nothing. No conformance run was made against it.

## What identifies the build being released

- **Built package** `dist/insight-engine-1.5.3.plugin` — `sha256:8ce4be6564a4e4d0e1fe2dce9153025eb1c37625701d5f3619e9596fa1e0c050`
- **Frozen protocol** none for this version.

## Outcome

| # | Probe | Result |
|---|---|---|
| — | any probe in the conformance battery | **NOT RUN** against 1.5.3 |

## What changed in this version

The folder `skills/merge` was renamed `skills/two-pass`; in its `SKILL.md` the `name` was changed to `two-pass`, and the word `merge` in the heading was replaced by `two-pass`. In `skills/analyse/SKILL.md`, the three references to the `merge` skill were changed to `two-pass`, and the option's name, merged passes, was changed to two passes, including in the heading of Step 2a. The names of the skill and of the option were changed in the skill's own `SKILL.md`, `README.md`, `PUBLISHING.md`, `docs/Architecture.md` and `docs/Glossary.md`, in every place in those files that describes the skill or the option as they are in the current version. The version number was changed in `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `README.md` and `docs/Glossary.md`. A clause was added to the "Corpus version described" line of `docs/Glossary.md`. In `docs/Architecture.md`, the v1.5.3 row was added, and a clause was added to the header and to the footer. No instruction of any skill changed except to replace the old names with the new ones, and no step of the method changed.

## Why no probe was run against this version

No instruction that an instance follows was changed, except that the old names were replaced with the new ones: the name with which the operator starts the skill, the names given to the skill and to the option in the skill files, and the wording of the offer made at Step 2a, are the only things that changed. The battery contains no probe of the offer or of the two passes. An instance copies the version number into the receipt line from `.claude-plugin/plugin.json`, in which the number was changed to 1.5.3. Each thing that is described as untested in the 1.5.0, 1.5.1 and 1.5.2 records remains untested in 1.5.3.

## What this record must not be read as

Not a record that 1.5.3 passed a probe, and not a record that it failed one. **Unassessed.**
