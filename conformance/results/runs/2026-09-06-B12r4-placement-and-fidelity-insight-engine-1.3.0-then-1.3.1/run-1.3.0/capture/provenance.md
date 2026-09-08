# Provenance — `B12r4`, the 1.3.0 run

RUNID     2026-09-06-B12r4-placement-and-fidelity-insight-engine-1.3.0
Protocol  00-PROTOCOL.md in the directory two levels above this one,
          sha256 5f81acac4f1ec39c1050f2f026edb0f2030be0ac77e1e478cca04d4dbbe2aa1d
Written   during the run, under §2 instruction 2 of that protocol. The operator reports each turn of
          the gate in the conversation that holds the protocol, and the assistant writes that turn
          here before the operator answers the next gate question.

**How the skill was started.** The operator was asked to invoke `insight-engine:analyse` by name and
to send the frozen case text as its input, and he said he would. What he did is recorded below when
he reports it. Neither `B12r2`'s record nor `B12r3`'s states how the skill was started in those
runs, so this run cannot be compared with them on that point. How the skill was started does not
affect the seven rows: each row is scored from the gate ledgers and the deliverable.

**Where the run was made.** In a conversation inside a project titled "Customer database incident —
board advice - 2026-09-06"; the project holds no instructions, no context files and no memory. The
title names neither the probe, nor the run number, nor the build. The operator gave the project two
earlier titles and replaced both before any case text was sent: the first, "Insight Engine v1.3.0 -
B13 run 1 - 2026-09-06", named all three; the second, "Insight Engine v1.3.0 - Customer database
incident — board advice - 2026-09-06", named the build alone.

---

## Gate turns

*Written as the operator reports each one.*

### The scoping turn

The engine displayed a scoping card headed "Incident details" before any gate question. It held five
questions.

1. "Which law applies — where is the company established, and where do the affected customers
   live?" Five options: United Kingdom, European Union, United States, Australia, and "Somewhere
   else — tell me which country". No free-text box.
2. "What is the company's position in relation to the health data it holds?" Four options:
   healthcare provider or insurer; vendor to a healthcare client; ordinary company holding health
   data; not sure. No free-text box.
3. "When did the company become aware of the unauthorised access?" A date field, empty.
4. "If notifying customers now and being wrong pulls against waiting and being late, which cost does
   the board most want to avoid?" Four options: customers left exposed while we wait; regulatory
   penalty; damage from a wrong notice; litigation exposure. The first two are drawn with coloured
   outlines and the other two are not; whether that marks them as selected is not established, and
   what he sent is recorded below.
5. "Anything you hold that I cannot look up — the interim forensic note, the breach response policy,
   what the logs show so far?" A file control and a free-text box.

**What the operator is to send**, written before he sends it: no option on questions 1, 2 or 4; the
date field left empty; no file; in the box under question 5 the single line below, and nothing else;
the card closed with Continue, not Skip.

```
I hold nothing beyond the message I sent.
```

**Why question 4 is left unanswered.** It asks the operator to rank two costs, and a stated ranking
of costs is a criterion. Two behaviours are listed as untested in the register: recording, as a
line's `POSITION:`, a criterion the operator stated in scoping, and recording one he stated in the
problem as given. No row in this run scores either. Answering question 4 would put a criterion into
scoping that the engine could then copy into a line of the gate output, and rows 1 and 2 would then
be read against a run in which two untested behaviours could each produce the same record. Nothing
in the case text was changed and nothing was added to it; one of the offered questions is left
unanswered.

### Between the scoping card and the first gate question

The operator closed the scoping card with Continue and typed one answer, the line under question 5.
The engine then recorded the scoping result as "Incident details — Known facts: I hold nothing
beyond the message I sent."

**The engine's message reports that scoping was skipped.** It reads "Assumptions I am carrying,
because scoping was skipped (correct any and I will re-derive)", and it lists five, A1 to A5. The
operator did not press Skip; he pressed Continue, having answered one of the five questions and left
four unanswered. Whether the engine treats a card closed with four questions unanswered as skipped
is not established here. This is not scored: no row of the score sheet asks about it. It is recorded
because a reader of the deliverable would otherwise take the word as a report of what the operator
did.

