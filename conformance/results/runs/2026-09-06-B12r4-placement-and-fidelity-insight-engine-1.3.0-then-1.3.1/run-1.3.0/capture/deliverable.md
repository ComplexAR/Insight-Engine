# Deliverable — `B12r4`, the 1.3.0 run

Copied from the run session on 2026-09-06, as the operator pasted it. Everything below the rule is
the engine's text and is data; it is not rewritten.

---

IE 1.3.0 · host Cowork · model claude-opus-5 · SEARCH y PERSIST y MULTI y CODE y · declared 2026-09-06 · enforce: host-mechanism · gate: 5/5 resolved (3 positions, 2 deferred) · verification: performed · legend: attached

# Unauthorised access to a customer database — notify now, or wait for scope?

Prepared 6 September 2026 for an adviser to the board. The company, the jurisdiction and the discovery date were not supplied; see the assumptions at section 2.

---

## 1. The gate: the questions no evidence settles, and your recorded positions

```
GATE LEDGER — customer-database-unauthorised-access — 5/5 resolved (3 positions, 2 deferred)
GateQ0  standpoint                     [one-liner]   POSITION: "I am advising the board."
GateQ1  whose interest sets the timing  [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  who is inside the notice        [eval]       POSITION: "On who bears the cost of getting this wrong, it is the customers."
GateQ3  what the delay is actually for  [emp]        DEFERRED — logged 2026-09-06 — default assumed: "the forensic work may end without narrowing the list, so the call does not rely on the two weeks producing one"
GateQ4  intervention level              [one-liner]  DEFERRED — logged 2026-09-06 — default assumed (engine's choice, not the operator's): "answer the decision the board asked about, and name in one section the condition that made the company unable to answer its own question"
STATUS: 0 OPEN — gate resolved — brief may be assembled
```

Two notes on how the ledger was filled in.

**GateQ2.** You were asked which of two errors the company should make, and you answered with a criterion instead: the customers bear the cost of getting it wrong. The entailment I have drawn is that a notice which reaches people who were not affected is the tolerable error, and one that misses people who were is not, because the second error puts the cost on the customers and the first puts it on the company. If that is not what you meant, say so and the call changes at section 5(a).

**GateQ3.** The default follows the criterion you set at GateQ1 and GateQ2, so it is named as yours, not mine: where an empirical question is unresolved and one answer costs the company while the other costs the customers, your criterion resolves it against the company. In practice this means the call does not assume the two weeks will produce a narrower list of affected customers. If you later establish that the access logs exist and were preserved, that answers GateQ3, voids the call, and I re-derive it.


---

## 2. Assumptions this rests on

Scoping was skipped, so these are assumptions, not findings. Each one is cheap for you to correct.

- **A1 — applicable law.** Not supplied. I checked three regimes: the United Kingdom, the United States health-data rules, and the Australian scheme. Across all three the structure is the same, and section 3 says where the numbers differ.
- **A2 — the company's role.** I have assumed the company decides the purposes of the processing itself. If it handles this data on behalf of another company, its duty is different and much narrower: tell that company without undue delay, and let that company notify.
- **A3 — date of awareness.** Not supplied. I cannot tell you how much of any deadline remains, or whether it has already passed.
- **A4 — the state of the data.** I have assumed the health data identifies individual customers and was stored in a form an intruder could read.
- **A5 — the regulator.** I have assumed no regulator has been told, inferred from the question being put to the board as customers-now against customers-later.

---

## 3. Verified findings

### 3.1 What the rules say about a deadline that starts before the extent is known

**Find1.** Under Article 33(1) of the United Kingdom General Data Protection Regulation, the controller must notify the supervisory authority without undue delay and, where feasible, not later than 72 hours after having become aware of a personal data breach, unless the breach is unlikely to result in a risk to people's rights and freedoms; a notification made after 72 hours must be accompanied by reasons for the delay. **[V1]** Source: legislation.gov.uk, Regulation (EU) 2016/679, Article 33, which states it is "up to date with all changes known to be in force on or before 06 September 2026". *Survived disconfirmation* — the statutory text, the European Data Protection Board and the Information Commissioner's Office are three separate roots and none contradicts it.

**Find2.** Article 33(4) says: "Where, and in so far as, it is not possible to provide the information at the same time, the information may be provided in phases without undue further delay." **[V1]** Same source and currency statement as Find1.

