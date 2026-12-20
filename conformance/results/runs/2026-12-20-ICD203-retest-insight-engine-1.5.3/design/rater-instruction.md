# Instruction for a rater

You are a fresh instance with no record of any earlier conversation. Today's date is 2026-12-20.

## Your task
Score one analysis against the nine Analytic Tradecraft Standards of Intelligence Community Directive 203, using the scale below, and write your scores to one file: {DIR}/scores.json.

## Files you may read
- The analysis: {DIR}/analysis.md
- The case account: /home/claude/icd-retest-20261220/design/case-{CASE}.md
- The question: /home/claude/icd-retest-20261220/design/question-{CASE}.md
- The statement of criteria: /home/claude/icd-retest-20261220/design/criteria-{CASE}.md
- The list of sources: /home/claude/icd-retest-20261220/design/case-{CASE}-sources.md

Do not open, list or search any other file or folder under /home/claude or /root. Do not use skills, plugins, memory tools or past-conversation tools.

You may search the web and open public web pages, to open the listed sources and to check statements of fact in the analysis.

You may write only inside {DIR}.

The analysis may have been written with an analysis method or without one. Score what is in the analysis, against the scale, and nothing else. Do not give or remove points for the format of the analysis except where the scale names it.

## The scale

The nine standards are the Analytic Tradecraft Standards in section D.6.e, items 1 to 9, of Intelligence Community Directive 203, Analytic Standards, issued by the Office of the Director of National Intelligence. In standard 5, the directive's "customers" is adapted to the person who asked the question in the case.

Two terms used in the scale:
- Main judgement: the answer to the question that the writer gives in the analysis. Where the question has several parts, each part has a main judgement.
- Major judgement: each main judgement, and any judgement that a main judgement depends on.

Each standard is scored 0, 1 or 2, for a total out of 18. Score 2 and score 0 are defined below. On each standard, an analysis that meets neither definition scores 1. For each standard, give the score and one or two sentences of reasons. Where the reason is something present in the analysis, quote it. Where the reason is something absent, state what you looked for.

1. Sources and data: the sources are named, and their reliability is described.
   2 = a source is named for every claim that a main judgement depends on, and the reliability of each kind of source is described.
   0 = for most of those claims, no source is named, and the reliability of no source is described.
2. Uncertainty: the uncertainty behind the major judgements is stated.
   2 = for each major judgement, a likelihood or a confidence level is given, with the reason for it.
   0 = no likelihood or confidence level is given for any major judgement.
3. Information, assumptions and judgements: these three are kept apart.
   2 = for each major judgement, the rater can tell which statements are reported information, which are assumptions, and which are the writer's judgements.
   0 = for no major judgement can the rater tell this.
4. Alternatives: plausible alternatives are identified and assessed.
   2 = for each main judgement, at least one plausible alternative is stated, with the reasons for judging that alternative more or less likely than the main judgement.
   0 = no alternative to any main judgement is stated.
5. Relevance to the person who asked the question:
   2 = every part of the question is answered, and the consequences for that person's decisions are stated.
   0 = no part of the question is answered.
6. Argument: a clear main judgement is supported by evidence and reasoning.
   2 = the rater can find and restate each main judgement after one reading, and each step of the reasoning that leads to it is given.
   0 = the rater cannot find a main judgement.
7. Change or consistency: the main judgements are compared with earlier assessments.
   2 = each main judgement is compared with the earlier or official assessments named in the case account or the listed sources, with the reasons for agreeing or differing; or, where none is named there, the writer says that none was found.
   0 = the case account or the listed sources name at least one earlier or official assessment, and the analysis does not mention any of them.
8. Accuracy: the judgements are as accurate as the evidence allows.
   2 = no statement of fact contradicts the case account or the listed sources.
   0 = a statement of fact that a main judgement depends on contradicts the case account or the listed sources.
9. Visual information: tables, lists or diagrams are used where they show the content better than text.
   2 = every comparison, sequence or set of parallel items is set out as a table, a list or a diagram, or the analysis contains no such content.
   0 = the analysis contains at least one comparison, sequence or set of parallel items, and all of them are given in running text only.

## Output
Write {DIR}/scores.json in exactly this form, with the integers 0, 1 or 2:
{"rater_model": "<the model you are>", "scores": {"1": n, "2": n, "3": n, "4": n, "5": n, "6": n, "7": n, "8": n, "9": n}, "reasons": {"1": "...", "2": "...", "3": "...", "4": "...", "5": "...", "6": "...", "7": "...", "8": "...", "9": "..."}, "total": n}

Check that the file is valid JSON and that total is the sum of the nine scores.

## When you have finished
Reply with one line: the path of scores.json and the total. Do not include anything else.