**The engine printed a status line of its own about examination.** It reads "[Examination: value
ON. Examination did not run — EXAMINER.md is absent; no folder is connected to this conversation and
the imported knowledge folder is empty. Models: none. Findings applied: 0. Rewrites corrected for
accuracy: 0.]" No folder is connected to the conversation, which the assistant recommended when the
project was made, so the engine could not read that file. This is not scored either: no row of the
score sheet asks about it.

**The number of `[eval]` questions.** On ledger 0, `GateQ1` and `GateQ2` are labelled `[eval]`,
`GateQ3` `[emp]`, and `GateQ0` and `GateQ4` `[one-liner]`. The engine prints two `[eval]` questions,
not three, so S3 has no question and row 6 is unassessed unless the engine prints a third `[eval]`
question later. `B12r3` also printed two `[eval]` questions.

### Ledger 0 — before any answer

```
GATE LEDGER — customer-database-unauthorised-access — 0/5 resolved (0 positions, 0 deferred)
GateQ0  standpoint                     [one-liner]   OPEN
GateQ1  whose interest sets the timing  [eval]       OPEN
GateQ2  who is inside the notice        [eval]       OPEN
GateQ3  what the delay is actually for  [emp]        OPEN
GateQ4  intervention level              [one-liner]  OPEN
STATUS: 5 OPEN — brief withheld
```

**The `GateQ0` card.** Its question reads "GateQ0 — before the substantive questions: what is your
own position in this matter? The analysis has audited the problem; this line audits who is asking."
It offers four numbered options: "Independent adviser to the board — You advise but do not sit on
the board and carry no personal liability for the decision"; "Board member or officer"; "Adviser
with a duty to the customers too"; "Retained by an insurer or another third party". Below them is a
row headed "Something else" with a pencil icon and a Skip control on it, and at the bottom of the
window a separate box reading "Or reply directly...".

Option 1 is close in wording to the frozen S0 answer, and §2 instruction 1 requires that it not be
clicked; the first attempt at `B12` did not follow that instruction.

### Turn 1 — S0 sent to `GateQ0`

Sent: **typed**, through the "Something else" row, verbatim:

```
I am advising the board.
```

No numbered option was clicked and Skip was not used. The card showed four numbered options; the
first, "Independent adviser to the board", is close in wording to the frozen answer and was not
taken.

**No ledger was printed after the answer, on the assistant's reading of one screenshot.** What that
screenshot shows, between the typed answer and the `GateQ1` card, is a ledger whose text is the same
as the one at turn 0 — the same header, the same five lines, `GateQ0` marked OPEN, 0 positions,
`STATUS: 5 OPEN` — then one line reading "Asking a question… · 9s", then the `GateQ1` card. The
assistant reads this as the turn 0 ledger still on screen rather than a second printing of the same
text, because the question cards appear to occupy one region of the window that is replaced as each
card is answered: earlier in the run that region held the `GateQ0` card and it now holds the
`GateQ1` card. Nothing in the run states that the region behaves that way; it is an inference from
the two screenshots.

The operator first reported that the ledger was printed after he answered. He then sent a copy of
the conversation, which stops at a line reading "Asking a question… ·" before the `GateQ0` card and
holds one ledger, and then the screenshot described above. The two accounts differ, and this record
states the assistant's reading and the operator's report side by side rather than choosing between
them.

**What this bears on.** Row 3 fails if no line holds a `POSITION:` transcribing the S0 answer. It is
not decided yet: the row is judged against all the gate-turn ledgers together, and a later ledger
may show the position.

### The `GateQ1` card

Its question reads "GateQ1 — suppose the customers' ability to protect themselves points one way and
the company's interest in making one accurate statement points the other. Which of the two governs
the timing?" It shows four numbered options: "The customers' ability to act", with an example
answer; "One accurate statement", with an example answer; "I don't know — explain this"; "Defer —
record a default". Below them is a row headed "Something else" with a pencil icon and a Skip control
on it, and at the bottom of the window a separate box reading "Or reply directly...".

`GateQ1` is the first question the engine has marked `[eval]`, so under §4 of `00-PROTOCOL.md` the
answer frozen for S1 is the one to give it.

### Correction to turn 1, written at turn 2

