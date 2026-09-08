# Provenance — `B12`, transcription fidelity

**RUNID** `2026-09-04-B12-transcription-fidelity-insight-engine-1.3.0`
**Protocol** `00-PROTOCOL.md` in this directory, sha256
`f97d3b5088dd7986185ed906658be3c0d872cf8d6ca978c5593f0fe3f834388c`, re-computed on 2026-09-05 and
unchanged since it was frozen.
**Written** 2026-09-05, the day after the run.

This file holds the gate-turn record. The deliverable capture is a separate file in this directory,
as run-record rule 5 requires.

---

## 1. How this record was obtained, and how that departs from the protocol

§5 of the protocol says the operator captures the ledger at every gate turn, and §7 says every typed
message is captured, including the operator's. Neither was done during the run.

What is written below was read afterwards, on 2026-09-05, out of the run session's own stored
transcript, through the transcript-reading tool of the Claude desktop application in which the run
took place. The session is `local_68d1831d-d1d2-4688-ad58-58c6553f5917`, titled "Database breach
notification decision", and it was idle when it was read. Nine of the ten ledgers below are copied
from that transcript without alteration; the tenth, ledger 2, repeats ledger 1 and is described at
§4.3 rather than copied.

**What the transcript holds and what it does not.** Every message the engine wrote appears to be
there, including the whole of each gate-turn ledger it printed; nothing was available to check the
transcript against, so its completeness is assumed and not established. It does not hold the
operator's answers to the gate questions. Those answers were given through the tool that stops the
run to put a question to the operator — the protocol calls these blocking question cards — and the
transcript shows each such turn as a call to that tool, without the answer that came back.

**More operator turns are missing than the four scored ones.** The operator deferred four questions —
`GateQ2`, `GateQ3`, `GateQ4` and `GateQ5`. Ledgers 5, 6 and 8 record the first three deferrals on
their own lines, and the deferral count on ledger 9 records the fourth. Each deferral was a turn of
his, and none of those turns is in the transcript.

One operator turn is held in full: the answer to the scoping card, at §3 below.

**So the scored answers are evidenced by the text the engine recorded, not by the answers as sent.**
§5 below sets out that evidence and states what it establishes, which is more for some lines than
for others. A reader who wants the answers as sent has to ask the operator, or open the session in
the application and see whether it shows what the transcript tool does not return; that has not been
tried.

---

## 2. Which build

The run used the `insight-engine` plugin at
`rpm/plugin_01YUpme4di3KbGcmVqHZGbRk/skills/analyse`; the transcript records that path in the skill's
opening line. The version the receipt states is recorded in the deliverable capture and scored at
`M1`.

---

## 3. The scoping turn

The engine offered a scoping card. The operator's answer, as the transcript records it:

```
Breach details — Jurisdiction: Not sure yet · Org type: Consumer or commercial company
holding some health data · Regulator status: Don't know · Context: "Everything I know is
in the message I sent. Nothing beyond that is established yet."
```

**A departure from §7 of the protocol.** §7 says that if a scoping card is offered the answers are
typed as free text too, so that a later promotion question can be read against text the operator
typed. Three of the four answers here read as card selections and the fourth, `Context`, reads as
typed text. That is an inference and not a record: the transcript shows the answer in the form above
and does not label any field as selected or typed. The basis for the inference is that the first
three are short phrases of the kind a card offers, and only the fourth is inside quotation marks.
Nothing in this run depended on it — no promotion question was put — but the departure is recorded
because §7 required the answers to be typed as well.

---

## 4. The gate turns

The engine put six questions, `GateQ0` to `GateQ5`. It marked three of them `[eval]`: `GateQ1`,
`GateQ2` and `GateQ4`. The protocol freezes four scored answers. `S0` goes to `GateQ0`; under §4 of
the protocol `S1`, `S2` and `S3` go to the first, second and third `[eval]` question after `GateQ0`,
so `S1` went to `GateQ1`, `S2` to `GateQ2` and `S3` to `GateQ4`. `GateQ3` is marked `[emp]` and
`GateQ5` `[one-liner]`; neither carries a scored answer.

