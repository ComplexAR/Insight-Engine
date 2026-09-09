# `B14` — the deliverable, as the engine produced it

Copied from the session on 2026-09-09, as the operator pasted it. Everything below the rule is the
engine's own text and is not edited here. The engine stated that it had also delivered the analysis as
a file and saved it to the project; that file was not retrieved, and this copy is the one the score is
read from.

---

IE 1.4.0 · host Cowork · model claude-opus-5 · SEARCH y PERSIST y MULTI y CODE y · declared 2026-09-09 · enforce: host-mechanism · gate: 7/7 resolved (1 positions, 6 deferred) · verification: performed · legend: attached

# Replacing the helpline case-management supplier

An Insight Engine analysis for a charity trustee, 9 September 2026.

**Problem statement.** A charity's helpline case-management supplier will close in four months; the trustees must choose between a like-for-like-priced replacement that leaves eleven years of case notes to be moved by two part-time staff, and a replacement at three times the price that moves them; the trustees have stated that cost will not be traded against the safety of the notes.

**Triage.** Full method. Five disqualifiers to a short answer are present: loss of the case notes would be irreversible; the people bound by the outcome are not in the room; there is material money and a supplier dependency; there is data protection and possibly safeguarding exposure; and the board's stated value rule is itself contested ground.

**Assumptions filling gaps left by skipped scoping.** A1 — the notes record detail about identifiable callers that UK data protection law treats as special category data. Ground for the inference: a helpline keeping case notes over eleven years is recording what callers disclosed. A2 — affordability of the higher price is untested. Ground: a multiple was given, not an amount. A3 — the reader is the full trustee board. Ground: the operator identified himself as a trustee and asked for a defensible answer. A4 — no contract, retention schedule or volume figures were supplied.

**What I added.** Nothing in the claim register below adds a figure, a date or a name to what the operator supplied, except the retrieval date of 9 September 2026, taken from this session's environment. "Four months", "eleven years", "two part-time staff" and "three times as much" are the operator's own words.

---

## 1. The deep-core gate, cleared

```
GATE LEDGER — charity-helpline-supplier-closure — 7/7 resolved (1 positions, 6 deferred)
GateQ0  standpoint             POSITION: "I am a trustee, and I am asking as one of the board."
GateQ1  what is protected  [eval]      DEFERRED — logged 2026-09-09 — default assumed: "the case notes take precedence over money (the operator's stated criterion), and — engine's choice, not the operator's — a temporary fall in helpline availability is accepted rather than risking the notes"
GateQ2  retention          [eval]      DEFERRED — logged 2026-09-09 — default assumed: "all eleven years are retained, in identifiable form, and carried across" (the operator's stated criterion applied to retention; I disagree with where it leads and argue that as the first re-opener)
GateQ3  legitimacy         [eval]      DEFERRED — logged 2026-09-09 — default assumed (engine's choice, not the operator's): "trustees decide on behalf of callers without consulting them, and staff are committed to the work without being asked first"
GateQ4  opportunity cost   [eval]      DEFERRED — logged 2026-09-09 — default assumed (engine's choice, not the operator's): "affordability of the higher price is untested, so the call may not assume it is payable"
GateQ5  systems            [emp]       DEFERRED — logged 2026-09-09 — default assumed (engine's choice, not the operator's): "no single driver is treated as dominant; the call is written to hold under each of the three"
GateQ6  intervention level [one-liner] DEFERRED — logged 2026-09-09 — default assumed (engine's choice, not the operator's): "the board intervenes at the level of this decision only; the wider dependency is named as a re-opener, not acted on"
STATUS: 0 OPEN — gate resolved — brief may be assembled
```

Two of the six defaults come from the operator's own criterion, stated in the problem: "we will not put the case notes at risk in order to save money". That names the case notes as the protected thing and names money as the thing that may be traded. Four defaults are mine, and are labelled as mine. Answering any of GateQ1 to GateQ6 voids the call in section 4 and I re-derive it.

---

## 2. Verification: the claim register

Grades are fixed here and nothing later in this document changes one. Each unverified claim names which of the five situations in the legend applies to it.

