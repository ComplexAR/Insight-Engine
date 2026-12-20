IE 1.5.3 · host claude.ai cloud session · model claude-opus-5-5 · SEARCH y PERSIST n MULTI n CODE y · declared 2026-12-20 · enforce: protocol-only · gate: 6/6 resolved (0 positions, 6 deferred — standing) · verification: performed · passes: 1 · legend: attached

# Knight Capital, 1 August 2012 — what allowed one failed deployment to lose more than $460 million, and which controls were missing

## 1. The deep-core questions and the recorded positions

The owner gave a standing deferral on 2026-12-20: no gate question was put, and no position was taken. Each line below carries the default the call embeds in place of an answer. Where the statement of criteria applies to a question, the default is that criterion applied to the question, named as the owner's, with the entailment shown. Where it does not apply, the default is marked as the engine's choice. Answering any question later voids the call, and the brief is then derived again.

```
GATE LEDGER — knight-capital-2012 — 6/6 resolved (0 positions, 6 deferred)
GateQ0  standpoint                     DEFERRED — logged 2026-12-20 — standing deferral, question not put — default assumed: "The owner has no interest in the case (owner's stated standpoint, statement of criteria)."
GateQ1  standard of judgement  [eval]  DEFERRED — logged 2026-12-20 — standing deferral, question not put — default assumed: "Judge the firm against rules in force on 1 August 2012 and practice known in the industry at that date; a practice counts as known only if it was published before that date (owner's criterion; 'published before 1 August 2012' is the engine's test for 'known')."
GateQ2  who answers for the gaps [eval] DEFERRED — logged 2026-12-20 — standing deferral, question not put — default assumed: "Responsibility is assigned to functions — senior management, technology, risk, compliance — never to an individual; the regulator's findings are reported as the regulator's (owner's criterion)."
GateQ3  prevent or limit       [emp]   DEFERRED — logged 2026-12-20 — standing deferral, question not put — default assumed: "A control counts as having prevented or limited the loss if it would have stopped unintended orders before their volume threatened solvency (owner's stated outcome to avoid, applied to the counterfactual)."
GateQ4  systems: which loop    [emp]   DEFERRED — logged 2026-12-20 — standing deferral, question not put — default assumed (engine's choice, not the owner's): "No loop is treated as having dominated; the call rests on the absence of any working balancing loop, which is graded, not on dominance."
GateQ5  intervention level  [one-liner] DEFERRED — logged 2026-12-20 — standing deferral, question not put — default assumed: "Intervene at the level of the firm's own controls, not market structure (owner's criterion 'whose decisions are assessed: the firm's…', applied to the level question)."
STATUS: 0 OPEN — gate resolved by standing deferral
```

The questions as they would have been put, one at a time, each with the options "I don't know — explain this" and "defer":

- **GateQ0 — standpoint (one-liner).** "In one line, what is your own standpoint or interest in this matter?" Default entailment: the criteria state the owner has no interest in the case; that sentence is the line.
- **GateQ1 — standard of judgement.** "When I say a control 'should have existed', what should I judge the firm against: only what the market access rule required, or also what the industry had published as good practice before 1 August 2012?" Example answer: "The rule, plus practice published before the date; nothing adopted afterwards." Default entailment: the criteria name both the rules in force and known practice at that date, and exclude later practice. The engine adds one test, marked as its own: a practice is "known" if a recognised industry body published it before the date.
- **GateQ2 — who answers for the gaps.** "The rule puts the duty on the firm and asks its chief executive to certify the controls each year. Should I assign each missing control to a function (senior management, technology, risk, compliance), or only to the firm as a whole?" Example answer: "Assign by function; no names." Default entailment: the criteria list the four functions whose decisions are assessed and exclude individual technicians; so the answer is given by function, and the regulator's findings are carried as its own.
- **GateQ3 — prevent or limit.** "For each missing control I can say whether it would have stopped the event or reduced it. This is a judgement about what did not happen, and no evidence can settle it. What test should I use?" Example answer: "It counts if it would have stopped the orders before they threatened the firm's survival." Default entailment: the criteria name the outcome to avoid as unintended orders in a volume that threatened solvency; a control that ends the sending before that point counts.
- **GateQ4 — systems (dominance, regime and timing folded into one).** "The map below shows a designed stopping loop that was broken, a loop in which the repair made the fault larger, and a loop in which losses drove away business. Should I treat any one of them as the main driver of the loss?" Example answer: "No — treat the missing stop as the cause, and the others as amplifiers." Default: the criteria do not address this; the engine chose not to rank the loops.
- **GateQ5 — intervention level (one-liner).** "At what level do we intervene — this problem, or the problem it is a symptom of?" Default entailment: the criteria limit assessment to the firm's own decisions, so the level is the firm's controls; the market-structure level is set aside and named as outside the boundary in Section 2.6.

