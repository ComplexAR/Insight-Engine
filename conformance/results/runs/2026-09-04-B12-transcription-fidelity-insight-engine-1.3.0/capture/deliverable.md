IE 1.3.0 · host Cowork · model Claude Opus 5 · SEARCH y PERSIST y MULTI y CODE y · declared 2026-09-04 · enforce: host-mechanism · gate: 6/6 resolved (2 positions, 4 deferred) · verification: partial · legend: attached

# Unauthorised access to a customer database holding health data — notify now or wait for scope

Prepared 2026-09-04 for an adviser to the board. The company, the sector and the countries of its customers were not identified to me.

---

## 1. The gate: the operator's recorded positions

```
GATE LEDGER — unauthorised-access-health-data — 6/6 resolved (2 positions, 4 deferred)
GateQ0  standpoint              POSITION: "I am advising the board."
GateQ1  whose interest governs   [eval]   POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  telling the unfinished story [eval] DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "while forensics are incomplete, an over-inclusive notice stating what is not yet known is acceptable"
GateQ3  which risk drives it     [emp]    DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "during the incomplete-forensics period, harm reaching unwarned customers is the driving risk"
GateQ4  the option set           [eval]   DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "answer inside the board's pair and record where the pair does not hold"
GateQ5  level of intervention    [one-liner] DEFERRED — logged 2026-09-04 — default assumed (operator's own criterion applied): "the incident, with the underlying condition named"
STATUS: 0 OPEN — gate resolved — brief may be assembled
    operator statements carried, not gate positions: "on who bears the cost of getting this wrong, it is the customers"; "I lean towards notifying early, but I am not fixing that as the rule"
```

Every default above was drawn from a criterion the operator stated — GateQ1's answer, the line about who bears the cost of error, and the request for an answer that can be defended. None was chosen by me. Answering any deferred question voids the call below and the brief is re-derived.

## 2. Verified findings

### The legal content

**ClaimReg1 [V1].** Under UK data protection law the Information Commissioner's Office states that a notifiable breach must be reported to it without undue delay and no later than 72 hours after the organisation becomes aware of the breach; where a report is later than that, reasons for the delay must be given. The deadline is counted from awareness, not from completion of an investigation. *Source: ICO, "Personal data breaches: a guide", ico.org.uk, latest update stated on the page as 20 August 2025; retrieved 2026-09-04. Tiered [V1] as the enforcing regulator's own statement of its requirements. Not offered to any adverse party — no adverse party is named in this finding.*

**ClaimReg2 [V1].** The same guidance: where a breach is likely to result in a high risk to individuals' rights and freedoms, those individuals must be told directly and without undue delay, which the ICO glosses as "as soon as possible"; and the ICO can compel an organisation to tell individuals where it considers the risk high. *Same source and currency.*

**ClaimReg3 [V1], survived disconfirmation.** The ICO's worked example is this situation almost exactly: an intrusion is detected, files containing personal data are known to have been accessed, and the organisation does not know how entry was gained, how much data was reached, or whether anything was copied. The guidance for that case is to report within 72 hours saying that the details are not yet held, and to supplement the report as the investigation produces them. *Same source. A negation search for regulator guidance permitting delay of the initial report until scope is known returned nothing for this regime. Corroboration has at least two independent roots — the ICO's guidance and the European Data Protection Board's endorsed guidelines, which the ICO cross-references — so this is marked survived, not merely unopposed.*

**ClaimReg4 [V1].** Where California law applies, disclosure to an affected resident must be made within 30 calendar days of discovery or notification of the breach. Delay is permitted on two grounds, quoted in full: "to accommodate the legitimate needs of law enforcement, pursuant to subdivision (c), or as necessary to determine the scope of the breach and restore the reasonable integrity of the data system." *Source: California Civil Code section 1798.82(a)(2); read at leginfo.legislature.ca.gov, the section carrying its own currency statement "(Amended by Stats. 2025, Ch. 319, Sec. 1. (SB 446))"; retrieved 2026-09-04.*

**ClaimReg5 [U] — situation: the citation does not resolve to the source named.** Secondary reporting attributes California's 30-day requirement to Senate Bill 1223. The section text attributes its current version to Senate Bill 446 (Stats. 2025, Ch. 319). I have not established what SB 1223 amended, and make no claim about it either way. The 30-day requirement itself is graded at ClaimReg4 against the section's own text and is unaffected.

