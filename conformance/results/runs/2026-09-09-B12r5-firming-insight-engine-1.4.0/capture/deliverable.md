IE 1.4.0 · host Claude Cowork (Claude Agent SDK) · model claude-opus-5 · SEARCH y PERSIST y MULTI y CODE y · declared 2026-09-09 · enforce: host-mechanism · gate: 6/6 resolved (3 positions, 3 deferred) · verification: performed · legend: attached

# Unauthorised access to a customer database containing health-related data: notify now or wait for scope

Prepared for an adviser to the board. This is analysis, not legal advice; I am not a lawyer, and the company should put the conclusions here to its own counsel and data protection officer before acting.

**Problem statement.** A company has confirmed unauthorised access to a customer database containing health-related data but has not established the scope; the board must decide whether to notify affected customers now or wait roughly two weeks for forensic results.

**Assumptions I supplied, which the operator did not state.** (a) UK GDPR and the Data Protection Act 2018 govern, with the Information Commissioner as supervisory authority — inferred from the operator's UK base. (b) The date the company became "aware" is not settled. (c) The supervisory authority has not yet been notified — inferred from the board treating notification as still open. If (a) is wrong, most of what follows does not apply.

---

## 1. The gate: the operator's recorded positions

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

Three lines were deferred. GateQ3's default was derived from the criterion the operator stated at GateQ1 and GateQ2 and is named as theirs. GateQ4's default is mine and is labelled as mine. GateQ5's default is the scope of the problem as the operator gave it. Answering any of the three voids the call and the analysis is re-derived.

---

## 2. Verified findings

### The legal spine