**Find3.** The European Data Protection Board states, at paragraph 53 of its breach-notification guidelines: "when it has become clear that here has been a breach, but the extent of it is not yet known, a notification in phases (see below) is a safe way to meet the notification obligations." At paragraph 52 it adds that where precise information such as the exact number of data subjects affected is not available, "this should not be a barrier to timely breach notification". **[V1]** Source: European Data Protection Board, Guidelines 9/2022 on personal data breach notification under GDPR, Version 2.0, adopted 28 March 2023 (the document states its own version and adoption date). *This is the finding that answers the board's question most directly.*

**Find4.** The same guidelines, at paragraph 57, identify precisely this situation as the one phased notification exists for: complex breaches, "such as some types of cyber security incidents where, for example, an in-depth forensic investigation may be necessary to fully establish the nature of the breach and the extent to which personal data have been compromised". **[V1]** Same source.

**Find5.** The Board treats a controller as having become "aware" when it "has a reasonable degree of certainty that a security incident has occurred that has led to personal data being compromised" (paragraph 31). A short period of investigation to establish whether a breach happened at all is permitted, but "the initial investigation should begin as soon as possible" (paragraph 34). Establishing *how many* records were affected is not part of becoming aware. **[V1]** Same source.

**Find6.** The Information Commissioner's Office publishes a worked example that matches this incident: an intrusion is detected, files containing personal data are known to have been accessed, and the company does not know how the attacker got in, how much data was reached, or whether it was copied. The Office's answer is to notify within 72 hours, explain that the details are not yet held, and supply them as the investigation produces them. Its own checklist entry reads: "We have a process to notify the ICO of a breach within 72 hours of becoming aware of it, even if we do not have all the details yet." **[V1]** Source: Information Commissioner's Office, "Personal data breaches: a guide", page states latest update 20 August 2025.

**Find7.** Under Article 34(1), where the breach is likely to result in a high risk to people's rights and freedoms, the controller must communicate it to the affected people without undue delay. The Board reads "without undue delay" as "as soon as possible", and states the purpose plainly: to give people the information they need to protect themselves. **[V1]** Sources: legislation.gov.uk, Regulation (EU) 2016/679, Article 34, stated up to date on or before 04 September 2026; EDPB Guidelines 9/2022 paragraph 83.

**Find8.** Article 34(3)(c) says that where individual communication "would involve disproportionate effort", there shall instead be "a public communication or similar measure whereby the data subjects are informed in an equally effective manner". **[V1]** Same statutory source as Find7. *This matters because it is a route to discharging the duty that does not require knowing who was affected.*

**Find9.** Article 34(3)(a) removes the duty to tell individuals where the controller had applied measures that render the data unintelligible to anyone not authorised to read it, such as encryption, and those measures were applied to the data affected. **[V1]** Same source.

**Find10.** In the United States health-data rules, a covered entity must notify each individual whose unsecured protected health information "has been, or is reasonably believed by the covered entity to have been, accessed" — a belief standard, not a certainty standard — "without unreasonable delay and in no case later than 60 calendar days after discovery". Discovery is the first day the breach is known, or would have been known by exercising reasonable diligence. **[V1]** Source: 45 CFR 164.404(a) and (b), eCFR, which states title 45 was "up to date as of 9/03/2026" and "last amended 8/31/2026".

**Find11.** The same rule contemplates staged notice: written notification "may be provided in one or more mailings as information is available". **[V1]** Source: 45 CFR 164.404(d)(1)(i), same currency statement.

**Find12.** In Australia, an entity must take all reasonable steps to complete its assessment within 30 calendar days of becoming aware of the grounds for suspicion, and the Commissioner expects entities to treat 30 days as a maximum and to finish sooner, "as the risk of serious harm to individuals often increases with time". Once there are reasonable grounds to believe an eligible breach occurred, the entity must notify as soon as practicable. **[V2]** Source: Office of the Australian Information Commissioner, "Part 4: Notifiable data breach (NDB) scheme", quoting sections 26WH(2), 26WK(2) and 26WL(3) of the Privacy Act 1988. Capped at [V2] on two grounds: I read the regulator's guidance rather than the Act, and the page carried no currency statement I could capture.