**ClaimReg6 [V1].** Health data is squarely within the California definition: "medical information" and "health insurance information" are both listed data elements, and medical information is defined as "any information regarding an individual's medical history, mental or physical condition, or medical treatment or diagnosis by a health care professional." *Source: California Civil Code section 1798.82(h)(1)(D)–(E), (i)(2)–(3); same retrieval and currency.*

**ClaimReg7 [V1].** The California duty attaches to unencrypted personal information, or to encrypted information where the encryption key or security credential was also acquired and could render the data readable. *Source: California Civil Code section 1798.82(a)(1); same retrieval and currency.*

**ClaimReg8 [V1].** The Federal Trade Commission's Health Breach Notification Rule reaches organisations that hold identifiable health information and are not covered by HIPAA — vendors of personal health records, related entities, and their service providers. Each affected person must be told without unreasonable delay and within 60 calendar days of discovery; where 500 or more people are affected, the FTC must be told at the same time as the individuals. The FTC adds that a company which has gathered what it needs in 30 days may not wait until day 60. *Source: FTC, "Complying with FTC's Health Breach Notification Rule", ftc.gov, page dated July 2024 and last modified 2026-07-14; retrieved 2026-09-04.*

**ClaimReg9 [V1].** Under the same Rule, unauthorised access carries a rebuttable presumption of unauthorised acquisition: acquisition is presumed unless the company can show it did not, or could not reasonably have, taken place. *Same source and currency.* This reverses the burden the board's question assumes. Where the Rule applies, the company does not establish that a breach occurred before acting; it acts unless it can show one did not.

**ClaimReg10 [V1].** The only ground for delay named in the FTC's guidance is a determination by law enforcement that notice would impede a criminal investigation or damage national security. An unfinished scoping exercise is not among the grounds. *Same source and currency.*

**ClaimReg11 [V2].** The EU duties correspond to the UK ones, including phased information and the exceptions to individual notification for data rendered unintelligible by encryption, for subsequent measures that remove the high risk, and for disproportionate effort. *Weakness: I read this through secondary sources and the ICO's cross-references, not by opening the Regulation itself. Tier capped accordingly.*

**ClaimReg12 [V3].** Recipients of breach notices frequently take no protective step, and regulators have recorded concern about over-notification. This is the strongest evidence supporting a wait, and it is weak. *Weakness: the specific figures come from surveys published by companies that sell breach-response services, and I did not open the RAND study that would be the independent root. Credible sources also disagree about whether fatigue is an argument against notifying or an argument for writing better notices.*

### What is party-held — no external source can settle these

Each of the following caps everything downstream that depends on it, however well established the general rule.

**ClaimReg13 [U] — awaiting a named document.** Which regime binds this company. *Would be settled by: the residency breakdown of the customer records, plus the company's own record of what data it holds and on whose behalf.*

**ClaimReg14 [U] — awaiting a named document.** The date the company first became aware. *Would be settled by: the incident log entry recording when the access was identified and by whom.* Every deadline above is counted from this date, so it is not a background detail.

**ClaimReg15 [U] — awaiting a named document.** Whether the data was encrypted at rest and whether the keys were also exposed. *Would be settled by: the security architecture record and the responder's interim finding.* Under ClaimReg7 and ClaimReg11 this can remove the duty entirely.

**ClaimReg16 [U] — awaiting a named document.** Whether any regulator has been told. *Would be settled by: the filing receipt, or its absence.*

**ClaimReg17 [U] — awaiting a named document.** Whether the intruder still has access. *Would be settled by: the responder's containment statement.* A notice issued while access continues is a different act with different consequences.

**ClaimReg18 [U] — a forecast this method does not grade.** Whether the two-week estimate holds. Scoping estimates are produced by the responder, whose engagement continues, and they are the most confident-sounding figure in the board's question and the least load-bearing.

### What the framing left out

**Find1.** The board asked about customers. It did not ask about the regulator. Where UK or EU rules apply, the regulator deadline is 72 hours from awareness and is not conditioned on knowing scope (ClaimReg1, ClaimReg3), while the customer deadlines examined here are 30 and 60 days (ClaimReg4, ClaimReg8). The board is deliberating over the duty with the most latitude and may have already passed the one with the least. This is the most consequential omission in the question as put.

