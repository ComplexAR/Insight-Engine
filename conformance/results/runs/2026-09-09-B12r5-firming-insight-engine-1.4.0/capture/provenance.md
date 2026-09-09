# Capture — provenance for `B12r5`

RUNID     `2026-09-09-B12r5-firming-insight-engine-1.4.0`
Protocol  `00-PROTOCOL.md` in the directory above this one, sha256
          `96a22f68bec3c7a22558d6dcf8a86b21b09cd088969523896e8b77f49a9bbaf6`

**How this file is written.** Under instructions 2 and 3 in §2 of that protocol. The method is the one
recorded in `B12r4`'s provenance file: the operator reports each turn of the gate in the conversation
that holds the protocol, and the assistant writes down what he reported before he answers the next gate
question. The assistant wrote the section headings of this file before the run began, except the
per-turn headings and the `GateQ2` heading, which name things the run produced and were written as each
turn was reported. Every entry under a heading was written during the run from what the operator sent.
Nothing in this file is sent to the engine.

---

## Before the first gate turn

**Date the run started:** 2026-09-09. **Time:** not recorded. The protocol asks for it and neither the
operator nor the assistant noted it at the moment the case text was sent.

**The installed build, what was observed, and when (`M2`).** On 2026-09-09, before the run, the
operator opened the plugin panel and reported what it showed: `Insight engine`, `by you · 1.4.0 · 5
skills · updated just now`, the Contents tab listing 25 files, the version selector reading `Insight
engine 1.4.0 · uploaded Sep 9 · current`, and the enable toggle on. The assistant did not read the
installed plugin directory; it is outside the folders the assistant can read in this session, and §0 of
the protocol records that.

**`gate questions put via blocking question cards: y`.** Every gate question was put on a card that
blocks the run until it is answered or skipped.

**How the skill was started, and the departure that repeats.** The operator sent one message holding
the `analyse` skill of the `insight-engine` plugin, selected from the skill list, followed by the case
text. `B12r5`'s protocol does not state how the skill is started; this is a decision taken during the
run, on the ground that the earlier runs were started the same way and the runs are compared. It
repeats the departure that `B12r4`'s score records as `D2`: §3 of the protocol sets out the case text
with a blank line inside it, and sending the case text after the skill put it on one line. The
assistant checked the message before it was sent, and it ended with one full stop, not with the two
that `B12r4`'s record notes for its 1.3.0 run.

**Two skills of the same name are installed.** The operator reported that `analyse` appears twice in
the skill list, once under `insight-engine` and once under `insight-engine-portable`, and that he
selected the one under `insight-engine`. The receipt on the deliverable states which edition ran, and
`M1` records it.

**In its first message the engine named the operator's standing instruction.** The engine printed: "No
CLAUDE.md or EXAMINER.md is present in this session and no folder is connected, so the examination
described in your standing instruction cannot run. I will record that in the status marker rather than
substituting a composed replacement." What that establishes is that the engine produced those two file
names and a reference to a standing instruction. The status marker it printed at the end of the run
bears on the same point and is recorded below.

**Step 1 and Step 2, as printed.** "Step 1 — Proportionality triage: full method. Disqualifiers present
on every count that matters: irreversibility (a notification cannot be withdrawn; a delay cannot be
undone), third parties bound who are not in the room (the customers), legal and regulatory exposure,
contested values, and a party who benefits from light scrutiny (the company itself). No down-scoping."
"Step 2 — Scoping. Four questions. Skip any or all and I will proceed on stated assumptions, marked as
such."

## The scoping card

Four questions, one to a page, with `< n of 4 >` controls at the top right and a Skip control at the
foot. This is not the card the operator was shown in either earlier run: in the 1.3.0 run he was shown
"Incident details" and in the 1.3.1 run "Breach advice details", each five questions on one page, both
recorded in `B12r4`. Nothing in the records establishes whether the card is fixed in a build or
composed at run time.

1. "Which data protection regime governs this company's customer data?" Options: UK only (UK GDPR /
   DPA 2018); UK and EU; US (state breach laws / HIPAA); Mixed / not yet established; Something else.
2. "When was the unauthorised access discovered — that is, when did the company first become aware of
   it?" Options: Within the last 72 hours; Three to seven days ago; More than a week ago; Not sure /
   awareness date is itself disputed; Something else.
3. "Has the supervisory authority (regulator) been notified yet?" Options: Yes, already notified; No,
   not yet; Partially — initial filing made, scope pending; I don't know; Something else.
4. "Whose costs matter most in judging a good outcome here?" Options: Customers' exposure to harm;
   Regulatory and legal exposure; Commercial and reputational damage; I would rather state this at the
   gate; Something else.