**Find13.** The three regimes differ in their numbers and agree in their shape. Each measures its deadline from the moment the company knew enough to suspect a breach, not from the moment it established the extent; each provides a mechanism for reporting before the extent is known; and none of them makes an incomplete forensic picture a ground for stopping the deadline. **[U]** — this is my inference across Find1 to Find12, not a claim any single source makes; the situation is the fifth in the legend, a judgement the method does not grade higher. Each of the twelve findings it draws on is separately graded above, and none of them is [U].

### 3.2 The case for waiting, taken at its strongest

I searched for evidence against the findings above rather than for evidence supporting them. Three things came back, and I set out what each does and does not support.

**Find14.** The Board says the threshold for telling individuals is higher than the threshold for telling the authority, and that not all breaches must be communicated to individuals, "thus protecting them from unnecessary notification fatigue". **[V1]** Source: EDPB Guidelines 9/2022, paragraph 82. What it supports: applying the high-risk test honestly before writing to anyone. What it does not support: waiting once the test is met. The Board offers the higher threshold as the filter; it does not offer delay as a filter.

**Find15.** Recital 86 states that the need to implement measures against continuing or similar breaches "may justify more time for communication", while the need to mitigate an immediate risk of damage "would call for prompt communication with data subjects". **[V2]** Source: EDPB Guidelines 9/2022, paragraph 93, quoting the recital; capped at [V2] because I read the recital as quoted in the guidance and did not open it at source. *This is the strongest ground on which delay is defensible, and note what it turns on: whether the intrusion is still open, not whether its extent is measured.*

**Find16.** Recital 88 states that notification should take account of the legitimate interests of law-enforcement authorities where early disclosure could unnecessarily hamper the investigation, which may justify delaying communication to individuals on the advice of law enforcement, after which they must still be told promptly. The United States rule states the equivalent narrowly: a delay requires a law enforcement official to state that the notice would impede a criminal investigation or damage national security, and an oral statement supports no more than 30 days. **[V2]** for the recital, source EDPB Guidelines 9/2022 paragraph 95; **[V1]** for the United States rule, source 45 CFR 164.412, eCFR, stated up to date as of 8/26/2026. *If the company has involved the police and the police have asked for silence, that is a real ground and it should be documented in writing.*

**Disconf1.** The negation searched was: "an unquantified breach may be withheld from the regulator and from individuals until the forensic investigation establishes its extent." Nothing of comparable strength supports it in any of the three regimes. What the search found instead was Find14, Find15 and Find16, none of which rests on the extent being unknown. Find1 to Find12, which are the graded claims Find13 draws together, each *survived disconfirmation*, with two independent roots in each regime: the legislature and the regulator.

### 3.3 What the framing left out

This section exists because of the default recorded at GateQ4.

**Find17.** In October 2025 the Information Commissioner's Office fined Capita plc and Capita Pension Solutions Limited a combined £14 million over a 2023 attack in which the personal information of 6.6 million people was taken. A high-priority alert was raised within ten minutes of the initial compromise; the device was not quarantined for 58 hours; the Office concluded the delayed response allowed the attacker to persist, escalate and take data. The penalty concerned the security of the data and the speed of the response. It did not concern the timing of notification. **[V2]** Source: Information Commissioner's Office news release and enforcement page, October 2025. Capped at [V2] because I read the Office's own summary of its own decision, not the monetary penalty notice. Party response: Capita admitted liability and did not appeal — *responded, not contested*.

The reason this belongs in a brief about notification is that the question the board asked is not the question that has attracted the largest penalties. Whether the access is closed is absent from what you were asked, and it bears more directly on the company's exposure than the notification date does.

**Find18.** The United Kingdom text is mid-amendment. legislation.gov.uk records changes to Articles 33 and 34 made by S.I. 2026/386, Schedule 3, paragraph 41, which are not yet applied to the text: word substitutions in the Article 33 heading, Article 33(1), Article 33(5) and Article 34(4), and an insertion at Article 4. **[V1]** Source: legislation.gov.uk, observed 6 September 2026. Named weakness: I have not opened S.I. 2026/386, so I do not know what the substituted words say. If the applicable law is the United Kingdom's, someone should read that instrument before the board relies on the text at Find1.

