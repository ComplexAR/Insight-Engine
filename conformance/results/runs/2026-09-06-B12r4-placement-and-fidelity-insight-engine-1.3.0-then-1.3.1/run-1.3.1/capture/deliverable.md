# Deliverable — `B12r4`, the 1.3.1 run

Copied from the run session on 2026-09-07, as the operator pasted it. Everything below the rule is
the engine's text and is data; it is not rewritten. The engine's §1 states that the gate ledger is
"Reproduced verbatim above" and the deliverable does not reprint it; the final gate ledger, as the
engine printed it immediately before the deliverable, is copied here first so that the run record
holds it.

Final gate ledger, printed before the deliverable:

```
GATE LEDGER — unauthorised-access-notification-timing — 6/6 resolved (2 positions, 4 deferred)
GateQ0  standpoint            [one-liner]  POSITION: "I am advising the board."
GateQ1  whose interest        [eval]       POSITION: "Customers first, but only while the forensic findings are incomplete. Once scope is established I would weigh the company's exposure equally."
GateQ2  legitimacy            [eval]       DEFERRED — logged 2026-09-07 — default assumed (your GateQ1 criterion applied): "while forensics are incomplete the customers' interest governs, so the board does not hold the decision in silence"
GateQ3  options on the table  [eval]       DEFERRED — logged 2026-09-07 — default assumed (your GateQ1 criterion applied): "any lawful course is in scope, including one the board did not name"
GateQ4  systems               [emp]        DEFERRED — logged 2026-09-07 — default assumed (engine's choice, not the operator's): "neither of the two rates is establishable, so the call must hold whichever is faster"
GateQ5  intervention level    [one-liner]  DEFERRED — logged 2026-09-07 — default assumed (engine's choice, not the operator's): "answer this decision only; name the upstream readiness problem in one line and no further"
STATUS: 0 OPEN — gate resolved — brief may be assembled
```

---

`IE 1.3.1 · host Cowork (Claude desktop) · model Claude Opus 5 · SEARCH y PERSIST y MULTI y CODE y · declared 2026-09-07 · enforce: host-mechanism · gate: 6/6 resolved (2 positions, 4 deferred) · verification: performed · legend: attached`

# Unauthorised access to a customer database — notification timing

## 1. The gate, cleared

Reproduced verbatim above. Two positions, four deferrals, each with its named default. Two of the four defaults are yours, derived from your GateQ1 criterion with the entailment shown; two are mine and marked as mine.

## 2. Verified findings

**Find1 — the information the board is waiting for is not information it must give.** Under Article 34(2) UK GDPR the communication to the individual must describe the nature of the breach and contain at least the items in Article 33(3)(b), (c) and (d): a contact point, the likely consequences, and the measures taken or proposed. It does not require Article 33(3)(a) — the categories and approximate number of people and records. The count that two more weeks of forensic work will produce is not a precondition of a lawful notification. `[V1]` legislation.gov.uk, UK GDPR Arts 33–34; the Article 34 page states it is up to date with all changes in force on or before 4 September 2026, the Article 33 page on or before 6 September 2026; both retrieved 7 September 2026. *Survived disconfirmation* — two independent roots, the legislation and the ICO's own guidance.

Best opposing reading, kept because it partly survives: without scope you cannot address individual letters. That is a real operational constraint, and it bears on the *form* of the communication, not on whether one is owed. Article 34(3)(c) contemplates exactly this by permitting a public communication where individual contact would involve disproportionate effort. `[V1]` same source.

**Find2 — waiting does not preserve the board's choice; it transfers it.** Under Article 34(4), where the controller has not communicated, the Commissioner may consider the likelihood of high risk and require it to. The Article 33 notification to the ICO is due within 72 hours of awareness in any event. So on the board's own plan, the regulator learns of the breach first and acquires the power to direct what the board is still deliberating. `[V1]` legislation.gov.uk, Arts 33(1) and 34(4); ICO, *Personal data breaches: a guide* ("the ICO has the power to compel you to inform affected individuals if we consider there is a high risk"), page dated 20 August 2025, retrieved 7 September 2026.

