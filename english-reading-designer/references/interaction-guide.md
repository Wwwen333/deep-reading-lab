# Data contract · v2
Read assets/unit-schema.json and examples/speech-demo.json / forum-demo.json.
Required presentation fields: brand, source, masthead, minutes (five positive
integers), stages (four arrays for Predict, Read & Map, Language Focus, Apply).
Each stage has activity slots {label, tasks:[task IDs]}. Every task appears
once. Each slot contains one task except the single cloze slot, which contains
all cloze IDs. Review has no authored tasks. Apply has exactly two open slots.
Paragraph IDs p1, p2 ... sequential; optional speaker for dialogue/forum.
Task kinds: choice (options/answer), order (scrambled items/answer permutation),
match (one-to-one pairs), evidence (exact quote anchors/candidate ID answer),
cloze (paragraph, anchor, target, answers, category, gapLabel), open (rubric).
For structure, match plus style:"paragraphs" and definitions array; right
values are paragraph numbers/ranges covering each paragraph exactly once.
Use "Paragraph 1" or "Paragraphs 2–4". Input allows P1, 2,3,4, 2–4, etc.
Optional note, locate (paragraph IDs), scenario, facts (left/right objects)
provide task-specific scaffolds without changing code.
Cloze gapLabel: e.g. "Noun · recover", "Verb form · concentrate",
"Relative word", "Noun phrase · 副作用". The build calculates offsets.
Use one exact anchor occurrence and target within anchor, no overlaps.
Hints and explanations may be bilingual; answers must be defensible.
A match/ordering activity counts as one checked activity, not each sub-item.
The browser preserves independent lesson records by ID/revision when storage
is available, plus in-session switching. Export reports manually.

Optional highlights: [{paragraph, quote}] for non-cloze/non-evidence activities. Unique verbatim anchors are checked and compiled; the text is highlighted only during that activity. A match label equal to quote gains a View in text control. Highlights locate language without revealing its function.

V3 optional presentation.guide: focus (string), core and optional (string arrays), steps (five strings in stage order). Optional task locateLabel and placeholder preserve appropriate task wording. Home, My Learning and Teacher's Guide are generated automatically. The platform uses versioned local storage and remembers stage/substage, with in-session fallback.

V1.0.2: 学习报告使用 Print / Save PDF，先预览再通过浏览器打印或另存 PDF，不再提供 JSON 下载。报告含已检查作答及写作草稿，请注意隐私。

V1.0.3: Optional presentation.collectionLabel is shown on Home when all lessons share the same label; original-only examples use ORIGINAL TEXTS / DEMONSTRATION EDITION. Privacy and rights notices remain in My Learning and Teacher Guide.
