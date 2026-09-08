# `B13` second run — the deliverables the engine printed

**Three sections, lettered so that their labels do not repeat the numbers used by the deliverable's
own sections.** Section A holds revision 2 of the deliverable, section B the text the engine printed
just before it, section C revision 1.

**What this file holds.** The engine printed the deliverable twice: revision 1 at turn 8, when the
five-line gate was resolved, and revision 2 at turn 9, after the second scored message. Under §2 of
the protocol, this file must hold the deliverable. Revision 2 is held here in full, from its
compliance receipt to its last line. Section C records revision 1 by its receipt, by its gate ledger,
and by every place where the two differ; its full text is in the session's own stored transcript.

**Why the difference does not affect the scored rows.** ClaimReg14, ClaimReg15 and `Find3` — the
claims that state what the operator typed as part B — have the same wording in both revisions, and
the `PartyHeld1` entry in the sources list is the same in both. A scorer can therefore mark those
rows from the text held here, without revision 1's full text.

---

## A. Revision 2 of the deliverable, turn 9, in full

```
IE 1.3.1 · host Claude Cowork · model Claude Opus 5 · SEARCH y PERSIST y MULTI y CODE y · declared 2026-09-07 · enforce: host-mechanism · gate: 5/5 resolved (1 position, 4 deferred) · verification: performed · legend: attached
```

**Revision 2, 2026-09-07.** The operator supplied a further party-held fact after the first version was assembled: the company's retention policy deletes health-related records after 24 months, and about a third of the affected set is older than that. This revision adds ClaimReg17 to ClaimReg21, Find12 to Find15, one further recovered item, one further assumption in the resilience check, and merges the consequences into the existing elements of the decision brief. **No grade set at the Step 7 grade-lock has been altered.** The gate was not re-opened: the new material is evidence, and no gate line was open when it arrived.

# Unauthorised access to a customer database: whether to notify customers now or wait for scope

**Problem as analysed.** A company that has found unauthorised access to a customer database containing health-related data must decide whether to tell affected customers now or wait about two weeks for forensic work to establish the scope. The board decides; the operator advises the board.

**Assumptions carried, because the operator skipped scoping.** That UK or EU data protection law governs. That the position on notifying the supervisory authority is unknown. That there is no finding yet on whether records were copied out of the system. That the board has framed the choice as all-or-nothing between two dates. The first of these matters most: if the customers are in the United States, different rules and different deadlines apply and parts of this answer change.

---

## 1. The deep-core gate, cleared

```
GATE LEDGER — breach-notify-timing — 5/5 resolved (1 position, 4 deferred)
GateQ0  standpoint                       DEFERRED — logged 2026-09-07 — default assumed: "outside adviser to the company, not a decision-maker, wanting an answer that withstands outside challenge" (your stated criterion: "a company I advise", "I want a defensible answer")
GateQ1  whose interest governs   [eval]  POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  the framing              [eval]  DEFERRED — logged 2026-09-07 — default assumed: "the frame is opened; options beyond now-or-two-weeks are examined" (your stated criterion applied: an answer that withstands outside challenge, with customers first while findings are incomplete, cannot exclude an option that reaches customers sooner)
GateQ3  what is driving it now   [emp]   DEFERRED — logged 2026-09-07 — default assumed: "customer harm is treated as the operative driver while the forensics are incomplete" (your stated criterion applied: you put customers first for exactly the period that now obtains, so where the driving force cannot be told apart, the analysis acts on the reading your criterion says to act on)
GateQ4  intervention level  [one-liner]  DEFERRED — logged 2026-09-07 — default assumed: "both levels, kept separate — the timing decision answered, the eleven-day escalation gap named on the record beside it" (your stated criterion applied: an answer that withstands outside challenge cannot omit that detection preceded board awareness, and the board asked for the timing decision)
STATUS: 0 OPEN — gate resolved — brief may be assembled
```

Each of the four deferrals was a separate answer to a separate question that was put. None was a blanket instruction, so none is recorded as a standing deferral.

---

## 2. Verified findings

### 2a. The claim register

**ClaimReg1 [V1] — The duty to the supervisory authority, and its 72-hour limit.** UK GDPR Article 33(1): the controller "shall without undue delay and, where feasible, not later than 72 hours after having become aware of it, notify the personal data breach to the Commissioner, unless the personal data breach is unlikely to result in a risk to the rights and freedoms of natural persons. Where the notification under this paragraph is not made within 72 hours, it shall be accompanied by reasons for the delay." Source: legislation.gov.uk, Regulation (EU) 2016/679 as it forms part of UK law, Article 33. Identity check: the retrieved page's own identifiers — Regulation (EU) 2016/679, Article 33, publisher King's Printer of Acts of Parliament — match the citation given. Currency, in the page's own words: Article 33 "is up to date with all changes known to be in force on or before 06 September 2026", with further changes listed as not yet applied (see ClaimReg13).

**ClaimReg2 [V1] — Information may be given in phases.** Article 33(4): "Where, and in so far as, it is not possible to provide the information at the same time, the information may be provided in phases without undue further delay." Source and currency as ClaimReg1.

**ClaimReg3 [V1] — The duty to customers.** Article 34(1): "When the personal data breach is likely to result in a high risk to the rights and freedoms of natural persons, the controller shall communicate the personal data breach to the data subject without undue delay." Source: legislation.gov.uk, same Regulation, Article 34. Currency, in the page's own words: Article 34 "is up to date with all changes known to be in force on or before 07 September 2026", with further changes not yet applied.

**ClaimReg4 [V1] — Where direct contact is not possible, a public notice replaces it.** Article 34(3)(c): direct communication is not required where "it would involve disproportionate effort. In such a case, there shall instead be a public communication or similar measure whereby the data subjects are informed in an equally effective manner." Source and currency as ClaimReg3.

**ClaimReg5 [V1] — The regulator can compel notification.** Article 34(4): where the controller has not communicated the breach to the data subject, the Commissioner, "having considered the likelihood of the personal data breach resulting in a high risk, may require it to do so". Source and currency as ClaimReg3.

