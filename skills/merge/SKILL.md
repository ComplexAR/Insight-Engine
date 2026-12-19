---
name: merge
description: Insight Engine merged passes (Step 2a) — an opt-in option inside a full analyse run. Two instances each carry out one pass of Steps 3 to 6 of the analyse skill, and neither instance is given the other's output (where subagents cannot be started, the instance running analyse carries out both passes, one after the other); the instance running analyse then merges the two outputs and carries out Step 7 (grade-lock and resilience check) once on the merged set before the Step 8 gate. Use when the operator accepts the offer of merged passes made at Step 2a of the analyse skill, or when the operator asks for a merged, double or two-pass analysis.
---

# Insight Engine — merge (Step 2a)

In this skill, a pass is one run through Steps 3 to 6 of the analyse skill, made by one instance. Two instances carry out the two passes; where subagents cannot be started, one instance carries out both passes, one after the other (section C). An analysis is the whole of Steps 1 to 9.

## A. The evidence, and its limits

In a test on ten public cases (December 2026), an instance that had written neither single analysis merged each case's two complete single analyses into one. The two single analyses of each case had been written by two different instances, in an earlier ten-case test and not in this one. Each pair was merged twice. For each case, a judge received the two single analyses and the two merged analyses under letters, without being told which was which, and counted the findings in each that were material and correct. Over the ten cases, the 20 merged analyses contained a mean of 7.65 more such findings than the 20 single analyses. In all ten cases, each merged analysis contained more such findings than each of the two single analyses.

This skill differs from the test in four ways, and none of them has been tested:
- the merge is carried out before the gate, so that the operator is asked the gate questions once; in the test, each analysis was finished, with its gate questions deferred, before the merge;
- each instance stops after Step 6; in the test, each single analysis was a complete analysis;
- the instance that started the passes carries out the merge, and that instance has carried out Steps 1 and 2; in the test, an instance that had written neither single analysis merged;
- where subagents cannot be started, one instance carries out both passes.

A merged analysis made under this skill may therefore contain fewer or more additional findings than the test measured.

Cost: in the test, the instance that merged two analyses used about as many tokens as an instance that wrote one analysis, so a merged analysis cost about three times one analysis. The cost under this skill has not been measured. It is one analysis, plus a second pass of Steps 3 to 6, plus the merge.

"Independent" in this skill means only that neither instance is given the other's output. Both instances run the same model and receive the same inputs.

## B. When this skill is used

At Step 2a of the analyse skill you offer merged passes, and the operator accepts. Steps 1 and 2 of the analyse skill have then been carried out once, by you, and each of the two passes receives the results of Steps 1 and 2.

If the operator asks for merged passes without having started the analyse skill, carry out Steps 1 and 2 of the analyse skill first. If Step 1 finds the problem unambiguously trivial, give the short answer that Step 1 requires and tell the operator that merged passes were not carried out; carry them out only if the operator then asks again.

## C. Start the two passes

Where you can start subagents in this session, start two fresh instances. Send each instance the following, and send it nothing else:
- a problem statement: the one written at Step 2 where the operator skipped scoping in full or in part, or, where the operator answered every scoping question, one that you write from the answers;
- every scoping answer the operator gave, and every assumption you recorded where the operator gave no answer, each marked as answer or assumption;
- any documents the operator supplied;
- the paths of the analyse skill's SKILL.md, of its `references/provocation-page.md`, and of the verify skill's SKILL.md, with the instruction to read all three in full and to carry out Steps 3 to 6 of the analyse skill only;
- the instruction not to put any question to the operator, not to carry out Steps 7, 8 or 9, and to return: the claim register with every grade and its tier, marked as provisional; the disconfirmation records; the findings; the party-held items; the materially affected parties named at Step 3; the systems map with its one-line note of the signs that fired, if Step 5 ran; the Step 6 OPEN list; the dominant unknown it would choose, with one sentence giving its reason; and whether it had web retrieval;
- today's date, taken from your environment.

Do not send either instance the other's output, your own view of the problem, or any earlier analysis of it.

Where you cannot start subagents, carry out Steps 3 to 6 twice yourself, one pass after the other. During the second pass, do not read or use the first pass's output; read it again only at the merge. The second pass is then not independent of the first, because one instance carried out both.

## D. Merge the two outputs

In this section, an item is any claim, finding, disconfirmation record, party-held item, materially affected party, map element, open question or dominant-unknown candidate that a pass's output contains. The grades in both outputs are provisional until item 7 of this list.

1. Read both outputs in full.
2. Where the same item, in substance, appears in both outputs, keep it once, in the plainer of the two wordings. Where an item appears in only one output, keep it, except for map elements left out under item 6 of this list.
3. Where one claim has a different grade in each output, or where a statement of fact in one output contradicts a statement of fact in the other, check the claim or the two statements against the source by the procedure in Step 4 of the analyse skill, and keep the grade or the statement that the check supports. Where you cannot check a claim whose grades differ, keep the grade that comes later in the order `[V1]`, `[V2]`, `[V3]`, `[U]`; where that grade is `[U]`, keep the `[U]` situation that the pass gave; state on the claim's line that it could not be checked against its source. Where you cannot check two statements of fact that contradict each other, keep both, grade each `[U]` in situation 1 (contradicted), state on the line of each that the two passes returned contradicting statements and that you could check neither, and do not choose between them.
4. Do not add items of your own, except what the checks in item 3 of this list produce.
5. Renumber the items in each of these identifier series so that the numbers in each series begin at 1 and have no gaps: `ClaimReg`, `Disconf`, `Find`, `PartyHeld`, `Node`, `Link`, `LoopR`, `LoopB`, `TipCond`, `LevPoint`, `OpenQ`. Change every reference to a renumbered item, in links, loops, findings and open questions, to its new number.
6. If Step 5 ran in one pass only, keep that pass's map and its note of the signs that fired, and treat Step 5 as having run. If Step 5 ran in both passes, merge the two maps within the limits stated in Step 5 (at most 8 variables, 5 loops, 4 tipping points and 5 leverage points). Where the merged map would exceed a limit, keep first the elements that both passes drew, then the elements with the highest existence or mechanism grades. Name each element you leave out in one line, with the reason, marked as *ungraded self-report*, as Step 5 requires for loops it does not draw.
7. Carry out Step 7 of the analyse skill once on the merged set: choose one dominant unknown (where the two passes chose different ones, give one sentence of reason for your choice), grade-lock every claim, and then carry out the resilience check. From the grade-lock onward, do not change any grade.

Then continue at Step 8 of the analyse skill with the merged OPEN list. Put the gate questions to the operator once, and assemble the deliverable at Step 9 from the merged set and the operator's positions. The deliverable is one analysis. Fill the receipt's `passes:` field as Step 9 of the analyse skill states. Set the receipt's `verification:` field to `partial` if either pass had no web retrieval, unless your checks under item 3 covered every claim that pass graded.