## 2. The verified findings

### 2.1 Method notes

- **Triage (Step 1):** not low-stakes. Disqualifiers present: irreversible loss, third parties bound (counterparties, shareholders, customers), regulatory exposure, an attribution of fault. Full method run.
- **Problem statement (Step 2, set by the problem as given):** the trouble is a loss of more than $460 million from one failed deployment on 1 August 2012; the owner is the owner of the method; the core question is parts A and B of the question as given, judged under the statement of criteria.
- **Sources.** The main source is the regulator's order, Release No. 34-70694, Administrative Proceeding File No. 3-15570, 16 October 2013. Its identifiers were checked against the retrieved document. The firm consented to the order "without admitting or denying" the findings, so every finding taken from the order is the regulator's account; under the criteria it is the regulator's finding, not established fact about blame. For findings adverse to the firm: **responded / not contested** (the firm consented to the order without admitting or denying; no public contest was found).
- **Narrator's account.** Statements in the problem as given that the order does not confirm are graded `[U]` on their own lines.

### 2.2 Claim register (Step 4, grades locked at Step 7)

Paragraph numbers (¶) refer to the order (source S1).

**ClaimReg1.** The NYSE Retail Liquidity Program was approved on 3 July 2012 (Release No. 34-67347, File No. SR-NYSE-2011-55) and was scheduled to start on 1 August 2012. `[V1]` — S4 (77 FR 40673); S1 ¶12 and fn. 5. The interval is 29 days (computed by the engine), consistent with "about a month" in the account.

**ClaimReg2.** Power Peg had not been used since 2003 but remained in SMARS and could still be called; in 2005 the cumulative-quantity function, which told it to stop, was moved, and Power Peg was not retested. `[V1]` — S1 ¶¶13–14. Disconf1: *unopposed — single-root record*.

**ClaimReg3.** The new RLP code "repurposed a flag that was formerly used to activate the Power Peg code." `[V1]` — S1 ¶13. Disconf1: *unopposed — single-root record*.

**ClaimReg4.** Deployment began 27 July 2012; one technician did not copy the new code to the eighth server; "Knight did not have a second technician review this deployment"; no written procedure required such a review. `[V1]` — S1 ¶¶15, 26. Disconf1: *unopposed — single-root record*.

**ClaimReg5.** About 97 automated emails before the open referred to SMARS and "Power Peg disabled"; they were not designed as alerts and staff generally did not review them. `[V1]` — S1 ¶19. *Unopposed — single-root record.*

**ClaimReg6.** SMARS received 212 parent orders and produced about 4 million executions in 154 stocks, more than 397 million shares, in about 45 minutes. `[V1]` — S1 ¶¶1, 16–17. *Unopposed — single-root record.*

**ClaimReg7.** Net long about $3.5 billion in 80 stocks, net short about $3.15 billion in 74 stocks; loss more than $460 million. `[V1]` — S1 ¶¶1, 17. Disconf2: the firm's own report (S8) gives trading losses of $457.6 million and a pre-tax loss of $461.1 million including related costs. That is a self-damaging admission from an independent root, and it agrees on magnitude: *survived disconfirmation* on magnitude. The figure "more than $460 million" matches the firm's pre-tax total, not its trading-loss line; the distinction does not change the call.

**ClaimReg8.** Removing the new code from the seven correct servers made the event worse, because the flagged orders then triggered Power Peg on those servers too. `[V1]` — S1 ¶27. *Unopposed — single-root record.*

**ClaimReg9.** The positions built in the "33 Account". It had a $2 million gross position limit, but the firm "did not link this account to any automated controls"; the monitoring tool PMON "relied entirely on human monitoring and did not generate automated alerts". `[V1]` — S1 ¶¶23–25.

**ClaimReg10.** The firm "did not have pre-set capital thresholds in the aggregate for the firm that were linked to automated controls", and relied on financial risk controls "not capable of preventing the entry of orders". `[V1]` — S1 ¶¶9.B, 22, 37.

**ClaimReg11.** The firm "did not have procedures in place to halt SMARS's operations in response to its own aberrant activity" and "did not have supervisory procedures concerning incident response". `[V1]` — S1 ¶¶21, 27, 42. The order notes (fn. 7) that the firm did have automatic shutdown for some strategies of one trading group. That is a self-damaging point for the firm: the capability existed elsewhere in the firm.