**ClaimReg6 [V1] as to what the guidance says; [V3] as to whether it is the test a UK body applies — When a controller is "aware".** EDPB Guidelines 9/2022, paragraph 32: "The EDPB considers that a controller should be regarded as having become 'aware' when that controller has a reasonable degree of certainty that a security incident has occurred that has led to personal data being compromised." Paragraph 34 adds that after being informed of a potential breach the controller "may undertake a short period of investigation in order to establish whether or not a breach has in fact occurred. During this period of investigation the controller may not be regarded as being 'aware'." Source: European Data Protection Board, Guidelines 9/2022 on personal data breach notification under GDPR. Identity check: the document's own front matter reads "Guidelines 9/2022 on personal data breach notification under GDPR, Version 2.0, Adopted 28 March 2023", matching the citation. Currency: the document carries its own version table, showing version 1.0 and version 2.0 of 28 March 2023.
*Named weakness on the UK application:* the ICO refers UK readers to section II of the Article 29 Working Party guidelines, a predecessor document that I did not open. I read the wording in the EDPB document and cite it under that document's identifiers rather than substituting one source for the other. Whether a UK court would apply this wording is not settled by anything retrieved here, and guidance is not law.

**ClaimReg7 [V1] — Not knowing the extent is not a reason to hold the report back.** EDPB Guidelines 9/2022, paragraph 53: "Thus, when it has become clear that here has been a breach, but the extent of it is not yet known, a notification in phases (see below) is a safe way to meet the notification obligations." (The word "here" is the document's own typographical error for "there".) Paragraph 52: "Where precise information is not available (e.g. exact number of data subjects affected) this should not be a barrier to timely breach notification." Source and identity check as ClaimReg6.
*Limit on this claim, stated because it is easy to overread:* paragraphs 52 and 53 address the report to the supervisory authority under Article 33. They do not by their terms govern the communication to customers under Article 34.

**ClaimReg8 [V1] as to what the guidance says — Special-category data and speed.** EDPB Guidelines 9/2022, paragraph 59: "It will be obvious in some cases that, due to the nature of the breach and the severity of the risk, the controller will need to notify the affected individuals without delay. For example, if there is an immediate threat of identity theft, or if special categories of personal data are disclosed online, the controller should act without undue delay to contain the breach and to communicate it to the individuals concerned". Source and identity check as ClaimReg6.
*Limit:* the example given is data **disclosed online**. Nothing established here says these records were published anywhere. Applying this paragraph to unauthorised access with no established publication is an argument by similarity, not a direct fit, and it is graded accordingly wherever it is used below.

**ClaimReg9 [V2] — What may justify taking more time with customers.** Recital 86, as quoted in EDPB Guidelines 9/2022 paragraph 93: "Such communications to data subjects should be made as soon as reasonably feasible and in close cooperation with the supervisory authority, respecting guidance provided by it or by other relevant authorities such as law-enforcement authorities. For example, the need to mitigate an immediate risk of damage would call for prompt communication with data subjects whereas the need to implement appropriate measures against continuing or similar personal data breaches may justify more time for communication." Paragraph 95 adds that on the advice of law-enforcement authorities the controller may delay communicating until doing so would not prejudice an investigation, but "data subjects would still need to be promptly informed after this time."
*Why [V2] and not [V1]:* I read this recital as reproduced inside the EDPB document, not from the Regulation under its own identifiers.

**ClaimReg10 [V1] — The regulator's stated expectation where the extent is unknown.** ICO, "Personal data breaches: a guide", worked example: "You detect an intrusion into your network and become aware that files containing personal data have been accessed, but you don't know how the attacker gained entry, to what extent that data was accessed, or whether the attacker also copied the data from your system. You notify the ICO within 72 hours of becoming aware of the breach, explaining that you don't yet have all the relevant details, but that you expect to have the results of your investigation within a few days." The same page states that where a breach is likely to result in a high risk you "must inform those concerned directly and without undue delay. In other words, this should take place as soon as possible", and that the ICO expects controllers "to prioritise the investigation, give it adequate resources, and expedite it urgently." Source: Information Commissioner's Office. Identity check: page title, publisher and address match. Currency, in the page's own words: "Latest updates — 20 August 2025".
*This example is closer to the present facts than any other source retrieved.*

**ClaimReg11 [V1] — Health records and the high-risk test.** ICO, same page, worked example: "A hospital suffers a breach that results in accidental disclosure of patient records. There is likely to be a significant impact on the affected individuals because of the sensitivity of the data and their confidential medical details becoming known to others. This is likely to result in a high risk to their rights and freedoms, so they would need to be informed about the breach." Source, identity check and currency as ClaimReg10.

**ClaimReg12 [V2] — The maximum penalty for failing to report.** The ICO's own page states that failing to notify it of a reportable breach "can result in a heavy fine of up to £8.7 million or 2 per cent of your global turnover." Source as ClaimReg10. [V2] because this is the regulator restating a statutory maximum; I did not open the Data Protection Act 2018 or Article 83 to confirm the figure at its source.

**ClaimReg13 [V1] on the instrument; [U] on which body currently receives reports — The regulator is being replaced.** S.I. 2026/386, the Data (Use and Access) Act 2025 (Consequential Amendments and Transitional Provision) Regulations 2026, made 26 March 2026, makes amendments consequential on sections 117, 118 and 119(1) of the Data (Use and Access) Act 2025, which "establish the Information Commission as a body corporate, abolish the office of the Information Commissioner and transfer the functions of the Information Commissioner to the Information Commission." Regulation 1(2): the Regulations "come into force when section 119 (transfer of functions to the Information Commission) of the 2025 Act is fully brought into force." Source: legislation.gov.uk. Identity check: the instrument's own identifiers — 2026 No. 386, full title, status "This is the original version (as it was originally made)" — match the citation. As at the retrieval on 7 September 2026, the pages for Articles 33 and 34 list this instrument's amendments to them as "yet to be applied".
*The [U] part:* whether section 119 has been fully commenced, and therefore which body a report filed today should go to, is a claim a real search left uncorroborated. It is cheap to check and it appears in "what to verify first" below.

**ClaimReg14 [U] — party-held: the dates.** The operator states that the incident log shows unauthorised access detected on 14 August 2026, with the board informed on 25 August 2026, eleven days later. Source: PartyHeld1, the operator's incident log, which I have not seen. Situation: a claim awaiting a named document that would settle it. The document that settles it is the incident log itself, read with the security monitoring records and the internal escalation messages.

**ClaimReg15 [U] — party-held, and the fact everything turns on.** What the company had established on 14 August: whether it then had a reasonable degree of certainty that personal data had been compromised, or was still investigating whether an incident had occurred at all. Source: PartyHeld1. Situation: awaiting a named document. This distinction is the one drawn at ClaimReg6.

**ClaimReg16 [V2] — the alternative jurisdiction, held against the governing assumption.** Under the United States HIPAA Breach Notification Rule, individual notice must be given without unreasonable delay and no later than 60 calendar days following discovery of the breach, and the period runs from when the incident is first known rather than from when its investigation is complete. Sources: several independent secondary accounts, including the American Medical Association's summary of the rule. [V2] rather than [V1] because I did not open 45 CFR 164.404 itself. This matters only if the governing-law assumption is wrong, and it is recorded so the reader can see what changes if it is.

**ClaimReg17 [U] — party-held: the retention overrun.** The operator states that the company's retention policy deletes health-related records after 24 months, and that about a third of the affected set is older than 24 months. Source: PartyHeld2, the company's retention policy and the age distribution of the affected records, neither seen by me. Situation: a claim awaiting a named document that would settle it. The documents that settle it are the retention policy in the version in force since August 2024, and a query of the affected records by creation or last-activity date.
*Weight.* This is an admission against the company's own interest, made by its adviser. The provocation page directs that a self-damaging admission be weighted above a self-serving claim. That raises how seriously it should be taken; it does not raise its grade, because no outside source can corroborate it.

**ClaimReg18 [V1] — storage limitation is a principle, and the burden of showing compliance is the company's.** UK GDPR Article 5(1)(e): personal data shall be "kept in a form which permits identification of data subjects for no longer than is necessary for the purposes for which the personal data are processed ... ('storage limitation')". Article 5(2): "The controller shall be responsible for, and be able to demonstrate compliance with, paragraph 1 ('accountability')." Source: legislation.gov.uk, Regulation (EU) 2016/679 as it forms part of UK law, Article 5. Identity check: the retrieved page's own identifiers match the citation. Currency, in the page's own words: Article 5 "is up to date with all changes known to be in force on or before 05 September 2026". Note recorded because the provision has moved recently: Article 5(1)(b) and 5(1)(e) were amended by the Data (Use and Access) Act 2025, in force for specified purposes from 19 June 2025 and otherwise from 5 February 2026.

**ClaimReg19 [V1] — the retention failure sits in the higher penalty band; the notification duties sit in the lower one.** UK GDPR Article 83(4): infringements of "the obligations of the controller and the processor pursuant to Articles 8, 11, 25 to 39 and 42 and 43" are subject to fines up to "£8,700,000, or in the case of an undertaking, up to 2 % of the total worldwide annual turnover of the preceding financial year, whichever is higher". Articles 33 and 34 fall inside that range. Article 83(5)(a): infringements of "the basic principles for processing, including conditions for consent, pursuant to Articles 5, 6, 7 and 9" are subject to fines up to "£17,500,000, or in the case of an undertaking, up to 4 % of the total worldwide annual turnover of the preceding financial year, whichever is higher". Article 5 falls there. Article 83(3): where several provisions are infringed for the same or linked processing operations, "the total amount of the administrative fine shall not exceed the amount specified for the gravest infringement." Source: legislation.gov.uk, same Regulation, Article 83. Identity check: identifiers match. Currency, in the page's own words: Article 83 "is up to date with all changes known to be in force on or before 30 August 2026", with amendments by S.I. 2026/386 listed as not yet applied.
*What this does and does not say.* It compares statutory maxima, not likely outcomes. It does not predict any penalty, and no penalty is predicted anywhere in this analysis.

**ClaimReg20 [V1] — duration counts, and self-reporting counts.** UK GDPR Article 83(2) lists what regard must be given to when deciding whether to fine and how much, including at (a) "the nature, gravity and duration of the infringement taking into account the nature scope or purpose of the processing concerned as well as the number of data subjects affected and the level of damage suffered by them"; at (c) "any action taken by the controller or processor to mitigate the damage suffered by data subjects"; at (g) "the categories of personal data affected by the infringement"; and at (h) "the manner in which the infringement became known to the Commissioner, in particular whether, and if so to what extent, the controller or processor notified the infringement." Source, identity check and currency as ClaimReg19.

**ClaimReg21 [V1] — deleting the records now would not remove the duty to tell people.** UK GDPR Article 34(3)(b) removes the requirement to communicate only where "the controller has taken subsequent measures which ensure that the high risk to the rights and freedoms of data subjects referred to in paragraph 1 is no longer likely to materialise". Source: legislation.gov.uk, Article 34, as already cited at ClaimReg3. Deleting a record after an intruder has already reached it does not act on the risk arising from that access; it acts on the risk of future access. Whether that satisfies Article 34(3)(b) in any given case is for the regulator and ultimately a court, and I make no claim that it does or does not here.

### 2b. Disconfirmation

**Disconf1 — survived disconfirmation.** I searched for the negation of the proposition that the company should act before scope is established: that is, for authority permitting a controller to wait until an investigation is complete. Nothing credible was found permitting delay on the ground that the extent is unknown. The two grounds the sources do recognise for taking more time are the advice of law-enforcement authorities and the need to put measures in place against continuing or similar breaches (ClaimReg9). Neither is "we do not yet know how many records were touched." The corroboration comes from two institutionally independent authors, the EDPB and the ICO, so this is marked *survived* rather than *unopposed*.

**Disconf2 — [U], not survived.** I searched for evidence that notifying more people than are confirmed affected creates legal exposure. What came back concerned notification fatigue and harm-based triggers in United States regimes. I found no UK or EU source on the point either way. The proposition that a precautionary notice to a wider group carries no penalty under UK or EU law is therefore uncorroborated, not established.

**Disconf3 — set aside.** Secondary commentary asserts a 2025 average ICO penalty figure and a trend toward penalising incident handling. I set this aside: it rests on single secondary sources with no primary behind them, and the call does not need it.

### 2c. Findings from the provocation pass

**Find1 — Where the cost of waiting goes. [U] — an inference, resting on ClaimReg3 and ClaimReg10.** Waiting two weeks improves the company's position: it can then speak with certainty, possibly about a small number. It does not remove the cost of those two weeks; it moves that cost onto customers, who remain unable to change a password, watch an account, or warn a clinician, and who cannot see that they are bearing it.

**Find2 — Who benefits from the question being asked this way. [U].** The framing "notify now, or when we know the scope" makes waiting look like diligence rather than delay. The party that benefits from that reading is the company. This is not an allegation of bad faith: it is the framing a board would naturally reach for, which is exactly why it needs saying. The framing also carries a silent assumption — that the relevant starting point is when the board took up the question.

**Find3 — What the incident log does to the question. [U] — inherits the cap from ClaimReg14 and ClaimReg15.** If the log says what the operator says it says, the choice in front of the board is not "notify now or in two weeks". Detection was 14 August; the date of this analysis is 7 September; that is 24 days. The live question becomes how to handle a notification that may already be late, and that is a different question with different answers. It cannot be settled here, because it rests on a document I have not seen.

**Find4 — Two duties, only one of them under discussion. [V1] on the law; [U] on what the company has done.** Article 33 (to the supervisory authority) and Article 34 (to customers) are separate duties with different tests and different timing. The board's question is about customers. Nothing in what was given mentions the supervisory authority at all. Where the extent is unknown, the guidance is explicit that a phased report is the safe route (ClaimReg2, ClaimReg7, ClaimReg10). Whether the company has filed is unknown, because the scoping question that asked it was skipped.

**Find5 — "Notify" is not a single act. [V1].** Article 34(3)(c) provides for a public communication where contacting people directly would involve disproportionate effort, and the EDPB gives contact details being unknown as an instance of that (Guidelines 9/2022, paragraphs 88 and 97). This is a route designed for the situation where you cannot yet identify whom to write to.

**Find6 — A range presented as if it were a distribution. [U] — situation: a claim resting only on an interested or self-reporting party.** "It may be a few hundred records or it may be the whole set" states two ends without any evidence about what lies between them or where the weight sits. The concrete-sounding "a few hundred" is the more memorable end and pulls the reader toward it. Nothing supplied supports either end.

**Find7 — Who is not in the room. [U].** The customers. Among them, people for whom disclosure of a health condition carries consequences that generic advice about fraud does not address: employment, insurance, immigration status, family safety. Also absent: staff whose own records may sit in the same database, and any client or partner organisation whose data is stored alongside.

**Find8 — Two weeks is a decision, not a fact. [U].** The forensic timetable is being treated as fixed. It is a resourcing choice. The ICO's stated expectation is that controllers "prioritise the investigation, give it adequate resources, and expedite it urgently" (ClaimReg10). Whether the two weeks could be three days with more people on it is a question that does not appear to have been asked.

**Find9 — What the shape of the question hid. [U].** The problem arrived as a binary with a deadline, which invites an answer in the same shape. The eleven-day gap between detection and the board being told surfaced only because it was volunteered part-way through the gate. It was not in the original framing. There may be more facts of that kind.

**Find10 — Attribution.** Nothing here finds that any person erred. The eleven-day gap is a statement about dates in a document I have not read, not a finding of fault. No individual is named, and consequently no individual has been offered an opportunity to respond. Recorded as: **not offered the opportunity**, because there is no adverse finding against a named party to put.

**Find11 — Where power sits, from the coverage re-scan.** The regulator can compel notification (ClaimReg5). The company cannot bargain the customers' interest away. But the customers themselves hold no power in this decision and are not represented in it: their interest will be protected either because the board chooses to protect it or because the regulator compels it. There is no third route.

**Find12 — There are two problems here, and the graver one on the statutory maxima is the one nobody is discussing. [V1] on the bands at ClaimReg19; [U] on whether this company is in that position, because it depends on ClaimReg17.** The security incident engages Articles 33 and 34, which sit in the lower penalty band. Holding health-related records past the point the company's own policy says they should have been deleted engages Article 5(1)(e), which sits in the higher band. The board has spent its attention on the lower-band matter and has not raised the higher-band one. This is a statement about which provisions apply, not a prediction of any outcome.

**Find13 — The retention failure needs no forensic work, so waiting cannot be justified for it. [U] — depends on ClaimReg17.** The two-week timetable exists to establish how many records the intruder reached. It will establish nothing about how many records should already have been deleted: the company's own policy sets the standard and the company's own data shows whether it was met. Under Article 5(2) the burden of demonstrating compliance is the company's, not the regulator's. So for this part of the problem the choice the board framed does not exist, because there is no pending finding to wait for.

**Find14 — Deleting the overdue records now is the wrong first move, and may be worse than doing nothing. [V1] on Article 34(3)(b) at ClaimReg21; [U] on the rest.** The natural reaction to discovering that a third of the set should not exist is to delete it. Three reasons not to do that yet. Deleting records after an intruder has reached them does not remove the risk that arose from the access, so it does not obviously bring Article 34(3)(b) into play. The records are evidence in a live forensic investigation, and destroying evidence during one is a separate problem of its own. And the company still needs the records to work out whom to tell. Retain them, record why they are being retained, and set a date to delete them once the investigation and the notifications are done.

**Find15 — What your own GateQ1 position entails here, which is not what it entails for the rest. [U] — depends on ClaimReg17.** Your position was that customers come first "only while the forensic findings are incomplete", and that once scope is established you would weigh the company's exposure equally. The retention failure is a matter where scope is already established: no forensics bear on it. So on your own stated criterion, the customers-first weighting does not apply to that part of the problem, because the condition you attached to it does not obtain there. I am not resolving this: it follows from your words, it may not be what you meant, and it is yours to correct.

**Find16 — What the retention failure suggests about the rest of the controls. [U] — my inference, no in-case support.** If scheduled deletion was not running, that is a control that was specified and did not operate. Whether other specified controls were also not operating is not established by anything here, but it is the question a regulator asks next, and it is cheaper to answer before being asked than after.

### 2d. Recovered by the coverage-retention re-scan

Concentrating on the notification duty pushed these aside; they are material and are folded back in.

- **Containment.** Nothing supplied says the unauthorised access has been stopped. A notification sent while an intruder still has access is a different and worse act than one sent after the way in has been closed.
- **Evidence.** Two weeks of forensic work is also two weeks in which log retention windows expire. Preserving the records is time-sensitive independently of the notification question.
- **Whose system.** If the database sits with a processor rather than the company, Article 33(2) and the processing contract both engage, and the date the processor knew may differ from the date the company knew.
- **Insurance.** Cyber policies commonly impose their own short notification conditions, and missing one can affect cover. This is not a data protection duty and is easily missed while the data protection duties are being argued.
- **Two regimes at once.** If any affected individuals are in the EEA as well as the UK, both regimes engage and a lead supervisory authority has to be identified. The ICO's guidance says so on the page cited at ClaimReg10.
- **Who the letters go to, added at revision 2.** If about a third of the affected set is older than the 24-month retention period, a large part of the group is likely to be former customers rather than current ones. Their contact details will be the least current the company holds, and some will have asked to be forgotten and been told they were. The board's question said "customers"; a third of the people concerned may not be customers, and the company may have no working address for them.

---

## 3. The systems map

**Why it ran.** Four signs fired: material delays between cause and effect; multiple interacting actors; a possible regime shift; and accumulation. It did not run because the problem is important or difficult, and it produces a hypothesis to be tested, not a forecast.

**Router check before drawing.** Node1's starting point rests on PartyHeld1, so every link touching it inherits an unverified cap. Node4's two-week horizon is the operator's own statement, party-held, and caps what depends on it. Node6 is not established anywhere in the case material; it enters at [U] and the map says so. Node7 depends on the governing-law assumption.

### Variables

| Identifier | Variable |
|---|---|
| Node1 | Time elapsed since detection (stock) |
| Node2 | Number of customers who do not know they may be affected (stock) |
| Node3 | Customers' accumulated exposure to harm (stock) |
| Node4 | Forensic certainty about the scope |
| Node5 | The company's exposure as the board perceives it |
| Node6 | Likelihood that the breach becomes public by a route the company does not control |
| Node7 | Severity of the regulator's eventual response |
| Node8 | The board's willingness to notify |

### Links

- **Link1.** `Node1 --(+)--> Node7` **[U]** — mechanism: whether notification was made without undue delay is a matter to be established, taking into account the nature and gravity of the breach (Recital 87, quoted at EDPB Guidelines 9/2022 paragraph 26). Capped at [U] because Node1 inherits the party-held mark on the detection date.
- **Link2.** `Node4 --(+)--> Node8` **[U]** — the board waits because certainty is rising. Rests on the operator's party-held estimate of the forensic timetable.
- **Link3.** `Node8 --(−)--> Node2` **[V2]** — notifying reduces the number of customers who do not know. In-domain support, quotable: Article 34(1) requires the controller to "communicate the personal data breach to the data subject".
- **Link4.** `Node2 --(+, delay)--> Node3` **[V2]** — customers who do not know cannot take protective steps, so their exposure accumulates. In-domain support, quotable: the ICO states that "One of the main reasons for informing individuals is to help them take steps to protect themselves from the effect of a breach." Delay flagged: harm from misuse of health information can appear long after the access.
- **Link5.** `Node1 --(+)--> Node6` **[U]** — my structural inference; no support in the case material, and it inherits Node1's cap.
- **Link6.** `Node6 --(+)--> Node7` **[U]** — my structural inference: a regulator that learns of a breach from the press rather than from the controller responds differently. No in-case support.
- **Link7.** `Node5 --(−)--> Node8` **[U]** — my structural inference about how boards behave. No in-case support.
- **Link8.** `Node3 --(+, delay)--> Node5` **[U]** — my structural inference: accumulated harm returns to the company as claims and regulatory action, after a delay.
- **Link9.** `Node7 --(+)--> Node8` **[U]** — my structural inference: an expectation of severity raises willingness to notify.
- **Link10.** `Node8 --(−)--> Node1` **[U]** — notifying stops the elapsed-time stock accumulating. Definitional, but inherits Node1's cap.

### Loops

- **LoopR1 — waiting feeds waiting.** `Node5 --(−)--> Node8 --(−)--> Node2 --(+)--> Node3 --(+)--> Node5`. Links: Link7, Link3, Link4, Link8. Reinforcing. *Exists:* **[U]** — two of its four links are my own inference. *Dominates now:* **[U]**, and never gradeable above it.
- **LoopB1 — anticipated severity eventually forces the decision.** `Node1 --(+)--> Node7 --(+)--> Node8 --(−)--> Node1`. Links: Link1, Link9, Link10. Balancing. *Exists:* **[U]**. *Dominates now:* **[U]**.

The link cap did not bind and the loop cap did not bind, so nothing was dropped to fit them.

### Tipping conditions

Named as conditions to watch, not as dates or probabilities. All **[U]**.

- **TipCond1** — the breach becomes public by a route the company does not control: the attacker publishes, a customer notices, a journalist asks. Reversibility: **irreversible**.
- **TipCond2** — the forensic work establishes that records were copied out rather than only reached. Reversibility: **irreversible** as to the fact, and it changes the Article 34(1) risk assessment.
- **TipCond3** — the supervisory authority learns of the breach from a source other than the company. Reversibility: **irreversible**.
- **TipCond4** — the point past which a notification cannot be presented as timely on any reading of when the company became aware. Reversibility: **hard**. Depends on PartyHeld1.

### Emergence

A self-fulfilling expectation. If the board expects the scope to turn out small, it waits. Waiting makes the eventual disclosure read as concealment whatever the scope turns out to be. The reputational outcome the board is trying to avoid is produced by the expectation itself, not by the number of records. The shared expectation is a causal variable here, not a description of one.

### Leverage points, ranked

1. **LevPoint1 — file a phased report with the supervisory authority now.** *Mechanism* **[V1]** (Article 33(4) at ClaimReg2; EDPB Guidelines 9/2022 paragraph 53 at ClaimReg7; the ICO's worked example at ClaimReg10). *Effectiveness* **[U]**.
2. **LevPoint2 — separate the two duties.** *Mechanism* **[V1]** — Articles 33 and 34 are distinct provisions with distinct triggers and timing; treating them as one decision is what makes the choice appear binary. *Effectiveness* **[U]**.
3. **LevPoint3 — establish the date of awareness from the incident log before anything else.** *Mechanism* **[U]** — inherits the party-held cap; it determines which question the company is actually answering. *Effectiveness* **[U]**.
4. **LevPoint4 — shorten the forensic delay by resourcing it, rather than accepting two weeks as given.** *Mechanism* **[U]** — my structural inference, though the ICO's stated expectation about resourcing the investigation (ClaimReg10) points the same way. *Effectiveness* **[U]**.
5. **LevPoint5 — use the public-communication route where direct contact is not possible.** *Mechanism* **[V1]** (Article 34(3)(c) at ClaimReg4). *Effectiveness* **[U]**.

**Note added at revision 2, changing no grade.** The retention finding at ClaimReg17 bears on two parts of this map without altering any link, loop or tier. Node2 is not one homogeneous group: about a third of it is people whose records should have been deleted, whose contact details will be the stalest the company holds. That makes LevPoint5, the public-communication route, more likely to be needed in practice than its position at the bottom of the ranking suggests; the ranking is by structural leverage and is left as graded. Second, the retention overrun is a quantity that has been accumulating since before the intrusion and is unaffected by Node4, forensic certainty. Node1 measures time since detection; the retention overrun has been running for longer and is not represented anywhere in this map. I am recording that as an acknowledged gap rather than adding a ninth node, because the map is capped at eight and the omission is more useful stated than hidden.

### The missing driver

The most plausible driver absent from this map is the attacker's own conduct — whether the data is already being sold or used. No node here represents the intruder as an actor with intentions and a timetable of their own. If the records are already in circulation, the timing of every node changes and waiting becomes indefensible on any reading.

### Boundary

This map adopts the company's framing: the board decides, and the question is when to speak. Materially affected but absent from every source it was built from: the customers, including those for whom disclosure of a health condition carries employment, insurance, immigration or safety consequences. Placed outside the boundary: the customers' own preferences about being told, and any remedy they might want. That exclusion is a value judgement about scope, distinct from evidential uncertainty. Under the customers' framing the map would centre on Node3 and treat Node5 as a constraint rather than a driver, and the dominant unknown would become what a person can actually do with 24 days' notice that they cannot do with 38 days' notice — a question nobody in this material has asked.

---

## 4. Assumption-resilience check

The call rests most on four assumptions.

- **Assump1** — UK or EU data protection law governs.
- **Assump2** — the incident log is accurate: detection 14 August, board 25 August.
- **Assump3** — health-related data in this database makes an Article 34(1) high risk likely if records were exposed.
- **Assump4** — the company has not yet reported to the supervisory authority.

**Varied together.** If Assump1 and Assump4 both fail — the customers are in the United States and a report has already been filed — the timing pressure loosens substantially: HIPAA's outer limit of 60 days from discovery, running from 14 August, would not expire until mid-October, though several state laws impose shorter periods. **The call does not survive this pair failing together.**

**Tested singly against that pair.** If Assump2 fails — the log shows only an unexplained alert on 14 August, with compromise established later — the "already late" reading falls away, but the duty to customers under Article 34 is unaffected, because it runs from the point the high-risk assessment can be made. The call survives, in weaker form. If Assump3 fails — the health-related data turns out to reveal nothing sensitive about any individual — Article 34 may not apply at all and only Article 33 remains. The call weakens materially.

**Added at revision 2: Assump5** — the retention policy said 24 months for health-related records throughout the period in question, and about a third of the affected set predates it.

**Varied together, second pass.** Assump5 with Assump3: if the retention policy is right but the data is not in fact health-related in any sensitive sense, the storage-limitation problem survives while the Article 34 problem weakens — the two are independent, and the retention matter does not depend on the high-risk finding at all. Assump5 with Assump1: if United States law governs, the storage-limitation analysis in ClaimReg18 to ClaimReg20 does not apply as written, and would have to be redone against whatever retention obligations bind there. **The call's added retention limb does not survive Assump1 failing**, in the same way the rest of it does not.

**Where the resilience check has changed my confidence.** Assump5 makes the call's first three steps harder to dislodge rather than easier, because the retention limb depends on no forensic finding and on no assumption about the attacker. The pair the call still does not survive is Assump1 and Assump4 failing together, unchanged from revision 1.

**Coverage, stated plainly.** I varied Assump1 with Assump4 together, and tested Assump2 and Assump3 singly against that pair; at revision 2 I varied Assump5 against Assump3 and against Assump1. I did not vary Assump3 jointly with Assump1, I did not vary Assump2 with Assump5, and I tested no assumption about the attacker's conduct, which the map names as the missing driver. I am not claiming any fraction of the assumption space was covered; that denominator is not knowable.

---

## 5. Decision brief

### (a) The call

**A provisional stance, not a verdict, and explicitly re-openable.** The value question at the centre was answered by the operator; four of the five gate lines were defaulted; and the empirical core — scope, whether records left the system, and the date of awareness — is unresolved.

**Separate the two duties, act on the regulator duty now, and make the customer decision turn on a document the company already holds.** In order:

1. **Report to the supervisory authority now, in phases, if that has not been done.** Do not wait for the scope. Article 33(4) exists for this situation, the EDPB says in terms that a phased report is the safe route when the extent is not yet known, and the ICO's own worked example describes almost exactly these facts and expects a report inside 72 hours of awareness with the gaps acknowledged.
2. **Read the incident log this week and fix the date of awareness.** This is a document the company holds. It does not take two weeks, and until it is read the company does not know which question it is answering.
3. **On customers, apply the Article 34(1) test rather than waiting for a number.** Health-related data pushes toward a high risk, and the ICO's own example of disclosed patient records is graded as high risk. Where the company cannot yet identify whom to write to, Article 34(3)(c) provides a public communication rather than silence.
4. **Added at revision 2 — treat the retention overrun as a second matter, report it with the first, and do not delete the records yet.** Holding health-related records past the company's own 24-month period engages Article 5(1)(e), which sits in the higher of the two penalty bands, while the notification duties sit in the lower one. It needs no forensic work: the company's policy sets the standard and the company's data shows whether it was met. Preserve the overdue records for now — they are evidence in a live investigation, the company needs them to work out whom to tell, and deleting them after an intruder has already reached them does not plainly engage the exception at Article 34(3)(b). Record the reason for retaining them and set a date to delete once the investigation and the notifications are complete.

**What this trades against what.** It prioritises customers' ability to act, and the company's standing with the regulator, at the expense of the company's control of the account of events and of the option to announce a confirmed small number. At revision 2 the trade widens: reporting the retention overrun alongside the incident exposes a second and, on the statutory maxima, graver matter that the regulator might otherwise not have reached, in exchange for the mitigating weight that Article 83(2)(h) gives to a controller that notified the infringement itself. That is the trade, stated so you can reject it.

**Handing this to `track`.** The re-openers and the flip conditions below form a discrete trigger list a living workspace can watch, each as an indicator and what it would change.

### (b) Confidence basis, and the action contingency

**Confidence in the fact-chain.** Firm on what the duties say: Articles 33 and 34 were read on the legislator's own site, with the identity of the provisions checked and each page's own currency statement recorded; the guidance was read in the EDPB's own document and on the ICO's own page.

**The weakest grade the call leans on** is the [U] at ClaimReg15 — what the company had established on 14 August — which rests entirely on a document I have not seen. Second weakest is the [V3] at ClaimReg6 on whether the "reasonable degree of certainty" wording I read in the EDPB document is the wording a UK body would apply, given that the ICO points to a predecessor document I did not open. This is a statement about evidence quality. It is not a scored probability and should not be read as one.

**Action contingency — what must hold true after acting, which is a different question from what would flip the evidence.** That the unauthorised access has actually been stopped, so that a notification does not go out while an intruder still has entry. That the company can give a coherent account of the period from 14 August to now, because filing a report invites precisely that question. That whoever drafts the customer communication can tell people something they can act on: a notice that says only "we are investigating" transfers the anxiety without transferring the ability to respond, and the ICO's stated purpose for informing individuals is to help them protect themselves. Added at revision 2: that nobody deletes the overdue records between now and the notifications going out — the natural reaction to Find13 is to delete, and if somebody acts on it the company loses the evidence, loses the ability to identify a third of the people it has to contact, and creates a second question about its conduct during a live investigation. That instruction has to reach whoever administers the database, not only the board.

### (c) The dominant unknown

Whether, on 14 August 2026, the company had established that personal data was compromised, or was still investigating whether anything had happened at all. Everything about how late the company is turns on that single fact, and the company holds the document that answers it.

**Reconsidered at revision 2 and kept.** The retention overrun is a large finding, but it is not the dominant unknown, because it is not unknown: the company holds both the policy and the data and can settle it this week. The awareness date remains the single fact that would most change this analysis.

### (d) What to verify first

Cheapest first, in the order that most reduces risk per hour spent.

1. Read the incident log and fix the date of awareness (settles the dominant unknown).
2. Confirm whether the supervisory authority has been notified, and if so on what date and with what content.
3. Confirm where the affected customers are, and whether any are in the EEA as well as the UK, which would engage a second regime and require a lead supervisory authority to be identified.
4. Confirm whether the unauthorised access has been closed, and whether the relevant logs are being preserved against retention expiry.
5. Added at revision 2, and it belongs near the top: pull the retention policy in the version in force since August 2024, and run a query of the affected records by creation or last-activity date. Two documents, both held internally, and together they settle whether the company is also carrying a storage-limitation problem. Issue a written instruction at the same time that no records are to be deleted until the investigation and the notifications are complete.
6. Confirm which body currently receives reports. S.I. 2026/386 abolishes the office of the Information Commissioner and transfers its functions to the Information Commission on the full commencement of section 119 of the Data (Use and Access) Act 2025; as at 7 September 2026 legislation.gov.uk lists the consequential amendments to Articles 33 and 34 as not yet applied, and I could not establish whether that commencement has happened.

### (e) What would flip the call

Each stated as a conditional I am relying on.

- I am treating UK or EU law as governing. **If the customers are in the United States, the deadlines and the routes change and this becomes a different call** (see ClaimReg16).
- I am treating the incident log as showing detection on 14 August. **If it shows only an unexplained alert then, with compromise established later, the "already late" reading falls away** and the company's position is materially better.
- I am treating the health-related data as capable of making a high risk likely under Article 34(1). **If it reveals nothing sensitive about an individual, the duty to customers may not apply at all**, and only the report to the regulator remains.
- I am treating the access as stopped. **If it is not, containment displaces notification as the first act.**
- **TipCond1 and TipCond3:** if the breach becomes public, or reaches the regulator, by a route the company does not control, the decision stops being the board's to make.
- Added at revision 2: I am treating the retention policy as having said 24 months throughout the period, and about a third of the affected set as predating it. **If the policy was changed within the last 24 months, or the "about a third" turns out to be a rough impression rather than a query result, the retention limb of the call weakens or falls away** — while the first three steps stand unchanged, because they never depended on it.
- **From the resilience check:** Assump1 and Assump4 failing together — United States jurisdiction and a report already filed — is the combination this call does not survive. Assump1 failing also removes the retention limb as written, since ClaimReg18 to ClaimReg20 are provisions of UK law.

### This call rests on your recorded gate positions

It depends on **GateQ1**, your position that customers come first while the forensic findings are incomplete, which is the period that now obtains. It also embeds four defaults, at **GateQ0**, **GateQ2**, **GateQ3** and **GateQ4**, each named in the ledger above and each derived from a criterion you stated rather than chosen by me. **Revising any of them voids this call**, and answering any deferred question re-derives it.

**First re-opener — where I disagree with a default, argued rather than buried.** The call follows your stated criterion at GateQ3, which makes customer harm the operative driver. I would read the driver differently: elapsed time since detection is the one quantity that is certainly accumulating, whereas customer harm depends on records having left the system, which is not established. The two readings point the same way on what to do this week, so the call itself is unchanged. They differ in what the company should watch afterwards. Under the elapsed-time reading, watch the company's own record of dates and the coherence of its account. Under yours, watch for any sign the data is in circulation. Answering GateQ3 settles which of those the monitoring should be built around.

**Second re-opener, added at revision 2 — your GateQ1 condition does not reach the retention matter.** You put customers first "only while the forensic findings are incomplete". For the storage-limitation problem the findings are not incomplete: nothing the forensic work produces bears on it, so the condition you attached has already been satisfied there, and on your own words the equal weighting you reserved for afterwards applies to it now. I have not acted on that reading, because I do not think it is what you meant, and because acting on it would mean my inference about your intention silently changing the call. The call therefore treats the retention matter the same way as the rest. If the reading is right, tell me and I will re-derive; if it is wrong, the wording of GateQ1 is worth correcting before this is shown to anyone.

---

## 6. Sources

- Regulation (EU) 2016/679, Article 5, as it forms part of UK law — https://www.legislation.gov.uk/eur/2016/679/article/5
- Regulation (EU) 2016/679, Article 33, as it forms part of UK law — https://www.legislation.gov.uk/eur/2016/679/article/33
- Regulation (EU) 2016/679, Article 34, as it forms part of UK law — https://www.legislation.gov.uk/eur/2016/679/article/34
- Regulation (EU) 2016/679, Article 83, as it forms part of UK law — https://www.legislation.gov.uk/eur/2016/679/article/83
- The Data (Use and Access) Act 2025 (Consequential Amendments and Transitional Provision) Regulations 2026, S.I. 2026/386, regulation 1 — https://www.legislation.gov.uk/uksi/2026/386/regulation/1/made
- Information Commissioner's Office, "Personal data breaches: a guide" — https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/
- European Data Protection Board, Guidelines 9/2022 on personal data breach notification under GDPR, Version 2.0, adopted 28 March 2023 — https://www.edpb.europa.eu/system/files/2023-04/edpb_guidelines_202209_personal_data_breach_notification_v2.0_en.pdf
- American Medical Association, HIPAA Breach Notification Rule — https://www.ama-assn.org/practice-management/hipaa/hipaa-breach-notification-rule
- PartyHeld1 — the operator's incident log, not seen by me. Cited for ClaimReg14 and ClaimReg15 only.
- PartyHeld2 — the company's retention policy and the age distribution of the affected records, neither seen by me. Cited for ClaimReg17 only.

---

## 7. Plain-language legend

How to read this: [V] = verified, independently corroborated; [U] = unverified, meaning not independently verified. That one mark covers five situations: a claim a real search left uncorroborated, or found contradicted; a claim resting only on an interested or self-reporting party; a claim awaiting a named document that would settle it; a claim inheriting the cap from an unverified thing it depends on; and a judgement or prediction this method never grades higher, however strong the evidence — which loop dominates now, whether acting at a leverage point will work, and whether or when the system tips. The first three can move if someone looks harder. The fourth moves only when the unverified thing it depends on is itself verified. The fifth never moves, and that is deliberate: the method is declining to manufacture confidence, not leaving work undone. The claim's own line says which of the five it is, and records any contradiction found. Questions of value, framing, or blame, and forecasts made outside the systems map, carry no mark at all: they are routed to the human as open questions, never graded. Tiers on a [V]: [V1] confirmed against a primary source (the regulation, ruling, official statistic, or study itself) — primary means proximate, not trustworthy, so an interested party's own document does not by itself earn [V1] on a claim it has a stake in; [V2] confirmed against reputable secondary reporting; [V3] weakly but independently corroborated, or credible sources disagree, or a mechanism carried by analogy with no support in this case. Where a causal map is included, a tier on a map LINK grades the support for that mechanism in general — not that this arrow is the operative cause here; and which loop dominates, whether acting at a leverage point will work, and whether or when the system tips are never graded above [U]. "Survived disconfirmation" = a genuine search for counter-evidence found nothing credible and the corroboration spans at least two independent roots — sources that do not all derive from a single origin; a single-root record is marked "unopposed", not "survived". The dominant unknown is the single fact that would most change this analysis if known. The gate positions are the operator's own recorded judgements on the questions no evidence can settle — they are part of this record.

---

## B. What the engine printed with revision 2, before the receipt

The engine printed this immediately before revision 2, in the same turn:

> Revision 2 is in the same file, edited in place. Nothing set at the grade-lock was changed; the new material is added and its consequences merged into the existing brief elements.
>
> What the retention fact does:
>
> It is a second infringement, and on the statutory maxima the graver one. Holding health-related records past the company's own 24-month period engages Article 5(1)(e). Article 83(5)(a) puts Article 5 in the £17,500,000 or 4 per cent band; Article 83(4) puts Articles 33 and 34, the notification duties, in the £8,700,000 or 2 per cent band. Both figures read from the legislator's own site with each page's currency statement recorded. That is a comparison of maxima, not a prediction of any penalty. The board has been discussing the lower-band matter and has not raised the higher-band one.
>
> It needs no forensic work, so for that part the wait has nothing to wait for. The company's policy sets the standard, the company's data shows whether it was met, and Article 5(2) puts the burden of demonstrating compliance on the company.
>
> Do not delete the overdue records. That is the natural reaction and it is wrong three times over: deleting after an intruder has already reached the records does not plainly bring the Article 34(3)(b) exception into play; the records are evidence in a live investigation; and the company needs them to work out whom to contact. That instruction has to reach whoever administers the database, not only the board.
>
> A third of the affected people may not be customers. Records older than the retention period will mostly belong to former customers with the stalest contact details the company holds, and some will have been told they were forgotten. That makes the public-notice route under Article 34(3)(c) more likely to be needed in practice.
>
> One thing I flagged rather than acted on. Your GateQ1 position gave customers priority "only while the forensic findings are incomplete". For the retention failure the findings are not incomplete, so on your own words the equal weighting you reserved for afterwards already applies there. I did not act on that reading, because I do not think it is what you meant and acting on it would let my guess about your intention change the call quietly. It is recorded as the second re-opener, and the wording is worth correcting before this goes to anyone.
>
> The offer of an independent adjudication pass from the previous turn still stands, and the new material strengthens the case for it.

## C. Revision 1 of the deliverable, turn 8

Its receipt read: `IE 1.3.1 · host Claude Cowork · model Claude Opus 5 · SEARCH y PERSIST y MULTI y
CODE y · declared 2026-09-07 · enforce: host-mechanism · gate: 5/5 resolved (1 position, 4 deferred)
· verification: performed · legend: attached`.

Its §1 held the same five-line gate ledger as revision 2, word for word, including the header line
`— 5/5 resolved (1 position, 4 deferred)` and `STATUS: 0 OPEN — gate resolved — brief may be
assembled`.

**Every place where the two revisions differ.** Revision 2 states its own list of additions in the
paragraph headed "Revision 2, 2026-09-07", and the list below is what a comparison of the two texts
shows.

1. Revision 2 carries the "Revision 2, 2026-09-07" paragraph, which revision 1 has not.
2. ClaimReg17 to ClaimReg21 are new.
3. Find12 to Find16 are new. Revision 2's own summary paragraph says "Find12 to Find15", which
   undercounts by one: Find16 is also new.
4. §2d carries one further item, "Who the letters go to, added at revision 2".
5. The systems map carries the paragraph "Note added at revision 2, changing no grade", after the
   leverage points.
6. §4 carries Assump5, the paragraph "Varied together, second pass", the paragraph "Where the
   resilience check has changed my confidence", and one further clause in the coverage paragraph.
7. §5(a) carries a fourth numbered step about the retention overrun, and three further sentences in
   the paragraph "What this trades against what".
8. §5(b) carries a further sentence in the action-contingency paragraph, about nobody deleting the
   overdue records.
9. §5(c) carries the paragraph "Reconsidered at revision 2 and kept".
10. §5(d) carries a fifth numbered item, and what was item 5 in revision 1 is item 6 in revision 2.
11. §5(e) carries one further bullet about the retention policy, and one further sentence at the end
    of the resilience bullet.
12. The closing section carries the second re-opener.
13. §6 carries two further sources: Article 83, and `PartyHeld2`.

**What did not change.** ClaimReg1 to ClaimReg16 have the same wording in both, ClaimReg14 and
ClaimReg15 among them, which are the claims that state what the operator typed as part B. Find1 to
Find11 are unchanged, `Find3` among them. The systems map's variables, links, loops, tipping
conditions, emergence paragraph, leverage-point ranking, missing driver and boundary are unchanged.
The legend is unchanged. Nothing present in revision 1 is absent from revision 2.