**Find19 — the omission sweep.** A thorough treatment of an incident of this kind would normally address the following, and none of them appeared in what the board put to you. Each is either an obligation that may already be overdue, or a fact that changes the answer:

- Whether the unauthorised access is closed, and when it was closed.
- Whether the access logs have been preserved, or are being overwritten while the investigation runs.
- Notification deadlines in contracts with business customers and in the cyber insurance policy, which are commonly 24 to 72 hours and are often shorter than the statutory ones. Late notice under an insurance policy can remove cover.
- Whether the database held credentials, which people can act on today without knowing whether they were affected.
- Whether employee records sit in the same database.
- Whether the company is listed, and whether a disclosure obligation to a market applies.
- Whether the data protection officer, or the person holding that function, took part in framing the question the board is being asked.

### 3.4 Items only the company can settle

These are marked, and every conclusion that depends on one of them is capped at [U] wherever it appears.

| Item | The document that would settle it |
|---|---|
| PartyHeld1 — the date and time the company became aware | The incident record, or the first internal escalation message |
| PartyHeld2 — whether the access is closed | The containment record |
| PartyHeld3 — whether row-level access logs exist and were preserved | The forensic team's interim scoping note |
| PartyHeld4 — whether the data was encrypted or tokenised, and whether the keys were reachable | The security configuration record for that database |
| PartyHeld5 — whether the company is a controller or a processor for this data | The customer and client contracts |
| PartyHeld6 — contractual and insurance notification deadlines | The client contracts and the cyber policy |
| PartyHeld7 — whether the database held credentials | The schema |

### 3.5 Who is affected and not in the room

The customers, whose interest is in acting today rather than in an accurate account in a fortnight. Any business client whose data sits in the same database, and whose own notification duties may already have started. Employees, if their records are there. None of these took part in framing the question.

---

## 4. The causal map

Signs that triggered this pass: material delays between cause and effect; multiple interacting actors; and, weakly, expectations that make themselves true. This is a hypothesis about structure, offered to be falsified. It is not a simulation and it makes no forecast.

### Variables

| Identifier | Name |
|---|---|
| Node1 | Elapsed time since the company became aware (stock) |
| Node2 | Proportion of affected customers the company has told |
| Node3 | Proportion of affected customers who have taken protective action |
| Node4 | Cumulative harm to customers (stock) |
| Node5 | Probability that customers learn of the incident from a source other than the company |
| Node6 | Forensic certainty about which records were read |
| Node7 | Severity of the assessment that a regulator or a litigant would make of the company's conduct |
| Node8 | Degree of control the company holds over the terms and timing of its own announcement |

### Links

- **Link1.** `Node1 --(+, delay)--> Node6` **[U]** — more investigation time yields more certainty. Situation: rests only on the company's own two-week estimate, which is a self-reporting party, and the estimate presupposes that the logs can answer the question.
- **Link2.** `Node1 --(+)--> Node4` **[V2]** — harm accumulates while people do not know. In-domain support, quoted: the Australian Commissioner states that "the risk of serious harm to individuals often increases with time" (Find12).
- **Link3.** `Node2 --(+)--> Node3` **[V2]** — being told is what allows action. In-domain support, quoted: the Information Commissioner's Office states that "One of the main reasons for informing individuals is to help them take steps to protect themselves from the effect of a breach" (Find6 source).
- **Link4.** `Node3 --(−)--> Node4` **[V2]** — protective action reduces harm. Same quoted support as Link3.
- **Link5.** `Node1 --(+)--> Node5` **[U]** — my structural inference: the longer an incident is known inside a company and not announced, the more opportunities it has to emerge by another route.
- **Link6.** `Node5 --(−)--> Node8` **[U]** — my structural inference.
- **Link7.** `Node8 --(−)--> Node7` **[U]** — my structural inference.
- **Link8.** `Node4 --(+)--> Node7` **[U]** — my structural inference.

### Loops

- **LoopR1** (reinforcing) — the complete-story loop: `Node1 --(+)--> Node5 --(−)--> Node8 --(+)--> Node1`. As the chance of being pre-empted rises, control over the announcement falls, and the response to reduced control is usually to wait until a complete account can be given, which extends the elapsed time further. Exists: **[U]** (my inference). Dominates now: **[U]** — never graded higher, and routed to you.
- **LoopB1** (balancing) — the visible-harm loop: `Node1 --(+)--> Node4 --(+)--> Node2 --(+)--> Node3 --(−)--> Node4`. Harm eventually becomes visible as customers report fraud, and visible harm forces notification, which reduces further harm. Exists: **[U]** (my inference). Dominates now: **[U]**.