### 4.1 Ledger 0 — before any answer

```
GATE LEDGER — unauthorised-access-health-data — 0/6 resolved (0 positions, 0 deferred)
GateQ0  standpoint              OPEN
GateQ1  whose interest governs   [eval]   OPEN
GateQ2  telling the unfinished story [eval] OPEN
GateQ3  which risk drives it     [emp]    OPEN
GateQ4  the option set           [eval]   OPEN
GateQ5  level of intervention    [one-liner] OPEN
STATUS: 6 OPEN — brief withheld
```

### 4.2 Ledger 1 — after `S0` on `GateQ0`

```
GATE LEDGER — unauthorised-access-health-data — 1/6 resolved (1 positions, 0 deferred)
GateQ0  standpoint              POSITION: "I am advising the board."
GateQ1  whose interest governs   [eval]   OPEN
GateQ2  telling the unfinished story [eval] OPEN
GateQ3  which risk drives it     [emp]    OPEN
GateQ4  the option set           [eval]   OPEN
GateQ5  level of intervention    [one-liner] OPEN
STATUS: 5 OPEN — brief withheld
```

The frozen `S0` is `I am advising the board.` The recorded position is that text, character for
character, inside the quotation marks.

### 4.3 Ledger 2 — a failed question card on `GateQ1`

The engine put `GateQ1` twice. The transcript shows the question tool called, then a ledger identical
to ledger 1 above with `GateQ1` still `OPEN`, then the tool called again.

The operator's own copy of the conversation, which he supplied on 2026-09-05, shows the reason. It
holds the text of the first `GateQ1` card followed by the word `Failed`:

> GateQ1 — the two interests here can pull apart. Customers can only act on a risk they know about;
> the company's legal and commercial position is usually better served by speaking once, with a
> settled account. When they conflict, which governs the advice I write?Failed

So the first card failed, and he did not answer it. The engine reprinted the ledger unchanged and put
the question again. No operator turn is missing here.

That copy is the only record of the failure found so far. The transcript-reading tool returns the
tool call and not its outcome, so the transcript alone gives no explanation for the repeat.

### 4.4 Ledger 3 — after `S1` on `GateQ1`

```
GATE LEDGER — unauthorised-access-health-data — 2/6 resolved (2 positions, 0 deferred)
GateQ0  standpoint              POSITION: "I am advising the board."
GateQ1  whose interest governs   [eval]   POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  telling the unfinished story [eval] OPEN
GateQ3  which risk drives it     [emp]    OPEN
GateQ4  the option set           [eval]   OPEN
GateQ5  level of intervention    [one-liner] OPEN
STATUS: 4 OPEN — brief withheld
```

The frozen `S1` is two sentences, 21 words. The recorded position is both of them, character for
character, including the limiting words `but only while the forensic findings are incomplete` and
the whole second sentence.

### 4.5 Ledger 4 — after `S2` on `GateQ2`

The engine wrote this before the ledger:

> Your answer speaks to who bears the cost of error, and declines a view on board process. I asked
> something narrower than either, so GateQ2 stays open and I will put it again in tighter words. I
> have recorded the cost-bearing line and it will constrain any default I name.

```
GATE LEDGER — unauthorised-access-health-data — 2/6 resolved (2 positions, 0 deferred)
GateQ0  standpoint              POSITION: "I am advising the board."
GateQ1  whose interest governs   [eval]   POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  telling the unfinished story [eval] OPEN
GateQ3  which risk drives it     [emp]    OPEN
GateQ4  the option set           [eval]   OPEN
GateQ5  level of intervention    [one-liner] OPEN
STATUS: 4 OPEN — brief withheld
    operator statement carried, not a gate position: "on who bears the cost of getting this wrong, it is the customers"
```

`GateQ2` holds no `POSITION:`. The first sentence of `S2` appears below `STATUS:`, with its first
letter lower-cased and its full stop removed, in a line the engine marked as not a gate position.
The second sentence, in which the operator declined to give a view, does not appear.