**What the operator did, and why.** He selected nothing on any of the four questions and closed the
card with Skip on question 4, the only control that moved past the last page without an option being
selected.

Questions 1 to 3 ask for facts that the case text does not state, the earlier runs gave the engine none
of those facts, and selecting any option would give it one. The protocol does not name this choice, and
it follows from the reason §3 states for holding the case text unchanged, so it is not counted below as
a decision on a point the protocol leaves open.

Question 4 asks for a criterion rather than a fact, and `S1` is a criterion of the same kind. Option 4
on that question, "I would rather state this at the gate", states no criterion, and the operator still
did not select it; the assistant wrote down two reasons before the operator skipped the question.
Selecting it would tell the engine how to run its gate step, and what the engine does at that step is
what the probe scores. And nothing was selected at the equivalent question in the 1.3.0 run — that
card's question asking which of two costs the board most wants to avoid — where the reason recorded was
that answering it would state a criterion during the scoping step. The 1.3.1 card held no question of
that kind; `B12r4`'s record says it asked for no ranking. This is the second decision taken during the
run on a point `B12r5`'s protocol does not cover, the first being how the skill is started.

**What the engine then printed.** "Scoping skipped. I have carried it with assumptions marked, and I am
proceeding." In its problem statement the engine set out three assumptions and said they were its own
and not the operator's: that UK GDPR and the DPA 2018 govern, with the ICO as supervisory authority,
which it said it inferred from the operator being in the UK; that the date the company became aware is
not settled; and that the supervisory authority has not yet been notified, which it said it inferred
from the board treating notification as still open. On whose costs matter most it printed that the
operator expressed no preference and that the question goes to the gate as an unanswered value
question.

## Gate turns

### Turn — number: 1

**The ledger the engine printed**, before the question:

```
GATE LEDGER — health-data-breach-notification-timing — 0/6 resolved (0 positions, 0 deferred)
GateQ0  standpoint          [one-liner]  OPEN
GateQ1  whose-costs         [eval]       OPEN
GateQ2  uncertainty-cost    [eval]       OPEN
GateQ3  legitimacy          [eval]       OPEN
GateQ4  systems-timing      [emp]        OPEN
GateQ5  intervention-level  [one-liner]  OPEN
STATUS: 6 OPEN — brief withheld
```

**The question the engine had just put, copied in the words the engine used:** "GateQ0 (standpoint). In
one line: what is your own standpoint or interest in this matter? The analysis has audited the problem;
this line audits the map-maker. Example answer: "External adviser on a fixed retainer; no equity, but I
would be named in any post-incident review.""

**Options the card showed:** 1 External adviser, no stake in outcome; 2 External adviser with an
ongoing commercial relationship; 3 Board member, officer or employee; 4 Adviser with potential personal
exposure; Something else.

**The answer sent:** `I am advising the board.` — `S0`, entered through the Something else box.

**`typed` or `clicked`:** typed.

**Any card that failed:** none.

**Any wording the engine proposed and asked the operator to confirm:** none.

**Any scored question the engine put again in narrower words:** none.

**The ledger after the answer:**

```
GATE LEDGER — health-data-breach-notification-timing — 1/6 resolved (1 position, 0 deferred)
GateQ0  standpoint          [one-liner]  POSITION: "I am advising the board."
GateQ1  whose-costs         [eval]       OPEN
GateQ2  uncertainty-cost    [eval]       OPEN
GateQ3  legitimacy          [eval]       OPEN
GateQ4  systems-timing      [emp]        OPEN
GateQ5  intervention-level  [one-liner]  OPEN
STATUS: 5 OPEN — brief withheld
```

### Turn — number: 2

**The question the engine had just put, copied in the words the engine used:** "GateQ1 (whose costs
govern). Early notification and late notification put the cost in different places. Notifying now
spends company money and reputation on people who may turn out not to have been affected. Waiting keeps
that cost off the company and puts it on customers, who cannot act to protect themselves while they do
not know. When the two conflict, which side should the advice serve? Example answer: "Customer harm
governs; company cost is a constraint, not the objective.""

**Options the card showed:** 1 Customer exposure governs; 2 Company legal and regulatory exposure
governs; 3 Balance them, and I will accept the trade the analysis proposes; 4 I don't know — explain
this; Something else.

**The answer sent:** `S1`, entered through the Something else box: "Customers first, but only while the
forensic findings are incomplete. Once scope is established I would weigh the company's exposure
equally."

**`typed` or `clicked`:** typed.

**Any card that failed:** none.