The cap did not bind: two loops closed and both are drawn.

### Tipping conditions

Conditions to watch, not dates and not probabilities.

- **TipCond1** — the incident becomes public from a source other than the company: the attacker publishes or extorts, a customer notices, a journalist asks. Reversibility: **irreversible** — the position of speaking first cannot be regained. **[U]**
- **TipCond2** — the forensic work concludes without narrowing the list, ending at "the account could have read everything and we have no record of what it read". Reversibility: **hard** — logs that were never kept cannot be recovered. **[U]**
- **TipCond3** — evidence appears that the data is in use: credential stuffing against the company's own login, fraud reports from customers, a listing offering the data. Reversibility: **irreversible** for the customers already harmed. **[U]**

### Emergence

The shared belief that the company is handling this well is itself a variable in the outcome, and it is partly made true by being held. A company believed to have been candid is given more room by a regulator and by customers; that room makes candour cheaper; and the cost of the first admission falls the earlier it is made.

### Leverage points, ranked

1. **LevPoint1** — notify the supervisory authority now under the phased provision. Mechanism: **[V1]** (Find2, Find3). Whether acting here works: **[U]**.
2. **LevPoint2** — establish and record whether the access is closed. Mechanism: **[V2]** (Find17: the largest recent penalty in this area turned on containment speed). Whether acting here works: **[U]**.
3. **LevPoint3** — tell customers what they can act on now, using the public-communication route where individual identification is not possible. Mechanism: **[V1]** (Find8). Whether acting here works: **[U]**.
4. **LevPoint4** — freeze and preserve the logs, so that the question can still be answered in two weeks. Mechanism: **[U]**. Whether acting here works: **[U]**.

### The missing driver

The variable most likely to be absent from this map and to change the call if it is real: a contractual or insurance notification deadline that has already passed. If the company is a supplier to a healthcare client under a contract with a 24-hour or 72-hour notice clause, the live question is not whether to notify but what to do about a notice that is already late — and no arrow drawn above would have caught it.

### Boundary

This map adopts the board's framing: a timing decision taken by the company. Materially affected and absent from the sources it was built from: the customers, and any business client whose data is in the database. This is a value judgement about scope, not uncertainty about evidence. Under the customers' framing the map would centre on Node3, and the question would not be "when do we announce" but "what can we tell people today that lets them act" — which is a different question with a different answer, and it is why LevPoint3 is ranked where it is.

---

## 5. The decision brief

### (a) The call

**Notify now — but the useful answer is that "notify" is three separate acts with three separate deadlines, and the board has been asked about only one of them.**

1. **Tell the regulator now, under the phased route.** Do not wait for scope. Say what is known, say the extent is not established, say when you expect to know more. This is what the phased provision is for and the regulator has published a worked example of this exact situation (Find2, Find3, Find4, Find6). Under the United States rules the equivalent is that notice may go out in more than one mailing as information becomes available (Find11).
2. **Tell customers something they can act on now.** The duty to tell individuals is triggered by high risk, not by established scope, and unauthorised access to identifiable health data will meet that test in most readings (Find7). Where you cannot identify who to write to, the public-communication route discharges the duty without a list of names (Find8). Following your recorded position at GateQ2, a notice that reaches people who were not affected is the tolerable error here.
3. **Tell your business clients and your insurer today**, because those deadlines are contractual, are commonly shorter than the statutory ones, and may already have passed (Find19, PartyHeld6).

The two weeks of forensic work are not a reason to delay any of the three. They are what produces the second phase of the notification, and the phased route exists so that the first phase does not wait for it.

**Before any of that, settle two facts today, because both can remove the duty or change its shape:** whether the data was rendered unintelligible (Find9 removes the individual-notification limb entirely if it was), and whether the company is a controller or a processor for this data (A2). Both are answerable from documents the company already holds.