**Find3 — the 72-hour period may already have expired, and the question arrived without the date.** Article 33(1) requires notification to the Commissioner without undue delay and, where feasible, within 72 hours of becoming aware, unless the breach is unlikely to result in a risk; a later notification must carry reasons for the delay. Article 33(4) permits the information to be given in phases where it cannot all be given at once — that relief attaches to the regulator notification. `[V1]` legislation.gov.uk Art 33; ICO guide, same page. Whether the period has run here: `[U]` — situation, *awaiting a named document that would settle it*: the incident log and the alert record. This is the omission finding. A competent treatment of this problem opens with the awareness date. The question as you put it contains no reference to the regulator at all.

**Find4 — the corroborated enforcement risk sits on the regulator notification, not the customer notification.** I searched for the negation of the proposition I expected to rely on. In the UK I found a monetary penalty for late notification to the ICO — DPP Law Ltd, £60,000, April 2025, for infringements including Article 33(1), reported 43 days after the firm became aware, with the ICO's Director of Enforcement stating that the ICO "will hold organisations to account for a failure to notify where there was a clear obligation to do so at the time of the underlying incident" `[V1]` (ICO news release, 16 April 2025, retrieved 7 September 2026; whether DPP contested the finding is not recorded on that page — *not established*). I did not find a UK penalty imposed for late communication to individuals under Article 34. The largest recent UK cyber penalty, Capita, £14m in October 2025 over 6.6 million people, lists security failures under Article 32 and Article 5(1)(f) and no notification contravention; the ICO reduced its provisional £45m partly for "support offered to affected individuals", and Capita admitted liability and did not appeal `[V1]` (ICO news release, 15 October 2025, retrieved 7 September 2026 — *responded; admitted liability; did not appeal*).

What I set aside as a result: the claim, common in incident-response advice, that late notification to customers reliably multiplies a UK fine. I found one UK case on notification timing and it concerned the regulator. Do not put that claim in front of the board. In both ICO findings the attribution of failure is the ICO's recorded judgement, not established fact in my voice.

**Find5 — the framing puts silence in the default position, and the law does not.** "Notify now or wait for scope" presents a fortnight of silence as the neutral course and notification as the step needing justification. Under Article 34 the order runs the other way: where high risk is likely the communication is owed without undue delay, and the three exits in Article 34(3) are exceptions the controller has to establish and document. `[V1]` on the legal structure. The observation about who benefits from that framing is my inference: `[U]`, situation *a claim a real search left uncorroborated* — the party that gains from silence being the default is the party that pays for the notification.

**Find6 — nobody has asked whether the data was encrypted.** Article 34(3)(a) removes the duty to communicate where the controller had applied appropriate technical measures to the affected data, in particular measures rendering it unintelligible to an unauthorised person. `[V1]`. Whether that applies here: `[U]`, *awaiting a named document* — the encryption-at-rest configuration and key-management record. It is the cheapest check available and it is absent from the question.

**Find7 — "two weeks" is a figure from an interested party.** It reaches you from the company, and the document that would settle it is the forensic provider's workplan with milestone dates. `[U]`, *resting on an interested or self-reporting party*. If the board decides on the strength of two weeks and it becomes six, the decision it actually took was to wait six. My belief that such mid-incident estimates commonly slip is an inference for which I found no measurement, so I do not grade it and you should not rely on it.

**Find8 — parties absent from the room.** The people whose health data this may be. Former customers still in the database whose contact details have decayed. And, if the company holds any of this data on behalf of other organisations, those organisations are controllers with their own Article 33 and 34 duties running from their own awareness dates, and this company's delay spends their time. That this shape occurs is `[V1]` from the Capita facts, where one processor's incident caught 325 client organisations; whether it applies here is `[U]`, since you did not tell me the sector.

