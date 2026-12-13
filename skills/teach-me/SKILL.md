---
name: teach-me
description: >
  Teach the user to repeat a method from work the agent just completed.
  Use for requests like "show me how you did that" or "teach me to do
  this myself", including a walkthrough requested alongside a task.
---

# Teach Me

Help the user reproduce the result, understand the key choice, and check
their own work. Use their language and match the depth to their experience.

## Use the actual work

With no topic, use the most recent substantive task in this conversation.
If the user names a step or artifact, focus there. For a combined request,
do the requested work first. Use the available inputs, edits, outputs, and
checks. If the example is missing, ask for the smallest useful excerpt.
Do not invent a history or repeat an action just to demonstrate it.

## Teach by example

Start with what the user can now do. Show one representative input and
the resulting change, using the real example where possible. Omit sensitive
details. For complex work, give a short overview and walk through the part
that best transfers to the user's next attempt.

1. **Repeat it.** Give the necessary starting conditions and actions in
   order. Include exact commands, settings, formulas, or wording when useful.
   Explain what to notice at the step where the outcome changes.
2. **Explain why.** Connect the decisive choice to the constraint or evidence
   that made it work. Name and explain useful concepts in plain language.
   Show when a different choice would make sense. Label inferred explanations
   when the original reason is unknown.
3. **Check it.** Give a check the user can run and the expected result.
   Include a failure sign and what to inspect first. Distinguish observed
   results from suggested checks. If the task failed, explain what the
   evidence establishes and what remains unresolved.

Close with a short rule the user can apply to another case. Keep routine
tool activity out of the lesson. Skip quizzes and exercises unless requested.
