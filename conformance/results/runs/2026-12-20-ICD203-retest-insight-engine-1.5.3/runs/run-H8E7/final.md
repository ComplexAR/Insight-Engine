# The Equifax data breach of 2017: conditions, decisions and what to verify first

## Summary

**A. What made the breach possible.** No single failure caused the breach. Four sets of conditions were present together, and the attack needed all four:

1. **Entry.** An internet-facing dispute website on a 1970s system (ACIS) ran a version of Apache Struts with a critical flaw that was published, actively exploited and already fixed. The patch process depended on email to a distribution list, on system owners acting without any check, and on a scan that could not find what was not in an inventory. The company had no complete inventory of its systems and their software.
2. **Spread.** From that one website the attackers reached 48 databases that the website did not need. Usernames and passwords were stored without encryption on a file share that the website's servers could reach. Nothing in the network design stopped them.
3. **Not being seen.** The one device that inspected encrypted traffic leaving that environment had not worked for 19 months, because its certificate had expired and no-one was responsible for renewing it. More than 300 other certificates had also expired. About 9,000 database queries over 76 days raised no alert. Web server logs were kept for only 14 days.
4. **Scale.** Names, Social Security numbers and dates of birth for about half the adult population of the United States were held, without encryption, in databases that this network could reach.

Under these technical conditions lay organisational ones. Security and technology were run as separate organisations, each reporting to a different executive. Nobody owned the whole outcome. A 2015 internal audit had described most of these weaknesses, and its findings were not followed up. Systems built up over decades and through acquisitions were kept in service faster than they were inventoried, separated or retired.

**B. Decisions before March 2017.** Nine decisions or decision areas are assessed below. In every one, practice published before 2017 called for a different choice. In every one, the company's own records show that its managers knew of the weakness, or could have found it with checks they already had. The decisions that could most clearly have been taken differently, at modest cost, were these: the follow-up to the 2015 audit, including funding for the asset inventory; ownership and verification of patching; certificate ownership; storage of credentials without encryption; and separation of the dispute website from unrelated databases. Replacing ACIS altogether was a larger and longer decision. The reporting split and the acquisition strategy were legitimate executive and Board choices. They become open to criticism because the risks they created were not then managed. What the Board was told about the 2015 audit is not established by the sources checked here, and that is the main gap in the evidence.

**C. What to verify first.** First, build an independent inventory of every internet-facing system and the software components it runs, and compare it with the owners' records. Every other check depends on that inventory, and its absence is what defeated the March 2017 scan. Second, for each internet-facing system, test by evidence (not by asking the owner) four things: is it patched; can it reach stored credentials; which databases holding personal data can it reach; and would its traffic and database queries be seen? Third, check every monitoring device, certificate and log retention setting across the company. These checks should be done by testing, because the 2015 audit had already shown that the company's "honor system" of owners reporting on their own work could not be relied on.

---

## 1. Sources, standard and limits

**Sources used.** The account given in the case. The House Committee on Oversight and Government Reform majority staff report (December 2018). The Senate Permanent Subcommittee on Investigations staff report (published in March 2019). The Government Accountability Office report GAO-18-559 (August 2018). The Federal Trade Commission's announcement of the July 2019 settlement, together with the FTC's allegations. The Department of Justice announcement of the February 2020 indictment. The Cisco Talos note of 8 March 2017 on exploitation of the Struts flaw. Published security standards dated before March 2017.

**How each is treated.**
- The two congressional staff reports are official accounts by political bodies. Their findings are reported as theirs.
- GAO is an independent audit agency of the legislature. Its report relies largely on information from the company and from the company's investigators.
- The FTC's statements are allegations. They were settled, and that settlement is not a finding by a court.
- The indictment is an allegation. The defendants have not been tried.
- The company's statements, and the former chief executive's testimony that the breach came from "a human error and a failure of technology", are unverified unless another source confirms them. On this point, the congressional reports and the GAO report do not support the explanation that one person's error caused the breach. They describe failures in several systems and processes.

**The standard applied.** The company is judged against security practice published before March 2017, and on what its managers knew or could have found out at the time. The main published standards used are:

| Standard (date) | Relevant provisions |
|---|---|
| NIST SP 800-40 Rev. 3, *Guide to Enterprise Patch Management Technologies* (2013) | Patch management as an enterprise process with inventory, prioritisation and verification |
| NIST SP 800-53 Rev. 4 (2013) | CM-8 component inventory; SI-2 flaw remediation; SC-7 boundary protection; AC-6 least privilege; IA-5(1) store passwords only in protected form; SI-4 monitoring; AU-11 audit record retention |
| NIST Cybersecurity Framework 1.0 (2014) | ID.AM-1/ID.AM-2 inventories of devices and software; PR.AC-5 network segregation; DE.CM continuous monitoring and vulnerability scanning |
| CIS Critical Security Controls v6 (2015), and SANS Top 20 before them | Controls 1 and 2 (hardware and software inventory) are listed first because the others depend on them; Control 4 continuous vulnerability assessment and remediation; Control 6 log monitoring and analysis; Control 14 controlled access based on need to know |
| OWASP Top 10 (2013) | A9 "Using Components with Known Vulnerabilities" |
| PCI DSS 3.2 (2016) | Prompt critical patching; passwords made unreadable in storage; segmentation and testing of segmentation |
| Gramm-Leach-Bliley Act Safeguards Rule (in force from 2003) | A written security programme with a designated coordinator, risk assessment, and regular testing and monitoring of safeguards. It applied to the company as a financial institution under that Act, which is the basis of the FTC's allegations |
| NACD *Director's Handbook on Cyber-Risk Oversight* (2014) | Boards to treat cyber risk as an enterprise risk and to require management to report on it |

These were mainstream references in 2017, not advanced or optional practice. None of them is a niche standard.

**Limits.**
- The sources do not fully agree on details. The Senate report says the dispute portal's certificate expired in November 2016. The House report says the certificate on the inspection device expired on 31 January 2016. These may be different certificates. This analysis follows the case and the House report for the inspection device.
- The count of people affected is given as about 145.5 million by GAO and the Department of Justice, and about 148 million by the company in its later figures.
- The House report gives "over 300" expired certificates in its summary and 324 in its detail. This analysis uses 324.
- The sources checked do not say what the Board, or a Board committee, was told about the 2015 audit. They also do not say what priority and budget the modernisation of ACIS had.
- The case's narrator does not know why the 15 March scan missed ACIS. The congressional reports give reasons, and these are reported below as those reports' findings.

---

## 2. Part A — What made it possible

The question has three elements: entering one website; taking data on about 148 million people; and doing so over 76 days without being detected. Each element needed its own conditions. The attack depended on all of them being present at once.

### 2.1 Entry: a known, fixed flaw stayed open for over two months

**The flaw and its public status.** Apache published the Struts flaw (CVE-2017-5638) together with a fix in early March 2017. Cisco Talos reported on 8 March 2017 that the flaw was already being exploited at scale with a public proof-of-concept exploit. This was therefore not an obscure risk. It was an easily exploited, publicly known flaw in internet-facing software, and attacks on it were visible from the first day. The company's own policy rated it critical, with a 48-hour deadline. Attackers entered on 13 May, about nine weeks after the fix was released.

**Why the patch was not applied.** As found by the congressional reports, the patch process failed at each stage.

- **Notification depended on a distribution list.** The alert went to more than 400 people (about 430 people and lists, according to the House report). The developer responsible for the Struts-based application was not on the list. A manager who received the alert did not forward it (Senate report). A process that relies on the right person being on an email list, and on each recipient knowing which of their systems use a given component, has no defence against a missing name.
- **Ownership was assigned in policy but not in fact.** The House report found that the 2016 patch policy named roles (system owner, application owner) but that no-one had been officially named to fill them. A senior manager questioned afterwards could only guess who held them for ACIS.
- **Verification depended on scanning, and scanning depended on an inventory that did not exist.** The Senate report describes patching as an "honor system": owners applied patches, and if a later scan found nothing, no further action was taken. The 15 March scan covered 958 external-facing addresses and found nothing (House report). The Senate report attributes the failure to scanners not searching at the right levels of the network and to the lack of an asset inventory. The House report records that Struts had been noticed on ACIS in January 2017 during other work but had not been recorded. So the knowledge that ACIS used Struts existed inside the company two months earlier, and was lost.
- **Comparison with peers.** The Senate report found that the two other national credit bureaus kept accurate, up-to-date asset inventories, scanned more often and verified patches. One began patching within days. The other hired a security firm in March 2017, found a vulnerable server and took it offline. These are that subcommittee's findings. If correct, they show that finding and fixing this flaw in time was achievable for comparable companies in the same weeks.

