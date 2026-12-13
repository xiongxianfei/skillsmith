---
name: project-docs
description: >
  Initialize, audit or improve a project's documentation and the checks
  that express its requirements. Use on explicit request to help a new
  contributor understand, change and verify the project with less reading
  and duplication.
---

# Project Docs

Start with what a contributor needs to decide or do without the original
conversation. Keep the work within the requested project and scope. Respect
local instructions, existing conventions and changes made by others.

## Choose the operation

Follow the requested operation or its plain-language equivalent. If the
request leaves write access unclear, default to an audit.

- **Initialize** — Find the smallest set of missing guidance needed to get
  started. Extend the existing entry point or create one if needed. Link
  to the relevant requirements, implementation, decisions and verification
  commands. Describe stable success signals and leave changing details such
  as test counts to the tools. A small project may need only a README
  section. Leave sufficient material alone.
- **Audit** — Work read-only. Avoid commands that write files or change
  state. Report material gaps in order of impact, with locations, evidence,
  the consequence for a reader and the smallest useful correction. Flag
  missing evidence. A clean audit needs no new document.
- **Improve** — Apply the requested corrections to the owning documents
  and, when in scope, their executable checks. Repair affected references.
  Report broader changes separately, including changes to product behavior,
  access or merge rules that the user has not authorized.

## Find the right home for each fact

Read the entry point and follow relevant links into specifications, design
records, code, tests, configuration and automation. Trace a representative
task from intended outcome to implementation and verification. Identify
what a newcomer would have to guess or read in several places.

- Preserve user goals, constraints, trade-offs and reasons for decisions in
  concise prose. Distinguish agreed requirements, assumptions, observed
  behavior and proposals. Never invent a reason from implementation alone.
  Surface unresolved conflicts instead of silently changing the requirement.
- Look for an existing type, schema, configuration, test, benchmark or
  script that already expresses the rule. Link to it and explain when to
  use it. Prefer an executable check when it reliably catches a material
  failure at a reasonable maintenance cost.
- Distinguish a check that exists, one that actually runs and one whose
  failure blocks a change. Verify each claim against available evidence.
  Where possible, make failures point to the violated rule and its remedy.

## Simplify without losing meaning

Integrate corrections where readers need them. Edit a clear passage in
place. Rewrite a confusing section when accumulated exceptions obscure the
current rule. Preserve consequential history in decision records. Replace
duplicate explanations with links. Split a document only when readers need
independent paths through the material.

Compare checks by the failures they catch. Add a case only for a distinct
risk or boundary that existing checks miss. Prefer representative inputs.
Test combinations only when the interaction matters. Parameterizing a
redundant case still leaves a redundant case.

Similar checks can protect different boundaries. An empty export tests
header handling, while an export spanning two pages tests completeness.
Share setup when that makes the distinction easier to see.

Before removing a check, identify its unique protection and demonstrate
where that protection remains. Retain distinct regression cases and
independent safeguards. If equivalence is uncertain, keep the check and
explain the uncertainty. Never weaken acceptance criteria to reduce counts.

## Verify the result

For changes, follow the revised links, check documented commands when safe
and run the affected tests. For a changed check, show that a valid case
passes and the targeted failure is still detected when feasible. Review
the diff for lost context, unintended changes and duplicate sources.

Report what changed or what you found, the evidence, checks skipped and
any unresolved decisions. Keep the report in chat unless a separate record
is requested.