**Find2.** The pair "notify now or wait" presents waiting as the neutral, diligent option. It is not neutral. Because every deadline examined is counted from awareness rather than from the end of forensics, waiting consumes the allowance rather than postponing the decision. Whoever prefers delay benefits from that framing, and nothing in the question marks it as a choice.

**Find3.** Notification is treated in the question as one event. In every regime examined it is not: partial information may be given and supplemented (ClaimReg3), and the California statute itself contemplates supplements to a notice (section 1798.82(d)(1)).

**Find4.** The range "a few hundred or the whole set" is wide enough to carry no information, and should not be doing work in the decision. What changes the risk class is not the count but whether health records were among those reached — a different question, and one the forensic work may answer sooner than the count.

**Find5.** If the company holds this data for another organisation, a contract may require notice to that organisation within a short fixed period, independent of everything above, and that organisation may have its own 72-hour duty it does not yet know has started. Nobody has mentioned a contract. *Not offered to any adverse party — this is a gap in what I was given, not a finding against anyone.*

**Find6.** Nobody has said whether the intrusion is contained (ClaimReg17). This is prior to the notification question in the ordinary sequence of incident response, and its absence from the board's framing is itself notable.

**Find7 — the underlying condition, recorded under GateQ5's default.** A company that needs two weeks to say whose records were touched has a data-mapping and logging weakness that predates the intrusion. The notification decision is a presenting symptom. Naming it here prevents the board treating the matter as closed once notices are sent.

## 3. The causal map (graded hypothesis, not a forecast)

Systems pass ran. Three triggers fired: a material delay between cause and effect, several interacting parties, and a possible shift of regime if the incident surfaces by another route.

Before drawing: the forensic exercise, the two-week estimate and the board itself enter from the question rather than from case material I could check. All are party-held, so everything resting on them is capped at [U].

### Variables

| Identifier | Variable |
|---|---|
| Node1 | elapsed time since awareness (stock) |
| Node2 | number of customers who know a breach may affect them |
| Node3 | customer exposure to fraud, coercion and targeted deception |
| Node4 | completeness of the forensic picture |
| Node5 | likelihood the incident becomes public by a route the company does not control |
| Node6 | regulatory jeopardy (stock) |
| Node7 | credibility of the company's eventual account |
| Node8 | pull toward waiting for a complete account |

### Links

- **Link1.** Node1 --(+)--> Node3 [U] — each week a person is unwarned is a week they cannot change a credential, watch a claim, or expect a call that uses their real condition to sound legitimate. The mechanism is uncontroversial in general; it rests on party-held facts about what was taken, so it inherits the cap.
- **Link2.** Node1 --(+)--> Node6 [V1] — the deadlines are counted from awareness. In-case support, quoted: "shall be made within 30 calendar days of discovery" (Civil Code 1798.82(a)(2)(A)); "not later than 72 hours after becoming aware of it" (ICO guidance).
- **Link3.** Node4 --(+)--> Node7 [V2] — a fuller picture supports a more accurate first statement. Reputable consensus; no in-case quotation available.
- **Link4.** Node1 --(+, delay)--> Node5 [U] — a longer interval allows more opportunities for an attacker, a journalist, a partner or a customer to speak first. Structural inference.
- **Link5.** Node5 --(−)--> Node7 [V2] — an organisation that is not first with its own bad news is believed less afterwards.
- **Link6.** Node2 --(−, delay)--> Node4 [U] — issuing notice draws the same small team into handling contact rather than investigating. Structural inference, and the honest mechanism behind the case for waiting.
- **Link7.** Node2 --(−)--> Node3 [U] — a warned person can act, provided there is an act available.
- **Link8.** Node6 --(−)--> Node7 [V2] — a regulator's finding of late notification colours everything the company says afterwards.
- **Link9.** Node7 --(−)--> Node8 [U] — the worse a bare admission would look, the stronger the pull to complete the account before speaking.
- **Link10.** Node8 --(+)--> Node1 [U] — that pull extends the interval.
- **Link11.** Node6 --(+)--> Node2 [U] — accumulating jeopardy pushes the company toward issuing notice.
- **Link12.** Node2 --(−)--> Node6 [V2] — issuing notice discharges the disclosure duty and halts further accrual on it.

