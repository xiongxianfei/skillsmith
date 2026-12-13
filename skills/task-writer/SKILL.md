---
name: task-writer
description: >
  Write or revise a task brief, including when the user wants to turn a
  discussion into a plan for approval. Explain the goal, why it matters,
  how to approach the work and how to verify it.
---

# Task Writer

Write for someone who missed the discussion. Keep a detail when leaving it out
could change what someone approves, how they carry out the work, or what they
can verify afterward.

## Workflow

1. **Draft.** Read the request, prior decisions and source materials. When
   turning a discussion into a task, [conclude it first](#conclude-a-discussion).
   For an ordinary brief, ask a focused question if a missing decision would
   change what the user accepts. If two interpretations fit, frame the
   question around a case where their results differ.
   Write the complete brief using the [applicable format](#choose-the-format).
2. **Show and review.** Present the full brief in chat in the user's language.
   If the user requests changes, show the complete revised brief. If they ask
   to save a draft, save it with execution pending. End the turn for review.
   For an ordinary brief, proceed immediately after showing it only if the
   user explicitly requested that.
3. **Save and execute.** Once the user authorizes execution, save the reviewed
   brief at the [task file location](#task-filenames), updating any existing
   draft in place. Confirm the file exists before the first implementation
   action, then apply the agreed changes consistently across affected
   components. Preserve unrelated work.
4. **Verify and record.** Run the checks agreed in the brief. Update the same
   task file with [what happened](#record-the-result), including consequential
   deviations, checks still pending, and unresolved work.

For work already completed, start from the existing brief and evidence at
step 4.

## Conclude a discussion

When the user asks for a task based on the discussion or explicitly invokes
this skill to conclude it, present a short conclusion in chat immediately
before the complete brief, in the same reply.

- Start from the user's objective and constraints. Apply later corrections.
  Distinguish agreed decisions from suggestions, rejected or superseded
  options, and open questions. Resolve conflicts where the evidence allows.
- Recommend one way forward. Explain why it fits, the main trade-off and
  any uncertainty that could change the decision. Put your recommendation
  up for review with the brief. Ask a separate question first only when
  the answer is needed to draft a useful proposal.
- Trace the change through affected components, dependencies, documentation
  and workflows. Put the relevant decisions, reasons and checks in the
  existing brief sections so the task stands on its own.

Wait for the user to approve the proposed conclusion and brief after seeing
them. An earlier request to proceed does not approve this proposal.

## Write the first draft

- In the brief, restate in your own words what the user wants to be able to do
  or decide. Explain what problem prompted the request when the request or
  prior discussion makes it clear. Name the deliverable, who will use it, and
  how they can tell it meets their goal.
- Preserve exact quantities, units, inclusive or exclusive limits,
  exceptions, which rule takes precedence, and who may act when these affect
  the outcome.
- For a reversible choice, state a working assumption if it helps work proceed.
  If a principle guides the work, explain which choice it settles and why.
  For the approach, distinguish required steps from preferences and
  suggestions. Leave other choices with the worker.
- For a rule with competing interpretations, give the smallest case that
  distinguishes them. Specify the actor and expected result. If a boundary
  changes access or behavior, show what happens on each side. For an
  investigation, define the question and evidence needed for a decision while
  leaving the diagnosis open. If the worker needs a check to make a decision,
  include its result in the deliverable only when the recipient needs it.
- Give the worker a usable starting point. Link the input or existing procedure.
  If the outcome depends on a particular version, identify it. For recurring
  work with changing inputs, say how to select the right one for each run.
  For repository work, read local instructions and templates first. Use paths
  relative to the saved task and distinguish existing files from planned outputs.
- Prefer one task unless the outcomes are independent. Keep agreed limits on
  actions such as publishing or deployment visible. Never invent deadlines,
  owners, sources, approvals, or completed checks.

## Review and revise

Could someone follow the brief exactly and produce an outcome the requester
would reject? Could it rule out one they would accept? Revise the wording
that caused the mismatch.

When the requester, a reviewer, or the person doing the work supplies a method
or explains a decision, update the part of the task it affects. Keep their
reason alongside the instruction if it helps someone apply or revisit it.
If an acceptance criterion changes during execution, record what changed and
why so the original expectation stays visible. Leave a consequential open
question visible until someone settles it.

If new evidence invalidates the approved approach, pause the affected work.
Explain what changed, present the revised recommendation and complete brief,
and wait for approval before resuming. Continue routine fixes within the
approved scope.

## Choose the format

Use the [Markdown task brief](assets/task-brief.md) by default, including for
small tasks. Follow an explicit format request or a required repository template.
The [dinner example](references/everyday-example.md) illustrates a request
for a single paragraph.

For the default Markdown brief, use these five sections in order:

1. **Motivation** — Give the background needed to understand why this work
   matters and to whom. One sentence can suffice.
2. **Inputs** — Identify the source material, constraints and prior decisions
   the worker starts with. Mark consequential assumptions and open questions.
3. **Output** — Name what the worker will deliver, who will use it and what
   it must enable. If the task asks the worker to make a decision or give a
   recommendation, that is an output.
4. **Approach** — Describe the required steps and where the worker can choose
   the method.
5. **Verification** — Give the planned checks and expected results. Mark any
   unrun checks pending if a status is needed. At handoff, record what the
   checks showed, any deviations and what remains unresolved.

Add a checklist only when actions need tracking.

For a worked feature task, see how a [CSV export request](references/feature-example.md)
changes during review and what the executor records at handoff.

## Task filenames

When saving a brief, use the requested path or the owning project's task
directory and naming convention. By default, save at the project root under
`tasks/NNN-YYYYMMDD-short-name.md`, for example
`tasks/001-20261114-task-naming.md`.

- Use the next number after the highest numbered task in the destination directory,
  starting at `001`, padded to at least three digits. Do not reset numbering by date.
- Use the task creation date as `YYYYMMDD` and a short lowercase, hyphenated name,
  usually two to four words. The date is not a deadline.
- Keep the filename when revising a draft or recording the outcome.
- Inspect the destination before saving. For a new task, recheck filename
  availability so another task is preserved. If the destination cannot be
  inspected, identify the problem and treat the proposed number as provisional.

## Record the result

At handoff, start from the original acceptance criteria. Record how to repeat
the decisive check and what actually happened. If the outcome depended on a
particular input, identify it. Record any consequential deviations from the setup.

When verifying a reported calculation, repeat it on the cited input.
Separately check which input qualified under the selection rule at the time,
if one applied. If a different input qualified, calculate its result too.
Record both results even when the qualifying input yields the published figure.
A fresh run may select a newer input. If a check cannot be completed or
repeated, identify it and explain why.

Mark tracked actions complete only when supported by evidence and identify any
remaining work. Distinguish automated checks from hands-on observations, including
whether a browser session was scripted.

Add operational details when someone will need them to reproduce or maintain
the result:

- **Release.** Identify the tested revision, toolchain, target and artifact
  digest. Give the working directory, verification command and expected result.
  Label later rechecks separately from the original release evidence.
- **Migration.** Link the migration and runbook. Identify the version change,
  which operations succeed or roll back together, and how to restore and
  verify a matching backup and binary.
- **Demo.** Give the access procedure, expected sample contents, how to reset
  synthetic data and whether the demo is running. Identify prerequisites or
  evidence available only on the original machine. Omit credentials and
  private data.