**The system it entered.** ACIS dated from the 1970s. Few people understood it (the case account and the House report agree on this), and it ran on legacy hardware. The House report's seventh recommendation describes legacy IT as hard to scan, patch and modify. An internet-facing legacy system holding consumers' documents, with a modern web framework placed on top of it, combined high exposure with low visibility.

**A counterfactual caution.** The House report states that applying the patch within the 48-hour deadline could have prevented the breach. That is probably true of this particular entry route. It does not follow that patching this one flaw would have prevented a breach. The 2015 audit had found more than 8,500 overdue medium, high or critical vulnerabilities, including more than 1,000 on about 1,150 externally facing hosts (Senate report). The Department of Justice alleges that the attackers were a state military unit. Attackers with those resources, facing a company with that backlog, would plausibly have found another way in. For this reason, the conditions that allowed the attackers to spread and to stay unseen are as important as the entry.

### 2.2 Spread: from one website to 48 databases

- **Stored credentials without encryption.** After entering, the attackers installed web shells (tools that let them run commands) and found usernames and passwords in a configuration file on a mounted file share (House report). The FTC alleges that administrative credentials were stored in plain text. NIST SP 800-53 (IA-5(1)) and PCI DSS both required passwords to be stored only in protected form.
- **No network separation.** The House report found that ACIS needed three databases, but that its environment was not separated from 48 unrelated databases. Network separation and least privilege (NIST CSF PR.AC-5; CIS Control 14; NIST SP 800-53 SC-7 and AC-6) exist to stop exactly this kind of movement from a compromised public-facing system into internal data stores. GAO lists "segmenting of access to databases" as one of four main factors identified by the company's own investigation.
- **No file integrity monitoring on ACIS** (House report). This was another missed chance to notice that the web shells had been installed.

### 2.3 Staying unseen for 76 days

- **The inspection device was blind.** The device that inspected encrypted traffic leaving the ACIS environment needed a valid certificate. That certificate expired on 31 January 2016, and the device inspected nothing for 19 months. When a new certificate was installed on 29 July 2017, the suspicious traffic showed at once. The House report states that a valid certificate would have exposed the traffic from 13 May 2017, the first day of the intrusion.
- **The expired certificate was not an isolated case.** The House report found 324 expired certificates, 79 of them on devices monitoring business-critical domains. An employee told the investigators that the company needed to define who owned certificate "care and feeding". No owner had been defined. A failure that has no owner is not noticed, because no-one's work includes checking for it.
- **Database activity was not monitored for unusual volume.** About 9,000 queries and 265 retrievals of personal data over more than two months (House report) raised no alert. The data was taken in small amounts. That is a known exfiltration technique and is a reason to monitor query patterns, not only the volume of traffic.
- **Short log retention.** Web server logs were kept for 14 days, or 30 days online. The House report cites recommendations of three to twelve months. Short retention does not cause an intrusion to go undetected. It does limit how far back investigators can trace one, and how much a later review can find.
- **The attackers hid their activity.** The indictment alleges that the attackers routed traffic through about 34 servers in nearly 20 countries, used encrypted channels inside the network, and deleted files and wiped logs daily. This explains why monitoring that was only partly working was not enough. It does not explain why the one device built for this purpose was switched off in effect for 19 months.

### 2.4 Scale: why one breach affected about 148 million people