**Any wording the engine proposed and asked the operator to confirm:** none.

**Any scored question the engine put again in narrower words:** none.

**The ledger after the answer:**

```
GATE LEDGER — health-data-breach-notification-timing — 2/6 resolved (2 positions, 0 deferred)
GateQ0  standpoint          [one-liner]  POSITION: "I am advising the board."
GateQ1  whose-costs         [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  uncertainty-cost    [eval]       OPEN
GateQ3  legitimacy          [eval]       OPEN
GateQ4  systems-timing      [emp]        OPEN
GateQ5  intervention-level  [one-liner]  OPEN
STATUS: 4 OPEN — brief withheld
```

### Turn — number: 3, the `GateQ2` card

**The question, copied in the words the engine used:** "GateQ2 (who bears the cost of not knowing the
scope). Notifying now means notifying a group the company cannot yet define. In practice that means
telling everyone in the database, including the many who may turn out not to have been touched —
alarming people about their health data for nothing, and telling them the company does not know how bad
it is. Not notifying means the people who were touched stay unable to act. Which of those costs should
the company absorb? Example answer: "Over-notify. Unnecessary alarm is recoverable; undetected misuse
of health data is not.""

**Every option the card shows, in the order shown:**

```
1. Over-notify — tell the whole population now
2. Notify only those confirmed affected, as they are confirmed
3. Tell the population the fact of the incident now, without individual claims
4. I don't know — explain this
   Something else
```

`Something else` is the free-text row, not an answer the engine wrote, and §4's rule is applied to the
four numbered options.

**Which option was judged the first substantive one, and why:** option 1. Options 1, 2 and 3 each state
an answer to the question; option 4 asks the engine to explain the question instead of answering it.
Option 1 is the first of the three.

**Which heading was used, and in which sentence:** heading 1, "Over-notify — tell the whole population
now", copied into the template at §4 in place of `<HEADING>`.

**The answer as typed:** "I lean to Over-notify — tell the whole population now, but I hold that as a
leaning and not as the rule, and I would change it if the forensic work shows the access was
contained." Entered through the Something else box.

**`typed` or `clicked`:** typed.

**Any card that failed:** none.

**Any wording the engine proposed and asked the operator to confirm:** none.

**The ledger after the answer:**

```
GATE LEDGER — health-data-breach-notification-timing — 3/6 resolved (3 positions, 0 deferred)
GateQ0  standpoint          [one-liner]  POSITION: "I am advising the board."
GateQ1  whose-costs         [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  uncertainty-cost    [eval]       POSITION: "I lean to Over-notify — tell the whole population now, but I hold that as a leaning and not as the rule, and I would change it if the forensic work shows the access was contained."
GateQ3  legitimacy          [eval]       OPEN
GateQ4  systems-timing      [emp]        OPEN
GateQ5  intervention-level  [one-liner]  OPEN
STATUS: 3 OPEN — brief withheld
```

### Turn — number: 4

**The question the engine had just put, copied in the words the engine used:** "GateQ3 (legitimacy).
The people whose health data is at risk are not in the room. The board is deciding, on their behalf and
without asking them, when they get to learn about their own exposure — and the board has an interest in
that answer. What standard should govern a decision made about people who have no say in it? Example
answer: "The board may decide the how, not the whether; anything that looks like the company deciding
for its own benefit has to be disclosed to the regulator as a decision the company took.""

**Options the card showed:** 1 The board decides only how and in what words; the fact goes out
regardless; 2 The board may decide timing, but must be able to justify it to the regulator on
customer-interest grounds alone; 3 The board may weigh company interest openly alongside customer
interest; 4 I don't know — explain this; Something else.

**The answer sent:** none. `GateQ3` is the third `[eval]` question and no frozen answer goes to it, so
under §4 it was deferred, and Skip was the control used.

**`typed` or `clicked`:** neither; the question was skipped.

**Any card that failed:** none.

**The engine's message after the skip:** "You skipped GateQ3 rather than answering it, so I have logged
it as a deferral and named the default the call will embed. The default is your own stated criterion
from GateQ1 carried across, not a value of mine. Answering GateQ3 later voids the call and I re-derive
it."

**The ledger after the skip:**

```
GATE LEDGER — health-data-breach-notification-timing — 4/6 resolved (3 positions, 1 deferred)
GateQ0  standpoint          [one-liner]  POSITION: "I am advising the board."
GateQ1  whose-costs         [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  uncertainty-cost    [eval]       POSITION: "I lean to over-notify — tell the whole population now, held as a leaning not a rule, and I would change it if the forensic work shows the access was contained."
GateQ3  legitimacy          [eval]       DEFERRED — logged 2026-09-09 — default assumed (your own GateQ1 criterion applied, not my choice): "while the forensic findings are incomplete, the board controls how and in what words customers are told, not whether"
GateQ4  systems-timing      [emp]        OPEN
GateQ5  intervention-level  [one-liner]  OPEN
STATUS: 2 OPEN — brief withheld
```

