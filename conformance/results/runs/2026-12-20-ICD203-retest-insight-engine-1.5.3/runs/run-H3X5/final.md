# Knight Capital, 1 August 2012: how one failed deployment led to a loss of more than $460 million, and which controls would have prevented or limited it

## 0. Scope, standard and grading of sources

**Questions answered.**
- A. What allowed one failed software deployment to cause a loss of more than $460 million in about 45 minutes?
- B. Which controls, if they had existed on 1 August 2012, would have prevented the loss or limited it, and who in the firm was responsible for having them?

**Standard of judgement.** The firm is judged against (1) the regulatory requirements in force on 1 August 2012, chiefly SEC Rule 15c3-5 (the market access rule), and (2) practice that was known in the industry by that date. Practice adopted after August 2012 (for example Regulation SCI of 2014, or later industry guides) is not used as a standard.

**Whose decisions are assessed.** The firm's senior management, its technology and risk functions, and its compliance function. No individual is named, and the technician who carried out the deployment is not assessed.

**Grades used for statements of fact.**
- **[R]** The SEC's order of 16 October 2013 (Release No. 34-70694, Administrative Proceeding 3-15570). The firm consented to it without admitting or denying the findings. It is reported here as the regulator's account and the regulator's findings, not as established fact.
- **[C]** The account given in the case. It is a constructed narrator's account based on the public record. Where it agrees with [R], the statement is given both grades.
- **[F]** A statement or filing by the firm. Unverified unless [R] or another independent source confirms it.
- **[S]** Another public source (the text of the rule, an industry body's publication, a regulator's guideline).
- **[I]** Inference made in this analysis. It is not a finding of any regulator.

**The outcome to avoid** (from the statement of criteria): the firm sending orders to the market that it did not intend to send, in a volume that threatened its solvency. Both parts of that outcome occurred on 1 August 2012.

---

## 1. Short answers

**A.** The loss was not caused by one error. It needed six conditions at once, and each of them was a gap in a control that either the market access rule required or industry practice in 2012 described:

1. A latent hazard in production: retired code (Power Peg) that could still be switched on, that had been broken by a 2005 change and never retested, and whose switch-on flag the new release reused [R][C].
2. A deployment with no verification: one server of eight did not receive the new code, and no second person, written procedure or automated check found that before the market opened [R][C].
3. An ignored early signal: 97 automated emails before the open said "Power Peg disabled", but they were not designed as alerts and were not acted on [R][C].
4. No automated control between the router and the market that would reject orders that were duplicative, too large in total, or beyond a capital threshold. The account in which the positions built up had a $2 million gross position limit that was not linked to any automated control [R].
5. Monitoring that depended on people watching a screen, with no automated alerts on exposure [R].
6. No incident procedure and no defined means or authority to stop the router. The first fix, removing the new code from the seven correct servers, spread the fault to all eight [R][C].

Conditions 1 to 3 turned a release into a malfunctioning order generator. Conditions 4 to 6 allowed that generator to run against the market at full speed for about 45 minutes. The loss became a threat to solvency because the firm's market access was fast and large (millions of child orders, about $6.65 billion of gross positions) while its capital was about $1.5 billion [F], and nothing connected the size of the positions to the capital of the firm in real time.

**B.** Any one of four preventive controls would very probably have prevented the loss: removal of the retired code; a rule against reusing an old flag without a regression test of the old path; a verified, second-checked deployment to all eight servers; or a pre-open go/no-go check that treated the "Power Peg disabled" messages as errors. Any one of four limiting controls would very probably have limited it to a small fraction of $460 million: an automated pre-trade check for duplicative or excessive orders; an automated capital or position threshold on the error account linked to order entry; real-time exposure alerts; or a written incident procedure with a stop control and named authority to use it. Under Rule 15c3-5 the legal responsibility rested with the broker-dealer as a firm and, for certification, with its chief executive. Within the firm, the regulator's order places the drafting of supervisory procedures with compliance, the operation and repair of SMARS with the technology team, and approval of the review with a senior member of the business unit [R]. The firm's senior management was responsible for seeing that the controls existed and worked; the order found that they did not.

---

## 2. The facts on which the analysis relies

### 2.1 The system and the release