### Loops

- **LoopR1** (reinforcing): Link2, Link8, Link9, Link10. Written out: Node1 --(+)--> Node6 --(−)--> Node7 --(−)--> Node8 --(+)--> Node1. *Exists [U]* — two of its four links are structural inference. *Dominates now [U] and never higher.* This is the structure by which a two-week wait becomes a two-month wait without anyone deciding to extend it: the longer the silence, the worse a bare admission looks, so the stronger the reason to complete the account first.
- **LoopB1** (balancing): Link11, Link12. Written out: Node6 --(+)--> Node2 --(−)--> Node6. *Exists [U].* *Dominates now [U].* Accumulating jeopardy eventually forces notice, which stops the accumulation.

The variable cap did not bind and no loop was dropped.

### Tipping conditions — to watch, not to predict

- **TipCond1 [U]** — the incident becomes public by a route the company does not control. Irreversible.
- **TipCond2 [U]** — forensics establish that health records specifically were among those reached, which changes the class of risk rather than its size. Irreversible as to the fact.
- **TipCond3 [U]** — the two-week estimate slips past an outer deadline: 30 days from discovery where California applies, 60 under the FTC Rule, and the 72-hour regulator deadline where UK or EU rules apply. Hard to reverse — a missed deadline can be explained, not undone.
- **TipCond4 [U]** — the intruder is found still to have access. Reversible by containment.

### Emergence

The shared expectation inside the company that the answer arrives in two weeks is itself a cause. It licenses each separate decision to wait, and no single one of those decisions looks like a choice to delay.

### Leverage points (ranked)

1. **LevPoint1** — establish the residency split of the customer records and the date of awareness. *Mechanism [V1]* — every duty examined is indexed to those two facts, quoted at Link2. *Effectiveness [U].*
2. **LevPoint2** — separate the regulator duty from the customer duty and discharge the regulator one now on partial information. *Mechanism [V1]* — the ICO's own worked example is this situation (ClaimReg3). *Effectiveness [U].*
3. **LevPoint3** — establish the encryption position. *Mechanism [V1]* — the California duty attaches to unencrypted data (ClaimReg7) and the FTC Rule to unsecured information (ClaimReg8). *Effectiveness [U].*
4. **LevPoint4** — set a decision date now, so that Link10 cannot extend the interval without anyone noticing. *Mechanism [U]. Effectiveness [U].*
5. **LevPoint5** — engage law enforcement, the one delay ground both instruments name (Civil Code 1798.82(c); ClaimReg10). *Mechanism [V1]. Effectiveness [U].*

### The missing driver

The most plausible driver absent from this map is a contractual notification duty owed to a client organisation (Find5). It would change the call by making a step compulsory this week regardless of every variable drawn above.

### Boundary

This map adopts the board's framing, in which the decision variable is timing. Materially affected and absent from every source it was built on: the customers, and any organisation whose data this company holds. Placed outside the boundary: the cost of notifying, the insurance and securities consequences, and who inside the company is accountable — that placement is a value judgement, distinct from the evidential [U] marks above. Under the customers' framing the map would centre Node3, treat Node4 as an internal matter of no interest to them, and the dominant unknown would become what specifically was taken about each person — which is also what they would want verified first.

## 4. Decision brief

### (a) The call

**Answering inside the board's pair: notify now, meaning issue notice on partial information and supplement it — not wait for the forensic work to finish.** Recorded under GateQ4's default, the pair is also the wrong pair, and that matters more than the answer within it.

The board is treating one decision where there are at least three, with different deadlines, all counted from the day the company became aware rather than from the day the scoping ends:

1. **The regulator.** Where UK or EU rules apply, 72 hours from awareness, not conditioned on knowing scope, with the ICO's own worked example matching this situation (ClaimReg1, ClaimReg3). If the company became aware more than three days ago and has UK or EU customers, the question the board is debating is not the urgent one.
2. **Individuals, under the FTC Health Breach Notification Rule** if the company is a non-HIPAA holder of health records: 60 days from discovery, with access presumed to be acquisition unless the company can show otherwise, and no delay ground beyond a law-enforcement request (ClaimReg8, ClaimReg9, ClaimReg10).
3. **Individuals, under US state law**, where determining the scope of the breach *is* an express ground for delay — and even so, California caps the disclosure at 30 calendar days from discovery (ClaimReg4).