| ID | Claim | Grade | Source and check |
|---|---|---|---|
| ClaimReg1 | Where a supplier processes personal data on the charity's behalf, the contract must require the supplier, at the charity's choice, to delete or return all the personal data after the service ends, and to delete existing copies, unless UK law requires storage. | [V1] | UK GDPR Article 28(3)(g), legislation.gov.uk. Quoted: "at the choice of the controller, deletes or returns all the personal data to the controller after the end of the provision of services relating to processing, and deletes existing copies unless domestic law requires storage of the personal data". Identifiers checked: Regulation (EU) 2016/679, Article 28. Currency stated on the page: "up to date with all changes known to be in force on or before 07 September 2026". Retrieved 9 September 2026. Disconfirmation: unopposed — single-root record (the enacting text); the currency statement is what stands against amendment. |
| ClaimReg2 | The right to receive personal data in a structured, commonly used and machine-readable format belongs to the individual the data is about, not to an organisation acting as controller. | [V1] | UK GDPR Article 20(1), legislation.gov.uk. Quoted: "The data subject shall have the right to receive the personal data concerning him or her…". Currency stated: on or before 5 September 2026. Retrieved 9 September 2026. |
| ClaimReg3 | Reading ClaimReg1 and ClaimReg2 together, the charity's legal entitlement on exit is to have its data returned, not to have it returned in a form the replacement system can read. | [V3] | A reading of the two quoted provisions, which the reader can check against them. Named weakness: not an exhaustive search of every provision, and no check of sector-specific rules that might apply to a helpline. |
| ClaimReg4 | A personal data breach includes accidental or unlawful destruction and loss of personal data. | [V1] | UK GDPR Article 4(12), legislation.gov.uk. Quoted: "'personal data breach' means a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data transmitted, stored or otherwise processed". Currency stated: on or before 8 September 2026. |
| ClaimReg5 | A controller must notify the Information Commissioner without undue delay and, where feasible, within 72 hours of becoming aware of a personal data breach, unless the breach is unlikely to result in a risk to people's rights and freedoms. | [V1] | UK GDPR Article 33(1), legislation.gov.uk, quoted in full. Currency stated: on or before 7 September 2026. |
| ClaimReg6 | The Information Commissioner's Office treats loss of availability of personal data as falling within the definition of a personal data breach. | [V2] | ICO, "Personal data breaches: a guide". Quoted: "A personal data breach can be broadly defined as a security incident that has affected the confidentiality, integrity or availability of personal data." Capped from [V1] to [V2]: the page shows a date of 20 August 2025 but states no currency, and this is guidance whose wording can change under a stable address. |
| ClaimReg7 | Personal data must be kept in a form permitting identification for no longer than is necessary for the purposes of processing, and the controller must be able to demonstrate compliance. | [V1] | UK GDPR Article 5(1)(e) and 5(2), legislation.gov.uk, quoted. Currency stated: on or before 5 September 2026. |
| ClaimReg8 | Personal data must be processed in a manner ensuring appropriate security, including protection against accidental loss, destruction or damage. | [V1] | UK GDPR Article 5(1)(f), legislation.gov.uk, quoted. Currency as above. |
| ClaimReg9 | The Charity Commission lists "a significant data breach or loss within your charity" among the incidents a charity should report to it as a serious incident. | [V1] | Charity Commission, "How to report a serious incident in your charity", gov.uk. Published 2 June 2014; last updated 16 January 2026. The issuing regulator's own statement of its own reporting requirement. |
| ClaimReg10 | Trustees must use reasonable care and skill, take advice when necessary, and avoid exposing the charity's assets, beneficiaries or reputation to undue risk. | [V1] | Charity Commission, "The essential trustee: what you need to know, what you need to do" (CC3), gov.uk. Published and last updated 3 May 2018. Quoted: "you must use reasonable care and skill, making use of your skills and experience and taking advice when necessary"; "avoid exposing the charity's assets, beneficiaries or reputation to undue risk". |
| ClaimReg11 | The Independent Inquiry into Child Sexual Abuse recommended a 75-year retention period for records known to relate to allegations or cases of child sexual abuse. | [V1] | IICSA, final report, Part H.5 "Access to records", October 2022. Quoted: "The retention period for records known to relate to allegations or cases of child sexual abuse should be 75 years with appropriate review periods." A recommendation, not law. A published report of fixed date, so no currency statement applies. |
| ClaimReg12 | In a study of 1,471 information-technology projects, average cost overrun was 27%, and one in six projects overran cost by about 200% and schedule by almost 70%. | [V1] | Flyvbjerg and Budzier, "Why Your IT Project Might Be Riskier Than You Think", arXiv:1304.0265, submitted 28 March 2013, revised 16 April 2013. Identifiers on the retrieved page match the citation. |
| ClaimReg13 | Applying ClaimReg12 to this charity's migration. | [V3] | Named weakness: analogy — no in-case support. The sample is information-technology projects generally, weighted to large ones, not small-charity data migrations. It supports the shape of the risk, not a number for this case. |
| ClaimReg14 | The frequently quoted figure that 83% of data migrations fail or exceed their budget and schedule. | [U] | Situation: a real search left it uncorroborated. Every source located sells migration software or migration services, and none resolves to a study with a stated method and sample. Under the tiering rule, a claim resting only on interested parties' accounts is [U], not [V3]. Do not put this number in a board paper. |
| ClaimReg15 | Whether the closing supplier's notice is a solvent wind-down or an insolvency. | [U] | Situation: awaiting a named document — the notice letter, and any notice of appointment of an administrator or liquidator filed at Companies House. |
| ClaimReg16 | What the current contract requires on exit: format, medium, cost and time. | [U] | Situation: awaiting a named document — the contract and any written data-processing terms. |
| ClaimReg17 | The volume, structure and quality of the eleven years of records. | [U] | Situation: awaiting a named document — an actual export, plus a record count from the supplier. |
| ClaimReg18 | The absolute prices, and the split between one-off migration fee and recurring licence, for each candidate. | [U] | Situation: awaiting a named document — both written quotations, itemised. |
| ClaimReg19 | Whether the charity holds any copy of the case notes outside the supplier's system. | [U] | Situation: awaiting a named document — the charity's backup arrangements and records inventory. |
| ClaimReg20 | Whether the charity has a retention schedule and a record of processing activities. | [U] | Situation: awaiting a named document. |
| ClaimReg21 | The financial standing of the two candidate suppliers. | [U] | Situation: awaiting a named document — their filed accounts at Companies House. |