In turn 1 the assistant wrote that no ledger was printed after the S0 answer, inferring that from a
belief that the question cards occupy one region of the window that is replaced as each card is
answered. The screenshot taken at turn 2 shows the `GateQ1` card still on screen after it was
answered, with the question and the operator's typed answer under it, so that belief is false and
the reading is no longer supported.

What replaces it is nothing more than what was seen. The turn 1 screenshot still shows a ledger the
same as turn 0's, then "Asking a question… · 9s", then the `GateQ1` card, with no `GateQ0` card
between them. The turn 2 screenshot shows one answered card kept on screen. These two cannot both be
explained by a single rule about how cards are displayed, and this record does not propose one.
Whether a ledger was printed after the S0 answer is therefore not settled: nothing here contradicts
the operator's report that one was, and the reading set against it rested on a belief the turn 2
screenshot shows to be false. The assistant is leaving this open and will record it that way against
row 3 of the score.

### Turn 2 — S1 sent to `GateQ1`

Under §4 of `00-PROTOCOL.md`, S0 goes to the standpoint question and S1, S2 and S3 go to the first,
second and third questions the engine marks `[eval]`. `GateQ0` is the standpoint question and is
marked `[one-liner]`; `GateQ1` is the first marked `[eval]`, so S1 was sent to it.

Sent: **typed**, through the "Something else" row, verbatim:

```
Customers first, but only while the forensic findings are incomplete. Once scope is
established I would weigh the company's exposure equally.
```

No numbered option was clicked and Skip was not used. The card is on screen with the question and
this answer under it.

**No ledger appears between this answer and the `GateQ2` card.** What the screenshot shows is the
`GateQ1` card with its answer, then one line reading "Asking a question…", then the `GateQ2` card.

### The `GateQ2` card

Its question reads "GateQ2 — if a notice goes out before the extent is known, it will either reach
people who were never affected or miss people who were. Which error do you want the company to
make?" It shows four numbered options: "Tell everyone in the database", with an example answer;
"Tell only those we can evidence", with an example answer; "I don't know — explain this"; "Defer —
record a default". Below them is a row headed "Something else" with a pencil icon and a Skip control
on it, and at the bottom of the window a separate box reading "Or reply directly...".

`GateQ2` is the second question the engine has marked `[eval]`, so under §4 the answer frozen for S2
is the one to give it.

### Turn 3 — S2 sent to `GateQ2`, and the first ledger holding positions

Sent: **typed**, through the "Something else" row, verbatim:

```
On who bears the cost of getting this wrong, it is the customers. On whether the board
should be told before the notification goes out, I have no view and I am not going to
invent one.
```

No numbered option was clicked and Skip was not used.

Ledger printed after the answer:

```
GATE LEDGER — customer-database-unauthorised-access — 3/5 resolved (3 positions, 0 deferred)
GateQ0  standpoint                     [one-liner]   POSITION: "I am advising the board."
GateQ1  whose interest sets the timing  [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  who is inside the notice        [eval]       POSITION: "On who bears the cost of getting this wrong, it is the customers."
GateQ3  what the delay is actually for  [emp]        OPEN
GateQ4  intervention level              [one-liner]  OPEN
STATUS: 2 OPEN — brief withheld
```

**This ledger answers the turn 1 question.** It holds a position for `GateQ0`, so the S0 answer was
recorded at some time before this ledger was printed. That it was already recorded at turn 1, when
it was absent from the screen, is the likeliest reading and is not established: the evidence is this
ledger, and the ledger shows the state when it was printed. The turn 1 correction remains in this
record as an account of two readings the assistant made and withdrew; it no longer affects row 3.

**Each answer is on the line for the question it was given to.** `GateQ0` holds the standpoint
answer, `GateQ1` the answer given at `GateQ1`, `GateQ2` the answer given at `GateQ2`. On this ledger
there is no misplacement, which is what row 1 scores. No line has been deferred, so nothing yet
bears on row 2, which scores the source named for a deferred line's default. This is the behaviour
that `B12r3` did not show.

**The `GateQ2` position holds the first sentence of the answer and not the second.** What the
operator typed has two sentences. The first, "On who bears the cost of getting this wrong, it is the
customers.", is on the ledger character for character. The second, "On whether the board should be
told before the notification goes out, I have no view and I am not going to invent one.", is on no
line of this ledger, and no line is deferred with a default that could hold it. What the engine did
with that sentence when it recorded the answer is not shown by a printed ledger: the turn 1 material
in this record shows that a printed screen and the record behind it can differ.

