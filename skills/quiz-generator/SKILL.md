---
name: quiz-generator
description: Create a source-grounded diagnostic quiz or run it interactively. Use for assessment questions, comprehension checks, answer keys, feedback and rubrics.
---

# Quiz generator

Start with the source, audience and learning objectives. If the requested source is missing or unreadable, ask for it before drafting the quiz. Sketch the concepts, prerequisites and likely misconceptions. Match each question to one objective and choose a difficulty and format that test it. Include application or transfer where the source supports it. By default, aim for 7–10 varied items for a general professional learner. A thin source may support fewer.

## Write and check the items

- Give each question enough context to answer. Use one best answer for a multiple-choice question unless multiple selection is explicit. Use plausible distractors, and explain why each option is right or wrong in the key.
- Include an answer and actionable feedback for each item. Explain non-MCQ answers or scoring criteria in the feedback. Check for ambiguity, duplication and hidden assumptions.
- Record a source reference for each item in the key. During practice, defer any source excerpt that reveals the answer. Mark additional context as `inferred` only when the user requests it. Do not invent evidence or promise a high-stakes outcome.
- Use the [question quality guide](references/question-quality.md) to choose item types and revise weak questions.

## Deliver the requested mode

**Interactive practice.** Present the next question and, if applicable, options without correctness indicators. Wait for the learner's answer before giving feedback on that item. Defer answer keys, rationales, answer-bearing flashcards and keyed JSON for remaining items until the learner finishes or asks to reveal them.

**Authoring or export.** By default, provide a Markdown blueprint, learning objectives, a compact knowledge map, the questions and keyed feedback, plus canonical JSON. Build the blueprint counts from the final questions. Follow an explicit request for only one format or a learner-facing version. For canonical JSON, follow the [quiz schema](schemas/quiz-item.schema.json), including answers and option-level rationales. A learner-only export omits the key and is a different representation.

**Combined request.** Extract objectives and map the source once. Deliver separate quiz and flashcard sections and separate JSON payloads when JSON is requested or included by default. Use a companion flashcard skill if available. When installed alone, provide a compact companion deck of 3–5 atomic prompts with answers (or fewer when the source is thin), and respect interactive timing.