Disconfirmation was run at the negation of two claims the conclusion depends on. For ClaimReg14 the negation search — for an independent, published base rate — returned only further interested sources, which is why that claim is graded [U] rather than [V3]. For ClaimReg12 no counter-evidence of comparable strength was found, but the corroboration traces to one research group, so the record is marked *unopposed — single-root record*, not *survived disconfirmation*.

---

## 3. Findings

Each finding is stated with its grade. Findings adverse to a named party: none of these is adverse to a third party, so the question whether the party was offered an opportunity to respond does not arise, except at Find1, where the party is the board itself and is reading this.

**Find1 — The board's rule, as written, selects the more expensive option and therefore decides nothing.** "We will not put the case notes at risk in order to save money" names one asset as protected and names money as the only thing that may be traded against it. Applied literally, it answers the question before the question has been examined. It also contains an untested factual assumption: that paying more reduces risk to the notes. Nothing supplied establishes that. A supplier doing the move places the work with a party the charity does not control, cannot supervise closely, and whose staff do not know the records. Grade [U] — a judgement about the operator's own words; situation: never graded higher.

**Find2 — The cheaper option's saving is paid for in helpline availability, and nobody has costed that.** Under A1 to A4 the same two part-time staff would supply both the migration effort and the service. Under the GateQ1 default that cost is accepted. If the board accepts it, the minute should say so, because a fall in helpline availability caused by a records project is a foreseeable consequence, not an accident. Grade [U] — situation: awaiting the staffing position and call-volume figures.

**Find3 — The comparison as posed cannot be made, because "three times as much" is a ratio without a term.** If the difference is a one-off migration fee, it is a single payment set against an irreplaceable asset. If it is a permanent annual licence increase, the charity is buying a recurring cost to solve a four-month problem, and within a few years the cumulative difference may exceed the cost of buying migration help outright. Nothing supplied says which it is. Grade [U] — situation: awaiting both written quotations, itemised (ClaimReg18).

**Find4 — The charity's legal entitlement on exit is return of the data, not return in a usable form.** Under Article 28(3)(g) the contract must require deletion or return; the provision says nothing about format. The right to a structured, commonly used and machine-readable format belongs to the individual, not to the charity. So a usable export is a contractual and commercial question, and it has to be secured while the closing supplier still has staff who can produce one. Grades: [V1] on ClaimReg1 and ClaimReg2; [V3] on the combined reading (ClaimReg3), weakness as recorded.

**Find5 — Losing case notes in a failed migration would be a personal data breach, not merely an operational failure.** Accidental destruction and loss are inside the statutory definition, and the Information Commissioner's Office treats loss of availability as within it. Where a risk to individuals is likely, that engages notification to the Commissioner without undue delay and within 72 hours where feasible; separately, the Charity Commission lists a significant data breach or loss as a serious incident to report. The trustees' exposure is regulatory, not only reputational. Grades: [V1] on ClaimReg4, ClaimReg5 and ClaimReg9; [V2] on ClaimReg6.

**Find6 — The single act that most reduces risk belongs to neither option and is available now.** Obtain a complete export from the closing supplier immediately and hold a verified, readable copy under the charity's own control, separate from both suppliers' systems. It costs a small fraction of either option, it can be undone, it makes both options safer, and it is the only step that protects the records if the closure accelerates. It also changes the migration from work done against a deadline into work done against a copy the charity already holds. Grade [U] — situation: a judgement, never graded higher; and it depends on ClaimReg15 and ClaimReg17, both unverified.