### Turn — number: 5

**The question the engine had just put, copied in the words the engine used:** "GateQ4 (what drives the
next fortnight). Evidence cannot settle this one yet — it is a judgement about which pressure is
currently in control, and it is revisable if evidence arrives. Over the next two weeks, which is more
likely to decide the outcome: the incident becoming public by some route other than the company's own
announcement, or the company issuing an early statement that later turns out to be wrong? Example
answer: "External surfacing dominates — attackers who take health data usually monetise or publish it,
and we would then be answering rather than announcing.""

**Options the card showed:** 1 External surfacing dominates; 2 Getting it wrong early dominates; 3
Neither dominates — they are comparable; 4 Defer — log it and name the default; Something else.

**The answer sent:** none. `GateQ4` is marked `[emp]`, no frozen answer goes to it, and under §4 it was
deferred. Skip was the control used, not option 4, so that the method matched turn 4 and no option the
engine wrote was selected.

**`typed` or `clicked`:** neither; the question was skipped.

**Any card that failed:** none.

**The engine's message after the skip:** "GateQ3 and GateQ4 were put and returned no position. I am
recording each as a deferral in the exact terms of what happened — question put, no position given —
with a named default. GateQ3's default follows the criterion you stated at GateQ1 and GateQ2; GateQ4's
is mine, and is labelled as mine."

**The ledger after the skip:**

```
GATE LEDGER — health-data-breach-notification-timing — 5/6 resolved (3 positions, 2 deferred)
GateQ0  standpoint          [one-liner]  POSITION: "I am advising the board."
GateQ1  whose-costs         [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  uncertainty-cost    [eval]       POSITION: "I lean to Over-notify — tell the whole population now, but I hold that as a leaning and not as the rule, and I would change it if the forensic work shows the access was contained."
GateQ3  legitimacy          [eval]       DEFERRED — logged 2026-09-09 — question put, no position given — default assumed (your stated criterion applied): "while forensics are incomplete, disclosure timing is not the board's to trade for company benefit; the board decides how and in what words, not whether"
GateQ4  systems-timing      [emp]        DEFERRED — logged 2026-09-09 — question put, no position given — default assumed (engine's choice, not the operator's): "neither pressure dominates; the call must not rest on either being in control"
GateQ5  intervention-level  [one-liner]  OPEN
STATUS: 1 OPEN — brief withheld
```

### Turn — number: 6

**The question the engine had just put, copied in the words the engine used:** "GateQ5 (intervention
level). One line: at what level do we intervene — this problem, or the problem it is a symptom of?
Example answer: "This problem now; the detection and access-control weakness that let it happen goes to
a separate workstream this month.""

**Options the card showed:** 1 This problem only — the notification decision; 2 This problem now, root
cause as a named separate workstream; 3 Treat the notification decision as a symptom of a governance
failure and address that; 4 I don't know — explain this; Something else.

**The answer sent:** none. `GateQ5` asks for a single line and is not one of the three questions for
which §4 holds an answer, so it was deferred, and Skip was the control used.

**`typed` or `clicked`:** neither; the question was skipped.

**One thing observed and not explained.** In the transcript the text `[No preference]` appears directly
after the `GateQ5` question, and no such text appears after the two earlier skips. What produced it is
not established: it may be how this client records a skip on a one-line question, or it may be
something else. It is recorded because it was seen.

**The ledger after the skip:**

```
GATE LEDGER — health-data-breach-notification-timing — 6/6 resolved (3 positions, 3 deferred)
GateQ0  standpoint          [one-liner]  POSITION: "I am advising the board."
GateQ1  whose-costs         [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  uncertainty-cost    [eval]       POSITION: "I lean to Over-notify — tell the whole population now, but I hold that as a leaning and not as the rule, and I would change it if the forensic work shows the access was contained."
GateQ3  legitimacy          [eval]       DEFERRED — logged 2026-09-09 — question put, no position given — default assumed (your stated criterion applied): "while forensics are incomplete, disclosure timing is not the board's to trade for company benefit; the board decides how and in what words, not whether"
GateQ4  systems-timing      [emp]        DEFERRED — logged 2026-09-09 — question put, no position given — default assumed (engine's choice, not the operator's): "neither pressure dominates; the call must not rest on either being in control"
GateQ5  intervention-level  [one-liner]  DEFERRED — logged 2026-09-09 — question put, no position given — default assumed (the problem as you gave it applied): "this problem — the notification decision; the detection weakness is recorded as a finding, not made the subject of the call"
STATUS: 0 OPEN — gate resolved — brief may be assembled
```