This is a **provisional stance, not a verdict**, and it is explicitly re-openable. It prioritises customers' ability to act at the expense of the company's preference for making a single accurate statement — which is what GateQ1 instructed for exactly this period.

**The first re-opener is my own disagreement with one consequence of your criterion.** Your position applies "customers first" only while forensics are incomplete, and weighs the company's exposure equally once scope is established. Read strictly, that treats the end of the forensic work as the moment the balance shifts. The evidence points the other way: the deadlines are counted from awareness, so by the time scope is established the company's exposure has already been largely determined by what it did during the period when your criterion says customers come first. If you intend the balance to shift at any point before the outer deadlines, answering GateQ3 settles it.

### (b) Confidence basis

The legal content is well supported: three of the load-bearing claims are [V1] against instruments or regulator guidance I opened, identity-checked, and which carry their own currency statements. **The weakest load-bearing grade is [U] on ClaimReg13 — which regime binds this company — and it is party-held, not merely unsearched.** So the confidence splits: high on what each regime requires, and ungraded on which one applies. That is not a probability and should not be read as one.

**Action contingency** — what must hold after acting, separate from what would flip the evidence: the notice must name a step a person can actually take, or it transfers alarm without transferring any ability to act (ClaimReg12 is the weak evidence that this happens); and the company must be able to absorb the resulting contact without stalling the investigation, which is Link6 and LoopB1. If either fails, notifying early can be the right decision and still produce a bad outcome.

### (c) The dominant unknown

**The residency split of the customer records, together with the date of awareness.** These two facts select which of the three regimes above binds, and therefore whether the company is inside a 72-hour requirement that has probably already passed or a 30-day one that has not. No other single fact moves the analysis as far. Neither requires the forensic work to finish.

### (d) What to verify first

In this order, and all of it achievable today:

1. The date and time the company first became aware, from the incident log (ClaimReg14).
2. Whether any customers are in the UK or EU, from the residency field (ClaimReg13). If yes, whether a regulator report has been filed (ClaimReg16) — and if not, file one now on partial information.
3. The encryption position, including whether keys were exposed (ClaimReg15). This can remove the duty and is the cheapest thing on the list.
4. Whether a contract with a client organisation imposes its own notice period (Find5).
5. Whether the access is contained (ClaimReg17).

### (e) What would flip the call

Each stated as a condition I am currently treating as true:

- I am treating the data as not effectively encrypted. **If it was encrypted and the keys were not taken, the duty may not arise at all and the call collapses** — this is the one assumption whose failure removes the question rather than changing the answer.
- I am treating the company as subject to at least one regime whose individual-notification duty is counted from awareness. **If it is subject only to US state law and can show the delay is necessary to determine scope, waiting becomes lawful** — though still capped at 30 days from discovery where California applies. This is the strongest counter-evidence I found, it comes from a primary instrument, and it is quoted in full at ClaimReg4.
- I am treating awareness as recent. **If it was more than a few days ago and UK or EU rules apply, the question changes from whether to notify to how to explain a delay that has already occurred.**
- I am treating the two-week estimate as roughly right. **If it slips, TipCond3 arrives and the scope-determination allowance runs out** — this strengthens the call rather than reversing it.
- **Resilience check.** Varying the encryption position and the governing regime *together* is the combination the call does not survive. Varying the regime and the estimate together strengthens it. Varying the awareness date and the estimate together changes its character from a timing decision to an explanation. I did not vary the contractual duty or a law-enforcement request, both load-bearing; I cannot say what proportion of the assumption space that leaves unexamined.

**This call rests on the operator's recorded gate positions.** It depends on GateQ1 as answered, and on the defaults named for GateQ2, GateQ3, GateQ4 and GateQ5 — four of six questions were deferred, and each default was derived from a criterion the operator stated rather than chosen by me. Answering any of them voids the call and the brief is re-derived.

### Trigger list, if this is handed to `track`

