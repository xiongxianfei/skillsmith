---
name: task-writer
description: >
  Write and revise task briefs that explain the intended outcome, why it
  matters, which principles guide decisions, and how to carry out the work
  and verify the result.
---

# Task Writer

Write for someone who missed the discussion. Keep a detail when leaving it out
could change what someone approves, how they carry out the work, or what they
can verify afterward.

## Write the task before executing it

For upcoming work, read enough context to write the brief. State the outcome,
the decisions that affect it, and the check that will show it is complete.
Deliver the brief in the user's language before taking the first action that
implements it. Use Markdown in chat by default. If the user asks for a file,
save it at the requested location and confirm it exists before starting work.

If the user asks only for a task, finish with the brief. If they ask for both
the task and its execution, proceed from the delivered brief. If they ask to
see the draft first, show it and wait for their review.

## Write the first draft

- Name the deliverable, who will use it, and how they can tell it is complete.
  When the purpose is known, say what the result will help that person do or
  decide. Preserve exact quantities, units, inclusive or exclusive limits,
  exceptions, which rule takes precedence, and who may act when these affect
  the outcome.
- Use the request, prior decisions and accessible source materials. Ask one
  focused question if a missing decision changes what the user would accept.
  For a reversible choice, state a working assumption if it helps work proceed.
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

## Choose the format

Follow the user's or repository's template, including required headings.
When the format is open, a short paragraph can carry the deliverable,
constraints and completion check, as in the [dinner example](references/everyday-example.md).
For a longer handoff or a request for a template, use the
[Markdown task brief](assets/task-brief.md). Keep the headings that help the reader.
Include **Background** when prior events or decisions need explaining. Fold a
sentence of context into **Outcome and purpose** when that suffices. Add a
checklist when actions need tracking. Fill in the planned check while drafting
and the observed result after execution. If a required field needs a status
before work starts, mark it pending.

For a worked feature task, see how a [CSV export request](references/feature-example.md)
changes during review and what the executor records at handoff.

## Task filenames

For repository task drafts, suggest a filename without creating a file. Follow
existing directory and naming conventions first; otherwise use
`tasks/NNN-YYYYMMDD-short-name.md`, for example
`tasks/001-20261114-task-naming.md`.

- Use the next number after the highest numbered task in the destination directory,
  starting at `001`, padded to at least three digits. Do not reset numbering by date.
- Use the task creation date as `YYYYMMDD` and a short lowercase, hyphenated name,
  usually two to four words. The date is not a deadline.
- Preserve existing task filenames when updating content or status. Do not rename
  old tasks merely to adopt this convention.
- Before an authorized save, inspect the destination and recheck filename availability;
  never overwrite another task. If the destination cannot be inspected, label the
  proposed number provisional. Create `tasks/` only when saving is authorized.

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