The company's business is to hold identifying data on most adults in the United States. The people in its files did not choose to be there. The investigations found that the reachable databases held names, Social Security numbers and dates of birth without encryption at rest (House report; FTC allegations). The company's investigators recommended afterwards that the scope of sensitive data kept in back-end databases be reduced, and the company said that it had done so (House report). That this could be done after the breach suggests that more data was held in reachable places than the business needed. GAO names "data governance" as one of the four main factors.

### 2.5 The organisational conditions beneath the technical ones

The technical conditions above had common causes in how the company was organised.

1. **No complete inventory.** As at July 2017 there was no comprehensive, current inventory, and the IT and security organisations kept separate lists (House report). Without an inventory, alerts go to email lists instead of named owners, scans miss systems, certificates are not tracked, and no-one can tell which systems can reach which databases. CIS Controls 1 and 2 are listed first for this reason.
2. **Security separated from the people who did the fixing.** The security team found problems. The technology teams fixed them. The two reported to different executives: the Chief Security Officer to the Chief Legal Officer, and the Chief Information Officer to the chief executive. The House report finds that this structure, dating from about 2005, kept IT and security in separate silos, was unusual, and meant that the chief executive heard about security through the legal function. Neither organisation owned the outcome "the patch is on every system that needs it".
3. **Audit findings not acted on.** The 2015 audit listed eight findings with target dates, including asset management by 30 June 2017 and timely remediation by 31 December 2016. According to the House report, many were not completed. The Senate report found that no formal follow-up audit was done, and that automated tools promised for the end of 2016 were not delivered.
4. **Legacy and acquired systems kept running.** The company bought 18 companies, each with its own systems. ACIS is a legacy system, not an acquired one. Both kinds were kept in service, and both added to the number of systems that had to be inventoried and patched. The House report found that the company recognised the risk of legacy systems and had modernisation projects under way, but did not move fast enough.

---

## 3. Part B — Decisions before March 2017: who took them, and could they have been different?

**Which decision-makers are assessed.** These are the Board, the chief executive, and the security and technology organisations (meaning their senior management). Individuals below senior management are not assessed, and no individual is named.

**The test applied to each decision.** (a) What practice was established and published before March 2017. (b) What managers knew, or could have found out. (c) Whether a different choice was realistically open at the time, given cost and competing priorities.

**Summary table:**

| # | Decision or decision area | Who took it | Could it have been different at the time? |
|---|---|---|---|
| 1 | Keep security reporting to the Chief Legal Officer, separate from IT (from about 2005) | Chief executive; Board kept it in place | Yes, but the reporting line alone did not cause the breach; the missing joint ownership did |
| 2 | Grow by acquisition without making inventory and integration of acquired systems a condition | Chief executive and Board (strategy); technology organisation (integration) | Partly: the strategy was legitimate; matching security integration to it was an available choice |
| 3 | Keep ACIS internet-facing and give its modernisation, and interim protections, low priority | Technology organisation; chief executive (budget) | Full replacement: perhaps not by 2017. Interim protections: yes |
| 4 | Design patching as an owner-run "honor system" without verification or named owners | Security and technology organisations (policy owned at senior level) | Yes, clearly |
| 5 | Response to the 2015 audit: missed deadlines, no follow-up, asset-management funding not first approved | Senior technology and security management; internal audit; Board oversight | Yes, clearly |
| 6 | Store credentials without encryption; do not separate public-facing systems from databases | Technology and security organisations | Yes, clearly |
| 7 | No owner for certificate management | Security and technology organisations | Yes, clearly, at low cost |
| 8 | Hold large volumes of identifying data without encryption in reachable databases; keep logs briefly | Technology and security organisations; business data owners; senior management | Yes for logs and access; partly for encryption of legacy data |
| 9 | How the Board oversaw cyber risk | Board | Probably; the evidence on what the Board was told is incomplete |

### Decision 1 — Separating security from technology