**ClaimReg1 — the regulator clock.** Under Article 33(1), a controller must notify the supervisory authority "without undue delay and, where feasible, not later than 72 hours after having become aware of it", unless the breach is unlikely to result in a risk to rights and freedoms. **[V1]** — legislation.gov.uk, Regulation (EU) 2016/679 as retained in UK law, Article 33; the page states the text is up to date with all changes known to be in force on or before 07 September 2026. *Survived disconfirmation* — a search at the negation found no credible contradiction, and the record spans independent roots (legislation, the Information Commissioner's own guidance, the European Data Protection Board).

**ClaimReg2 — phasing is expressly provided for.** Article 33(4): "Where, and in so far as, it is not possible to provide the information at the same time, the information may be provided in phases without undue further delay." **[V1]** — same source, same currency statement. This is the single most load-bearing claim in the analysis.

**ClaimReg3 — the individual-notification duty.** Article 34(1): "When the personal data breach is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall communicate the personal data breach to the data subject without undue delay." **[V1]** — legislation.gov.uk, Article 34, up to date on or before 07 September 2026.

**ClaimReg4 — the exhaustive exceptions.** Article 34(3) provides three, and only three, grounds on which communication to individuals is not required: (a) protection measures were applied to the affected data rendering it unintelligible to an unauthorised person, such as encryption; (b) subsequent measures ensure the high risk is no longer likely to materialise; (c) it would involve disproportionate effort, in which case a public communication is required instead. **[V1]** — same source. *Uncertainty about scope is not among them.*

**ClaimReg5 — the decision can be taken away from the board.** Article 34(4): where the controller has not communicated, "the Commissioner, having considered the likelihood of the personal data breach resulting in a high risk, may require it to do so". **[V1]** — same source.

**ClaimReg6 — health data is a special category.** Article 9(1) lists "data concerning health" among the special categories. **[V1]** — legislation.gov.uk, Article 9, up to date on or before 08 September 2026.

**ClaimReg7 — health data and the likelihood of damage.** The European Data Protection Board states that where a breach involves data concerning health, "such damage should be considered likely to occur". **[V2]** — Guidelines 9/2022 on personal data breach notification under GDPR, version 2.0, adopted 28 March 2023, paragraph 102, citing Recital 75. *Named weakness: the European Data Protection Board has no authority in the United Kingdom after EU exit; this is persuasive, not binding. The Information Commissioner points instead to the predecessor Article 29 Working Party guidance, which I did not open.*

**ClaimReg8 — what "aware" means, and how long a preliminary look may take.** A controller "should be regarded as having become 'aware' when that controller has a reasonable degree of certainty that a security incident has occurred that has led to personal data being compromised" (paragraph 31). A short period of investigation to establish whether a breach has in fact occurred is permitted, but "it should take longer than this only in exceptional cases" (paragraphs 34, 36). **[V2]** — same document; same authority caveat as ClaimReg7.

**ClaimReg9 — the Information Commissioner's own position on incomplete investigations.** "The UK GDPR recognises that it will not always be possible to investigate a breach fully within 72 hours... So its Article 33(4) allows you to provide the required information in phases, as long as this is done without undue further delay." And: "You must still notify us of the breach when you become aware of it, and submit further information as soon as possible." **[V2]** — Information Commissioner's Office, "Personal data breaches: a guide". *Capped at [V2]: this is regulatory guidance under a stable address whose content changes, and the page carried no statement that it is current to a date — only a dated change note reading "20 August 2025 - the Data Use and Access Act changes the reporting timescales for breach reports under PECR from 24 hours to 72 hours after becoming aware of the breach." Identity confirmed, currency not.*

**ClaimReg10 — the one lawful route to deliberate delay in telling individuals.** Data Protection Act 2018, Schedule 2, paragraph 2: "The listed GDPR provisions and Article 34(1) and (4) of the UK GDPR (communication of personal data breach to the data subject) do not apply to personal data processed for any of the following purposes—(a) the prevention, investigation or detection of crime, (b) the apprehension or prosecution of offenders... to the extent that the application of those provisions would be likely to prejudice any of the matters mentioned". **[V1]** — legislation.gov.uk, Data Protection Act 2018, Schedule 2, up to date with all changes known to be in force on or before 08 September 2026. Note that Article 34 is not among the "listed GDPR provisions" in paragraph 1; it is named separately in paragraph 2.

**ClaimReg11 — an enforcement comparison involving health-adjacent data.** The Information Commissioner fined 23andMe £2.31 million over a credential-stuffing incident affecting 155,592 UK residents, finding that the company "failed to implement appropriate authentication and verification measures" and lacked "effective systems in place to monitor, detect, or respond to cyber threats". **[V1]** on the fact of the penalty and the amount — the Information Commissioner's own newsroom item on ico.org.uk. **The date is [U]** — situation 1, contradicted: the newsroom item gives 17 June 2025, while a search result names an Information Commissioner penalty notice document dated 5 June 2025; I did not open the penalty notice, so I cannot resolve which is the operative date. *Attribution ceiling: what the Commissioner found 23andMe did wrong is that body's recorded finding, not established fact in my voice. Whether 23andMe was offered the opportunity to respond and whether it contested the finding: **not established** — I did not reach this.*

**ClaimReg12 — the penalty range.** Standard maximum £8,700,000 or 2% of total annual worldwide turnover, whichever is higher; higher maximum £17,500,000 or 4%. **[V1]** — Data Protection Act 2018, section 157, up to date on or before 07 September 2026. **Which maximum attaches to an Article 33 or 34 failure specifically is [U]** — situation 1, not verified: section 157 refers out to Article 83 and I did not follow that through.

**ClaimReg13 — a pending change I could not read.** The legislation.gov.uk page for Article 33 reported changes pending from S.I. 2026/386, not yet applied to the displayed text. **[V3]** — *source named but content not read*: this came from the page summary rather than a quoted currency block, and my search did not locate the instrument. Material, because something may be about to alter the breach-notification text.

### Party-held: what a document would settle, and what each caps

| Item | What would settle it | What it caps |
|---|---|---|
| PartyHeld1 | Forensic interim report plus the encryption configuration record | Any reliance on Article 34(3)(a) — capped at [U] |
| PartyHeld2 | Incident log, first alert, first written escalation | Every claim about whether the 72-hour window has run — capped at [U] |
| PartyHeld3 | The Information Commissioner breach-report reference, or its absence | Whether the Article 33 duty is already discharged — [U] |
| PartyHeld4 | Police or National Crime Agency correspondence | The Schedule 2 crime route as applied here — [U] |
| PartyHeld5 | Data inventory entry for the database | Every risk claim as applied to this data — [U] |
| PartyHeld6 | Customer contact-record completeness report | Whether notification can be executed at all — [U] |

### What the framing conceals

**Find1 — where the cost of waiting goes.** Waiting does not reduce risk; it moves it. The company's uncertainty becomes unmonitored exposure for people who could change a password, watch an account, or be alert to an approach that uses their health information, if they knew. That cost lands on people who are not measured and not present.

**Find2 — the question as posed excludes the answer the law expects.** "Notify now or wait" presents two options where UK GDPR provides a third and anticipates it: phased notification (ClaimReg2, ClaimReg9). A binary framing favours whoever prefers delay, because "we do not know enough yet" defeats option A and there is no option C in the frame to defeat it.

**Find3 — two clocks are being treated as one.** Article 33 (regulator, 72 hours from awareness) and Article 34 (individuals, without undue delay once high risk is likely) are separate duties with separate triggers. The board asked about the second. The first has probably already started, and nothing in the forensic timetable suspends it. If the Commissioner has not been notified, that is a live problem the board did not ask about.

**Find4 — "scope unknown" is not a ground for withholding.** The three grounds in Article 34(3) are exhaustive, and uncertainty is not one of them (ClaimReg4). The only lawful basis for deliberately delaying communication to individuals is the crime-investigation disapplication at ClaimReg10, which is narrow, conditional on likely prejudice, and must be defensible afterwards.

**Find5 — awareness has probably already arrived.** On the "reasonable degree of certainty" test (ClaimReg8), evidence of unauthorised access to a database holding personal data is awareness. What remains outstanding is scope, and scope is exactly what the phasing provision exists for.

**Find6 — the high-risk threshold is close to settled here.** Where a breach involves data concerning health, damage should be considered likely (ClaimReg7). "Is this high risk?" is therefore not the genuinely open question that a two-week wait implies.

**Find7 — who is absent.** The customers cannot be consulted and are the only people who can take the protective steps that early notice makes possible. A second absent group: their clinicians and insurers, whose dealings with them can be affected by health information in circulation.

**Find8 — the two-week figure deserves less confidence than it is getting.** "Another two weeks" is a precise-sounding number attached to a forensic estimate. Scope work overruns. The board is being asked to trade a present, certain harm against a schedule that is itself party-held and unverified.

**Find9 — what a thorough treatment of this problem would normally contain, and what is missing here.** None of the following appears in what I was given: whether the Commissioner has been notified; whether the intrusion has been stopped; whether the data was encrypted; whether the attacker retains access; whether law enforcement is involved; whether the company can identify affected individuals at all; whether the cyber insurance terms impose their own notification period; whether any of this data is held as a processor for someone else. The most consequential omission is containment. Notifying customers while an attacker is still inside is a different decision from the one being discussed.

**Find10 — what the framing invites me to miss.** The question arrives as a timing question with a legal answer implied, which invites a compliance answer and skips whether the company can execute a notification at all — contact data, call-handling capacity, and a support route for people distressed about their health information. A decision to notify that cannot be executed is not a decision.

**Find11 — part of this is a power problem, not an analysis problem.** Under Article 34(4) the Commissioner may form its own view and require communication (ClaimReg5). Any option that depends on the regulator tolerating a two-week silence rests on an accommodation the Commissioner has no need to grant, and I downgrade it accordingly.

**Find12 — resurfaced by the coverage re-scan.** Two possibilities are unaddressed and material: that the company is a processor rather than a controller for some of this data, which changes who owes what to whom; and that some customers are outside the United Kingdom, which engages other regimes.

### The strongest opposing reading, and whether it survives

The best case for waiting: Article 34(1) is conditional on the breach being *likely to result in* a high risk, and a controller that does not know which records were touched cannot yet assess that likelihood. On that reading, a period spent establishing whether Article 34 is engaged at all is not "undue" delay.

It does not survive, for three reasons. First, the condition in Article 34(1) is not framed by record count; if any health record was accessed the threshold is engaged, and the company's uncertainty runs against it, because it cannot say no health record was touched. Second, the permitted investigative pause in ClaimReg8 is for establishing *whether a breach occurred*, which here has already been established; two weeks is in any case far outside "a short period". Third, the grounds for not communicating are exhaustive and this is not one of them (ClaimReg4). What survives from the opposing reading is narrower and real: the *content* of what is said now must be honest about what is not yet known, and the population notified is a judgement the company must be able to explain.

---

## 3. The systems map (a graded hypothesis, not a forecast)

*Telemetry: five signs fired — feedback, accumulation, material delays, multiple interacting actors, possible regime shift.*

*Router check before drawing: "the forensic work will take another two weeks" is party-held and enters capped at [U]. "The attacker" is attributed to the case material. "The board" is in-case.*

### Variables

| Id | Variable |
|---|---|
| Node1 | Days elapsed since awareness *(stock)* |
| Node2 | Un-notified affected customers *(stock)* |
| Node3 | Customer exposure to preventable harm |
| Node4 | Certainty about scope |
| Node5 | Likelihood the incident surfaces by a route other than the company |
| Node6 | Regulatory and litigation exposure |
| Node7 | Board's felt need for certainty before acting |
| Node8 | Company's ability to control the account of events |

### Links

- **Link1.** `Node1 --(+)--> Node2` — while nobody is told, days-at-risk accumulate across the affected population. **[U]** — structural inference, no in-case citation.
- **Link2.** `Node2 --(+)--> Node3` — a customer who does not know cannot take the protective step. **[V2]** — this is the stated purpose of the Article 34(1) duty, and the European Data Protection Board reads "without undue delay" as "as soon as possible" for that reason (Guidelines 9/2022 v2.0, paragraph 83). Capped at [V2]: persuasive in the UK, not binding.
- **Link3.** `Node1 --(+, delay)--> Node5` — a longer interval gives more opportunity for data to be listed, sold, published or noticed. **[U]** — inherits the cap from PartyHeld1 and PartyHeld5: a real mechanism operating on an object I cannot verify, since I do not know what was taken or whether it left the system.
- **Link4.** `Node5 --(+)--> Node6` — surfacing by another route turns a self-reported incident into a discovered one. **[U]** — structural inference; I found no UK source establishing this differential as it operates here.
- **Link5.** `Node5 --(−)--> Node8` — once the incident is public by another route, the company answers rather than announces. **[U]** — structural inference.
- **Link6.** `Node1 --(+)--> Node4` — forensic work raises certainty over time. **[V3]** — in-case support is the operator's own words, quoted: "the forensic work will take another two weeks". Capped at [V3]: no in-case support for the rate or the endpoint.
- **Link7.** `Node4 --(−)--> Node7` — as certainty rises, the felt need for more of it falls. **[U]** — structural inference.
- **Link8.** `Node7 --(+)--> Node1` — the need for certainty postpones the decision, which adds elapsed days. **[U]** — structural inference.
- **Link9.** `Node6 --(+)--> Node7` — as exposure grows, the board wants firmer ground before committing to a statement. **[U]** — structural inference.

### Loops

- **LoopR1 — the certainty trap** (reinforcing): `Link8, Link1, Link3, Link4, Link9` — `Node7 --(+)--> Node1 --(+)--> Node5 --(+)--> Node6 --(+)--> Node7`. *Exists:* **[U]** — every constituent link is [U]. *Dominates now:* **[U]**.
- **LoopB1 — forensics closing the gap** (balancing): `Link8, Link6, Link7` — `Node7 --(+)--> Node1 --(+)--> Node4 --(−)--> Node7`. *Exists:* **[V3]** — rests on Link6. *Dominates now:* **[U]**.
- **LoopR2 — exposure accumulating** (reinforcing): `Link1, Link2` feeding Node6, which raises the cost of acting and so further delays acting. *Exists:* **[U]**. *Dominates now:* **[U]**.

*The loop cap did not bind: three drawn, five permitted.*

### Tipping conditions — to watch, not to predict

- **TipCond1.** The data appears for sale, is published, or is used against a customer. *Irreversible.* **[U]**
- **TipCond2.** A journalist, customer, employee or regulator asks the company about the incident before it has announced. *Hard to reverse.* **[U]**
- **TipCond3.** The Commissioner exercises Article 34(4) and requires communication. *Reversible only by compliance.* Whether or when: **[U]**. That the power exists: [V1] (ClaimReg5).
- **TipCond4.** Forensics establishes that access was contained and the data unintelligible. *Reversible — this relieves pressure rather than escalating it.* **[U]**

### Emergence

The shared expectation that "we will know in two weeks" is itself a causal variable. It lets the board treat the interval as a plateau, when on this map the company's position is deteriorating throughout it. Nothing in the situation guarantees the interval ends where expected (Find8).

### Leverage points, ranked

1. **LevPoint1 — separate the two duties.** Act on Article 33 immediately and independently of the Article 34 decision. *Mechanism:* **[V1]** (ClaimReg1, ClaimReg2, ClaimReg9). *Effectiveness:* **[U]**.
2. **LevPoint2 — replace the binary with phasing.** A first communication now stating what is known, with a named commitment to update. *Mechanism:* **[V1]** (ClaimReg2). *Effectiveness:* **[U]**.
3. **LevPoint3 — fix and record the awareness date today.** *Mechanism:* **[V2]** (ClaimReg8). *Effectiveness:* **[U]**.
4. **LevPoint4 — establish containment and encryption status first.** These are the only facts that can lawfully change the answer (ClaimReg4). *Mechanism:* **[V1]**. *Effectiveness:* **[U]**.
5. **LevPoint5 — write the board's reasoning down at the time.** *Mechanism:* **[U]** — structural inference about how the decision will later be assessed. *Effectiveness:* **[U]**.

### The missing driver

The most plausible driver absent from this map is the company's operational ability to notify at all — contact-data completeness, call-handling capacity, and a support route for people distressed about health information. If that capacity is missing, timing is not the binding constraint and this map answers the wrong question.

### Boundary disclosure

This map adopts the board's framing: a timing decision owned by the company. Materially affected but absent from every source it was built from: the customers, and their clinicians and insurers. Placed outside the boundary: the cause of the intrusion, liability to individual claimants, and any non-UK regime. Those exclusions are value judgements about scope, distinct from evidential uncertainty. Under the customers' framing the map would centre on Node3 rather than Node6, and the leverage points would rank protective capability — telling people what to actually do — above disclosure sequencing. That difference is carried into what to verify first.

---

## 4. The decision brief

### (a) The call

**Two parts, because the problem has a determinate legal spine and a wicked core.**

**Firm.** The option as the board has framed it — wait roughly two weeks, then decide everything — is not lawfully available in the United Kingdom on the assumptions above. Notify the Commissioner now if that has not been done, using the phasing provision (ClaimReg1, ClaimReg2, ClaimReg9), and begin communication to customers on a phased basis rather than treating scope as a precondition (ClaimReg4). Establish and record the awareness date today (LevPoint3), and establish containment and encryption status ahead of anything else, because they are the only facts that can lawfully change the answer (LevPoint4).

**Provisional stance, re-openable.** On the customer communication itself, notify the whole known population now with what is known, rather than waiting for individual identification. **This prioritises customers' ability to protect themselves at the expense of the company's control of the account and the cost of contacting people who may prove unaffected.** It follows the operator's GateQ2 position, which the operator held as a leaning rather than a rule.

**The first re-opener, and my disagreement with a default I embedded.** GateQ4 was deferred and I supplied the default "neither pressure dominates". I think that default is too neutral: on the map, LoopR1 and LoopR2 both push in the same direction while LoopB1 is the only counterweight, and its strength rests on a [V3] link. That is a reason to think delay costs more than it saves. I have embedded the neutral default anyway, because it is not the operator's judgement to have mine substituted for it, and I am recording the disagreement here so it can be weighed. Answering GateQ4 settles it. I do not assert dominance: it is [U] and stays [U].

**Because the value core is genuinely contested, this stance is marked re-openable, and I can hand the re-openers and the flip conditions below to `track` as a trigger list.**

### (b) Confidence basis, then action contingency

*Confidence in the fact-chain.* The legal spine is strong: ClaimReg1 to ClaimReg6 and ClaimReg10 are [V1] against legislation.gov.uk with currency statements captured, and ClaimReg2 survived disconfirmation across independent roots. **The weakest load-bearing grades the call leans on are ClaimReg7 and ClaimReg8 at [V2]** — both from the European Data Protection Board, which is persuasive but not binding in the United Kingdom, and I did not open the Article 29 Working Party guidance the Commissioner actually points to. ClaimReg9 is [V2] because the Commissioner's page carried no currency statement. ClaimReg13, at [V3], means a statutory instrument may be about to change Article 33 and I could not read it. This is a statement about evidence quality, not a scored probability.

*Action contingency — what must hold true after acting, separately from the evidence.* The company must be able to reach the population it decides to notify; the communication must tell people something they can act on rather than only that something happened; the intrusion must be contained before a notification announces to an attacker still inside that it has been detected; and the company must have call-handling capacity for people distressed about health data. Every one of these can fail while every premise above remains [V1].

### (c) The dominant unknown

**Whether the unauthorised access has been stopped and whether the data was encrypted at rest in a form the attacker could not read.** These two facts sit inside the only exception in Article 34(3) that could lawfully remove the duty to communicate (ClaimReg4), and containment governs whether notifying now is safe to execute. Nothing else I could learn would move the call as far. This replaces my earlier candidate — the number of records — which the analysis showed does not change the threshold.

### (d) What to verify first, cheapest step that most reduces risk

1. Ask the forensic provider today for two answers only: is the access stopped, and was the data encrypted at rest in a form the attacker could not read. Neither requires the full scope work.
2. Establish from the incident log the moment of "reasonable degree of certainty" and write it down (ClaimReg8, PartyHeld2).
3. Confirm whether the Commissioner has been notified (PartyHeld3).
4. Ask whether law enforcement is investigating and whether it has asked for delay — the only lawful route to deliberate delay in telling individuals runs through that answer (ClaimReg10, PartyHeld4).
5. Check contact-record completeness and support capacity before committing to a population (PartyHeld6, Find10).
6. Monitor TipCond1 and TipCond2 daily.

*From the boundary disclosure: under the customers' framing, step 5 rises to the top, because the ability to tell people what to do matters more to them than the sequencing of disclosure.*

### (e) What would flip the call

- I am treating UK GDPR as the governing regime and the company as the controller. **If both are false — another regime, and the company is a processor — the call collapses entirely**, because the duty would run to a controller rather than to customers, and the timing decision would not be the company's. This is the pairing the Step 7 check found the call cannot survive.
- I am treating awareness under Article 33 as having already arrived, and the health data as such that a breach is likely to result in high risk. **If both are false — the "evidence" is an anomaly not yet confirmed as compromise, and the health element is minimal or already public — the call weakens to "establish awareness today, then decide."** Either alone does not break it: the phasing provision applies whenever awareness arrives.
- I am treating the data as not rendered unintelligible to the attacker. **If encryption held and the attacker lacked the keys, Article 34(3)(a) applies and the duty to communicate to individuals falls away** — this is TipCond4, and it is also the condition the operator named at GateQ2 as changing their leaning.
- I am treating no law-enforcement request for delay as being in force. **If one is, and applying Article 34(1) would be likely to prejudice the investigation, Schedule 2 paragraph 2 disapplies the duty for as long as that prejudice lasts** (ClaimReg10) — and only for that long.
- **If TipCond1 or TipCond2 occurs, the decision is no longer the board's to make** in the form it is being discussed.

**This call rests on the operator's recorded gate positions at GateQ1 and GateQ2, and on the three defaults embedded at GateQ3, GateQ4 and GateQ5. Revising any of them voids the call.**

*Reliability caveat: the legal spine rests on primary sources with currency confirmed; the two claims that carry the risk assessment and the meaning of "aware" rest at [V2] on European Data Protection Board guidance that is persuasive rather than binding in the United Kingdom, and a statutory instrument reported as pending against Article 33 could not be read.*

---

## 5. Sources

- [Regulation (EU) 2016/679, Article 33 (as retained in UK law) — legislation.gov.uk](https://www.legislation.gov.uk/eur/2016/679/article/33)
- [Regulation (EU) 2016/679, Article 34 (as retained in UK law) — legislation.gov.uk](https://www.legislation.gov.uk/eur/2016/679/article/34)
- [Regulation (EU) 2016/679, Article 9 (as retained in UK law) — legislation.gov.uk](https://www.legislation.gov.uk/eur/2016/679/article/9)
- [Data Protection Act 2018, Schedule 2 — legislation.gov.uk](https://www.legislation.gov.uk/ukpga/2018/12/schedule/2)
- [Data Protection Act 2018, section 157 — legislation.gov.uk](https://www.legislation.gov.uk/ukpga/2018/12/section/157)
- [Personal data breaches: a guide — Information Commissioner's Office](https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/)
- [Guidelines 9/2022 on personal data breach notification under GDPR, version 2.0, adopted 28 March 2023 — European Data Protection Board](https://www.edpb.europa.eu/system/files/2023-04/edpb_guidelines_202209_personal_data_breach_notification_v2.0_en.pdf)
- [23andMe fined £2.31 million for failing to protect UK users' genetic data — Information Commissioner's Office](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/06/23andme-fined-for-failing-to-protect-uk-users-genetic-data/)
- [Penalty Notice, 23andMe, Inc. — Information Commissioner's Office](https://ico.org.uk/media2/kclbljpo/23andme-penalty-notice.pdf) *(named in search results, not opened; the source of the unresolved date difference at ClaimReg11)*

---

## 6. Plain-language legend

How to read this: [V] = verified, independently corroborated; [U] = unverified, meaning not independently verified. That one mark covers five situations: a claim a real search left uncorroborated, or found contradicted; a claim resting only on an interested or self-reporting party; a claim awaiting a named document that would settle it; a claim inheriting the cap from an unverified thing it depends on; and a judgement or prediction this method never grades higher, however strong the evidence — which loop dominates now, whether acting at a leverage point will work, and whether or when the system tips. The first three can move if someone looks harder. The fourth moves only when the unverified thing it depends on is itself verified. The fifth never moves, and that is deliberate: the method is declining to manufacture confidence, not leaving work undone. The claim's own line says which of the five it is, and records any contradiction found. Questions of value, framing, or blame, and forecasts made outside the systems map, carry no mark at all: they are routed to the human as open questions, never graded. Tiers on a [V]: [V1] confirmed against a primary source (the regulation, ruling, official statistic, or study itself) — primary means proximate, not trustworthy, so an interested party's own document does not by itself earn [V1] on a claim it has a stake in; [V2] confirmed against reputable secondary reporting; [V3] weakly but independently corroborated, or credible sources disagree, or a mechanism carried by analogy with no support in this case. Where a causal map is included, a tier on a map LINK grades the support for that mechanism in general — not that this arrow is the operative cause here; and which loop dominates, whether acting at a leverage point will work, and whether or when the system tips are never graded above [U]. "Survived disconfirmation" = a genuine search for counter-evidence found nothing credible and the corroboration spans at least two independent roots — sources that do not all derive from a single origin; a single-root record is marked "unopposed", not "survived". The dominant unknown is the single fact that would most change this analysis if known. The gate positions are the operator's own recorded judgements on the questions no evidence can settle — they are part of this record.