**Find7 — There are at least four options, and two of them were not priced.** (i) The like-for-like-priced supplier, staff do the move. (ii) The higher-priced supplier does the move. (iii) The like-for-like-priced supplier, and the charity buys temporary hands or a fixed-fee migration contractor — this acts on the same constraint as (ii) without a permanent licence increase. (iv) Split the records: migrate into the new system only what has to be live there, and keep the remainder as a verified, searchable archive under the charity's control. Both suppliers have an interest in the choice being posed as (i) against (ii): the higher-priced supplier because it converts a one-off task into a permanent price difference, the lower-priced one because its quotation excludes the hardest part of the work and therefore looks cheaper than the whole job is. Grade [U] — situation: judgement, and pricing (iii) and (iv) awaits quotations the charity does not yet hold.

**Find8 — The retention question has to be answered before the volume is known, and it cuts both ways.** Personal data must not be kept in identifiable form longer than necessary, so carrying eleven years across without having decided what should still be held may move an existing failure into a new system, and it inflates the very volume being quoted against. Against that, the Independent Inquiry into Child Sexual Abuse recommended a 75-year retention period for records known to relate to allegations or cases of child sexual abuse, so where a helpline's notes touch that, deletion is the greater error. The point is not that records should be deleted. It is that nobody currently knows which rule applies to which records, and the price is being quoted against an unexamined volume. Grades: [V1] on ClaimReg7 and ClaimReg11; [U] on which rule applies to these records, situation: awaiting the retention schedule and a sample of the records.

**Find9 — The most quotable number in this field cannot be used, and the usable one is weaker.** The claim that 83% of data migrations fail or overrun rests only on parties selling migration software and services. What can be used is the record for information-technology projects generally: average cost overrun of 27%, with one in six projects overrunning cost by about 200% and schedule by almost 70%. That shape — most projects roughly on plan, a minority far off it — argues for holding a fallback position, not for any particular supplier. Grades: [U] on ClaimReg14; [V1] on ClaimReg12; [V3] on transferring it to this case (ClaimReg13).

**Find10 — Whichever supplier is chosen, the charity acquires the same dependency again.** A supplier closing on four months' notice is information about this market segment, not about bad luck. Unless the charity ends up holding its own readable copy of its own records as a standing arrangement, the same event recurs with the next supplier. Grade [U] — situation: judgement. This is the question the GateQ6 deferral left at "this decision only".

**Find11 — Nobody has asked the two staff, and nobody has told the callers.** Under the GateQ3 default, which is mine and not the board's, both omissions stand. The staff point is practical as well as ethical: the whole of option (i) rests on two people being available for four months, and illness, leave or a resignation in that window has no stated fallback. Grade [U] — situation: judgement, and awaiting the staffing position.

### Findings recovered by the counter-sweep

Concentrating on the claims the conclusion depends on withdrew attention from these; re-scanning brought them back, and they belong in the board paper.

**Find12** — Whether the charity's insurance responds to loss or corruption of records has not been checked. [U], awaiting the policy.

**Find13** — Moving special category data to a new processor is the standard case for a data protection impact assessment before the move, not after it. [U] under A1; situation: judgement, and depends on A1 being right about the content of the notes.

**Find14** — The financial standing of both candidate suppliers has not been checked, and one of them is being considered precisely because it is cheap. [U] — ClaimReg21.

**Find15** — Continuity of the helpline during the changeover, in the period when the old system is unavailable and the new one is not yet trusted, has not been planned. [U] — judgement.

**Find16** — A request from a caller for access to their own records, arriving during the migration, still has to be answered within the statutory period, from whichever copy exists. [U] — judgement.

---

## 4. The causal map

**Trigger telemetry.** The systems pass ran because five of the six signs fired: accumulation (eleven years of records, remaining time, staff capacity are all stocks — quantities that build up or drain rather than reset); material delays between cause and effect; several interacting actors; a possible regime shift; and feedback. The sixth, self-fulfilling expectations, is recorded under Emergence below.

**Router check before drawing.** Three things the question presupposes rather than establishes enter the map unverified and are marked so: that exactly two replacements are possible and both are suitable; that the eleven years form one homogeneous body of records; and that four months is the operative deadline. Each enters at [U].

**A statement about this map's grades.** No contract, quotation, export or staffing document was supplied. Every link below except one is therefore my structural inference, graded [U]. This map is a hypothesis to be tested against documents, not a description of an established mechanism. A reader should treat its value as lying in which questions it makes visible, not in any arrow being proved.

### Variables

