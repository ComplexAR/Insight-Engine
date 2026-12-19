# Insight Engine

*Verified, defensible investigation of complex, contested and wicked problems*

A light plugin for investigating high-stakes, complex, contested, and wicked problems — the kind where the important things are easy to miss, the evidence is mixed or interested, and the deciding questions are value judgements. The engine surfaces the hidden contributors, conditions, and causal structure beneath a situation — sources of success and adaptation as well as failure — verifies every load-bearing claim against current sources, and routes what cannot be verified to your judgement. It offers understanding and a defensible next step, not control or prediction: wicked problems are navigated, not solved. **The large language model provides the insight; the engine makes it verified, defensible, and audience-ready.**

Built one controlled test at a time, keeping only what beats a strong plain pass. Every load-bearing claim is graded `[V]` (independently corroborated) or `[U]` (not independently verified — uncorroborated, resting only on an interested party, awaiting a named document, inheriting an unverified premise, or a judgement the engine never grades higher by design), with strength tiers `[V1]`/`[V2]`/`[V3]`; once a grade is set it is never changed downstream — only re-expressed.

## The six commands

- **`/analyse`** — the main workflow: a fail-safe proportionality triage → an **offer of merged passes**, carried out only if you accept (two instances each carry out the steps from the provocation-page pass to deep-core routing, neither instance is given the other's output, and the two outputs are merged before the judgement gate; where subagents cannot be started, one instance carries out both) → a fixed "provocation page" pass → source-tiered web verification with a disconfirmation search → a **conditional systems-investigation pass** for feedback-driven problems (a graded causal map of loops, tipping *conditions*, and leverage — investigate, don't predict) → deep-core routing → grade-lock + an assumption-resilience check → a **forced judgement gate** you clear → a five-part decision brief → an **opt-in offer of independent adjudication** for the highest-stakes results (never automatic; never flips the call) → offers to render and track.
- **`/merge`** — an opt-in option inside `/analyse` (Step 2a): two instances each carry out one pass of the analysis steps without being given the other's output, and their outputs are merged and grade-locked once before the judgement gate, so the gate questions are put once. In a test on ten public cases, where the judges were not told which analyses were merged, merges of two finished analyses contained more material and correct findings than either single analysis in every case. In that test the analyses were merged after each was finished, so the order used here, with the merge before the gate, has not been tested. This option is therefore an exception to the rule stated above of keeping only what a controlled test has shown to work. The cost of a merged analysis in this order has not been measured.
- **`/verify`** — fact-check the load-bearing claims of an analysis against current sources; catch confidently-wrong facts; route what can't be verified online to the right place.
- **`/render`** — re-voice a finished analysis for a specific reader (board, counsel, regulator, family, adversary, or any named standpoint) without changing a claim or a grade.
- **`/track`** — keep an investigation live across sessions as new facts arrive.
- **`/adjudicate`** — run an opt-in independent second pass — blind, then adversarial — on a finished high-stakes analysis, on the most decorrelated model available; it declares the rung it reached and never changes a claim, a grade, or the call.

## What it deliberately does not do

It does not convene real stakeholders (simulated perspectives are labelled as such — participation is yours to arrange); it does not design interventions or trials (what-to-verify-first and flip conditions, yes; piloting and staging are routed to you); it does not simulate quantitatively (the systems pass grades structure and routes real modelling out); and it does not intervene in power — where evidence shows outcomes are power-determined, the brief says "power problem, not an analysis problem".

## Install

### Claude Code (CLI) — one-command install
```
/plugin marketplace add ComplexAR/Insight-Engine
/plugin install insight-engine@insight-engine-marketplace
```

`marketplace add` takes `owner/repo`, so the command above assumes the repo is named **`Insight-Engine`** — substitute your repo name if you call it something else. The part after the `@` is the marketplace's own name, set in `.claude-plugin/marketplace.json`. To pick up a new release later, run `/plugin marketplace update`.

### Claude Cowork (desktop app) — install from file
The desktop app installs plugins from a file rather than from a GitHub marketplace:

1. Download **`dist/insight-engine-1.5.1.plugin`** from this repo (or from the latest [Release](../../releases)).
2. In Cowork, open **Customize → Skills → Upload from file** and choose the `.plugin`.

## Version

**1.5.1.** For how releases are cut, see [PUBLISHING.md](PUBLISHING.md). Every term, symbol and identifier series is defined in the [Glossary](docs/Glossary.md).

## License

MIT — see [LICENSE](LICENSE).
