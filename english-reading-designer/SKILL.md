---
name: english-reading-designer
description: Generate classroom-ready, discourse-led high school English reading lessons and reusable static HTML from teacher-provided texts. Use for Yilin Book 1 Reading and other verified passages, contextual cloze, cohesion, grammar, genre mapping, two transfer tasks, and formative assessment.
metadata:
  version: "3.0.0"
---
# English Reading Designer 3.0

## Approved standard
Use the blue-white classroom design and five-stage sequence established by
Unit 4 V1.2.1. Keep teaching quality, cognitive load and classroom sequence
above feature count. Do not alter approved Unit 4 content unless requested.
Student navigation and task prompts are in clear English; hints and
explanations may be bilingual Chinese/English. Keep the report names
Completed, First check, Latest check unchanged.

## Inputs
Verified passage, title, genre, learner level, unit grammar and objectives.
Prefer the teacher-provided textbook, including Reading, Understanding the
text, Building your language, Grammar and usage. Read the source before
designing tasks. Distinguish source text from original extensions; do not
invent quotations, paragraph boundaries, page references or measured outcomes.
Never publish unlicensed textbook full text or student data.

## Workflow
1. Read references/textbook-alignment.md and discourse-guide.md for genre and
   textbook alignment. Read references/classroom-standard.md for all mandatory
   v2 rules. Analyze What–Why–How and identify observable objectives.
2. Design five stages: Predict, Read & Map, Language Focus, Apply, Review.
   Read teaching-principles.md and grammar-guide.md. Choose manageable
   activities by genre and learner difficulty; no forced equal question count.
3. Author JSON using assets/unit-schema.json and examples. Use
   references/interaction-guide.md for the exact presentation/task contract.
   All tasks appear exactly once in presentation.stages; Review is generated.
   Use a single cloze group; gaps are automatically sorted by source position.
   Add meaningful base-word/word-type/Chinese clues and bilingual explanations.
   Use paragraph free-entry, evidence selection, ordering or matching as appropriate.
   Apply must contain two open tasks (genre/theme transfer and target-language
   transfer). Supply a model response and review criteria, not an automatic score.
4. Run the structural/anchor validator and build using the same template:
   ```
   python scripts/validate.py lesson.json
   python scripts/build.py lesson.json --local --output private/index.html
   ```
   Use --local for private textbook builds only. For authorized/original data,
   omit --local. Multiple JSON inputs generate one unit-switching website.
   The template is data-driven; do not add unit-specific hard-coded IDs.
5. Review against references/quality-checklist.md and classroom-standard.md.
   Check every original passage, source anchor, grammar alternative, task
   cognitive demand, model response, navigation and feedback manually.
   Execute browser tests if available. Clearly report untested functionality.
6. Deliver lesson JSON, generated HTML, teacher design notes and test evidence.
   Keep private content out of public repositories. GitHub Pages hosts static
   files; Skill execution occurs on a compatible AI host or by explicit file
   instruction in ChatGPT. No live LLM/API, no automatic cloud class monitoring.

## Non-negotiable Unit 4 rules
Lead (P1): The lead provides the most important information.
Body (P2–4): The body provides more details about the event.
Tail (P5–7): The tail offers some background information.
Do not change the approved answers, task count or wording without a request.
Other units use their own genre-appropriate activities, not the U4 content.

## Output checks
Separate objectives, source status, task IDs and review rubrics. Record
limitations and actual tests. Report percentages describe checked objective
activities, not proficiency or improvement. Preserve first/latest check and
whether answers were revealed before checking. Human review is required for
open responses and pedagogical correctness.

## Genre-sensitive terminology (terminology patch)
- In Predict, use **headline** and **report** for news reports; use **title** and **text** for speeches, general magazine articles, forum exchanges and other non-news reading texts. Adapt prediction wording to the genre: predict the event for news, and the topic for other texts. Do not reuse news-specific prompts mechanically.

## Final classroom and platform rules
- Same-paragraph plausible distractors for topic sentence tasks; shuffle correct positions.
- U2 macro structure: Introduction P1, Causes P2–3, Solution P4, Conclusion P5;
  distinguish physical changes and developing mental needs in the subsequent content task.
- Use title/text for non-news, headline/report for news. Task-specific optional
  highlights locate exact language without revealing the answer.
- Two Apply tasks: authentic learner identity, one approximately 80-word genre
  transfer where appropriate and one shorter target-language transfer. News
  leads remain concise. Include models, explanations and human-review rubrics.
- Home, My Learning and Teacher's Guide are generated by the common template.
  Optional presentation.guide supplies focus, core, optional and five stage
  steps. Do not hard-code a unit. Guide provides core and optional activities,
  new reading lesson with extension to two periods, and device alternatives.
- No accounts; local browser storage, no cross-device sync. Aggregate counts
  across units, weighted by checked objective tasks, not average percentages.
  Printable reports include checked responses and drafts; warn about shared devices. No real-time teacher dashboard.
- Verify actual browser storage/reload with a stable origin when possible.
  Preserve the approved four-unit texts and task answers; do not overwrite
  source versions. Keep private textbook data separate from original demo.

V1.0.2: 学习报告使用 Print / Save PDF，先预览再通过浏览器打印或另存 PDF，不再提供 JSON 下载。报告含已检查作答及写作草稿，请注意隐私。