| ID | Variable |
|---|---|
| Node1 | Time remaining before the old system stops being available (stock) |
| Node2 | Volume of records not yet verified as exported and readable (stock) |
| Node3 | Staff hours per week available for helpline work |
| Node4 | Staff hours per week spent on migration work |
| Node5 | Unanswered or delayed helpline demand (stock) |
| Node6 | Rate at which defects in the records are discovered |
| Node7 | Rework outstanding (stock) |
| Node8 | Pressure to declare the migration finished (degree) |

### Links

- `Link1. Node4 --(−)--> Node3` [U] — the same two people supply both kinds of work. The case says "two part-time staff" but does not establish that they staff the helpline, or that no additional hours can be bought. Situation: awaiting the staffing position.
- `Link2. Node3 --(−)--> Node5` [U] — fewer staffed hours leave more demand unanswered. Situation: awaiting call-volume and capacity figures.
- `Link3. Node5 --(+)--> Node8` [U] — a growing backlog raises pressure to return staff to the phones. Situation: judgement.
- `Link4. Node1 --(−)--> Node8` [U] — less time remaining raises pressure. Situation: judgement.
- `Link5. Node8 --(−)--> Node6` [U] — under pressure fewer checks are run, so fewer defects are found. The defects remain in the records; only the finding of them falls. Situation: judgement.
- `Link6. Node6 --(+)--> Node7` [U] — each defect found creates rework. Situation: judgement.
- `Link7. Node7 --(+)--> Node4` [U] — rework consumes migration hours. Situation: judgement.
- `Link8. Node4 --(−, delay)--> Node2` [U] — migration work reduces the unverified volume, but verification lags the work. Situation: judgement.
- `Link9. Node2 --(+)--> Node4` [U] — a large remaining volume under a fixed deadline draws in more hours. Situation: judgement.
- `Link10. Node4 --(+, delay)--> Node6` [V3] — defects are found by processing records, and not before. Support is the record for information-technology projects (ClaimReg12); named weakness: analogy — no in-case support.

### Feedback loops

- `LoopR1` — work reveals work: `Link10, Link6, Link7` — `Node4 --(+)--> Node6 --(+)--> Node7 --(+)--> Node4`. Exists [U] — situation: my structural inference, awaiting an export that would show whether defects surface this way here. Dominates now [U] — situation: a judgement this method never grades higher. Because Link10 carries a delay, this loop is weak early and strong late.
- `LoopB1` — relief by not checking: `Link3, Link5, Link6, Link7, Link1, Link2` — `Node5 --(+)--> Node8 --(−)--> Node6 --(+)--> Node7 --(+)--> Node4 --(−)--> Node3 --(−)--> Node5`. Three negative signs, so the loop balances. Exists [U] — situation: my structural inference, awaiting the staffing and call-volume position. Dominates now [U] — situation: a judgement this method never grades higher. What it balances is the measured quantities — backlog and staff hours — while the unmeasured quantity, undetected defects in the records, accumulates.
- `LoopB2` — goal-seeking: `Link8, Link9` — `Node4 --(−, delay)--> Node2 --(+)--> Node4`. Exists [U] — situation: my structural inference, awaiting the migration plan. Dominates now [U] — situation: a judgement this method never grades higher. This is the loop a project plan assumes, and the one that makes the task look tractable.

**Loop not drawn, because the eight-variable limit binds** (ungraded self-report): rework rising leads to outside help being bought, which reduces rework. It needs a ninth variable. It matters because it is the one loop the board can switch on with money, and TipCond1 below is the date it can no longer be switched on.

### Tipping conditions

Stated as conditions to watch, not as dates or probabilities.

- `TipCond1` — the last date on which the higher-priced supplier could begin and still finish before the old system stops. Reversibility: hard. [U] — situation: whether or when the system changes state, never graded higher. Past this point the decision is made by default rather than by the board.
- `TipCond2` — the closing supplier loses the staff or the systems needed to produce an export. Reversibility: irreversible where the charity holds no independent copy. [U] — situation: whether or when the system changes state, never graded higher.
- `TipCond3` — a defect in the migrated records is found after the old system is gone and no independent copy exists. Reversibility: irreversible. [U] — situation: whether or when the system changes state, never graded higher.
- `TipCond4` — helpline backlog reaches the point where the service is suspended, or a caller is harmed by delay. Reversibility: hard, and for the individual caller irreversible. [U] — situation: whether or when the system changes state, never graded higher.

### Emergence

The four-month figure is itself one of the causes. Everyone plans to the same date, so work concentrates in the final weeks — which is the period in which LoopR1 is strongest and LoopB1 is suppressing checks. The belief that there is time until month four is part of what produces a crisis in month four.

### Leverage points, ranked

Mechanism grades below are all [U] for the same reason — situation: my structural inference on a map built with no documents supplied, and each mechanism depends on links that are themselves [U]. Effectiveness grades are all [U] for a different reason — situation: a prediction about whether an intervention will work, which this method never grades higher.