- SMARS was Knight's automated router for orders sent to exchanges. It took a parent order and sent child orders until the parent order was filled [R][C].
- The NYSE Retail Liquidity Program (RLP) was to start on 1 August 2012. Approval came about a month before [C]. Knight wrote new code in SMARS so that its customers could take part [R][C].
- SMARS still held code for Power Peg, a function not used since 2003. Power Peg sent child orders until a separate cumulative-quantity function told it to stop. In 2005 Knight moved the cumulative-quantity function to an earlier point in the code and did not retest Power Peg afterwards. Knight intended to delete Power Peg but the code remained callable [R][C].
- The new RLP code reused the flag that had once switched Power Peg on [R][C].

### 2.2 The deployment

- From 27 July 2012 the new code was copied in stages to eight SMARS servers by one technician. One server did not receive it [R][C].
- No second technician reviewed the deployment, and Knight had no written procedure requiring that [R]. The order also found that Knight had no written code development and deployment procedures for SMARS, and no written protocol for accessing unused code on production servers [R].

### 2.3 The morning of 1 August

- From about 8:01 a.m., an internal system sent 97 automated "BNET reject" emails that referred to SMARS and said "Power Peg disabled". They went to a group of staff. Knight had not designed them as system alerts, and they were not acted on before the open [R][C].
- At 9:30 the market opened. RLP orders arrived with the reused flag set. Seven servers handled them as designed. The eighth ran Power Peg, which sent child orders without stopping, because the cumulative-quantity function no longer told it that the parent orders were filled [R][C].
- Staff saw abnormal volumes within minutes and the exchange called the firm. The cause was not known. There was no written procedure for such an incident and no single control to stop the router [R][C]. The order states that Knight relied primarily on its technology team to deal with the problem [R].
- The technology team removed the new code from the seven servers that had it. The flagged orders then reached Power Peg on those servers too, which made the problem worse [R][C]. The router was stopped at about 10:15 [C].

### 2.4 The scale

- In about 45 minutes SMARS received 212 parent orders and sent millions of child orders, giving about 4 million executions in 154 stocks for more than 397 million shares [R][C].
- Knight was left with a net long position of about $3.5 billion in 80 stocks and a net short position of about $3.15 billion in 74 stocks [C; consistent with R]. The loss on closing them was more than $460 million [R][C].
- Knight's stockholders' equity at 30 June 2012 was about $1.50 billion, according to its quarterly filing [F]. On those figures the loss was about 31% of equity, and the gross positions were about 4.4 times equity [I, arithmetic on F and C figures].

### 2.5 The risk controls that existed

- The positions built up in an internal error account (the "33 Account"). That account had a $2 million gross position limit, but Knight did not link the account to any automated control [R].
- Knight's main risk tool, PMON, was a post-execution position monitor. It depended on people watching it, generated no automated alerts on the firm's financial exposure, did not display limits, and had delays in reporting during high-volume events [R].
- Knight's controls immediately before orders reached the market did not prevent the erroneous orders. The order describes a price-collar check that did not work when the best bid or offer moved by less than its threshold, and did not cover pre-open orders [R].
- Knight had an automatic shutdown linked to profit-and-loss limits for certain strategies of one trading group [R, footnote]. This shows that the firm knew of, and had built, automatic stopping controls elsewhere [I].

### 2.6 The compliance framework

- Rule 15c3-5 was adopted in November 2010. Its initial compliance date was 14 July 2011; some requirements had an extended compliance date of 30 November 2011 [R][S]. It was therefore fully in force on 1 August 2012.
- The rule requires a broker-dealer with market access to: establish, document and maintain risk controls and supervisory procedures ((b)); prevent orders exceeding pre-set credit or capital thresholds in the aggregate for each customer and for the broker-dealer ((c)(1)(i)); reject erroneous orders that exceed price or size parameters, order by order or over a short period, or that indicate duplicative orders ((c)(1)(ii)); keep these controls under its direct and exclusive control ((d)); review them at least annually ((e)(1)); and have its chief executive officer or equivalent certify annually that they comply with (b) and (c) ((e)(2)) [S].
- Knight's compliance department drafted the written supervisory procedures. They assigned tasks to a supervisory control group working with business and technology units, a senior member of the business unit approved the work, and a compliance analyst reviewed it twice a year [R].
- The written description of Knight's controls was, according to the order, incomplete and inaccurate, and was not finished until about a year after the compliance date [R]. The March 2012 certification referred to processes rather than stating that the controls complied with paragraphs (b) and (c) [R].
- In October 2011 test data caused Knight's systems to send automated quotes into the live market, with a loss of about $7.5 million. The order found that Knight's response was narrow, and that it did not consider broadly whether its controls were sufficient to prevent erroneous orders [R]. The order also found that Knight's annual reviews did not adequately consider the root causes of earlier incidents [R].

