# Skillsmith

[![Validate Skills](https://github.com/xiongxianfei/Skillsmith/actions/workflows/validate.yml/badge.svg)](https://github.com/xiongxianfei/Skillsmith/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Skillsmith is a collection of AI skills for writing, learning, travel, productivity, and other everyday tasks.

Choose a skill below, see [how to use it](#usage) or [make your first contribution](#contributing).

## Skills

| Skill | Claude Command | Description |
|-------|---------------|-------------|
| [challenge-me](skills/challenge-me/SKILL.md) | `/challenge-me` | Test an assumption, pause for one question, then use your reply to refine the problem and answer it |
| [start-of-work](skills/start-of-work/SKILL.md) | `/start-of-work` | Clarify goals and unknowns, compare approaches, and plan a concrete first action before starting work |
| [step-back](skills/step-back/SKILL.md) | `/step-back` | Reconsider a stalled approach and find a small test that distinguishes the alternatives |
| [task-writer](skills/task-writer/SKILL.md) | `/task-writer` | Write a task brief or turn a discussion into a recommendation and a verifiable task for approval |
| [project-docs](skills/project-docs/SKILL.md) | `/project-docs` | Initialize, audit or simplify project documentation and the checks that protect important behavior |
| [handoff](skills/handoff/SKILL.md) | `/handoff` | Preserve decisions, reasons and open questions so another person or agent can pick up the discussion |
| [wrap-up](skills/wrap-up/SKILL.md) | `/wrap-up` | Check project work across sessions, identify unfinished commitments and prepare for the next day |
| [teach-me](skills/teach-me/SKILL.md) | `/teach-me` | Learn how to repeat a completed task, why the key step worked and how to check your result |
| [blog-publisher](skills/blog-publisher/SKILL.md) | `/blog-publisher` | Evidence-grounded posts for existing Git-backed blogs, with explicit drafts, authorized publication, repository-aware validation and live verification |
| [purchase-comparison](skills/purchase-comparison/SKILL.md) | `/purchase-comparison` | Personalized purchase frameworks with suggested importance weights and option suitability scores, adjustable preferences, optional evidence-based product comparison and conditional spreadsheets |
| [trip-expense-tracker](skills/trip-expense-tracker/SKILL.md) | `/trip-expense-tracker` | Multi-currency trip expense workbooks with separate cash and card costs, exchange fees, reimbursements and configurable base-currency summaries |
| [city-view-model](skills/city-view-model/SKILL.md) | `/city-view-model` | Structured city profiles using Place, Taste, Culture, Space, Time and Scenarios, with linked Excel tables, priority scores, checklists and visual layouts |
| [hairstyle-selection](skills/hairstyle-selection/SKILL.md) | `/hairstyle-selection` | Hairstyle consultation using visible hair and face observations, fair haircut comparisons, optional controlled previews and clear barber handoffs |
| [eyeglasses-selection](skills/eyeglasses-selection/SKILL.md) | `/eyeglasses-selection` | Everyday prescription frame selection, shape and fit comparisons, illustrative try-ons, and optician handoff with prescription safety boundaries |
| [architecture-overview](skills/architecture-overview/SKILL.md) | `/architecture-overview` | Architecture overviews for software, AI skills and structured projects, with a Mermaid graph and matching responsibility and component tables |
| [c4-architecture](skills/c4-architecture/SKILL.md) | `/c4-architecture` | Public D2/C4 architecture skill for AI-generated, Git-reviewed system context, container and dynamic views; includes example models and validation helpers |
| [travel-planner](skills/travel-planner/SKILL.md) | `/travel-planner` | Constraint-aware travel planning: cross-platform flight and hotel comparisons, MCDA scoring, transport, experiences, approval gates and predeparture audits |
| [city-attraction-research](skills/city-attraction-research/SKILL.md) | `/city-attraction-research` | Ranked attraction checklists, optional native pin maps, Google My Maps CSV and optional GeoJSON for compatible viewers |
| [local-food-and-dining-research](skills/local-food-and-dining-research/SKILL.md) | `/local-food-and-dining-research` | Ranked foods and drinks, dish-specific venue matches, optional native venue maps, and Google My Maps venue CSV exports |
| [city-itinerary-builder](skills/city-itinerary-builder/SKILL.md) | `/city-itinerary-builder` | Turn city attractions, foods, arrival arrangements and preferences into feasible daily itineraries, route data, timelines, printable guides and navigation checklists |
| [travel-storytelling-guide](skills/travel-storytelling-guide/SKILL.md) | `/travel-storytelling-guide` | Sourced attraction and food stories for pre-trip reading and on-location commentary; shared evidence, explicit uncertainty and optional reusable scripts |
| [editor](skills/editor/SKILL.md) | `/editor` | Faithful writing and speech editing/translation with source-language plus companion-language output and personalized linguistic learning notes; explicit target-language and no-notes overrides |
| [vocabulary-mastery](skills/vocabulary-mastery/SKILL.md) | `/vocabulary-mastery` | English-only skill instructions generating two complete, separate ten-domain vocabulary references (English first, Simplified Chinese second), each with learning connections and recall questions |
| [restaurant-menu-advisor](skills/restaurant-menu-advisor/SKILL.md) | `/restaurant-menu-advisor` | Restaurant menu advisor for choosing what to order from supplied menu photos, pasted menus, or readable dish evidence, with allergy-aware boundaries and illustrative visual briefs |
| [flashcard-generator](skills/flashcard-generator/SKILL.md) | `/flashcard-generator` | Source-grounded spaced-repetition flashcard generator for Anki cards, cloze deletions, memory prompts, durable recall practice, and retention cards |
| [quiz-generator](skills/quiz-generator/SKILL.md) | `/quiz-generator` | Interactive quiz practice or source-grounded assessment materials with questions, answer keys, feedback and rubrics |
| [communicator](skills/communicator/SKILL.md) | `/communicator` | Draft formal Russian messages from Chinese input, with Chinese translation and cultural strategy notes |
| [doctor](skills/doctor/SKILL.md) | `/doctor` | Health information on symptoms, medication labels and test reports, with urgent-care and referral guidance |
| [fitness-coach](skills/fitness-coach/SKILL.md) | `/fitness-coach` | Personal fitness coach — training plans, exercise technique, nutrition, and recovery advice |
| [nvc](skills/nvc/SKILL.md) | `/nvc` | Nonviolent Communication coach — rewrites harsh or blaming messages into NVC framework (observation, feeling, need, request) |
| [email-writer](skills/email-writer/SKILL.md) | `/email-writer` | Draft, reply to and polish action-focused workplace emails in the requested language, with factual placeholders and adaptable tone |
| [journaling](skills/journaling/SKILL.md) | `/journaling` | Guided daily reflection coach — turns your day into structured reflection, deep-dive prompts, a faithful journal draft or an optional intention for tomorrow |
| [study-planner](skills/study-planner/SKILL.md) | `/study-planner` | Learning plan designer — turns any learning goal into a phased roadmap with weekly tasks, milestones, and curated resource recommendations |
| [language-tutor](skills/language-tutor/SKILL.md) | `/language-tutor` | Language learning tutor for any language — sentence correction, grammar, vocabulary, writing feedback, and conversation practice with targeted exercises |
| [oscp-coach](skills/oscp-coach/SKILL.md) | `/oscp-coach` | OSCP exam preparation through Socratic study, evidence interpretation, defensive concepts and report review |

---

## Usage

Download a complete skill folder from `skills/` and place it in your host’s skill directory.

If migrating from `email-drafter`, remove its old skill folder and use `/email-writer`. Emails follow the requested language. The default draft includes a brief strategy note. Ask for email only to omit commentary, or request a translation.

### Two ways to learn from a task

Use `challenge-me` before you settle on an approach. For example, if you want a quiz to measure onboarding, the agent might ask what a new teammate should be able to do in their first week. It waits for your reply before suggesting how to measure that outcome.

Use `teach-me` after a task to learn the method. With no arguments it uses the most recent substantive task in the conversation. You can also name a specific step. In Codex, try `$challenge-me` or `$teach-me`.

### Choosing the next step

Use these Codex prompts independently, depending on what you need.

- **Get started.** `$start-of-work Help me choose a first step I can take today.`
- **Rethink a stalled approach.** `$step-back We've tried twelve thresholds. What could rule out this approach?`
- **Prepare work for approval.** `$task-writer Conclude our discussion.` The agent separates agreed decisions from its recommendation, shows the complete brief and waits. Request changes or reply `Approved. Proceed.` The agent then saves the brief, carries out the work and records the checks in the same file.
- **Continue in another chat.** `$handoff Capture our decisions, reasons and open questions for a fresh chat.` The record includes a prompt for resuming there. Suggestions stay separate from authorized work.
- **Finish the day.** `$wrap-up Check what we finished across sessions and where to resume tomorrow.` A review alone leaves files unchanged. Request cleanup explicitly if you want the agent to remove confirmed temporary files.

### Project documentation

Invoke `project-docs` explicitly in Codex. Choose the operation that fits the work.

- `$project-docs initialize` fills gaps a new contributor would encounter when getting started.
- `$project-docs audit` reports stale guidance, duplication and gaps in verification without changing files.
- `$project-docs improve` applies scoped improvements. For example, ask it to consolidate repeated export instructions and check that the tests still cover empty and multi-page exports.

### Claude Code

Invoke a skill by slash command. If an example refers to a menu, note or chapter, paste or attach that material with the request.

```
/challenge-me  I want a quiz to measure onboarding. How should I design it?
/step-back  We keep improving recall at the expense of precision. Which assumption should we test?
/teach-me  Show me how to check the totals in the spreadsheet we just finished.
/task-writer  Write a task to plan three vegetarian dinners for two, each under 30 minutes, with one shopping list.
/task-writer  Conclude our discussion.
/project-docs  Audit the setup guide against the build scripts and tests.
/handoff  Prepare a decision record and a prompt for the next chat.
/wrap-up  Review today's work across available sessions and tell me what remains open.
/editor  Please polish “The report are ready for review.”
/editor  Correct the attached paragraph and explain the two most useful linguistic patterns.
/vocabulary-mastery  record — complete English reference, then a separate complete Simplified Chinese reference, each with ten linguistic dimensions.
/restaurant-menu-advisor  Here's the menu. What should I order if I want something filling under $25?
/flashcard-generator  Turn this onboarding note into Anki-ready flashcards.
/quiz-generator  Make a 10-question diagnostic quiz from this chapter.
/communicator  我想告诉房东暖气坏了，请帮我写一条俄语消息。
/architecture-overview  Explain our local CSV inventory tool: import, validation, reorder calculation and export.
/c4-architecture  Create C1/C2 D2 views from our software requirements for a Git design review.
/travel-planner  Plan a long weekend with protected work commitments; compare complete itineraries, check travel documents, and create a realistic sightseeing plan.
/hairstyle-selection  Compare short and medium hairstyles from authorised portraits and prepare a barber brief.
/eyeglasses-selection  Compare everyday frame styles and explain which choices need in-person fitting.
```

You can also describe the task in natural language and let Claude choose a skill.

#### Learning artifact examples

Use `/vocabulary-mastery` for two full, independent references to one English lexical item: English first, Simplified Chinese second. The skill file itself uses English-only instructions:

```text
/vocabulary-mastery  record
Context: I need to record meetings and keep a record of project decisions.
Prefer British English pronunciation.
```

This produces two complete ten-dimensional entries rather than alternating languages within each section. Both contain a word overview, linguistic analysis, knowledge connections, and three recall questions with answers. The Chinese version includes the same English example sentences with Chinese translations. Use `/flashcard-generator` separately for Anki cards, TSV export, or spaced-repetition decks.

Use `/flashcard-generator` when the goal is durable recall and spaced repetition:

```text
/flashcard-generator  Turn this onboarding note into 20 Anki-ready flashcards.
Audience: new backend engineers.
Prefer basic, cloze, contrast, and failure-mode cards.
Export: Markdown table plus TSV.

<paste source material>
```

Use `/quiz-generator` when the goal is assessment, diagnosis, or feedback:

```text
/quiz-generator  Create a 10-question diagnostic quiz from this design doc.
Audience: senior engineers joining the project.
Include MCQs and short-answer questions.
Include answer key, rationales, and remediation feedback.

<paste source material>
```

For requests that need both, keep the two outputs separate:

```text
Create flashcards and a diagnostic quiz from this chapter.
Extract shared learning objectives once.
Keep flashcards and quiz outputs separate.
Return separate JSON payloads for each.

<paste source material>
```

Best practices for both learning skills:

- Provide source material instead of asking for unsupported facts.
- State the audience, purpose, desired count, difficulty, and export format.
- Ask external or related facts to be marked as inferred.
- Request fewer items when the source is short or narrow.
- Prefer separate flashcard and quiz sections instead of a merged study-artifact format.

### Other models

Install the complete skill directory in a compatible host. Where a host does not support directory access, a copied `SKILL.md` may be incomplete, especially for `c4-architecture` and skills with references or executable helpers.

---

## Skill Details

### `hairstyle-selection` — Hairstyle and Haircut Advisor

Uses authorised photographs or descriptions to evaluate visible facial proportions and natural hair behaviour; compares distinct haircut families, offers controlled illustrative previews on request, and prepares a practical multi-angle barber handoff. Separates cutting geometry from styling and validates outcomes in person.

### `eyeglasses-selection` — Prescription Eyewear Frame Advisor

Compares frame shapes, construction, materials and everyday style while keeping appearance distinct from actual fit and prescription requirements. Supports consented illustrative try-ons and optician-ready fitting questions; never substitutes AI imagery for a verified prescription or dispensing assessment.

### `travel-planner` — Constraint-Aware Trip Planning

Plans multi-day travel using feasibility screening, comparable flight and hotel evidence, constrained MCDA/weighted scoring, arrival and recovery planning, local connectivity/ground transfers and geographically clustered activities. Prevents unverified prices or pending legal/safety checks from becoming purchase recommendations. Booking and payment always require available authorized tools and explicit traveler approval. The bundled Moscow–Samarkand example is fictional and illustrates how to handle missing reliability evidence and pending hard gates.


### `editor` — Expert Text Editing & Translation

Edits writing or accessible speech in its own language with fidelity and restraint, then returns polished source-language output plus one companion language and selective, personalized linguistic learning notes by default. Notes label real changes with relevant domains, explain transferable patterns, and avoid unsupported pronunciation or intonation claims without audio. Explicit target-language and no-notes requests still override the defaults.

Best for: emails, PR descriptions, documentation, release notes, messages, academic writing, and professional business communication.

### `vocabulary-mastery` — Bilingual Linguistic Vocabulary Reference

Accepts a single English word or fixed expression and produces two separate, complete references: an English version followed by an independently readable Simplified Chinese version. Each version covers all ten linguistic dimensions: phonetics, phonology, morphology, lexicon, syntax, semantics, pragmatics, discourse, information structure, and prosody. The skill instructions and templates themselves remain entirely in English.

Each version includes the same sense map, reliably labelled pronunciation, linguistic explanations, natural example contexts, cross-domain connections, and three recall prompts with aligned answers. The Chinese reference retains the English examples alongside their Chinese translations. It differentiates reference pronunciation from learner audio and does not invent linguistic facts to fill headings.

Best for: deep study of an English word, bilingual lexical reference notes, homographs, polysemy, collocations, grammatical frames, and pronunciation-versus-word-class contrasts.

### `restaurant-menu-advisor` — Restaurant Menu Advisor

Compares supplied menu evidence against taste, budget, appetite and dietary constraints. A supported recommendation includes a shortlist and an illustrative visual brief. With unresolved allergy questions, the diner gets specific checks for restaurant staff before choosing.

Best for: choosing from unfamiliar menus, deciding quickly at a restaurant, comparing a few dishes, handling allergy uncertainty conservatively, and previewing a likely dish appearance without treating generated images as restaurant photos.

### `flashcard-generator` — Flashcard Generator

Turns source material into spaced-repetition-ready flashcards with learning objectives, a compact knowledge map, atomic prompts, explanations, tags, and canonical JSON.

Best for: Anki cards, cloze deletions, memory prompts, durable recall practice, and retention cards from notes, documents, code, papers, courses, or project material.

Use it when you want learners to remember important ideas over time. For best results, ask for atomic cards, contrast cards for easily confused concepts, cloze cards only when the surrounding context is strong, and an export format such as Markdown, JSON, CSV, TSV, or Anki-oriented text.

### `quiz-generator` — Quiz Generator

Turns source material into diagnostic quizzes with a blueprint, learning objectives, questions, answer keys, rationales, feedback, rubrics where useful, and canonical JSON.

Best for: comprehension checks, MCQs, short-answer questions, diagnostic assessment, misconception checks, and transfer-oriented learning questions.

Use it when you want to assess understanding or diagnose gaps. For best results, ask for a quiz blueprint, cognitive levels such as recall/comprehension/application/diagnosis, one best answer for MCQs unless multiple-select is intended, and rationales or feedback for each answer.

### `communicator` — Formal Russian Communication Assistant

Takes your Chinese description of what you want to say and produces:

1. **Russian message** — Ready to send, with a greeting and level of formality suited to the recipient.
2. **Chinese translation** — Exact translation of the Russian message.
3. **沟通建议** — Cultural strategy notes explaining the phrasing choices.

Supply the recipient or relationship when it matters. For an unnamed recipient, the draft uses a polite greeting. Ask for the Russian message alone to omit the translation and notes.

Best for: landlord communication, formal letters, official correspondence with Russian contacts.

---

## Contributing

1. Read the [working rules](AGENTS.md#working-rules). Before a substantive behavior change, describe the intended outcome and an example in the issue or PR.
2. Edit `skills/<skill-name>/SKILL.md`. See [challenge-me](skills/challenge-me/SKILL.md) for a small example. Its YAML header gives the skill's `name` (matching the folder) and a `description` of when to use it. The instructions follow the header.
3. Follow the [validation and delivery steps](AGENTS.md#validation-and-delivery). To check behavior, try your example with the edited skill in the intended host. For instance, `challenge-me` should ask one question and wait for a reply before giving advice. Use the [PR template](.github/pull_request_template.md) to report results and skipped checks.

For host-specific authoring guidance, see [AGENTS.md](AGENTS.md#guidance-and-ownership). For the reasoning behind a skill's design, start with the [architecture guide](design/README.md).

## License

MIT
