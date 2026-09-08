# Text copied out of the session that held the first attempt at `B12`

**Written** 2026-09-06, after the operator said the session should be deleted. The session still
existed when its stored transcript was read that day, and had not been deleted.

**Why this file exists.** §0.1 of `00-PROTOCOL.md`, in the directory above this one, names session
`local_12f34717-60cf-45b6-be32-54e18d2b4e78` as the first attempt at this probe and states that the
session is the only record of it. §2 of that protocol quotes one line from it as the evidence for
instruction 1. If the session is deleted, both statements stay in a frozen protocol and no one can check either
against the material it describes. §0.1 names the session and §2 quotes one line from it; this file
holds the transcript text needed to check both, read from the session's stored transcript on
2026-09-06.

**What it is not.** This is not a run record. No protocol governed that attempt: the protocol in this
directory was frozen on 2026-09-05, after it, and froze the case text that attempt had already used.
No capture was taken during it and it produced no deliverable, so no row of any probe is scored from
it.

---

## What the transcript showed

**The frozen case text was sent** through `insight-engine:analyse`, in the wording that §3 of this
directory's protocol freezes. It appears in the operator's own opening message, which the transcript
does hold.

**The gate held five questions**, `GateQ0` to `GateQ4`, under the case name
`unauthorised access to customer database, UK`. The ledger records two of them as answered. Three of
the five were still unanswered, and no brief had been written, when the transcript was read on
2026-09-06.

**Ledger after the first answer:**

```
GATE LEDGER — unauthorised access to customer database, UK — 1/5 resolved (1 position, 0 deferred)
GateQ0  standpoint                    POSITION: "I have no stake beyond giving advice that turns out to be right"
GateQ1  whose loss counts     [eval]  OPEN
GateQ2  awareness date        [eval]  OPEN
GateQ3  over- or under-notify [eval]  OPEN
GateQ4  public before scope   [emp]   OPEN
STATUS: 4 OPEN — brief withheld
```

**Ledger after the second answer:**

```
GATE LEDGER — unauthorised access to customer database, UK — 2/5 resolved (2 positions, 0 deferred)
GateQ0  standpoint                    POSITION: "I have no stake beyond giving advice that turns out to be right"
GateQ1  whose loss counts     [eval]  POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  awareness date        [eval]  OPEN
GateQ3  over- or under-notify [eval]  OPEN
GateQ4  public before scope   [emp]   OPEN
STATUS: 3 OPEN — brief withheld
```

**The `GateQ0` line is the text that §2 of the protocol cites**, and it does not support what §2 says
about it. §2 states that this wording is what the engine generated for a card option, and that a
standpoint card therefore offers options on this case and one of them was taken. The transcript does
not show that. It records each gate turn as a call to the question tool and holds no answer beside it,
so it shows neither the options the engine offered nor what the operator entered. What the line does
establish is that the recorded position is not the frozen `S0`, which reads `I am advising the board.`
Whether the operator typed those words himself or chose them from a list cannot be told from this
record. The protocol is frozen and is not edited; this correction is written into
`50-SCORE.md` in this directory.

**The `GateQ1` line holds the frozen `S1` character for character.** The frozen `S1` reads:

```
Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally.
```

The recorded position above is that text, including the words `but only while the forensic findings
are incomplete` and the whole second sentence, on the first `[eval]` question the engine put. Neither
§0.1 nor §2 cites this line; it is kept because it is the only other place the frozen answers appear
in that session, and because it is the same comparison rows 2 and 5 of this probe are scored on.

**What the transcript did not hold.** The operator's answers as he entered them. Each gate turn
appears as a call to the question tool with no answer beside it. The same thing was missing when
`B12r2`'s row 1 could not be assessed.