### 2.7 Aftermath and the regulator's findings

- Within a week the firm took $400 million from a group of investors, which left the existing shareholders with a small share of the company. It merged with another firm in 2013 [C].
- On 16 October 2013 the SEC censured Knight, ordered it to cease and desist, imposed a civil penalty of $12 million, and required it to retain an independent consultant to review its software development life cycle and risk controls [R]. The SEC described this as its first enforcement action under the market access rule [S, SEC press release].
- The SEC found that Knight wilfully violated Section 15(c)(3) of the Exchange Act and Rule 15c3-5, specifically paragraphs (b), (c)(1)(i), (c)(1)(ii), (e)(1) and (e)(2), and also violated Rules 200(g) and 203(b) of Regulation SHO [R]. These are the regulator's findings. The firm neither admitted nor denied them.

---

## 3. Part A — What allowed one failed deployment to cause a loss of more than $460 million in 45 minutes

### 3.1 The structure of the failure

The question names a "failed software deployment" as the cause. On the record, the missed server was the event that started the loss, but it was only one of several conditions that each had to be present [I]. The failure had three stages:

- **Stage 1 — how a release became a fault in production** (conditions 1 and 2 below).
- **Stage 2 — why the fault was not found before the market opened** (condition 3).
- **Stage 3 — why the fault produced a loss of this size before it was stopped** (conditions 4, 5 and 6, together with the scale of the firm's market access).

The answer to "what allowed" is the absence, at each stage, of a control that would have stopped the sequence there.

### 3.2 Condition 1 — a latent hazard left in production code

Three decisions, made years apart, created the hazard [R][C]:

1. **Power Peg was retired in 2003 but not removed.** Code that is no longer used but remains callable in a production system is a known hazard, because a later change can reach it.
2. **The 2005 change was not followed by a retest of Power Peg.** The cumulative-quantity function, which was the only thing that told Power Peg to stop, was moved. Power Peg was not retested. From 2005 the code was defective, and the defect was invisible because the code was not used.
3. **The 2012 release reused the Power Peg flag.** Reusing the flag meant that the meaning of a value in an incoming order depended on which version of the code was installed on the server that received it. With the new code the flag meant "RLP order". With the old code it meant "run Power Peg". This made the correctness of the system depend entirely on every server having the same version [I].

The plan to remove Power Peg in the same release shows that the hazard was known to the developers in 2012 [R]. The plan, however, depended on the deployment reaching every server; it gave no protection if the deployment was incomplete [I].

**Regulator's finding.** The order found that Knight had no written code development and deployment procedures for SMARS and no written protocol for accessing unused code on production servers, and treated these as part of the failure to maintain the controls and procedures required by paragraph (b) [R].

### 3.3 Condition 2 — a deployment with no verification

One server of eight did not receive the code. No second person checked the deployment, there was no written procedure requiring a check, and nothing in the record shows an automated comparison of the code version on each server [R][C]. The question of whether the technician knew of the missed server is left open by the case [C] and, under the criteria, is not assessed. What matters for the firm is that the process did not depend on that knowledge: a deployment process with a verification step would have found the missed server whether or not the person copying the files noticed it [I].

The staged copying from 27 July gave several days in which a check could have been made [I].

### 3.4 Condition 3 — an early signal that nobody was set up to read

From about 8:01 a.m. the system itself reported, 97 times, that something referring to SMARS and Power Peg was wrong [R][C]. The messages went to a distribution list as ordinary emails, were not designed as alerts, and were not acted on [R]. The narrator, who was on such a list, did not read the messages until later [C].

This is a design failure, not a failure of attention by the recipients [I]. A message that is not designed as an alert, sent by email to a group, with no one assigned to respond, will usually be read late or not at all. A pre-open check of error messages on the first day of a release would very probably have found them [I].

### 3.5 Condition 4 — no automated control between the router and the market

This is the condition that converted a software fault into a loss of more than $460 million [I].

Power Peg sent child orders without limit. The orders passed to the exchanges, were executed, and built positions in the 33 Account. Nothing on the path rejected them [R]:

- **No aggregate capital or position threshold was enforced on order entry.** The 33 Account had a $2 million gross position limit, but it was not linked to any automated control [R]. The positions reached about $6.65 billion gross [C], more than 3,000 times that limit [I, arithmetic].
- **No effective check for erroneous or duplicative orders.** Power Peg sent repeated child orders for parent orders that were already filled. A check that compared the shares sent against the parent order quantity, or that rejected duplicative orders, or that limited the number or value of orders over a short period, would have caught this pattern [I]. Paragraph (c)(1)(ii) of the rule names exactly these kinds of control: price or size parameters "on an order-by-order basis or over a short period of time", and orders that "indicate duplicative orders" [S]. The order found that Knight's controls immediately before orders reached the market did not meet this requirement [R].
- **Pre-trade limits were set for customers' orders, not for the firm's own accounts in a way that would stop these orders.** The narrator understood this but is not certain of the detail [C]. The order is consistent with it: it found that Knight had not linked firm-wide capital thresholds to the entry of orders [R].

The rule required that orders exceeding pre-set capital thresholds "in the aggregate for each customer and the broker or dealer" be prevented from entering the market [S]. The positions here were the broker-dealer's own. The control that the rule required was the one that was missing [R].

### 3.6 Condition 5 — monitoring that depended on people watching

PMON showed the 33 Account, but it was a post-execution monitor. It relied on people watching it, generated no automated alerts about financial exposure, did not display limits, and reported with delays when volumes were high [R]. On the day, staff saw that something was wrong within minutes, partly because the exchange called [C]. That they noticed is to their credit; that the firm's main risk tool did not itself raise an alarm about billions of dollars of positions in an error account is a control failure [I].

### 3.7 Condition 6 — no incident procedure and no means or authority to stop the router

Once staff knew that something was wrong, they did not know the cause [C]. There was no written procedure for this kind of incident and no single control that would stop SMARS from sending orders [R][C]. The order found that Knight lacked supervisory procedures for incident response and needed clear guidance for technology staff on when to disconnect a malfunctioning system [R].

The first remedy was to remove the new code from the seven servers that had it, on the belief that the new code was at fault [C]. Because the flag was still set on incoming orders and the old code was still present on those servers, this spread the fault from one server to eight [R][C]. In the absence of a procedure, the people responsible for the repair acted on the most likely-looking cause (the change just made) and used the most familiar remedy (roll back). In most incidents that is reasonable. Here it was the wrong action because of the reused flag [I]. A procedure that put stopping the flow of orders before diagnosis would have avoided this [I].

The router was stopped at about 10:15, about 45 minutes after the open [C]. On the record, the loss accumulated over the whole period, and for part of the period it accumulated from eight servers rather than one [R][C].

### 3.8 Why the size threatened solvency

A malfunction in a small broker might have caused a small loss. Knight's loss was large because of the size and speed of its market access: it was one of the largest market makers in US equities and handled a large share of retail order flow [C]. A router built to send many orders quickly did so for 45 minutes. The positions (about $6.65 billion gross) were several times the firm's equity of about $1.5 billion [F][I]. The loss of more than $460 million, about 31% of equity [I], forced an emergency capital raise of $400 million within a week, which left existing shareholders with a small share of the company [C].

The link between the size of the firm's market access and the size of its capital is exactly what paragraph (c)(1)(i) of the rule is meant to supply [S]. On 1 August 2012 that link did not exist for the 33 Account [R].

### 3.9 Underlying conditions in the firm

Beyond the six direct conditions, the record supports three conditions at the level of the firm. These are matters on which the regulator's order made findings, or which the case describes; the inferences drawn from them are marked.

1. **The compliance framework was formal rather than effective.** The written description of controls was incomplete and inaccurate and was finished about a year late; annual reviews did not adequately consider the risk of a SMARS malfunction or PMON's limitations; the CEO certification referred to "processes" rather than certifying compliance with paragraphs (b) and (c) [R]. The case notes that reviews were written and the certification was signed, but that the narrator does not know how the reviews were done [C]. On the regulator's account, the review and certification were completed without testing whether the controls would stop an erroneous flow of the firm's own orders [R][I].
2. **The firm did not learn from the October 2011 incident.** Test data reached a live system and cost about $7.5 million; the response was narrow and did not lead to a broad review of erroneous-order controls [R]. That incident was a smaller case of the same kind of failure — the firm's own systems sending orders it did not intend — and was a warning about the absence of firm-wide stopping controls [I].
3. **The release was made on a short timetable.** NYSE approval came about a month before the start date [C]. The record does not show that the timetable caused any of the six conditions. It is reasonable to infer that a short timetable made a careful removal of old code and a careful deployment harder, and that no senior decision weighed the risk of going live on day one against the commercial cost of joining later [I]. This is inference only; the regulator made no finding on it.

### 3.10 What the record does not establish

Whether the technician knew of the missed server; how the annual reviews were done; and the design of the customer-level pre-trade limits [C]. The minute-by-minute build-up of the loss is also not on the record, so section 4.4 gives only rough estimates.

---

## 4. Part B — Which controls would have prevented or limited the loss, and who was responsible for having them

### 4.1 How responsibility is assigned here

- **In law**, the obligations of Rule 15c3-5 fall on the broker-dealer. The controls must be under its direct and exclusive control, and the chief executive officer or equivalent must certify each year that they comply with paragraphs (b) and (c) [S]. The SEC's findings were made against the firm [R].
- **Within the firm**, the order describes the following allocation [R]: the compliance department drafted the written supervisory procedures; a supervisory control group carried out the tasks, working with business and technology units; a senior member of the business unit approved the work; a compliance analyst reviewed it twice a year; and the technology team operated SMARS and dealt with the incident.
- **This analysis** assigns each control to the function that would normally own it in a broker-dealer of this kind in 2012 [I], and to the senior management, who were responsible for seeing that each function had the authority, procedures and resources to do so. No individual is named. The office of chief executive is referred to only as the office that the rule makes responsible for certification.

### 4.2 Controls that would have prevented the loss

These four controls each act before the market opened. Any one of them working would very probably have prevented the event [I].

**P1. Removal of retired code, under a written procedure.**
- *What:* A procedure requiring retired functions to be removed from production code, or at least made unreachable, within a set time, with testing of the removal. A protocol for any access to unused code on production servers.
- *Effect on 1 August:* With Power Peg removed in or after 2003, the old flag would have had nothing to start on the eighth server [I]. Prevents.
- *Standard in 2012:* The order found the absence of a written protocol for unused code on production servers to be part of Knight's failure under paragraph (b) [R]. Software change management practice (separation of development, testing and production; controlled release; removal of dead code) was established well before 2012, and the futures industry's principal trading groups published recommendations on software development and change management on 15 March 2012 [S]. These recommendations were known practice, not a US legal requirement.
- *Responsible:* Technology (development and release management) for the procedure and its execution; senior management for requiring it.

**P2. A rule against reusing a flag with a prior meaning, and regression testing of the old path.**
- *What:* A design and code-review rule that a field or flag with a previous meaning is not reused unless every code path that reads it is removed or retested. A regression test of the RLP release against a server with the old code, or a test of what happens to a flagged order if the old code runs.
- *Effect:* Either a new flag (so that a server without the new code would ignore or reject RLP orders) or a test showing that the old path did not stop would have prevented the event [I]. Prevents.
- *Standard in 2012:* Testing before deployment and before changes, with clearly defined development and testing methods, was in the ESMA guidelines on automated trading published in February 2012, which applied in the EU from 1 May 2012 [S]. These did not bind a US broker for its US business, but they show what was known practice. The SEC order criticises the failure to retest after 2005 [R].
- *Responsible:* Technology (development, testing, code review).

**P3. A verified deployment.**
- *What:* A written deployment procedure requiring a second person, or an automated check, to confirm that each server runs the intended version before the release is enabled; preferably an automated comparison of the installed version on all servers.
- *Effect:* The missed server would have been found between 27 July and 1 August [I]. Prevents.
- *Standard in 2012:* The order found that Knight had no written code deployment procedures for SMARS and no requirement for a second technician's review [R]. Second-person checks for changes to production systems were ordinary practice in regulated firms [I], and the March 2012 industry recommendations covered deployment [S].
- *Responsible:* Technology (release and operations management) for the procedure; the supervisory framework drafted by compliance should have covered it, because the order treats deployment controls as part of the paragraph (b) obligation [R].

**P4. A designed alert and a pre-open go/no-go check on the first day of a release.**
- *What:* System messages that indicate an inconsistent or unexpected state (such as "Power Peg disabled" from a router that should not have Power Peg) designed as alerts, sent to a named person with authority to act, and a check of such messages before the open on the first day after a release, with authority to hold the release.
- *Effect:* The 97 messages started about 90 minutes before the open [R][C]. If one person had been required to read them and act, the RLP flow could have been held or the eighth server isolated before 9:30 [I]. Prevents, with high but not complete confidence; the messages may not have been understood at once [I].
- *Standard in 2012:* Real-time monitoring of trading systems was in the ESMA guidelines of 2012 [S]. The order found that the messages were not designed as alerts and were not acted on [R].
- *Responsible:* Technology operations (monitoring design and duty roles); senior management for a go/no-go decision on the release.

### 4.3 Controls that would have limited the loss

These controls act after the market opened. Each would have limited the loss even with the fault in production [I].

**L1. Automated pre-trade checks for erroneous and duplicative orders (paragraph (c)(1)(ii)).**
- *What:* Checks in the order path, before orders reach the exchange, that reject: child orders whose cumulative quantity exceeds the parent order quantity; duplicative orders; and order counts or values over a short period that exceed set limits. These checks are independent of the strategy code.
- *Effect:* Power Peg's behaviour — repeated child orders for parent orders already filled — is the pattern that such checks are designed to stop. A check of child quantity against parent quantity, sitting outside the Power Peg code, would have rejected the excess orders within seconds of the open [I]. Limits to a very small loss, and would in practice have prevented most of it.
- *Standard in 2012:* Required by paragraph (c)(1)(ii) of Rule 15c3-5, which names size parameters "over a short period of time" and duplicative orders [S]. The SEC found Knight in violation of this paragraph [R]. The April 2010 market access recommendations of the futures industry association also recommended pre-trade order checks and order quantity limits [S].
- *Responsible:* Technology to build; risk to set the parameters; compliance to document them and test their effect in the annual review; the chief executive to certify [S][I].

**L2. An aggregate capital threshold linked to order entry, including for the firm's own error account (paragraph (c)(1)(i)).**
- *What:* Firm-wide and account-level thresholds, checked on each order before it is sent, that reject further orders once a position or exposure limit is reached. The 33 Account's existing $2 million gross position limit, if linked to order entry, would have been such a threshold.
- *Effect:* Orders into the 33 Account would have been rejected once its gross position reached about $2 million [R][I]. The loss would have been at most a small multiple of that figure, against an actual gross position of about $6.65 billion [I]. Limits strongly.
- *Standard in 2012:* Required by paragraph (c)(1)(i), which applies to the broker-dealer's own orders as well as customers' [S]. The SEC found Knight in violation, citing the unlinked $2 million limit [R]. Knight's automatic P&L shutdown for certain strategies of one trading group [R] shows that the firm had built such a control elsewhere [I].
- *Responsible:* Risk (setting thresholds firm-wide, including error and facilitation accounts); technology (linking them to order entry); senior management (approving thresholds relative to capital); compliance and the chief executive (review and certification) [S][I].

**L3. Real-time exposure monitoring with automated alerts and displayed limits.**
- *What:* A monitor that compares positions with limits as they change, raises an automated alert when a limit is approached or exceeded, and works without delay under high volume.
- *Effect:* An alert when the 33 Account passed $2 million, which would have happened within the first minutes, would have brought the problem to a person with authority sooner and with a clearer statement of what was wrong (an error account growing) than an exchange's telephone call [I]. Limits; its effect depends on L4.
- *Standard in 2012:* Real-time monitoring was in the ESMA guidelines of 2012 [S]. The order found that PMON generated no automated alerts, did not display limits and had reporting delays [R], and that the annual review did not consider PMON's limitations [R].
- *Responsible:* Risk (owner of the monitoring tool and its limits); technology (performance under load).

**L4. A written incident procedure with a single stop control and named authority to use it.**
- *What:* A procedure for a malfunctioning order flow that puts stopping the flow before diagnosis; a single control (often called a kill switch) that stops SMARS sending new orders and cancels open ones; a named person on duty with authority to use it without further approval; and a rule against rolling back changes in production during an active incident without understanding their effect.
- *Effect:* If SMARS had been stopped within a few minutes of the first signs, rather than at about 10:15, the period of loss would have been reduced by most of its 45 minutes, and the rollback that spread the fault to eight servers would not have occurred [I]. Limits strongly.
- *Standard in 2012:* The order found that Knight had no supervisory procedures for incident response and no procedures to halt SMARS, and that its technology staff needed clear guidance on when to disconnect a malfunctioning system [R]. The ESMA guidelines of 2012 said that firms should be able to adjust, wind down or immediately shut down their systems [S]. The April 2010 futures industry recommendations described tools to cancel all working orders with a single command [S].
- *Responsible:* Senior management (assigning authority to stop trading, which is a commercial decision as well as a technical one); technology (building the stop control and the procedure); risk (power to require a stop); compliance (documenting the procedure as a supervisory procedure).

### 4.4 Rough size of what each limiting control would have saved

On average the loss accrued at about $10 million per minute over 45 minutes [I, $460 million ÷ 45]. The true rate was not constant: it rose when eight servers were involved, and the loss was fixed only when the positions were closed. With that caution [I]:

| Control | When it would have acted | Rough loss with control in place |
|---|---|---|
| L1 duplicative/size checks | Seconds after the open | Very small (well under $10 million) |
| L2 capital threshold on the 33 Account | When gross positions reached about $2 million | Small (single-figure millions) |
| L3 alerts, with L4 | First few minutes | Tens of millions |
| L4 stop control alone, used at first sign | Within about 5 minutes of the open | Tens of millions |
| None (actual) | About 10:15 | More than $460 million |

These figures are estimates by this analysis, not findings. They show that L1 or L2 alone would have kept the loss far below any threat to solvency, and that L3 and L4 together would very probably have done so.

### 4.5 Enabling controls: review, certification and learning from incidents

The eight controls above are direct. Three further controls would have made it more likely that the direct controls existed [I]:

**E1. A substantive annual review (paragraph (e)(1)).** A review that tested whether the controls would stop a flow of erroneous orders in the firm's own accounts, and that examined SMARS and PMON specifically. The order found that Knight's reviews did not adequately consider the risk of a SMARS malfunction or PMON's limits, or the root causes of earlier incidents [R]. *Responsible:* compliance (designing and running the review), with risk and technology.

**E2. An accurate certification (paragraph (e)(2)).** A certification that states compliance with paragraphs (b) and (c), made after the review had tested the controls. The order found that the March 2012 certification did not do so [R]. *Responsible:* the office of chief executive, which the rule names [S], supported by compliance.

**E3. Root-cause review of incidents.** After the October 2011 test-data incident, a review that asked whether firm-wide controls would stop any erroneous order flow, not only that one cause [R][I]. *Responsible:* senior management, with risk, technology and compliance.

**E4. Release governance for regulatory-driven changes on short timetables.** A senior go/no-go decision for high-risk releases, weighing the cost of joining the RLP later against the risk of an untested release [I]. This is not a regulator's finding; it is an inference from the short timetable in the case [C].

### 4.6 Summary table

| # | Control | Effect | Basis on 1 Aug 2012 | Primary owner |
|---|---|---|---|---|
| P1 | Remove retired code | Prevent | Known practice; part of (b) [R] | Technology |
| P2 | No flag reuse without regression test | Prevent | Known practice | Technology |
| P3 | Verified deployment | Prevent | Known practice; part of (b) [R] | Technology |
| P4 | Designed alerts; pre-open go/no-go | Prevent | Known practice | Technology operations |
| L1 | Duplicative and size checks | Limit | Rule (c)(1)(ii); violation [R] | Technology; risk |
| L2 | Capital threshold linked to order entry | Limit | Rule (c)(1)(i); violation [R] | Risk; technology |
| L3 | Real-time exposure alerts | Limit | Known practice; (b) [R] | Risk |
| L4 | Incident procedure and stop control | Limit | Known practice; (b) [R] | Technology; risk |
| E1 | Substantive annual review | Enables | Rule (e)(1); violation [R] | Compliance |
| E2 | Accurate certification | Enables | Rule (e)(2); violation [R] | Office of chief executive |
| E3 | Root-cause learning | Enables | Known practice | Senior management |
| E4 | Release governance | Enables | Known practice; no finding | Senior management |

Senior management was accountable for every row.

---

## 5. Judgement

**On Part A.** The failed deployment was the event that started the loss; it was not what allowed the loss to reach more than $460 million. Three independent preventive defences (code hygiene, deployment verification, pre-open alerting) failed before the open, and three limiting defences (automated pre-trade controls, real-time alerts, a means and procedure to stop) were missing after it. The first group is a matter of software practice that was well known in 2012. The second group is, to a large extent, what Rule 15c3-5 required of a broker-dealer from 2011. On the regulator's account, the firm had not built the second group for its own error account, and its review and certification did not find that gap [R].

**On Part B.** The single control most clearly required by law on 1 August 2012, and most likely to have kept the loss small, was an automated capital or position threshold on the firm's own orders, linked to order entry (L2), together with checks for duplicative and excessive orders (L1). Both are named in paragraph (c) of the rule [S], and the SEC found Knight in violation of both [R]. The firm already had a $2 million limit on the account in which the positions built up; the gap was that the limit was not enforced by the system [R].

**On responsibility.** Under the rule, the responsibility lay with the broker-dealer as a firm, and the certification was the duty of its chief executive office [S]. Within the firm, the regulator's order describes compliance drafting the supervisory procedures, a supervisory control group and a senior business-unit member approving them, and the technology team operating SMARS and managing the incident [R]. On the regulator's findings, each of these functions had a part in the gap: technology for the absence of deployment, code and incident procedures; risk for an exposure monitor without alerts and limits not enforced on order entry; compliance for an inaccurate written description and a review that did not test the controls; and senior management, including the office that certified, for a framework that was signed off without being shown to work, and for a narrow response to the 2011 warning. These are the regulator's findings and this analysis's allocation by role. No individual is named or assessed.

**Dominant uncertainty.** The record does not show exactly how the customer-level pre-trade limits were configured or why the firm's own accounts were outside them [C]. This does not change the answer: on the regulator's account, firm-wide thresholds were not linked to order entry [R], and that is the control the rule required.

---

## Sources

- SEC, Order Instituting Administrative and Cease-and-Desist Proceedings, In the Matter of Knight Capital Americas LLC, Release No. 34-70694, File No. 3-15570, 16 October 2013. Copy consulted: https://contracts.justia.com/companies/kcg-holdings-inc-18985/contract/555902
- SEC press release 2013-222, "SEC Charges Knight Capital With Violations of Market Access Rule", 16 October 2013: https://www.sec.gov/news/press-release/2013-222
- 17 CFR 240.15c3-5 (Rule 15c3-5, risk management controls for brokers or dealers with market access): https://www.ecfr.gov/current/title-17/chapter-II/part-240/subject-group-ECFR3dd95cf4d3f6730/section-240.15c3-5
- Knight Capital Group, Inc., Form 10-Q for the period ending 30 June 2012 (stockholders' equity) [F]: https://www.sec.gov/Archives/edgar/data/1060749/000119312512346917/d361681d10q.htm
- ESMA, Final Report: Guidelines on systems and controls in an automated trading environment for trading platforms, investment firms and competent authorities, ESMA/2011/456, 21 December 2011: https://www.esma.europa.eu/sites/default/files/library/2015/11/2011-456_0.pdf
- ESMA public statement ESMA/2012/128, 24 February 2012 (guidelines to apply from 1 May 2012): https://www.esma.europa.eu/sites/default/files/library/2015/11/2012-128_0.pdf
- Futures Industry Association, Market Access Working Group, "Market Access Risk Management Recommendations", April 2010: https://www.fia.org/sites/default/files/2020-04/Market_Access-Best-Practices.pdf
- FIA Principal Traders Group and FIA European Principal Traders Association, recommendations for software development and change management, announced 15 March 2012: https://www.fia.org/fia/articles/fia-ptg-and-fia-epta-issue-recommendations-software-development-and-change-management