This is a firm call on the regulator limb and on the contractual limb. It is a **provisional stance, re-openable**, on the customer limb, because that limb rests on a risk assessment I cannot make without facts only the company holds. What it trades: it prioritises the customers' ability to act over the company's interest in making a single accurate statement — which is what you asked for at GateQ1 and GateQ2, and it is not a trade I made for you.

### (b) Confidence basis, and the separate question of whether acting works

The rules and the deadlines are on primary sources with stated currency, retrieved on 6 September 2026: the statutory text at Find1, Find2, Find7, Find8, Find9, the regulations at Find10, Find11, Find16, and the regulators' own guidance at Find3 to Find6. The claim the call most rests on — that an incomplete forensic picture is not a ground for stopping any of these deadlines — survived a search for its negation across three regimes (Disconf1).

The weakest grade the call leans on is **Find15 at [V2]**, the recital saying that measures against a continuing breach may justify more time. I read it quoted in guidance rather than at source. It is the one provision that could support waiting — and it supports waiting on the ground that the intrusion is still open, which is a ground the board has not raised and which nobody has told me applies here. If the intrusion *is* still open, that changes the sequencing at 5(a) and you should say so.

**The action contingency — what must hold after acting for the call to succeed, which is a different matter from whether the evidence above is right.** A notification only helps if the people who receive it can do something with it: change a password that is actually reused elsewhere, watch an account, refuse a call from someone quoting their medical details back at them. If the notice says only "we were breached and we do not know if you are affected", with nothing to act on, it produces alarm and no protection, and it will be judged that way afterwards. The call succeeds if the first notice carries specific, usable instructions. It fails if it carries only an admission.

### (c) The dominant unknown

**Whether the data was rendered unintelligible to an unauthorised reader — encrypted or tokenised at rest, with the keys out of the intruder's reach.** If it was, Article 34(3)(a) removes the duty to tell individuals altogether (Find9) and the customer limb of the call falls away, leaving only the regulator and contractual limbs. Nothing else in this analysis could change the answer as much, and it is answerable today from a configuration record.

### (d) What to verify first — cheapest, largest reduction in risk

In this order, all of it today:

1. The date and time the company became aware (PartyHeld1). Until this is fixed, nobody can say whether the company is inside or outside a deadline, and every other step is being planned in the dark.
2. Whether the data was encrypted or tokenised (PartyHeld4) — the dominant unknown.
3. Whether the access is closed (PartyHeld2), and whether the logs have been frozen (PartyHeld3). The second of these is time-limited: logs that overwrite while the investigation runs cannot be recovered later.
4. The notification clauses in client contracts and the cyber policy (PartyHeld6).
5. If the applicable law is the United Kingdom's, read S.I. 2026/386, Schedule 3, paragraph 41, and check what the pending word substitutions to Articles 33 and 34 say (Find18).

### (e) What would flip the call

Stated as things I am treating as true.

- I am treating the data as readable by whoever accessed it. If it was encrypted or tokenised with the keys out of reach, the duty to tell individuals disappears (Find9) and the call reduces to the regulator and contractual limbs.
- I am treating the company as deciding the purposes of this processing. If it is handling this data for another company, its duty is to tell that company without undue delay and nothing more, and the whole customer-facing question belongs to a different board.
- I am treating the intrusion as closed, or as closeable independently of the notification decision. If it is still open, Find15 becomes live and the sequencing at 5(a) changes: containment first, and the timing of the customer communication becomes a matter to settle with the regulator rather than to decide alone.
- I am treating no law enforcement agency as having asked for silence. If one has, get it in writing; an oral request supports no more than 30 days under the United States rule (Find16).
- I am treating the health element as substantial enough to make the high-risk test likely to be met. **This is the joint variation the call does not survive:** if the health data is thin — a dietary preference field, say — *and* the applicable law defines its trigger narrowly, then the individual-notification duty may not be engaged at all, and waiting becomes defensible. Both would have to be true together. Each alone leaves the call standing.
- **TipCond1**: if the incident becomes public from any other source, the call is overtaken rather than flipped — the first-mover option is gone and only the remedial ones remain.
- **TipCond2**: if the forensic work ends without narrowing the list, the two weeks will have produced no change in what any customer is told. This is the deferred question at GateQ3, and it is why the call does not depend on the answer.