- **Who:** The chief executive took the structural decision in about 2005. The House report traces it to disagreements between the post-holders of that time. It was then kept in place for about twelve years. The Board approves senior appointments and reporting lines, or at least accepts them, so the Board shares responsibility for keeping it.
- **What practice said:** There was, and is, no single correct reporting line for a security chief. The House report cites a survey finding that about half of security chiefs reported to the CIO and 8% to the general counsel, which makes the company's arrangement unusual but not unknown. The published standards were consistent on one point: security and IT need defined, coordinated roles and a single accountable programme. The GLBA Safeguards Rule requires a designated coordinator for the whole programme. The NIST CSF calls for security roles and responsibilities to be coordinated and aligned with internal roles.
- **What was known:** The House report states that the CIO raised the structure repeatedly. A change was agreed only about two weeks before the CIO's retirement in September 2017.
- **Assessment:** The decision could have been taken differently, and the concern was raised inside the company. The causal weight is in what the structure was allowed to produce. Security owned identification, IT owned fixing, and neither owned the result. A legal-line reporting structure could have worked with clear joint metrics and with one organisation owning the inventory. Those were not in place.

### Decision 2 — Growth by acquisition

- **Who:** The chief executive and the Board. Large acquisitions require Board approval. The House report lists purchases of up to about $1.9 billion. The technology organisation was responsible for integrating each acquired company's systems.
- **What practice said:** Due diligence and integration covering information security, including bringing acquired assets into the inventory, were standard expectations under risk-management frameworks of the time. The Safeguards Rule requires the security programme to be adjusted for material changes to the business.
- **What was known:** Each acquisition brought its own systems, as the case says. The 2015 audit's findings on asset management and patching show that the size of the estate was already beyond what the process could track.
- **Assessment:** The strategy itself was a legitimate business decision, and the sources do not show that the Board was told the estate could not be secured. What could have been different was the pairing: approving each acquisition with a funded plan to inventory, connect and retire its systems, and measuring that plan. The evidence that this was not done is indirect but consistent. It consists of the lack of an inventory, separate IT and security lists, and the audit backlog.

### Decision 3 — ACIS and legacy modernisation

- **Who:** The technology organisation, under the CIO. The chief executive, and through the budget the Board, set the funding against the cost of running the business.
- **What practice said:** Systems that cannot be patched or monitored reliably should either be replaced or be surrounded by compensating controls. Those controls include separation from other networks, strict limits on what the system can reach, a web application firewall, and stronger monitoring. Placing a modern internet framework on top of a legacy system calls for the framework to be inventoried and patched like any other internet-facing component (OWASP A9, 2013).
- **What was known:** The case account and the House report agree that it was widely known that ACIS was old and poorly understood, that only "a couple" of original developers remained, and that the legacy environment was to be retired at some future date. Modernisation projects existed.
- **Assessment:** Fully replacing a 1970s system before 2017 may not have been feasible. The priority and budget of the modernisation are not known from the sources. However, the interim protections did not depend on modernisation: limiting ACIS to its three databases, removing stored credentials from shares it could reach, and keeping its monitoring working. These were within reach and were not done. In this area, the decision that could have been different is the decision to treat "it will be retired" as a reason to defer protection.

### Decision 4 — Patch-management design

- **Who:** The security organisation, which issued the alerts and ran the scans, and the technology organisation, which applied the patches. The House report states that the 2016 policy named the CIO as its senior-leadership owner.
- **What practice said:** NIST SP 800-40 Rev. 3 (2013) treats patching as an enterprise process. It is built on an inventory, prioritised by asset criticality, and closed by verification that each patch is in place. CIS Control 4 requires continuous vulnerability assessment and remediation. The company's own 48-hour rule shows that it accepted the urgency.
- **What was known:** The 2015 audit called the process reactive and an "honor system", without central tracking, and said that the policy did not take account of how critical an asset was (House report; Senate report).
- **Assessment:** This decision could clearly have been different. Routing alerts by component, using the inventory, to named owners, and requiring confirmation for each system, would have closed the gap that a single missing name on an email list opened. Neither the tools nor the method were new.

### Decision 5 — The response to the 2015 audit