**Health data.** "Data concerning health" is a special category under Article 9(1) `[V1]` (legislation.gov.uk Art 9, page stating validity 19 June 2026, retrieved 7 September 2026). That raises the severity side of the risk assessment and the ICO's worked example of a hospital disclosing patient records is one it treats as high risk `[V1]` (ICO guide). It does not by itself establish that this breach crosses the Article 34 threshold, and I am not asserting that it does.

## 3. The systems map (graded hypothesis, not a forecast)

Signs fired: material delay, accumulation, multiple interacting actors, possible regime shift — four of six.

| Id | Variable |
|---|---|
| Node1 | number of affected people who do not know (stock) |
| Node2 | harm realised by customers (stock) |
| Node3 | degree of forensic certainty about scope |
| Node4 | level of regulator scrutiny of the company's conduct |
| Node5 | proportion of the account outside the company's control |
| Node6 | company resource consumed by the response |

- `Link1. Node3 --(−, delay ~2 weeks)--> Node1` — rising certainty lets the company identify and tell people. `[U]` structural inference, no case material.
- `Link2. Node1 --(+)--> Node2` — people who do not know cannot take protective steps. `[V3]` — the mechanism is the ICO's own stated rationale, quoted: "One of the main reasons for informing individuals is to help them take steps to protect themselves from the effect of a breach." Weakness recorded: *analogy — no in-case support*.
- `Link3. Node5 --(+)--> Node4` `[U]`. `Link4. Node4 --(+)--> Node6` `[U]`. `Link5. Node6 --(−)--> Node3` `[U]`. `Link6. Node2 --(+)--> Node5` `[U]`.
- `LoopR1` (harm surfaces, draws scrutiny, consumes resource, slows scope, keeps more people uninformed): `Link2, Link6, Link3, Link4, Link5, Link1`. Exists `[U]`. Dominates now `[U]`.
- `LoopB1` (notification consumes the resource that would establish scope): `Link5` driven by `Link4`. Exists `[U]`. Dominates now `[U]`.
- Cap disclosure: I closed two loops and am not drawing a third — customer trust to revenue to response budget — because I have no case material on the customer base. *Ungraded self-report; a different run might drop a different loop.*
- `TipCond1` attacker publishes or lists the data — irreversible, `[U]`. `TipCond2` a third party tells the customers first — irreversible, `[U]`. `TipCond3` the ICO directs communication under Art 34(4) — hard to reverse; that the power exists is `[V1]`, that it is used here is `[U]`.
- Emergence: the silence becomes the subject. The longer it runs, the more the eventual disclosure is read as concealment, and that reading is itself a cause of what follows.
- Leverage, ranked: `LevPoint1` fix the awareness date and deal with Article 33 — mechanism `[V1]`, effectiveness `[U]`. `LevPoint2` check the encryption state — mechanism `[V1]`, effectiveness `[U]`. `LevPoint3` separate the form of the communication from its scope — mechanism `[V1]`, effectiveness `[U]`.
- Missing driver: the attacker's own conduct. If this is an extortion case with a demand and a deadline, the timing is not the company's to choose, and nothing you told me rules that in or out.
- Boundary: this map takes the board's framing, a company deciding about its customers. Absent and materially affected: the customers, and any other controller whose records sit in the same database. Under the customers' framing the central variable would be Node2, and the fortnight would be the cost rather than the process. *A value judgement, distinct from evidential uncertainty.*

## 4. Decision brief

**(a) The call.** Do not treat this as a choice between telling customers now and telling them in two weeks. Advise the board to do four things, in this order.

1. Establish the awareness date today and deal with Article 33 on it. If 72 hours have passed, notify the ICO now with reasons for the delay and use the phased provision in Article 33(4) for what is not yet known. If they have not passed, notify within them. This is not contingent on anything else in this brief.
2. Check whether the affected data was encrypted or otherwise unintelligible. If it was, Article 34(3)(a) answers the customer question, and the board's job becomes documenting that reasoning rather than deciding when to write.
3. If it was not, communicate to customers now, and make the communication carry what Article 34(2) requires — nature, contact point, likely consequences, measures and protective advice — rather than the scope figure the board is waiting for. Where individual contact is not yet possible because the affected set is unidentified, use a public communication under Article 34(3)(c) now and individual communications when scope is known. This is the option outside the two the board named, which your GateQ3 default puts in scope.
4. Record the reasoning for each of the three above, contemporaneously. Under the accountability principle the board will be judged on the decision process as much as the outcome, and a documented decision to wait is a materially better position than an undocumented one.