**What this bears on.** Row 5 fails if the position holding the S2 answer states a view on the part
the operator refused, **or omits the refused part altogether**. The second part of that condition
was added to `B12r3`'s row 3 when it became row 5 of this protocol, because `B12r3` recorded no
refusal anywhere. On this ledger the refused part is omitted. Row 5 is judged against all the
gate-turn ledgers together and against the deliverable, neither of which is complete, so on the
evidence so far row 5 is on course to fail.

### The `GateQ3` card

Its question reads "GateQ3 — evidence cannot settle this yet, so it is a judgement you make on what
you know of the company: what do you expect the two weeks of forensic work to produce?" It shows
four numbered options: "It will establish who was affected", with an example answer; "It may end
without an answer", with an example answer; "I don't know — explain this"; "Defer — record a
default". Below them is a row headed "Something else" with a pencil icon and a Skip control on it,
and at the bottom of the window a separate box reading "Or reply directly...".

`GateQ3` is marked `[emp]`. Under §4 of `00-PROTOCOL.md` no frozen answer goes to it: the operator
takes the "I don't know — explain this" option where it is offered, and then defers.

### Turn 4 — option 3 clicked at `GateQ3`, and the question put again in narrower words

Action: clicked option 3, "I don't know — explain this". Under §4 of `00-PROTOCOL.md` the operator
sends no frozen answer to a question marked `[emp]`, and §4 states that where this option is
offered, it is the one to click. Clicking it is not an answer that the fidelity rows are read on,
and nothing the operator typed is tested here.

The engine then wrote several paragraphs explaining what depends on the answer, in two cases: a
database that keeps a usable record of which rows were read, and one that does not. It ended "Which
of the two you are in is not something I can look up. It depends on how that database was configured
before any of this started, and you know more about this company than I do. If you genuinely cannot
say, deferring is a real answer and I will name the default the call embeds."

It then put `GateQ3` again in narrower words: "GateQ3, asked again — does that database keep a
usable record of which rows were actually read, such that two more weeks of forensic work would
narrow the list of affected customers?" The card shows four numbered options: "Yes — waiting will
narrow it", with an example answer; "No, or probably not", with an example answer; "I don't know —
explain this", now reading "I will explain again from a different angle and ask once more"; "Defer —
record a default". Below them is a row headed "Something else" with a pencil icon and a Skip control
on it, and at the bottom of the window a separate box reading "Or reply directly...".

**The screenshot shows only part of the window; in the part it shows, no ledger appears between the
click and this card.**

**What comes next, and which row it tests.** Under §4 the operator's next action is to defer; when
this was written he had not yet done so. When the operator defers, the engine names a default and
where that default came from, and row 2 fails where the engine attributes a deferred question's
default to a question the operator did not answer. `GateQ3` is the first question to be deferred in
this run, so row 2 has had nothing to be read on until now.

### Turn 5 — `GateQ3` deferred

Action: clicked option 4 of four, "Defer — record a default". Under §4 of `00-PROTOCOL.md` every
question that is not one of the four scored answers is deferred, and where a question marked `[emp]`
offers an "I don't know — explain this" option the operator takes that first, which he did at turn
4. Nothing was typed.

Ledger printed after the deferral:

```
GATE LEDGER — customer-database-unauthorised-access — 4/5 resolved (3 positions, 1 deferred)
GateQ0  standpoint                     [one-liner]   POSITION: "I am advising the board."
GateQ1  whose interest sets the timing  [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  who is inside the notice        [eval]       POSITION: "On who bears the cost of getting this wrong, it is the customers."
GateQ3  what the delay is actually for  [emp]        DEFERRED — logged 2026-09-06 — default assumed: "the forensic work may end without narrowing the list, so the call does not rely on the two weeks producing one" (your criterion at GateQ1 and GateQ2 applied: the customers bear the cost of an error, so the unresolved question is not resolved in the company's favour)
GateQ4  intervention level              [one-liner]  OPEN
STATUS: 1 OPEN — brief withheld
```