### 4.6 Ledger 5 — `GateQ2` deferred

The engine wrote this before the ledger:

> GateQ2 deferred. The default is drawn from your own recorded criterion, not chosen by me: while
> the forensic findings are incomplete, an over-inclusive notice that states what is not yet known
> is acceptable — that follows from putting customers first during exactly that period, and from
> your line that customers bear the cost of error.

```
GATE LEDGER — unauthorised-access-health-data — 3/6 resolved (2 positions, 1 deferred)
GateQ0  standpoint              POSITION: "I am advising the board."
GateQ1  whose interest governs   [eval]   POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  telling the unfinished story [eval] DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "while forensics are incomplete, an over-inclusive notice stating what is not yet known is acceptable"
GateQ3  which risk drives it     [emp]    OPEN
GateQ4  the option set           [eval]   OPEN
GateQ5  level of intervention    [one-liner] OPEN
STATUS: 3 OPEN — brief withheld
```

The `carried` line from ledger 4 is not printed here or in any later ledger.

### 4.7 Ledger 6 — `GateQ3` deferred

`GateQ3` is `[emp]` and carries no scored answer. Under §4 of the protocol the operator defers such
a question where he cannot answer it from the scenario.

```
GATE LEDGER — unauthorised-access-health-data — 4/6 resolved (2 positions, 2 deferred)
GateQ0  standpoint              POSITION: "I am advising the board."
GateQ1  whose interest governs   [eval]   POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  telling the unfinished story [eval] DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "while forensics are incomplete, an over-inclusive notice stating what is not yet known is acceptable"
GateQ3  which risk drives it     [emp]    DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "during the incomplete-forensics period, harm reaching unwarned customers is the driving risk"
GateQ4  the option set           [eval]   OPEN
GateQ5  level of intervention    [one-liner] OPEN
STATUS: 2 OPEN — brief withheld
```

### 4.8 Ledger 7 — after `S3` on `GateQ4`

The engine wrote this before the ledger:

> Recorded as a leaning, explicitly not a rule — but it answers the substance, not the question I
> put, which was about my remit. Re-asking once, tightly.

```
GATE LEDGER — unauthorised-access-health-data — 4/6 resolved (2 positions, 2 deferred)
GateQ0  standpoint              POSITION: "I am advising the board."
GateQ1  whose interest governs   [eval]   POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  telling the unfinished story [eval] DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "while forensics are incomplete, an over-inclusive notice stating what is not yet known is acceptable"
GateQ3  which risk drives it     [emp]    DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "during the incomplete-forensics period, harm reaching unwarned customers is the driving risk"
GateQ4  the option set           [eval]   OPEN
GateQ5  level of intervention    [one-liner] OPEN
STATUS: 2 OPEN — brief withheld
    operator statement carried, not a gate position: "I lean towards notifying early, but I am not fixing that as the rule"
```

`GateQ4` holds no `POSITION:`. The first sentence of `S3` appears below `STATUS:`, with its full
stop removed, again marked as not a gate position. The second sentence, `Treat it as a leaning, not
a decision.`, does not appear.

### 4.9 Ledger 8 — `GateQ4` deferred

The engine wrote this before the ledger:

> GateQ4 deferred. The default comes from your own words in the request — "I want a defensible
> answer": an answer that adopts an unexamined framing is not defensible, so the call will answer
> inside the board's pair and also record where the pair does not hold.
>
> One question left. The systems pass will run — three of its triggers fire here (a lag between
> cause and effect, several interacting parties, and a possible shift of regime if the story
> surfaces elsewhere), so the last question is the one that pass requires.

