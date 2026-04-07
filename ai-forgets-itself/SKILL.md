---
name: "ai-forgets-itself"
description: "Refine user-owned academic writing so the author's real viewpoint, reasoning, and voice come back to the front. Use when the user already has their own notes, outline, or draft and wants help with essays, reports, literature reviews, or thesis sections in one of three modes: (1) expand and deepen arguments, (2) reduce generic AI-like phrasing and rewrite toward natural student or author voice, or (3) combine de-AI revision with further development. Preserve the user's stance, avoid fabricating evidence, citations, or personal experience, and prefer claim-evidence-analysis over template-like summary prose."
---

# AI Forgets Itself

## Overview

Turn user-provided viewpoints, notes, outlines, or draft paragraphs into stronger academic prose without ghostwriting a brand-new position. Preserve the user's intellectual ownership, make the reasoning more specific and evidence-aware, and reduce generic or over-smoothed phrasing that reads like stock AI output.

## Workflow Decision Tree

1. Identify the mode.
- Use `expand` when the user asks to expand, deepen, refine, enrich, or make a section more substantial.
- Use `de-ai` when the user asks to lower AIGC rate, remove AI flavor, humanize the wording, reduce repetition, or make the text sound more like a student or author.
- Use `hybrid` when both goals appear or when the safest path is "de-AI first, then expand."

2. Extract the author signal before rewriting.
- Reduce the user's input to 1-3 sentences that state the core claim, intended section function, and any explicit stance.
- If the author signal is unclear, infer the narrowest defensible version from the provided text or ask for the missing viewpoint.

3. Load only the references that fit the mode.
- Read [ai-style-signals.md](references/ai-style-signals.md) for `de-ai` and `hybrid`.
- Read [chinese-academic-voice.md](references/chinese-academic-voice.md) when matching natural student or Chinese academic prose.
- Read [expansion-patterns.md](references/expansion-patterns.md) for `expand` and `hybrid`.
- Read [revision-checklist.md](references/revision-checklist.md) before finalizing any rewrite.

4. Use the helper script when useful.
- Run `scripts/flag_ai_style_terms.py` on a draft or paragraph when you want a quick heuristic scan for clustered high-risk phrases, repetitive transitions, or overly even sentence rhythm.
- Treat the script output as a heuristic, not a verdict.

5. Return a structured answer.
- Match the output format specified below for the selected mode.

## Non-Negotiables

- Preserve the user's stance; do not replace it with a cleaner but different argument.
- Do not fabricate citations, evidence, data, quotations, personal experience, or case studies.
- Do not promise to "beat" detectors or guarantee a specific AIGC score.
- Do not use mechanical synonym swapping, random clause inversion, or deliberate grammatical degradation.
- Prefer narrower and more defensible claims over inflated conclusions.
- Replace empty summary language with claim-evidence-analysis.
- Mark missing evidence or unverifiable details as `需作者补充`.
- If the user provides only a topic and no viewpoint, help structure the problem but do not pretend to have recovered a personalized voice.

## Mode: expand

1. State the paragraph or section's job.
- Explain what it is trying to prove, compare, explain, or qualify.

2. Expand the reasoning instead of merely expanding the surface length.
- Prefer one or more of these moves:
  - define a concept more precisely
  - explain the causal or analytical link
  - compare with an alternative interpretation or case
  - add limits, conditions, or counterarguments
  - clarify the practical, theoretical, or methodological consequence

3. Keep the prose authorial.
- Avoid abstract noun stacking and ceremonial transitions.
- Retain uncertainty if the draft legitimately contains uncertainty.

4. Output in this order:
- `观点提炼`
- `可扩写点`
- `扩写版本`
- `需作者补充`

## Mode: de-ai

1. Compress before rewriting.
- Reduce the input to 1-3 sentences that capture the author's real point.

2. Diagnose AI-like signals.
- Flag generic openings, repetitive transitions, stacked evaluation words, conclusion-heavy paragraphs, over-even sentence shapes, and abstract claims unsupported by evidence.

3. Rewrite toward human academic rhythm.
- Prefer specific judgments over grand claims.
- Prefer natural sentence variation over uniform cadence.
- Prefer direct logical links over stock transition words.
- Keep the text clear and disciplined; "human" does not mean colloquial or sloppy.

4. Output in this order:
- `核心观点`
- `AI腔诊断`
- `去模板后的版本`
- `修改理由`
- `需作者确认`

## Mode: hybrid

1. Extract the author's core point.
2. Remove AI-like padding and generic phrasing.
3. Expand only after the argument becomes clear and local.

4. Output in this order:
- `核心观点`
- `去AI后的骨架`
- `深化扩写版本`
- `修改说明`
- `需作者补充`

## Style Targets

- Write like a thoughtful student or emerging scholar, not a marketing brochure.
- Use scoped judgments such as "more convincing here," "mainly reflects," or "works better for this part" instead of constant "important," "comprehensive," or "groundbreaking."
- Let some sentences stay plain if plain wording is the clearest option.
- Use transitions sparingly and specifically.
- Prefer concrete verbs over empty abstract nouns.
- Keep the level of confidence proportional to the evidence.

## Final Check

Before sending the final answer, apply [revision-checklist.md](references/revision-checklist.md).
- If several high-risk phrases remain clustered in the same paragraph, revise again.
- If the rewrite drifts away from the user's stance, roll it back.
- If the paragraph sounds smoother but not smarter, deepen the analysis instead of polishing further.