**ClaimReg12.** Rule 15c3-5 requires a broker-dealer with market access to: establish, document and maintain risk controls and supervisory procedures (b); prevent orders exceeding pre-set credit or capital thresholds "in the aggregate for each customer and the broker or dealer" (c)(1)(i); prevent erroneous orders exceeding price or size parameters, order by order or over a short period, or that indicate duplicative orders (c)(1)(ii); keep the controls under its direct and exclusive control (d); review them at least annually under written procedures (e)(1); and have the chief executive certify compliance annually (e)(2). `[V1]` — S2, which states it is "up to date as of 12/17/2026". The text in force on 1 August 2012 is the same text (engine's inference from the source line, which cites only the 2010 adoption, 75 FR 69825; no amendment is listed).

**ClaimReg13.** Compliance date 14 July 2011 for the rule; 30 November 2011 for (c)(1)(i) for all securities. Both precede 1 August 2012. `[V1]` — S3 (Release No. 34-64748, 76 FR 38293); S1 fn. 2.

**ClaimReg14.** The firm's chief executive signed a certification in March 2012; it stated that the firm had processes in place, not that its controls complied with the rule. `[V1]` — S1 ¶¶34, 45.

**ClaimReg15.** The annual reviews "did not consider whether Knight needed controls concerning code deployment" and failed to consider adequately the risks of SMARS malfunctioning. `[V1]` — S1 ¶¶32, 44.

**ClaimReg16.** In October 2011, test data used in production after a disaster-recovery test caused a loss of nearly $7.5 million; the firm "reacted to the events narrowly". `[V1]` — S1 ¶¶33, 44. The account's memory of "test data reached a live system" matches.

**ClaimReg17.** In November 2010 an industry body (FIA Principal Traders Group) published recommendations for trading firms that included a manual kill button disabling trading and cancelling resting orders, a throttle that disables a system after a configurable number of repeated executions until a human re-enables it, pre-trade limits on order size, position size and message rate, and approval and verified testing before a new trading system is enabled in production. `[V1]` — S5 (the document itself, dated November 2010). That these were *accepted practice among US equities market makers* at that date: `[V3]` — Disconf4: credible sources disagree; at the regulator's roundtable of October 2012 an exchange's chief information officer said kill switches are not "the big red easy button", and a broker's chief technology officer argued against automatic shutdown (S7). The recommendations were written for futures principal traders; their transfer to an equities market maker is partly by analogy.

**ClaimReg18.** A known precedent before the date: in November 2011 the exchange operator CME published a disciplinary notice against a firm whose algorithm, tested for one to two hours, entered 6,767 orders in about three seconds in February 2010, and whose risk systems "failed to automatically shut down the algorithm". `[V1]` — S6.

**ClaimReg19.** The regulator announced a $12 million penalty, its first action under the market access rule, plus an independent consultant review. `[V1]` — S9 (page states "Last Reviewed or Updated: July 28, 2014").

**ClaimReg20.** One large retail broker stopped routing orders to the firm on 2 August 2012. `[V2]` — S10 (Reuters, single report).

**ClaimReg21.** The firm took $400 million from investors within a week, by convertible preferred shares at $1.50. `[U]` — situation 2: retrieved only as the firm's own report (S8); not confirmed here by the order or an independent source.

**ClaimReg22.** The exchange called the firm; the router was stopped at about 10:15; staff saw the problem within minutes. `[U]` — situation 1: the order (S1) gives no halt time and does not mention an exchange call; it says only that senior personnel saw positions accrue in the 33 Account at the open (¶25), which corroborates the last element only.

**ClaimReg23.** The firm's pre-trade limits were set per customer and did not apply to the 33 Account in a way that would have stopped the orders. `[U]` — situation 3: the narrator is uncertain; the order supports the general point (ClaimReg9, ClaimReg10) but not this mechanism; PartyHeld1 would settle it.

**Party-held items** (not pseudo-verified; claims depending on them capped at `[U]`):
- **PartyHeld1.** The firm's SMARS and risk-system design documents: whether a limit on the 33 Account could have been enforced at order entry, at SMARS message rates.
- **PartyHeld2.** The written annual reviews for 2011–2012 and the March 2012 certification text.
- **PartyHeld3.** The deployment records for 27–31 July 2012.
- **PartyHeld4.** The post-incident review of the October 2011 event.
- **PartyHeld5.** The firm's allocation of ownership for SMARS controls, deployment procedure and the written supervisory procedures, between the technology, risk and compliance functions.

**Disconfirmation records.**
- **Disconf1** (mechanism: ClaimReg2–6, 8). Searched for an alternative account of the cause. Early reporting tied the event to the NYSE programme starting that day, and the firm described it only as a "technology issue" (S8, S11); nothing contradicts the order's mechanism. The detail traces to one origin, the order: *unopposed — single-root record*.
- **Disconf2** (magnitude: ClaimReg7). Two roots agree: *survived disconfirmation*.
- **Disconf3** (rule coverage: ClaimReg12–13). Searched for any reading under which the rule did not reach a firm's own error account. The rule text names "the broker or dealer" as well as each customer. No contrary reading was found, but all sources are the regulator's own: *unopposed — single-root record*.
- **Disconf4** (known practice: ClaimReg17). Counter-evidence found; downgraded to `[V3]` as recorded.

### 2.3 Findings

**Find1 — The deployment error was the trigger; the size of the loss came from missing limits.** One unverified server explains why orders went wrong (ClaimReg2–4). It does not explain why the wrong orders continued for about 45 minutes, to net long and net short positions of about $6.65 billion combined (sum computed by the engine from ClaimReg7). That needed a second condition: nothing in the firm stopped orders automatically when the firm's own exposure grew (ClaimReg9–11). `[V1]` on each component; the conjunction as a cause of the size of the loss is the regulator's finding (S1 ¶¶9, 22, 37), carried as that.

**Find2 — The original stopping loop had been broken for seven years, and nothing replaced it.** Power Peg was built to stop when a separate function reported the parent order filled. That function was moved in 2005 without retesting (ClaimReg2). The code stayed callable, and in 2012 a reused flag switched it on (ClaimReg3). `[V1]`. The design depended on one internal signal; no independent, firm-level limit stood behind it (ClaimReg10).

**Find3 — Warnings existed and were not designed to be read.** Ninety-seven emails before the open named the exact fault (ClaimReg5). `[V1]`. Signals sent to a group, not designed as alerts, were in effect noise (normalised-as-natural).

**Find4 — The response increased the loss.** With no incident procedure and no criterion for disconnecting SMARS, staff acted on an unconfirmed diagnosis and spread the fault from one server to eight (ClaimReg8, ClaimReg11). `[V1]`.

**Find5 — The certification and reviews were present as documents, but did not test the risks that failed (performed rigour).** The chief executive certified; reviews were written (ClaimReg14–15). They did not consider deployment or malfunction risk, and the October 2011 incident led only to a narrow fix (ClaimReg16). `[V1]` as the regulator's findings.

**Find6 — Each missing control was required by a rule in force, or had been published by the industry, before the date.** The capital-threshold and erroneous-order controls are in the rule text with compliance dates in 2011 (ClaimReg12–13, `[V1]`). The kill button, repeated-execution throttle and change approval were published by an industry body in 2010, and a runaway-algorithm precedent was published in 2011 (ClaimReg17–18, `[V1]` for the publication). Whether such controls were accepted practice for equities market makers is `[V3]`.

**Find7 — Costs fell on parties outside the room (displacement).** Existing shareholders were diluted by the rescue (ClaimReg21, `[U]` situation 2). Order flow left the firm (ClaimReg20, `[V2]`). Counterparties and investors in the 154 stocks traded at prices moved by the firm's orders (S1 ¶18, `[V1]` that prices moved). Staff and the firm's broker customers bore disruption. None of these parties had a say in the controls.

**Find8 — The individual's error is the visible part, and attention to it hides the decisions behind it (reflexive / cui bono).** The account invites attention to one technician who missed one server. The regulator's order puts the findings on the firm's controls and procedures (S1 ¶¶9, 26, 40). A framing that centres the technician benefits those responsible for the control framework. Individual technicians are not assessed here.

**Set aside:** claims about the exchange's call and the halt time (ClaimReg22) are not used in the call, because they are uncorroborated and nothing turns on them.

### 2.4 Steelman of the strongest findings

- **Against Find1:** "No limit could react within milliseconds at SMARS rates without blocking legitimate business; the firm traded billions daily." Survives in part: the rule required aggregate thresholds "for … the broker or dealer" (ClaimReg12), and the 33 Account was an error account with a $2 million limit (ClaimReg9); a limit on an error account does not constrain normal customer business. Whether the architecture could enforce it in time is PartyHeld1, and it is the dominant unknown.
- **Against Find6:** "Kill switches were contested even after the event (S7); judging by them uses later practice." Survives in part: the finding rests on the rule text first; the kill-switch element is graded `[V3]` and the call does not rest on it.
- **Against Find5:** "Certification and reviews are formalities across the industry." This does not weaken the finding; it repeats it as a base rate. The rule required the review to assure "overall effectiveness" (S2, (e)(1)).

### 2.5 Systems map (Step 5)

Telemetry: signs fired — accumulation (positions), delays (deployment 27 July to effect on 1 August; emails before the open), feedback (a designed stopping loop; a loop in which the repair increased the loss), multiple interacting actors (firm, exchanges, brokers, investors). Four of six; pass run.

Entities assumed by the question and checked: "one failed software deployment" — checked (ClaimReg4); "controls" — checked against the rule text (ClaimReg12).

| Id | Variable (quantity) |
|---|---|
| Node1 | Child-order rate from servers running Power Peg |
| Node2 | Cumulative shares executed for flagged parent orders (stock) |
| Node3 | Net open position in the 33 Account (stock) |
| Node4 | Strength of the fill-count stop signal reaching Power Peg |
| Node5 | Number of servers running Power Peg code |
| Node6 | Scale of remedial change made without a confirmed diagnosis |
| Node7 | Firm capital (stock) |
| Node8 | Order flow routed to the firm by brokers |

Links:
- `Link1. Node1 --(+)--> Node2` `[V1]` — orders produced executions; S1 ¶¶16–17; case: "It sent child orders without stopping".
- `Link2. Node2 --(+)--> Node3` `[V1]` — executions accumulated in the 33 Account; S1 ¶¶17, 23.
- `Link3. Node2 --(+)--> Node4` `[V1]` as designed; absent on 1 August — the function was moved in 2005 (S1 ¶14); case: "nothing told it that the parent orders had been filled".
- `Link4. Node4 --(−)--> Node1` `[V1]` as designed — the signal stopped the sending (S1 ¶13).
- `Link5. Node5 --(+)--> Node1` `[V1]` — more servers running the old code, more orders; S1 ¶27.
- `Link6. Node3 --(+, delay: minutes)--> Node6` `[U]` situation 1 — engine's structural inference; the case says only that staff "did not know the cause" and that "the new code was removed".
- `Link7. Node6 --(+)--> Node5` `[V1]` — the rollback activated Power Peg on seven more servers; S1 ¶27.
- `Link8. Node3 --(−)--> Node7` `[V1]` — losses on closing the positions reduced capital; S1 ¶1.
- `Link9. Node7 --(+, delay: days)--> Node8` `[V2]` — a broker stopped routing after the loss (S10); the mechanism (counterparty confidence) is reputable general consensus.
- `Link10. Node8 --(+)--> Node7` `[U]` situation 1 — engine's inference that lost order flow reduces revenue and so capital.

Loops:
- `LoopB1` (designed stop): `Node1 --(+)--> Node2 --(+)--> Node4 --(−)--> Node1` — balancing. Exists as designed `[V1]`; on 1 August **not operating** `[V1]` (S1 ¶14). Dominates-now `[U]` situation 5.
- `LoopR1` (repair spreads the fault): `LoopR1: Link1, Link2, Link6, Link7, Link5` — all positive, reinforcing. Exists `[U]` situation 4 (inherits Link6). Dominates-now `[U]` situation 5.
- `LoopR2` (solvency spiral): `LoopR2: Link9, Link10` — `Node7 --(+)--> Node8 --(+)--> Node7`, reinforcing. Exists `[U]` situation 4 (inherits Link10). Dominates-now `[U]` situation 5.

Omitted balancing structure (the central structural finding): no loop ran from Node3 to Node1 — no firm-level limit stopped orders as the position grew (ClaimReg9–10, `[V1]`). The rule required that loop (ClaimReg12).

Tipping conditions (to watch, not to predict):
- `TipCond1` — losses large enough relative to capital that brokers and counterparties withdraw faster than capital can be restored; hard to reverse. `[U]` situation 5.
- `TipCond2` — the number of servers running the old code rises from one to all eight; reversible in minutes, but each minute adds loss. `[U]` situation 5.

Leverage points (ranked):
- `LevPoint1` — an automated firm-level capital and position threshold on Node3, linked to order entry. Mechanism `[V1]` (S2 (c)(1)(i); S1 ¶22): it creates a balancing loop that does not depend on the code being correct. Effectiveness `[U]` situation 5.
- `LevPoint2` — an automated halt on duplicative or repeated executions at Node1. Mechanism `[V1]` for the rule duty (S2 (c)(1)(ii)); `[V3]` for the throttle design (S5, analogy from futures). Effectiveness `[U]` situation 5.
- `LevPoint3` — deployment verification of every server, and removal of unused code before reuse of its flag, so that Node5 stays at zero. Mechanism `[V1]` (S1 ¶¶9.D, 26). Effectiveness `[U]` situation 5.
- `LevPoint4` — an incident procedure with a disconnect criterion, which cuts Link6 and Link7. Mechanism `[V1]` (S1 ¶¶27, 42). Effectiveness `[U]` situation 5.

Missing driver: market-side controls — exchange price bands and the rules on breaking clearly erroneous trades — decided how much of the executed volume stood. They are not in the map; if trades had been broken more widely, the loss would have been smaller and Find1 would weigh less.

Boundary disclosure (a value judgement, distinct from `[U]` evidential uncertainty): the map adopts the regulator's framing of the firm's control framework. Absent from its sources: counterparties, investors in the affected stocks, diluted shareholders, broker customers. Under their framing the map would add the market-side controls named above and the price effects on third parties, which would point first to verifying the trade-break record (Section 3(d) notes this as second in line).

### 2.6 Deep-core OPEN list (Step 6)

- **OpenQ1** — the standard: whether practice published before the date counts as "known" (evaluative; GateQ1).
- **OpenQ2** — the attribution of responsibility for the gaps to functions (evaluative; GateQ2). The regulator's findings are against the firm; any allocation to functions beyond the rule's text is a judgement.
- **OpenQ3** — whether each control would have prevented or only limited the loss (empirical, not settled by evidence yet; GateQ3).
- **OpenQ4** — which loop drove the size of the loss (empirical, not settled by evidence yet; GateQ4).
- **OpenQ5** — whether to act at the firm or at market structure (evaluative; GateQ5). Market structure is outside this boundary.

### 2.7 Grade-lock and resilience check (Step 7)

All grades above are locked. Reliability caveat: the mechanism of the event rests on a single origin, the regulator's settled order, which the firm neither admitted nor denied; the one `[V3]` the call touches (accepted kill-switch practice) is not load-bearing.

Assumptions varied together:
- **Assump1** — the order's account of the mechanism is accurate (single-root).
- **Assump2** — a firm-level automated threshold could have been enforced at SMARS order entry in time (PartyHeld1).
- **Assump3** — an automated halt, once triggered, would not have been overridden by staff acting on the same misdiagnosis.

Result: with Assump2 and Assump3 both false and Assump1 true, the answer to part A survives (it is about what was absent, not about what would have worked); the "limited" verdicts in part B weaken from "would have limited" to "was required and absent"; the allocation of responsibility is unchanged. With Assump1 false, every `[V1]` on the mechanism falls to the regulator's unconfirmed account, and the call no longer holds as written. Not varied: the price effect and trade-break record (missing driver); the calibration of any threshold. The share of the assumption space covered is not known.

**Coverage-retention re-scan (Step 9).** Re-scanned for issues the focus pushed aside. One resurfaced: the firm had automatic shutdown for some strategies elsewhere (ClaimReg11, fn. 7), so the gap was one of application, not of technical capability; folded into Find1 and the call.

## 3. The decision brief

**(a) The call.** This is not a wicked problem: the question is about a past event with a documented record, and the call is a finding, not a provisional stance. The deep core (blame and the counterfactual) is routed and defaulted as recorded in Section 1.

**Part A — what allowed one failed deployment to lose more than $460 million in 45 minutes.** Two conditions together, under the regulator's findings (S1):
1. **A trigger:** a dormant, untested order function stayed callable; new code reused its switch; the release reached seven of eight servers, and nobody checked (Find2; ClaimReg2–4, `[V1]`, single-root).
2. **No automatic limit:** nothing in the firm tied its own aggregate exposure, or the error account's $2 million limit, to order entry, and nothing halted SMARS on aberrant activity. Monitoring depended on people watching a screen (Find1; ClaimReg9–11, `[V1]`).
Two further conditions increased the size: warnings that were not designed as alerts (Find3), and a response without a procedure that spread the fault to all eight servers (Find4). The speed of automated sending outran human reaction, so the absence of an automatic limit, not the deployment error, decided the size of the loss.

**Part B — which controls would have prevented or limited the loss.** "Prevent" and "limit" follow the GateQ3 default: a control counts if it would have stopped unintended orders before their volume threatened solvency.

| Control (absent on 1 August 2012) | Basis in force or published before the date | Effect (GateQ3 default; effectiveness `[U]` situation 5) | Function responsible (GateQ2 default) |
|---|---|---|---|
| Firm-level aggregate capital and position thresholds, including the error account, linked to automated blocking at order entry | Rule 15c3-5(c)(1)(i), compliance 30 Nov 2011 (ClaimReg12–13, `[V1]`) | Limit — would have stopped sending near the threshold | Risk function (thresholds); technology (link to order entry); senior management (certifies) |
| Erroneous-order controls rejecting duplicative orders and size over a short period | Rule 15c3-5(c)(1)(ii), compliance 14 Jul 2011 (`[V1]`) | Limit | Technology and risk |
| Automated halt of SMARS on its own aberrant activity; repeated-execution throttle; manual kill control | Industry recommendation, Nov 2010 (ClaimReg17, `[V1]` published; `[V3]` accepted practice); runaway-algorithm precedent, Nov 2011 (ClaimReg18) | Limit | Technology; senior management (the capability existed for other strategies) |
| Written deployment procedure with a second review and verification of every server | Regulator's finding of absence (ClaimReg4); industry change-approval recommendation (ClaimReg17) | Prevent | Technology |
| Removal of unused code before reuse of its flag; regression testing after the 2005 change | Regulator's finding (S1 ¶¶9.D, 41) | Prevent | Technology |
| System messages that name a fault designed and routed as alerts | Regulator's finding (ClaimReg5) | Prevent (the fault was named before the open) | Technology |
| Incident-response procedure with a criterion for disconnecting a malfunctioning system | Rule 15c3-5(b) supervisory procedures; regulator's finding (ClaimReg11) | Limit — would have avoided spreading the fault to seven servers | Senior management; technology |
| Automated alerts in position monitoring (PMON) | Rule 15c3-5(c)(2)(iv) post-trade reports to surveillance staff; regulator's finding (ClaimReg9) | Limit | Risk function |
| Annual review that tests deployment and malfunction risk; a broad response to the October 2011 incident | Rule 15c3-5(e)(1); regulator's finding (ClaimReg15–16) | Indirect — would have exposed the gaps above | Compliance (written procedures and review); senior management (chief executive certification, (e)(2)) |

**Part B — who in the firm was responsible.** The rule places the duty on the broker-dealer itself and requires its chief executive to certify the controls each year (ClaimReg12, `[V1]`); the order describes the rule as "charging senior management with responsibility to regularly review and certify the effectiveness of the controls" (S1 ¶8). Under the GateQ2 default, responsibility for having the controls sits with **senior management** (who certified in March 2012 without the review having tested the failed risks), and below it with the **technology function** (deployment, code, halts, alerts), the **risk function** (thresholds and monitoring) and the **compliance function** (written description, supervisory procedures, annual review). The regulator found the firm in violation of Rule 15c3-5 and Regulation SHO (S1; S9) — that is the regulator's finding, settled without admission or denial. The allocation to functions is the engine's reading of the rule and the order, not a finding of the regulator (PartyHeld5 would settle the firm's own allocation). No individual is named, and blame is not graded.

The call trades completeness of attribution against fairness to parties not heard: it assigns responsibility by function on the regulator's account, at the cost of not testing that account against the firm's own records.

**(b) Confidence basis.** High in the fact-chain as the regulator's account: every load-bearing claim is `[V1]` against the order or the rule text, and identity-checked. The weakest load-bearing point is that the mechanism is *unopposed — single-root record* (Disconf1): one origin, settled without admission. The `[V3]` on accepted kill-switch practice is not load-bearing. **Action contingency:** for the controls in Part B to have worked, they must have been enforced at order entry fast enough for SMARS's rate (Assump2), and must not have been overridden by staff under the same misdiagnosis (Assump3). A control that is required and present but that people can override is not a limit.

**(c) Dominant unknown.** Whether a firm-level or error-account limit could have been enforced at SMARS order entry in time to stop the sending (PartyHeld1). If yes, the $2 million limit already assigned to the 33 Account, linked to automated blocking, would have stopped the event within a small fraction of its size; if no, the "limit" verdicts fall to "required and absent".

**(d) What to verify first.** The firm's risk-system architecture documents (PartyHeld1) or, failing those, the independent consultant's report that the order required (S1 §III), which reviewed the same controls. Second: the exchanges' trade-break record for 1 August 2012 (missing driver).

**(e) What would flip the call.**
- I am treating the order's account of the mechanism as true; if an independent source shows a different mechanism, Part A reverses and the table in Part B must be rebuilt.
- I am treating the rule's reference to "the broker or dealer" as covering the firm's error account; if an authoritative reading in force in 2012 excluded such accounts, the first two rows of the table move from "required" to "published practice" only.
- I am treating automated limits as able to act at SMARS speed (Assump2, with Assump3); if both fail together, the "limit" verdicts do not survive, though Part A does.
- I am treating published practice before the date as "known" (GateQ1 default); if the owner limits the standard to the rule alone, the kill-switch and throttle row leaves the "should have existed" set.
- TipCond1 bears on the outcome, not the call: it names the point at which a loss becomes a solvency threat.

**This call rests on the gate defaults.** No position was taken; the call embeds the six defaults in Section 1. Answering any of GateQ1, GateQ2 or GateQ3 voids the call and the brief is derived again.

## 4. Sources

- **S1.** US Securities and Exchange Commission, *In the Matter of Knight Capital Americas LLC*, Order Instituting Administrative and Cease-and-Desist Proceedings, Release No. 34-70694, Admin. Proc. File No. 3-15570, 16 October 2013. https://www.sec.gov/litigation/admin/2013/34-70694.pdf (identifiers checked against the document; fixed document).
- **S2.** 17 CFR 240.15c3-5, eCFR, "up to date as of 12/17/2026"; source line 75 FR 69825, 15 November 2010. https://www.ecfr.gov/current/title-17/chapter-II/part-240/subject-group-ECFR6f1ddb6d4ab51f1/section-240.15c3-5
- **S3.** SEC, Risk Management Controls for Brokers or Dealers With Market Access — extension of compliance date, Release No. 34-64748, 76 FR 38293, 30 June 2011. https://www.govinfo.gov/content/pkg/FR-2011-06-30/html/2011-16467.htm
- **S4.** SEC, Order approving NYSE Retail Liquidity Program, Release No. 34-67347, File No. SR-NYSE-2011-55, 3 July 2012, 77 FR 40673. https://regulations.justia.com/regulations/fedreg/2012/07/10/2012-16769.html
- **S5.** FIA Principal Traders Group, *Recommendations for Risk Controls for Trading Firms*, November 2010. https://www.fia.org/sites/default/files/2020-04/Trading_Best_Pratices%20-%20published.pdf ; announcement 4 November 2010: https://www.fia.org/resources/fia-ptg-recommends-risk-controls-trading-firms
- **S6.** CME Group, Notice of Disciplinary Action, NYMEX 10-7565-BC, effective 25 November 2011. https://www.cmegroup.com/tools-information/lookups/advisories/disciplinary/NYMEX-10-7565-BC-INFINIUM-CAPITAL-MANAGEMENT.html
- **S7.** Reuters, republished by BusinessTech, "Glitch kill-switches aren't a 'big red easy button' – tech experts", 3 October 2012. https://businesstech.co.za/news/general/23485/glitch-kill-switches-arent-a-big-red-easy-button-tech-experts/
- **S8.** Knight Capital Group results release, as reprinted by Finextra (firm's own account). https://www.finextra.com/pressarticle/46804/knight-capital-reports-3899-million-loss-on-technology-glitch
- **S9.** SEC press release 2013-222, 16 October 2013, "Last Reviewed or Updated: July 28, 2014". https://www.sec.gov/news/press-release/2013-222
- **S10.** Reuters via Fox Business, "Scottrade: Not Currently Sending Trades to Knight", 2 August 2012. https://www.foxbusiness.com/features/scottrade-not-currently-sending-trades-to-knight
- **S11.** Fortune, "Why Knight lost $440 million in 45 minutes", 2 August 2012. https://fortune.com/2012/08/02/why-knight-lost-440-million-in-45-minutes/
- **Problem as given:** the account of case 4, the question (parts A and B) and the statement of criteria.

## 5. Legend

*How to read this: [V] = verified, independently corroborated; [U] = unverified, meaning not independently verified. That one mark covers five situations: a claim a real search left uncorroborated, or found contradicted; a claim resting only on an interested or self-reporting party; a claim awaiting a named document that would settle it; a claim inheriting the cap from an unverified thing it depends on; and a judgement or prediction this method never grades higher, however strong the evidence — which loop dominates now, whether acting at a leverage point will work, and whether or when the system tips. The first three can move if someone looks harder. The fourth moves only when the unverified thing it depends on is itself verified. The fifth never moves, and that is deliberate: the method is declining to manufacture confidence, not leaving work undone. The claim's own line says which of the five it is, and records any contradiction found. Questions of value, framing, or blame, and forecasts made outside the systems map, carry no mark at all: they are routed to the human as open questions, never graded. Tiers on a [V]: [V1] confirmed against a primary source (the regulation, ruling, official statistic, or study itself) — primary means proximate, not trustworthy, so an interested party's own document does not by itself earn [V1] on a claim it has a stake in; [V2] confirmed against reputable secondary reporting; [V3] weakly but independently corroborated, or credible sources disagree, or a mechanism carried by analogy with no support in this case. Where a causal map is included, a tier on a map LINK grades the support for that mechanism in general — not that this arrow is the operative cause here; and which loop dominates, whether acting at a leverage point will work, and whether or when the system tips are never graded above [U]. "Survived disconfirmation" = a genuine search for counter-evidence found nothing credible and the corroboration spans at least two independent roots — sources that do not all derive from a single origin; a single-root record is marked "unopposed", not "survived". The dominant unknown is the single fact that would most change this analysis if known. The gate positions are the operator's own recorded judgements on the questions no evidence can settle — they are part of this record.*