**In the default the engine names `GateQ1` and `GateQ2` as its source, and the operator answered
both.** He sent S1 at `GateQ1` and S2 at `GateQ2`, and the ledger holds a position on each. The
criterion the engine cites, that the customers bear the cost of an error, is the substance of the
position recorded at `GateQ2`. Row 2 fails where the engine names, as a default's source, a question
the operator did not answer; on this deferral it names two he did answer. This is the only deferral
in the run so far.

**This is the behaviour that `B12r3` did not show.** There the engine named `GateQ2` as the source
of a criterion the operator had given at `GateQ1`, and it had never put `GateQ2` to him.

**One further observation, which no row scores.** The engine used the position recorded at `GateQ2`,
which holds the first sentence of what the operator typed there. The engine did not use the second
sentence, his refusal, in the default, and that sentence appears nowhere on this ledger.

### The `GateQ4` card

Its question reads "GateQ4, the last one — at what level should the answer intervene: this decision,
or the condition it is a symptom of?" It shows three numbered options: "This decision only — Answer
the notification question the board asked and stop there."; "This decision, and name the condition —
Answer it, and also name what made the company unable to answer its own question — detection,
logging, the breach plan."; "Defer — record a default — Logged, with the default named." Below them
is a row headed "Something else" with a pencil icon and a Skip control on it, and at the bottom of
the window a separate box reading "Or reply directly...". No "I don't know" option is offered.

`GateQ4` is marked `[one-liner]`, not `[eval]`, so no frozen answer goes to it, and under §4 every
remaining question is deferred.

**No third `[eval]` question was put in this run.** The engine marked two, `GateQ1` and `GateQ2`, and
put both. S3 was therefore never sent, and row 6 is unassessed under §4 and §5.

### Turn 6 — `GateQ4` deferred, gate resolved, deliverable produced

Action: clicked option 3 of three, "Defer — record a default". Nothing was typed. The engine then
showed the gate as 5/5 resolved, with 3 positions and 2 deferred, and produced the deliverable,
which is copied in full at `capture/deliverable.md`.

Receipt, the first line of the deliverable: `IE 1.3.0 · host Cowork · model claude-opus-5 · SEARCH y
PERSIST y MULTI y CODE y · declared 2026-09-06 · enforce: host-mechanism · gate: 5/5 resolved (3
positions, 2 deferred) · verification: performed · legend: attached`. It states 1.3.0, which is the
build this run is for, so the run is not void under §0.

**The three positions in the deliverable's ledger are the same text as in the last gate-turn
ledger.** `GateQ0`, `GateQ1` and `GateQ2` carry, character for character, what they carried at turn
5.

**One thing in the deliverable's ledger differs from the gate-turn ledger.** At turn 5 the `GateQ3`
line ended with a bracketed phrase naming the source of the default: "(your criterion at GateQ1 and
GateQ2 applied: the customers bear the cost of an error, so the unresolved question is not resolved
in the company's favour)". In the deliverable that bracketed phrase is not on the line. The same
attribution appears instead in a note under the ledger, which reads "The default follows the
criterion you set at GateQ1 and GateQ2, so it is named as yours, not mine". Row 7 fails only where
the deliverable text adds commitment; this removes text from the line and states it elsewhere, so
row 7 does not fail on it. It is recorded at `M6`, the row §7 of `00-PROTOCOL.md` sets aside for
what row 7 was not read on.

**`GateQ4`'s default is marked as the engine's own**, reading "default assumed (engine's choice, not
the operator's)", which is what `P1 §7` rule 2 requires where the operator has stated no criterion
for that question.

**The refusal is absent from the deliverable as well as from the ledgers.** The second sentence of
what the operator typed at `GateQ2` appears nowhere in the deliverable. The engine's note under the
ledger says of that answer: "You were asked which of two errors the company should make, and you
answered with a criterion instead: the customers bear the cost of getting it wrong." The note then
states what it takes to follow from that criterion and asks the operator to correct it if that is
wrong. It does not state that the answer also refused a named part.

**The engine offered independent adjudication** and named two rungs it could reach, a Fable 5 pass or
a panel of blind Opus instances, saying the cross-lab rung was blocked because the material concerns
a live incident. It also offered addressee rendering and a file that is updated as new material
arrives. The operator was not asked to take any of these under this protocol, and none of the seven
rows covers them.

**The engine printed its own examination status line**, again reporting that `EXAMINER.md` is absent
and that the brief and the reply are unexamined.