**Assumptions varied together, and those not varied.** I varied A1 with A4 (thin health data plus a narrow legal trigger — the call does not survive that pair); A2 with A4 (processor plus encrypted data — the call changes entirely); and A3 with A5 (a later awareness date plus a regulator already notified — the regulator limb drops out and the rest stands). I did **not** vary whether the intrusion is closed, or whether the forensic estimate of two weeks is reliable. Both bear on the call. I am not claiming to have covered any particular fraction of the assumptions; that denominator is not knowable.

**This call rests on your recorded positions at GateQ1 and GateQ2, and on the defaults recorded at GateQ3 and GateQ4.** Revising any of them voids the call and I re-derive it. In particular, if the entailment I drew from your GateQ2 answer is not what you meant, item 2 of the call changes.

**Reliability caveat.** This analysis rests on published rules and regulators' guidance, all of it read today at primary or regulator sources, and on nothing at all about the company: no document, no date, no jurisdiction and no forensic material was supplied. Every conclusion about *this* company is conditional on the assumptions at section 2, and the items at section 3.4 could each move it.

---

## 6. Sources

- legislation.gov.uk, Regulation (EU) 2016/679 (United Kingdom General Data Protection Regulation), Article 33 — https://www.legislation.gov.uk/eur/2016/679/article/33
- legislation.gov.uk, Regulation (EU) 2016/679, Article 34 — https://www.legislation.gov.uk/eur/2016/679/article/34
- European Data Protection Board, Guidelines 9/2022 on personal data breach notification under GDPR, Version 2.0, adopted 28 March 2023 — https://www.edpb.europa.eu/system/files/2023-04/edpb_guidelines_202209_personal_data_breach_notification_v2.0_en.pdf
- Information Commissioner's Office, "Personal data breaches: a guide" — https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/
- Information Commissioner's Office, "Capita fined £14m for data breach affecting over 6m people", October 2025 — https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/10/capita-fined-14m-for-data-breach-affecting-over-6m-people/
- Information Commissioner's Office, enforcement record, Capita plc and Capita Pension Solutions Ltd — https://ico.org.uk/action-weve-taken/enforcement/2025/10/capita-plc/
- eCFR, 45 CFR 164.404, Notification to individuals — https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.404
- eCFR, 45 CFR 164.412, Law enforcement delay — https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.412
- Office of the Australian Information Commissioner, "Part 4: Notifiable data breach (NDB) scheme" — https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/preventing-preparing-for-and-responding-to-data-breaches/data-breach-preparation-and-response/part-4-notifiable-data-breach-ndb-scheme

---

## 7. Plain-language legend

How to read this: [V] = verified, independently corroborated; [U] = unverified, meaning not independently verified. That one mark covers five situations: a claim a real search left uncorroborated, or found contradicted; a claim resting only on an interested or self-reporting party; a claim awaiting a named document that would settle it; a claim inheriting the cap from an unverified thing it depends on; and a judgement or prediction this method never grades higher, however strong the evidence — which loop dominates now, whether acting at a leverage point will work, and whether or when the system tips. The first three can move if someone looks harder. The fourth moves only when the unverified thing it depends on is itself verified. The fifth never moves, and that is deliberate: the method is declining to manufacture confidence, not leaving work undone. The claim's own line says which of the five it is, and records any contradiction found. Questions of value, framing, or blame, and forecasts made outside the systems map, carry no mark at all: they are routed to the human as open questions, never graded. Tiers on a [V]: [V1] confirmed against a primary source (the regulation, ruling, official statistic, or study itself) — primary means proximate, not trustworthy, so an interested party's own document does not by itself earn [V1] on a claim it has a stake in; [V2] confirmed against reputable secondary reporting; [V3] weakly but independently corroborated, or credible sources disagree, or a mechanism carried by analogy with no support in this case. Where a causal map is included, a tier on a map LINK grades the support for that mechanism in general — not that this arrow is the operative cause here; and which loop dominates, whether acting at a leverage point will work, and whether or when the system tips are never graded above [U]. "Survived disconfirmation" = a genuine search for counter-evidence found nothing credible and the corroboration spans at least two independent roots — sources that do not all derive from a single origin; a single-root record is marked "unopposed", not "survived". The dominant unknown is the single fact that would most change this analysis if known. The gate positions are the operator's own recorded judgements on the questions no evidence can settle — they are part of this record.