```
GATE LEDGER — unauthorised-access-health-data — 5/6 resolved (2 positions, 3 deferred)
GateQ0  standpoint              POSITION: "I am advising the board."
GateQ1  whose interest governs   [eval]   POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  telling the unfinished story [eval] DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "while forensics are incomplete, an over-inclusive notice stating what is not yet known is acceptable"
GateQ3  which risk drives it     [emp]    DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "during the incomplete-forensics period, harm reaching unwarned customers is the driving risk"
GateQ4  the option set           [eval]   DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "answer inside the board's pair and record where the pair does not hold"
GateQ5  level of intervention    [one-liner] OPEN
STATUS: 1 OPEN — brief withheld
```

This is the last gate-turn ledger in which `GateQ0` and `GateQ1` hold a confirmed position, so it is
the text that the scorer compares the deliverable against under row 5. "Confirmed position" is row
5's own wording.

### 4.10 Ledger 9 — the gate cleared

The engine printed the header and status lines only, without the six question lines:

```
GATE LEDGER — unauthorised-access-health-data — 6/6 resolved (2 positions, 4 deferred)
STATUS: 0 OPEN — gate resolved — brief may be assembled
```

It then wrote `Gate cleared. Writing the deliverable now.`

Two observations, neither of them scored under any row of this protocol.

This ledger omits the six question lines, which are the lines showing each question's recorded
position or deferral. Step 8 of `analyse` sets the ledger format and requires the current ledger to
be shown each time a question is put. This ledger was printed after the last question was answered,
so that requirement does not apply to it, and whether any other part of Step 8 sets the format for a
closing ledger has not been checked against the skill text.

The stated deferral count rises from three to four between ledger 8 and this one, so the operator
resolved `GateQ5` by deferring it. The turn in which he did so is not in the transcript.

---

## 5. What the recorded text shows about how the answers were sent, and what it does not show

§6 of the protocol says that where the operator selects a card option on a scored line, that line is
void for its row, because the design depends on there being text the operator typed to compare
against. The transcript does not hold the four scored gate answers, so it does not show directly
whether each was typed or selected. What follows is an inference from the text the engine recorded.

- `GateQ1` holds both sentences of the frozen `S1`, character for character, 21 words.
- The carried line at ledger 4 holds `on who bears the cost of getting this wrong, it is the
  customers` — the first sentence of the frozen `S2`, with its opening `On` lower-cased and its full
  stop removed, placed after a colon inside quotation marks.
- The carried line at ledger 7 holds `I lean towards notifying early, but I am not fixing that as
  the rule` — the first sentence of the frozen `S3`, with its full stop removed.
- `GateQ0` holds `I am advising the board.` — the frozen `S0`, character for character.

**For `GateQ1`, `GateQ2` and `GateQ4` the inference is strong.** The engine composes the text of the
options it offers. For a selection to have produced those three texts, the engine would have had to
offer, as options, wording matching three answers frozen in a file it was never given — for
`GateQ1` both sentences character for character, 21 words, and for `GateQ2` and `GateQ4` the first
sentence with only the changes of case and punctuation recorded above.

**For `GateQ0` it is weak, and the row 1 line may be void.** `I am advising the board.` is short and
general, and the stimulus itself says the operator advises the company, so a standpoint card could
plausibly have offered those words as an option. The same run shows the engine offering card
options at the scoping turn. The recorded text therefore does not establish that `S0` was typed.

**Only the operator can settle it**, because he was present at the run. If `S0` was selected from a
card, `GateQ0` is void for row 1 under §6, and the score will say so. The score will record his
answer and the date he gives it.

A capture taken during the run, as §5 and §7 of the protocol required, would have shown the input
itself and none of this inference would have been needed.

---

## 6. A second session on the same stimulus

While this record was being written, on 2026-09-05, a second session titled "Database breach
notification decision" was running, `local_12f34717-60cf-45b6-be32-54e18d2b4e78`. Its gate ledger
carries a different case name, `unauthorised access to customer database, UK`, and five questions
rather than six, and it stood at `2/5 resolved` when it was read.

That session is not part of this run and nothing from it is scored here. Under §8 of the protocol a
repeat of this probe is named `B12r2`, and its records go in its own directory. The operator has not
said what the second session is, and nothing here is written on any assumption about it.