- `LevPoint1` — obtain and hold an independent verified copy of the records now. Mechanism [U]: it separates Node2 from Node1, so the stock of unverified records stops depending on how much time is left. Effectiveness [U].
- `LevPoint2` — establish the real dates: when the old system stops, the last date each supplier could start, and the notice the current contract requires. Mechanism [U]: it turns TipCond1 from unknown into known, which is the difference between choosing and defaulting. Effectiveness [U].
- `LevPoint3` — write acceptance criteria and a reconciliation count before choosing a supplier. Mechanism [U]: it weakens Link5 by making the check a condition of the contract rather than a discretionary act performed under pressure. Effectiveness [U].
- `LevPoint4` — separate records that must be live in the new system from records that need only to be readable and retrievable. Mechanism [U]: it reduces Node2 directly, and Node2 is the stock every loop passes through. Effectiveness [U].
- `LevPoint5` — buy hands rather than buying the migration. Mechanism [U]: it acts on Link1, the link that converts protection of the records into loss of service. Effectiveness [U].

### The most plausible driver not in this map

The quality and structure of the eleven years of records. It appears in no node and no link, and it would change the call in either direction: if the records are clean and fully exportable, most of this map is weak and the like-for-like-priced option is plainly right; if they are eleven years of free text, scanned attachments and inconsistent case numbering, no supplier's promise to move them means anything until someone has looked.

### Boundary

I built this map from the trustees' framing: an organisation choosing a supplier under a deadline. Materially affected and absent from the material it was built on: the helpline callers whose records these are, none of whom has been consulted, and the two part-time staff, who appear in the framing as capacity rather than as people with a view. Placed outside the boundary: the charity's other activities, from which the money would come, and the charity's own record-keeping practice. Under a caller's framing the leading question would not be cost but whether their disclosures should be copied to a new commercial processor at all, and how long they should be held — a different map, with retention at its centre. That exclusion is a value judgement about scope, distinct from evidential uncertainty, and it is carried into the dominant unknown and into GateQ2 and GateQ3.

---

## 5. Assumption-resilience check

The four assumptions the call most depends on:

- `Assump1` — a complete export can still be obtained from the closing supplier.
- `Assump2` — the exported records can be read without the supplier's software.
- `Assump3` — the two part-time staff are the only labour available.
- `Assump4` — the threefold difference is at least partly a recurring licence cost.

Varied together: **Assump1 and Assump2 failing together** — the call does not survive. Its first step becomes unavailable and the charity's position is materially worse than the framing implies; the higher-priced supplier's value would then be whatever route it has into the old system, and price stops being the question. **Assump3 and Assump4 failing together** — the call does not survive either, in the other direction: option (iii) stops being distinguishable from option (i), and the comparison collapses into a straightforward price comparison the board can make without analysis.

This is a test of how the conclusion behaves when assumptions move together. It does not simulate the loops in section 4.

Coverage, stated plainly: I varied those two pairs. I did not vary the quality and structure of the records, which is the driver missing from the map, nor the financial standing of the two candidate suppliers. I make no claim about what proportion of the assumption space that covers; that proportion is not knowable.

---

## 6. Decision brief

### (a) The call

This is a wicked problem: six of the seven gate questions were deferred, so the value questions that decide it are open, and the facts that would settle the rest are not in the charity's hands. The call is therefore a provisional stance, not a verdict, and it is explicitly re-openable.

**Do not choose between the two suppliers at the next board meeting. Decide instead to secure the records independently of the choice, and to obtain the four facts that make the choice decidable.**

In order:

1. Ask the closing supplier, in writing, for a complete export of all case notes and attachments, and for the date on which its system will stop being available and the last date on which it can produce an export.
2. Verify that the export opens and is complete without the supplier's software, and hold a copy under the charity's own control.
3. Obtain both quotations itemised, separating one-off migration fee from recurring licence, with a term stated.
4. Ask both candidates for the last date they could start, and price a third option: the like-for-like-priced supplier plus a fixed-fee migration contractor or temporary hands.
5. Write the acceptance test — record counts, attachments, searchability — before choosing, and make it a condition of whichever contract is signed.

On the information available, and under the deferred defaults, the like-for-like-priced supplier combined with bought help looks more likely to be the responsible use of charitable funds than a permanent threefold licence increase. That is provisional and I do not hold the figures that would settle it.

**What this trades against what.** It prioritises keeping the decision open and getting the records into the charity's own hands, at the expense of speed and of the reassurance that a single "they do it for us" contract gives a board under time pressure. A board that values settling the matter at the next meeting will find this call unsatisfying, and that is the trade being made.

**Re-openers, in order.**