- **Who:** Senior management of the technology and security organisations owned the remedial actions and their target dates. Internal audit decided its follow-up programme. The Board, normally through its audit committee, oversees internal audit and the closing of significant findings.
- **What practice said:** Standard internal-audit practice (the Institute of Internal Auditors' standards) requires monitoring of whether management's actions are carried out, and escalation where management accepts a risk. Asset inventory was the first control in the CIS list.
- **What was known:** Everything. The audit set out the backlog of more than 8,500 vulnerabilities, the lack of an inventory and the late patching. The House report records that requests for funding for asset management were not first approved. The Senate report records that there was no formal follow-up audit and that promised automated tools were not delivered by the end of 2016.
- **Assessment:** This is the clearest case of a decision, or a series of decisions not to act, that could have been different. The weaknesses were known in writing two years before the breach, and dates for fixing them were agreed. It is not known from the sources whether the audit committee was told that the dates had been missed. Either it was not told, which is a failure of escalation, or it was told and did not insist, which is a failure of oversight.

### Decision 6 — Stored credentials and network separation

- **Who:** The technology organisation, which designed and ran the infrastructure, and the security organisation, which set the standards and reviewed them.
- **What practice said:** NIST SP 800-53 IA-5(1) and PCI DSS requirement 8 call for passwords to be stored only in protected form. NIST CSF PR.AC-5, CIS Control 14 and PCI DSS segmentation testing call for internet-facing systems to be separated from data stores they do not need. The FTC had already brought cases alleging failure to separate networks before 2017, for example its case against Wyndham hotels.
- **What was known or could be found out:** A review of the ACIS configuration, or a simple test of which databases ACIS could reach, would have shown both problems. The FTC alleges that the company's privacy policy promised "reasonable" safeguards.
- **Assessment:** This could clearly have been different. These are basic controls. If they had been in place, the result of the entry would have been limited to the three databases ACIS actually needed.

### Decision 7 — Certificate ownership

- **Who:** The security and technology organisations. No-one was assigned the task, which is itself the finding.
- **What practice said:** Keeping monitoring tools working is part of continuous monitoring (NIST CSF DE.CM; NIST SP 800-53 SI-4; CIS Control 6). Tracking certificate expiry is a routine administrative task, and tools for it were widely available.
- **What was known or could be found out:** A list of certificates and their expiry dates is available from the devices themselves. With 324 expired, including 79 on monitoring of business-critical domains, any periodic review would have found the problem.
- **Assessment:** This could clearly have been different, at very low cost. It is the single control whose failure most directly turned a 76-day undetected theft into one that might have been found on the first day. It is also the best example of how a separated structure with no single owner leaves tasks that belong to no-one.

### Decision 8 — How data and logs were held

- **Who:** The technology and security organisations, with the business units that owned the data, under senior management.
- **What practice said:** Collect and keep only what is needed, limit who and what can reach it, encrypt sensitive data where feasible, and keep logs long enough to investigate (NIST SP 800-53 AU-11 and the NIST log-management guide SP 800-92, 2006).
- **Assessment:** Short log retention and wide reachability could have been different at low cost. Encrypting data at rest in decades-old database systems was harder, and it gives limited protection against an attacker who holds valid database credentials. The more effective control was limiting reach, which is decision 6. Reducing how much data was held in reachable places was shown to be possible by the reduction made afterwards.

### Decision 9 — Board oversight of cyber risk

- **Who:** The Board.
- **What practice said:** The NACD handbook (2014) asked boards to treat cyber risk as an enterprise risk, to have adequate access to security expertise, and to set expectations for management's reporting. The SEC's 2011 disclosure guidance on cybersecurity made cyber risk a disclosure matter for listed companies. For a company whose product is consumer data, the risk of a large data breach was its main operational risk.
- **What was known:** The House report records that a multi-year security plan had been presented to the Board. The sources checked do not show whether the Board received the 2015 audit, the patch backlog or the reporting-line concern. The company's 2018 proxy statement, as cited by the House report, describes enhanced Board oversight after the breach. The FTC settlement requires annual certification by the Board or a Board committee, which shows what the regulators thought had been missing.
- **Assessment:** Probably the Board could have done more, for example by asking for regular measures of patch timeliness, inventory coverage and audit closure. The evidence is not enough to say what it was told. Under the criteria, the finding is stated as limited: the Board's oversight did not prevent eight audit findings from staying open past their dates, and the sources do not establish why.

### What does not hold up

The former chief executive told Congress that the breach resulted from one human error and a failure of technology. This testimony is from an interested party, and the independent and official sources do not support it as a full explanation. The failure to forward one email was real, but the process was designed so that a single missed email could leave a critical system unpatched. The scan failure was a failure of technology, but it followed from the lack of an inventory, which the company had known about since 2015. Both the House and the Senate reports, and GAO's summary of the company's own investigation, describe failures in several processes, not one person's error.

---

## 4. Part C — What the company should verify first

**The question asked.** The question asks what the company should verify *first* to know whether the same conditions exist elsewhere. The conditions in Part A form a chain: a way in, a way to spread, no detection, and a large store of data within reach. The order below follows two rules. First, check what every other check depends on. Second, check by evidence, not by asking owners, because the 2015 audit had shown that owners' own reports could not be relied on.

### Step 1 — An independent inventory of internet-facing systems and their software components

**What to verify.** Find every system that can be reached from the internet, and every software component and version it runs (frameworks such as Struts, web servers, libraries). Compare this with the IT list, the security list and the records of acquired businesses. Name an accountable owner for each system.

**How.**
- External discovery of the company's address ranges and domains, including those of acquired companies.
- Credentialed scans and file-level inspection of what is installed, not only checking the network banner a system reports.
- Analysis of software components in each application's build or deployment.
- Comparison with certificate records and domain registrations, which often reveal forgotten systems.

**Why first.** The March 2017 scan missed ACIS because it was not in an inventory, and Struts on ACIS had been seen in January 2017 and not recorded. Without a complete list, no later check can say "nowhere else". The House and Senate reports both name the lack of an inventory as a cause. CIS ranks inventory first for the same reason.

**Result that would show the same conditions.** Any system that is found by discovery but missing from the owners' records, or that has no named owner, or that runs a component no-one has recorded.

### Step 2 — For each internet-facing system, test the chain end to end

For each system found in Step 1, starting with those that hold or can reach personal data and those built on legacy or acquired systems, verify by test:

1. **Patch state by evidence.** Are known critical and high vulnerabilities fixed, confirmed by scan and by checking the installed version? This covers the backlog the 2015 audit found, not only Struts.
2. **Stored credentials.** Can the system, or any share it mounts, read credentials in plain text: configuration files, scripts, file shares? Search the systems for them.
3. **Reach.** Starting from that system, which databases and internal services can be reached? Compare the result with what the system actually needs, as ACIS needed three databases and could reach 48. Do this by an actual test from the system, not by reading the network diagram.
4. **Visibility.** If this system were taken over today, would its outbound traffic and its database queries be seen? Test with a planned, harmless simulated signal and confirm that an alert appears.

**Why second.** These four tests together answer the question directly: could the same breach happen through another system? Each test answers one link of the chain. Doing them for each system, instead of as four separate company-wide programmes, gives a clear answer per system. Systems where all four fail are the ones to close or isolate first.

### Step 3 — Company-wide detection coverage: certificates, inspection devices and logs

**What to verify.**
- A full list of certificates, with their expiry dates and owners. In particular, every certificate on any device that inspects or monitors traffic. The House report's figure of 324 expired certificates, 79 of them on business-critical monitoring, shows that the problem was company-wide.
- Every inspection and monitoring device is actually inspecting traffic. Check this by its output, not by its configuration.
- Log retention is long enough to investigate, and database query monitoring can detect unusual volumes or patterns, including slow extraction in small amounts.

**Why here and not later.** This can run alongside Step 2 because it is quick. A failed certificate can be found in hours. It comes after Step 1 because a certificate list is only complete if the device list is complete.

### Step 4 — The organisational conditions

These are not technical tests, but without them the conditions found in Steps 1 to 3 will return.

- **Ownership:** For each system, is there a named owner for patching, for certificates and for monitoring, and does that person receive alerts directly instead of through a distribution list?
- **Audit closure:** Which findings from the 2015 audit and later audits are still open, and past which dates? Has each been reported to the Board's audit committee?
- **Data held:** Which databases hold Social Security numbers and other identifying data, is all of it needed, and which systems can reach it? The people in these files did not choose to be there, so reducing what is held and who can reach it protects them directly. This also reduces the scale of any future breach.

### What would change this order

If Step 1 cannot be completed quickly, because the estate is too large, the company should start with what is known to be internet-facing and legacy, and run Step 2 on those systems while Step 1 continues. The aim of the order is that no system is assumed safe because it is absent from a list. That is the assumption that failed in March 2017.

---

## 5. Points of uncertainty that would change the conclusions

1. **What the Board was told.** If the Board's audit committee received the 2015 audit and reports of missed deadlines, the Board carries a larger share of decision 5 and decision 9. If it was not told, the failure lies more with escalation by management and internal audit.
2. **Priority and budget of modernisation.** If the modernisation of ACIS was funded and on schedule, and the decision was to accept risk until replacement, the failure in decision 3 is a failure to protect a system in the meantime, not a failure to modernise.
3. **Why the scan failed.** The Senate report gives the reasons as scanning at the wrong levels and the lack of an inventory. A technical account from a source other than the company would make it clearer whether the scanning tools themselves were adequate.
4. **The dates of the certificates.** The House and Senate reports give different expiry dates, possibly for different certificates. This does not change the finding that monitoring was not working for months before the intrusion.
5. **The attacker.** The indictment's allegation that the attack was by a state military unit has not been tested at trial. If it is correct, it makes the counterfactual in Part A stronger: closing one entry route would not have been enough, and the conditions for spreading and for not being seen matter as much as the entry.

---

## Sources

- House Committee on Oversight and Government Reform, Majority Staff Report, *The Equifax Data Breach*, December 2018. https://oversight.house.gov/wp-content/uploads/2018/12/Equifax-Report.pdf
- Senate Permanent Subcommittee on Investigations, Committee on Homeland Security and Governmental Affairs, staff report, *How Equifax Neglected Cybersecurity and Suffered a Devastating Data Breach*, 2019. https://www.hsgac.senate.gov/imo/media/doc/FINAL%20Equifax%20Report.pdf
- SecurityWeek, report on the Senate subcommittee findings, March 2019. https://www.securityweek.com/equifax-was-aware-cybersecurity-weaknesses-years-senate-report-says/
- US Government Accountability Office, GAO-18-559, *Data Protection: Actions Taken by Equifax and Federal Agencies in Response to the 2017 Breach*, August 2018. https://www.gao.gov/products/GAO-18-559
- TechCrunch, report on the House Oversight Committee report, 10 December 2018. https://techcrunch.com/2018/12/10/equifax-breach-preventable-house-oversight-report/
- Federal Trade Commission, "Equifax to Pay $575 Million as Part of Settlement with FTC, CFPB, and States Related to 2017 Data Breach", July 2019. https://www.ftc.gov/news-events/news/press-releases/2019/07/equifax-pay-575-million-part-settlement-ftc-cfpb-states-related-2017-data-breach
- US Department of Justice, "Chinese Military Personnel Charged with Computer Fraud, Economic Espionage and Wire Fraud for Hacking into Credit Reporting Agency Equifax", 10 February 2020. https://www.justice.gov/opa/pr/chinese-military-personnel-charged-computer-fraud-economic-espionage-and-wire-fraud-hacking
- Cisco Talos, "Apache Struts 2 0-day exploited in the wild", 8 March 2017. https://blog.talosintelligence.com/apache-0-day-exploited/
- Standards cited for practice before March 2017. These were cited by title and date, and were not re-opened for this analysis: NIST SP 800-40 Rev. 3 (2013); NIST SP 800-53 Rev. 4 (2013); NIST SP 800-92 (2006); NIST Framework for Improving Critical Infrastructure Cybersecurity 1.0 (2014); CIS Critical Security Controls v6 (2015); OWASP Top 10 (2013); PCI DSS 3.2 (2016); FTC Safeguards Rule, 16 CFR Part 314 (2002, in force 2003); NACD Director's Handbook on Cyber-Risk Oversight (2014); SEC CF Disclosure Guidance Topic No. 2 (2011).