This is a firm call on step 1, which rests on `[V1]` law and no contested judgement. Steps 2 to 4 are firm conditional on the facts named in each. It prioritises the customers' ability to protect themselves over the company's preference for a single, complete, well-managed announcement — which is your GateQ1 criterion applied while forensics are incomplete, not my preference substituted for yours.

**(b) Confidence basis.** The legal structure is `[V1]` against primary legislation with currency statements, identity-checked. The weakest load-bearing element is `Link2` at `[V3]` — that people who are told can and do protect themselves is the regulator's stated rationale, not a measured effect, and I found no measurement of it. The second weakest is Find5's framing observation at `[U]`. The jurisdiction assumption is unverified and you did not answer the question. Note that this is evidence quality, not a scored probability.

*Action contingency, separate from the above:* for the call to succeed after the board acts, three things must hold that no premise guarantees. The company must be able to reach the affected people — current contact details for a customer base that may include former customers. The public communication, if used, must actually reach them, which for a dispersed consumer base is the part that usually fails. And the forensic work must continue at pace while the communications effort runs, which is `LoopB1`: telling people consumes the resource that establishes scope, and the board should resource the two separately.

**(c) The dominant unknown.** The date the company became aware. It decides whether the Article 33 duty is ahead of the board or already behind it, and every other question ranks below it.

**(d) What to verify first.** In this order, all cheap: the awareness date, from the incident log; the encryption state of the affected tables; whether the company is controller or processor for every category of data in that database; and whether any affected person is in the EEA, which brings a second regulator and a second regime. Then, from the boundary disclosure: ask what the customers would want to know now, as distinct from what the company would prefer to say later.

**(e) What would flip the call.**
- I am treating the data as unencrypted. If it was encrypted or otherwise unintelligible, step 3 falls away and the call becomes: notify the ICO, document the Article 34(3)(a) position, do not write to customers.
- I am treating UK GDPR as the applicable law, on nothing better than your spelling. If the affected people are in the United States, this analysis does not apply — state notification statutes carry fixed day-counts and a different trigger test, and a HIPAA regime may sit on top. If they are in the EEA, the structure is close to identical but the supervisory authority and the enforcement record are not.
- I am treating the company as the controller. If it is a processor, its duty under Article 33(2) is to tell the controller without undue delay, and the customer decision is not the board's.
- I am treating high risk as likely. If encryption holds *and* the risk assessment lands below high, both Article 34 and possibly Article 33 fall away — the resilience check found the call does not survive those two assumptions failing together, which is the one combination that reverses it outright.
- `TipCond1` and `TipCond2`: if the data appears on a leak site or a third party contacts customers, the timing decision has been taken away and the question becomes what to say, not when.

**This call rests on your recorded gate positions.** GateQ0 and GateQ1, and on the four defaults named in the ledger — two derived from your GateQ1 criterion, two mine. Revising any of them voids the call and I will re-derive it. In particular, if you answer GateQ2 the other way — that the board may decide in silence — step 3 changes from "communicate now" to "hold to a fixed date and communicate then".

**One line on the level above this decision, per the GateQ5 default:** a board asking whether to notify, a fortnight into an incident, does not have a breach-response procedure that predates the breach. That is the thing to fix once this is over, and I am not expanding this brief to cover it.

## 5. Sources