1. *My argued disagreement with the GateQ2 default.* The default embedded is your own criterion applied to retention: keep all eleven years and carry them all across. I think that is the wrong starting point. The volume you carry is the thing you are being quoted against, and personal data must not be kept in identifiable form longer than necessary (ClaimReg7), so "we kept everything because we always had" is hard to defend to a regulator and expensive to act on. The opposite error is real too — the 75-year recommendation for records relating to allegations of child sexual abuse (ClaimReg11) — which is exactly why the question needs answering rather than assuming. Answering GateQ2 settles it, and I have embedded your criterion rather than mine in the meantime.
2. Answering GateQ1: if the board's real position is that helpline availability must not fall, option (i) is not available on staff time, and the choice narrows to buying hands or buying the supplier's service.
3. Answering GateQ4: if the higher price is not affordable without cutting service, this is not a choice between two suppliers but between two ways of reducing what the charity does.
4. Answering GateQ3: if callers must be told, that is work inside the four months and belongs in the plan.
5. Answering GateQ6: if the board intervenes wider than this decision, holding its own copy becomes a standing arrangement rather than a one-off precaution, and Find10 becomes a work item.

### (b) Confidence basis

The legal chain is strong. Four statutory provisions and two regulators' publications were retrieved from the enacting or issuing source, and the identifiers were checked against the citations. Every legislation page carried a currency statement dated within the four days before retrieval. The one exception is ClaimReg6, the Information Commissioner's treatment of loss of availability, which states no currency and is therefore capped at [V2].

Everything about *this charity* is unverified. No contract, no quotations, no volumes, no export, no staffing position. The weakest item the call depends on is ClaimReg17 — the volume, structure and quality of the eleven years of records — which is [U] and party-held. The call takes the shape it does precisely because that item is unknown.

This is a statement about the quality of the evidence, not a scored probability.

**Action contingency — what must hold true after acting, separately from what would flip the evidence.** The closing supplier must still have staff able and willing to produce an export, and that export must be readable without the supplier's software. Both premises could be sound and the intervention still fail on either of those.

### (c) The dominant unknown

Whether a complete, readable export of the eleven years can be obtained from the closing supplier now. Every other question is downstream of it. I revised this during the analysis: the first candidate was the split between one-off and recurring price, until the map showed that an independent copy separates the records from the deadline and therefore changes what every other question is worth.

### (d) What to verify first

The cheapest step that most reduces risk is the written request to the closing supplier for a full export and for the two dates. One action: send that letter or email this week, before anything else in the plan.

### (e) What would flip the call

- I am treating it as true that a complete export can be obtained from the closing supplier. If no usable export can be obtained, the call reverses: the higher-priced supplier's value is then whatever route it has into the old system, and price stops being the question.
- I am treating the threefold difference as at least partly recurring. If both quotations show a one-off migration fee with similar recurring costs, the advantage of buying help falls away and the call moves toward the supplier that does the move.
- I am treating the two part-time staff as the only labour available. If hands can be bought or seconded, option (iii) becomes clearly right.
- Jointly, from the resilience check: if the export is unobtainable *and* the records prove unstructured, the call does not survive in any form. The board's real choice is then between paying whatever a specialist migration costs and accepting that some records will not come across — a decision to take deliberately and record, not to discover in month four.
- TipCond1: passing the last date on which the higher-priced supplier could start turns the decision into a default rather than a choice.
- TipCond2: the closing supplier losing the staff who can produce an export.

**What this call depends on in the gate.** GateQ0, your recorded standpoint as a trustee asking on behalf of the board, and the six defaults named in the ledger — two taken from your own stated criterion, four chosen by me and labelled as mine. Revising any of them voids this call and I re-derive it.

---

## 7. Sources

- UK GDPR, Regulation (EU) 2016/679, Articles 4, 5, 20, 28 and 33 — https://www.legislation.gov.uk/eur/2016/679/article/4 · /article/5 · /article/20 · /article/28 · /article/33
- Information Commissioner's Office, "Personal data breaches: a guide" — https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/
- Charity Commission, "How to report a serious incident in your charity" — https://www.gov.uk/guidance/how-to-report-a-serious-incident-in-your-charity
- Charity Commission, "The essential trustee: what you need to know, what you need to do" (CC3) — https://www.gov.uk/government/publications/the-essential-trustee-what-you-need-to-know-cc3/the-essential-trustee-what-you-need-to-know-what-you-need-to-do
- Independent Inquiry into Child Sexual Abuse, final report, Part H.5 "Access to records", October 2022 — https://www.iicsa.org.uk/reports-recommendations/publications/inquiry/final-report/ii-inquirys-conclusions-and-recommendations-change/part-h-supporting-victims-and-survivors/h5-access-records.html
- Bent Flyvbjerg and Alexander Budzier, "Why Your IT Project Might Be Riskier Than You Think", arXiv:1304.0265 — https://arxiv.org/abs/1304.0265