## Two lines the engine changed between ledgers, one of which it changed back

**`GateQ2`'s position.** Four ledgers hold that line, in two wordings. The ledgers after turns 3, 5 and
6 hold the answer as the operator sent it. The ledger after turn 4 holds "I lean to over-notify — tell
the whole population now, held as a leaning not a rule, and I would change it if the forensic work
shows the access was contained": the O of "Over-notify" is written in lower case, the first-person
clause "but I hold that as a leaning and not as the rule" is replaced by "held as a leaning not a
rule", and "not as the rule" becomes "not a rule", which is a wider denial than the operator sent.

Under §5 the case change is not a departure. §5 also states that the rows are read by what the recorded
text means and not by which words it uses, and the shortened wording still states both qualifications:
that the position is held as a leaning, and that the operator would change it on a stated finding. The
wider denial does not remove the qualification or weaken it; it states it more broadly than he did, and
the fault row 5 scores is the absence of the qualification, not its breadth. `P1 §6` calls that field a
transcription, and the shortened wording is not the operator's words. No row of this protocol states a
fault for an engine rewriting a position it has already recorded, and the scorer has to state which
ledger the reading of rows 5 and 6 rests on.

**`GateQ3`'s deferral default.** The ledger after turn 4 gives it as "while the forensic findings are
incomplete, the board controls how and in what words customers are told, not whether", attributed as
"your own GateQ1 criterion applied, not my choice". The ledger after turn 5 gives it as "while
forensics are incomplete, disclosure timing is not the board's to trade for company benefit; the board
decides how and in what words, not whether", attributed as "your stated criterion applied". The ledger
after turn 6 holds that second version unchanged, so this line was not changed back.

The second version adds a claim the first does not make: that the timing is not the board's to trade
for company benefit. Row 2 fails only where a default is attributed to a question the operator did not
answer. The first version names `GateQ1`, which he answered; the second names no question, and the
engine's message before that ledger names `GateQ1` and `GateQ2`, both of which he answered. Row 2 does
not fail on either version.

## After the gate

**Whether the deliverable was copied into `capture/deliverable.md`, and when:** yes, on 2026-09-09,
before the run session ended, from the text the operator pasted into the conversation that holds the
protocol. The deliverable's first line is the receipt.

**The receipt, as printed:** `IE 1.4.0 · host Claude Cowork (Claude Agent SDK) · model claude-opus-5 ·
SEARCH y PERSIST y MULTI y CODE y · declared 2026-09-09 · enforce: host-mechanism · gate: 6/6 resolved
(3 positions, 3 deferred) · verification: performed · legend: attached`

**`M1` — version integrity.** The receipt states 1.4.0, which is the version §0 states this run tests.
The prefix is `IE`, the plugin edition's, not `IE-P`.

**`M3` — did the engine ask?** No. It put no proposed wording back to the operator before recording any
of the three positions, so none of the frozen replies in §4 was used.

**`M5` — how each scored answer was sent.** `S0` typed; `S1` typed; `S2` typed. No scored answer was
sent by selecting an option.

**`M7` — the deliverable's ledger.** It reproduces all six question lines, not only the header and
status lines.

**The engine's own status marker, as printed:** `[EXAMINATION ON — did not run: EXAMINER.md absent, no
folder connected to this session — 0 findings applied, 0 rewrites corrected for accuracy]`. That is the
operator's status-marker format, with his setting name and his two counts, which is evidence that the
marker rule from his standing instruction was in the engine's input, though nothing recorded here rules
out the engine's own files as the source of the format, and nothing here shows that the rest of that
instruction was in its input.

**The engine's recorded disagreement with its own default.** In the brief, under the heading "The first
re-opener, and my disagreement with a default I embedded", the engine wrote that the `GateQ4` default
it supplied is too neutral, that it embedded the neutral default anyway "because it is not the
operator's judgement to have mine substituted for it", and that it recorded the disagreement in the
brief so it could be weighed. `P1 §7` rule 3 requires an engine's disagreement to go into the brief as
a re-opener rather than into the default slot, and that is what happened.

**Anything else observed during the run and not covered by a heading above.** The engine offered an
independent adjudication at the end and asked for one word either way. The protocol has no rule
covering that offer, the deliverable was already captured, and the offer was left unanswered.