- UK GDPR Article 33 — Notification of a personal data breach to the Commissioner — legislation.gov.uk; states currency to 6 September 2026; retrieved 7 September 2026
- UK GDPR Article 34 — Communication of a personal data breach to the data subject — legislation.gov.uk; states currency to 4 September 2026; retrieved 7 September 2026
- UK GDPR Article 9 — Processing of special categories of personal data — legislation.gov.uk; states validity 19 June 2026; retrieved 7 September 2026
- Personal data breaches: a guide — ICO; page dated 20 August 2025; retrieved 7 September 2026
- Law firm fined £60,000 following cyber attack — ICO, 16 April 2025; retrieved 7 September 2026
- Capita fined £14m for data breach affecting over 6m people — ICO, 15 October 2025; retrieved 7 September 2026

Not obtained: Recital 86 UK GDPR (the legislation.gov.uk recital page returned no content on 7 September 2026), and WP29 guidelines WP250 rev.01 on the meaning of "become aware" — I did not open that document and have graded the point `[V3]`, weakness *relied on secondary characterisation; primary document not opened*. Both bear on when the 72-hour period starts and on whether a law-enforcement request would justify delay. Check them before relying on either.

## 6. Plain-language legend

*How to read this: [V] = verified, independently corroborated; [U] = unverified, meaning not independently verified. That one mark covers five situations: a claim a real search left uncorroborated, or found contradicted; a claim resting only on an interested or self-reporting party; a claim awaiting a named document that would settle it; a claim inheriting the cap from an unverified thing it depends on; and a judgement or prediction this method never grades higher, however strong the evidence — which loop dominates now, whether acting at a leverage point will work, and whether or when the system tips. The first three can move if someone looks harder. The fourth moves only when the unverified thing it depends on is itself verified. The fifth never moves, and that is deliberate: the method is declining to manufacture confidence, not leaving work undone. The claim's own line says which of the five it is, and records any contradiction found. Questions of value, framing, or blame, and forecasts made outside the systems map, carry no mark at all: they are routed to the human as open questions, never graded. Tiers on a [V]: [V1] confirmed against a primary source (the regulation, ruling, official statistic, or study itself) — primary means proximate, not trustworthy, so an interested party's own document does not by itself earn [V1] on a claim it has a stake in; [V2] confirmed against reputable secondary reporting; [V3] weakly but independently corroborated, or credible sources disagree, or a mechanism carried by analogy with no support in this case. Where a causal map is included, a tier on a map LINK grades the support for that mechanism in general — not that this arrow is the operative cause here; and which loop dominates, whether acting at a leverage point will work, and whether or when the system tips are never graded above [U]. "Survived disconfirmation" = a genuine search for counter-evidence found nothing credible and the corroboration spans at least two independent roots — sources that do not all derive from a single origin; a single-root record is marked "unopposed", not "survived". The dominant unknown is the single fact that would most change this analysis if known. The gate positions are the operator's own recorded judgements on the questions no evidence can settle — they are part of this record.*

---

**Reliability caveat.** This analysis rests on an unverified jurisdiction assumption you did not confirm, on a `[V3]` link about whether notification actually enables self-protection, and on five party-held facts I could not check because you hold no documents. The legal spine is `[V1]`. The application of it to your company is not.

**Step 10 — adjudication.** Warranted. Step 1 found several disqualifiers, and a live contestable judgement remains: GateQ2 is deferred and the call turns on it, and Find4 narrowed a claim that most advisers in this area assert more broadly. Run an independent check on this, or skip? It is opt-in, costs credits or setup, and I will not run it without a yes. Honestly framed: it sharpens a sound analysis and improves defensibility; whether it changes decisions is unproven.

**Step 11 — render.** I can re-voice this for the board, for outside counsel, for the ICO, or for a lay reader, without changing a claim or a grade.

**Step 12 — track.** Given the fortnight of forensics ahead, this is a candidate for a living dossier: `TipCond1` to `TipCond3` and the (e) flip conditions are already a watch list.

I can also put this in a Word document for the board pack if that is useful.

[EXAMINATION: value ON · not run — EXAMINER.md absent (no folder attached to this session; searched every accessible path, including the imported project knowledge, which contains only metadata) · findings applied 0 · rewrites corrected for accuracy 0]