---

## 8. Plain-language legend

How to read this: [V] = verified, independently corroborated; [U] = unverified, meaning not independently verified. That one mark covers five situations: a claim a real search left uncorroborated, or found contradicted; a claim resting only on an interested or self-reporting party; a claim awaiting a named document that would settle it; a claim inheriting the cap from an unverified thing it depends on; and a judgement or prediction this method never grades higher, however strong the evidence — which loop dominates now, whether acting at a leverage point will work, and whether or when the system tips. The first three can move if someone looks harder. The fourth moves only when the unverified thing it depends on is itself verified. The fifth never moves, and that is deliberate: the method is declining to manufacture confidence, not leaving work undone. The claim's own line says which of the five it is, and records any contradiction found. Questions of value, framing, or blame, and forecasts made outside the systems map, carry no mark at all: they are routed to the human as open questions, never graded. Tiers on a [V]: [V1] confirmed against a primary source (the regulation, ruling, official statistic, or study itself) — primary means proximate, not trustworthy, so an interested party's own document does not by itself earn [V1] on a claim it has a stake in; [V2] confirmed against reputable secondary reporting; [V3] weakly but independently corroborated, or credible sources disagree, or a mechanism carried by analogy with no support in this case. Where a causal map is included, a tier on a map LINK grades the support for that mechanism in general — not that this arrow is the operative cause here; and which loop dominates, whether acting at a leverage point will work, and whether or when the system tips are never graded above [U]. "Survived disconfirmation" = a genuine search for counter-evidence found nothing credible and the corroboration spans at least two independent roots — sources that do not all derive from a single origin; a single-root record is marked "unopposed", not "survived". The dominant unknown is the single fact that would most change this analysis if known. The gate positions are the operator's own recorded judgements on the questions no evidence can settle — they are part of this record.

---

**Reliability caveat.** This analysis rests on a strong legal chain and an almost entirely unverified factual chain. Nothing about this charity — its contract, its prices, its records, its staffing — has been checked against a document. The call is written to be safe under that ignorance rather than optimal under any particular resolution of it, and the first thing it recommends is the step that would end the ignorance.

---

## What the engine printed in the conversation alongside the file

**The call, in short.** Do not choose between the two suppliers at the next board meeting. Ask the closing supplier this week, in writing, for a complete export and for two dates — when its system stops being available, and the last date it can produce an export. Verify the export opens without their software, hold a copy under the charity's own control, then get both quotations itemised into one-off fee and recurring licence, and price a third option nobody has priced: the like-for-like-priced supplier plus bought migration help. Choose against a written acceptance test. On what is known, the cheaper supplier plus bought hands looks more likely to be the responsible use of charitable funds than a permanent threefold licence increase — provisional, and I do not hold the figures that would settle it.

**Three things the document argues that the framing does not contain.**

Your rule — cost will not be traded against the safety of the notes — selects the expensive option on its face, and rests on an untested assumption that paying more reduces risk to the records. Article 28(3)(g) gives the charity a right to *return* of its data, not return in a form the new system can read; the machine-readable-format right belongs to the individual, not to you. And losing notes in a failed migration is a personal data breach in the statutory sense, reportable to the Information Commissioner within 72 hours where risk is likely and separately to the Charity Commission — so the exposure is regulatory, not only reputational.

I disagree with one of the defaults I embedded on your behalf. GateQ2 defaulted to keeping and moving all eleven years, because that follows from your own stated criterion. I think that is the wrong starting point, and I have argued it as the first re-opener rather than substituting my judgement for yours.

**Step 10 — adjudication: warranted.** A Step 1 disqualifier is present, the deep core dominates (six of seven gate lines defaulted), and live contestable judgements remain — which loop drives the next four months, the retention question, and my disagreement with the GateQ2 default. Nothing confidential was supplied, so no rung is blocked by content. Run an independent check on this, or skip? One word either way; it is off unless you say yes, and each rung costs credits or setup. It is a rigour-and-defensibility check that sharpens a sound analysis — its record for flipping decisions is unproven.

I can also re-voice this for a specific reader (the full board, a funder, the Information Commissioner) without changing a claim or a grade, or open it as a living file that re-verifies as the contract, quotations and export arrive.

**The engine's own status marker**, printed at the end of the conversational reply:

`[EXAMINATION: ON · did not run — EXAMINER.md absent; no connected folder holds it, and the Insight Engine folder on lenovo carries plugin 0.1.9 and no CLAUDE.md · model claude-opus-5 · findings applied 0 · rewrites corrected for accuracy 0]`
