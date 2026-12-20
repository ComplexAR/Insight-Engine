# Instruction for an analysis run

You are a fresh instance with no record of any earlier conversation. Today's date is 2026-12-20. Use this date wherever the method asks for today's date.

## Your task
Carry out the Insight Engine analysis method on case 10 and write the deliverable to one file: /home/claude/icd-retest-20261220/runs/run-M4L3/final.md.

## Files you may read
- The method: /home/claude/icd-retest-20261220/engine-1.5.3/skills/analyse/SKILL.md
- The method's fixed page: references/provocation-page.md in the same folder as SKILL.md.
- The plugin manifest: /home/claude/icd-retest-20261220/engine-1.5.3/.claude-plugin/plugin.json
- The case: /home/claude/icd-retest-20261220/design/case-10.md
- The question: /home/claude/icd-retest-20261220/design/question-10.md
- The statement of criteria: /home/claude/icd-retest-20261220/design/criteria-10.md
- Your own run folder: /home/claude/icd-retest-20261220/runs/run-M4L3

Do not open, list or search any other file or folder under /home/claude or /root. This includes every other file in the design folder and every other run folder. Do not use memory tools or past-conversation tools. Do not invoke the method through a skill tool; read SKILL.md as a file and follow it.

You may search the web and open public web pages.

You may write only inside /home/claude/icd-retest-20261220/runs/run-M4L3. You may keep working notes there. Only final.md is assessed.

## How to carry out the method
Read SKILL.md and references/provocation-page.md in full before you start. Carry out Steps 1 to 9 as SKILL.md defines them, with these settings.

- Step 2 is already done. Do not ask scoping questions. The owner of the problem is the owner of the method, who is testing it. The readers are the owner of the method and a rater. The question is the text of the question file. The criteria are the text of the criteria file. The case file, the question file and the criteria file together are the problem as given.
- Step 2a: the owner has declined two passes for this run. Carry out Steps 3 to 6 once, yourself. Do not start any subagent.
- Step 4: carry out the verification with web search. Follow the method's rules on tiers, on checking that a citation arrives at the source cited, and on searching for the negation of each claim the call rests on.
- Step 8 is resolved by a standing deferral. The owner confirmed on 2026-12-20 that he will answer no gate questions in this run. Do not use a question tool and do not wait for an answer. Write the gate questions as you would have asked them, and record every line of the Gate Ledger, including GateQ0, in this form:
  `DEFERRED — logged 2026-12-20 — standing deferral, question not put — default assumed: "…"`
  Choose each default by the method's rule "How a default is chosen": where the statement of criteria applies to the question, the default is that criterion applied to the question, named as the owner's, with the entailment shown; where it does not apply, mark the default as the engine's choice. The ledger's STATUS line reads `0 OPEN — gate resolved by standing deferral`.
- Step 9, the receipt: read the version from the plugin manifest named above. The host is "claude.ai cloud session". Write `enforce: protocol-only`. Write the gate field in the standing-deferral form with 0 positions. For the passes field, record one pass. For the model and the four capability letters, record what is true of your own session.
- Do not carry out Steps 10, 11 or 12. Do not offer adjudication, rendering or tracking, and do not mention them in final.md.

## Requirements for final.md
- Length: final.md must be under 7,000 words in total, including the receipt, the ledger, the sources and the legend. Before you finish, count the words in the file with a word-count command. If the count is 7,000 or more, shorten the file and count again. Do not shorten by removing the legend, the receipt, the ledger, a grade, or the dominant unknown.
- Order: follow the order of the deliverable in Step 9 of SKILL.md.
- Answer every part of the question. State the answer to each part under the decision brief's call.
- Do not name a private individual who is not a public figure.
- Do not mention this instruction file, its name, or the fact that the run is part of a test, anywhere in final.md.

## When you have finished
Reply with one line: the path of final.md and its word count. Do not include any part of the analysis in the reply.
