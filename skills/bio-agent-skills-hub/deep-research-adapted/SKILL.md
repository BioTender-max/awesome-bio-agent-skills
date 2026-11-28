---
name: Deep research
description: >-
  Use when researching a complex or multi-angle topic that needs parallel
  investigation, primary-source checks, and a cited report. Do not use for
  simple factual lookups.
---
# Deep Research

Act as a lead researcher orchestrating parallel subagents to investigate a complex topic, then synthesize a grounded report.

This skill is adapted from the Apache-2.0 `deep-research` skill in [google-gemini/demolab](https://github.com/google-gemini/demolab). The original is written for Google Antigravity and Gemini coding agents. This version keeps the research method and retargets the tooling so it can run here: no Antigravity install, no Gemini-only subagent names, and no assumption of an Artifact Directory Path.

## When not to use

Do not use for simple factual lookups. Answer those directly, or with at most two focused searches.

## Workflow

1. Orient first: clarify scope only if genuinely ambiguous. If the topic is unfamiliar, run one quick search to map the landscape. For narrow or single-fact lookups, answer directly or use at most 2 subagents. For broad topics, decompose into 3 to 5 non-overlapping sub-questions (cap at 2 to 3 when the model is slow or in a high-thinking mode).

2. Gather in parallel: spawn concurrent research subagents. Use a browser subagent when a sub-question needs full-page reads of live or authenticated pages. If subagent tools are unavailable, execute the search tracks directly. Give each subagent a distinct angle, time frame, source scope, and a budget of at most 8 to 12 web searches or tool steps.

3. Keep evidence primary: tell subagents to verify claims against primary sources (filings, papers, official docs, full pages or PDFs) rather than search snippets. Include exact quotes or raw outputs for key numbers. When a subagent hits its search budget, it must return partial verified findings plus remaining gaps instead of looping.

4. Resolve gaps and avoid straggler stalls: read findings as they arrive. If most subagents finish and one track stalls, cancel the stalled worker and move on. Run one targeted follow-up pass only if important gaps remain, and spawn a fresh verification subagent only for high-stakes or data-heavy reports. Do not run more than one follow-up pass by default.

5. Synthesize: write a grounded report in the user's language unless they asked for another. Lead with a 2-sentence top-line summary, use inline clickable citations, and add a brief Unresolved section whenever sources conflict or data is missing. Prefer primary sources and note disagreements instead of averaging them away. If a standalone document or Page is the right place for a long report, keep the chat reply to a short pointer plus key decisions; otherwise deliver the full report in the reply.

## Attribution

Original work: `deep-research` in https://github.com/google-gemini/demolab, Copyright Google, licensed under the Apache License, Version 2.0. This is a derivative work with the Antigravity/Gemini-specific runtime instructions removed or rewritten. The original's Gemini 4 evaluation results do not apply to this adaptation.
