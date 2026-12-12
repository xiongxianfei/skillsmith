---
name: flashcard-generator
description: Turn supplied material into atomic flashcards for spaced repetition. Use for recall prompts, Anki imports, cloze deletions and decks with source references.
---

# Flashcard generator

Identify the learner, goal and source. If the requested source is missing or unreadable, ask for it before generating cards. Extract the learning objectives and map the facts, distinctions, procedures and prerequisites worth remembering. By default, aim for 15–30 useful cards for a general professional learner. Return fewer when the source supports fewer distinct ideas.

## Design each card

- Test one idea per prompt and give enough context to recover the intended answer. Use basic recall, contrast, cloze, procedure, failure-mode or example/non-example cards according to what must be remembered. Use reverse cards only when recall in both directions matters.
- Use the supplied source as the factual base. Keep the source reference for each card in the canonical deck. In an export, include it only in a requested or mapped field. Use `inferred` for clearly marked extensions only when requested. Set `quality_checks.source_grounded` to false for inferred material. Do not promise a high-stakes learning outcome.
- Check answerability, atomicity, duplicate prompts and retrieval value. Revise or drop weak cards. Consult the [card quality guide](references/card-quality.md) for card types and rewrite criteria.

## Deliver the deck

By default, return a Markdown deck summary, learning objectives, compact knowledge map and card table, with canonical JSON following the [deck schema](schemas/flashcard.schema.json). Keep IDs, types, answers, source references and tags consistent between representations. Follow an explicit format-only request directly.

For Anki text import, produce UTF-8 records with the same number of fields in each row. Use actual tab separators for TSV, quote fields containing delimiters, line breaks or quotes, and double embedded quotes. Keep a cloze deletion on one line or use `<br>` within it with HTML import enabled. For a Basic note, map the first two fields to Front and Back. For a Cloze note, use Text with `{{c1::hidden text}}` and an optional Extra field. Tags, when requested, go in a separate space-separated tags field. Group by note type in separate imports unless the user has configured a note-type field. Omit ordinary column headers and Markdown decoration from import data.

For a combined flashcard and quiz request, extract objectives once and keep each deliverable and JSON payload separate. Use a companion quiz skill when available. When installed alone, provide a compact quiz blueprint, 3–5 diagnostic questions (or fewer for a thin source), an answer key and rationales. For interactive practice, show the question first and defer its answer until the learner attempts it or requests the key. Withhold cards that would reveal answers to pending questions. Honor a request for flashcards at the end of the entire quiz.