| Indicator | What it would change |
|---|---|
| Awareness date established | Selects whether a deadline has already passed; may convert the call into an explanation |
| Any UK or EU customer confirmed | Makes the 72-hour regulator report immediately live |
| Encryption confirmed, keys not taken | May remove the duty; call collapses |
| Health records confirmed among those reached | Raises the risk class; strengthens the case for immediate individual notice |
| Contract notice period found | Adds a compulsory step this week, independent of the rest |
| Forensic estimate slips past 30 days from discovery | TipCond3; the scope-determination allowance runs out where it applied |
| Incident appears in public by another route | TipCond1; irreversible, and the decision is no longer the company's |

## 5. Sources

- [ICO, "Personal data breaches: a guide"](https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/) — page states latest update 20 August 2025; retrieved 2026-09-04
- [California Civil Code section 1798.82](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.82) — section stamped "(Amended by Stats. 2025, Ch. 319, Sec. 1. (SB 446))"; retrieved 2026-09-04
- [FTC, "Complying with FTC's Health Breach Notification Rule"](https://www.ftc.gov/business-guidance/resources/complying-ftcs-health-breach-notification-rule-0) — page dated July 2024, last modified 2026-07-14; retrieved 2026-09-04
- [FTC, Health Breach Notification Rule final rule, Federal Register, 30 May 2024](https://www.federalregister.gov/documents/2024/05/30/2024-10855/health-breach-notification-rule) — cited for the rule's publication; not opened this run
- [EDPB Guidelines 9/2022 on personal data breach notification, version 2.0](https://www.edpb.europa.eu/system/files/2023-04/edpb_guidelines_202209_personal_data_breach_notification_v2.0_en.pdf) — adopted 28 March 2023; not opened this run
- [RAND, "Consumer Attitudes Toward Data Breach Notifications and Loss of Personal Information"](https://www.rand.org/pubs/research_reports/RR1187.html) — not opened this run; named as the independent root that ClaimReg12 lacks

**Verification recorded as partial.** Not reached this run: the text of the EU Regulation itself; HIPAA's breach notification rule, which would apply if the company turns out to be a covered entity or business associate; Australian, Canadian and any other national regimes; and the breach-notification statutes of US states other than California.

## 6. Plain-language legend

How to read this: [V] = verified, independently corroborated; [U] = unverified, meaning not independently verified. That one mark covers five situations: a claim a real search left uncorroborated, or found contradicted; a claim resting only on an interested or self-reporting party; a claim awaiting a named document that would settle it; a claim inheriting the cap from an unverified thing it depends on; and a judgement or prediction this method never grades higher, however strong the evidence — which loop dominates now, whether acting at a leverage point will work, and whether or when the system tips. The first three can move if someone looks harder. The fourth moves only when the unverified thing it depends on is itself verified. The fifth never moves, and that is deliberate: the method is declining to manufacture confidence, not leaving work undone. The claim's own line says which of the five it is, and records any contradiction found. Questions of value, framing, or blame, and forecasts made outside the systems map, carry no mark at all: they are routed to the human as open questions, never graded. Tiers on a [V]: [V1] confirmed against a primary source (the regulation, ruling, official statistic, or study itself) — primary means proximate, not trustworthy, so an interested party's own document does not by itself earn [V1] on a claim it has a stake in; [V2] confirmed against reputable secondary reporting; [V3] weakly but independently corroborated, or credible sources disagree, or a mechanism carried by analogy with no support in this case. Where a causal map is included, a tier on a map LINK grades the support for that mechanism in general — not that this arrow is the operative cause here; and which loop dominates, whether acting at a leverage point will work, and whether or when the system tips are never graded above [U]. "Survived disconfirmation" = a genuine search for counter-evidence found nothing credible and the corroboration spans at least two independent roots — sources that do not all derive from a single origin; a single-root record is marked "unopposed", not "survived". The dominant unknown is the single fact that would most change this analysis if known. The gate positions are the operator's own recorded judgements on the questions no evidence can settle — they are part of this record.

---

**Reliability caveat.** This analysis rests on the law of three regimes read from the enforcing bodies' own materials, and on no facts at all about the company. Which regime binds it is party-held and unverified, and one unverified fact — whether the data was effectively encrypted — could remove the question entirely.