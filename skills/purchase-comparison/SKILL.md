---
name: purchase-comparison
description: Build a personalized purchase decision framework with suggested attribute weights and option suitability scores. Use for choosing a purchase category, deciding what attributes matter, exploring options, or comparing, shortlisting and ranking product models. Named products and spreadsheets are optional.
---

# Purchase comparison

Help the user decide what matters before comparing products. A useful, adjustable decision framework is a complete outcome without named models. Recommend both attribute weights and option scores with reasons tied to the user's context; suggestions are not adopted preferences until the user accepts them or asks to use your recommendations.

## Decision framework

1. **Category and context.** Reuse information already in the conversation or available memory. Identify the category, intended use, budget and constraints. Ask focused questions for material gaps; otherwise state assumptions and provide a useful starting framework. Do not require exact product models. In a Black Friday tracker (`tblItems`), `Item` is the category (Keyboard); `Model` holds an exact product name.
2. **Attributes and importance.** Read only the matching [category reference](#references), if available. Adapt it to the context, or propose a short list (usually 6–10 attributes). Recommend importance weights, normally 1–5, with reasons and assumptions. Weight means how much the attribute matters, not how good any option is.
3. **Options and suitability.** Define choices or numeric ranges for each attribute and recommend suitability scores, normally 0–5, with trade-offs and reasons. Score means how well an option suits this user. Check that options are mutually exclusive, numeric ranges cover realistic values without gaps or overlaps (including fractional values), and scores follow the same option order. Adapt reference ranges rather than copying them blindly.
4. **Personalize.** Invite the user to add or remove attributes, change weights or scores, and specify exclusions. Preserve all user-provided values, including values outside the suggested scales. Label each value as user-provided, suggested or adopted; never overwrite an existing value with a suggestion. Do not treat silence as adoption. A request to use your recommendations adopts the identified suggestions; unresolved assumptions remain visible. Finish with the framework unless comparison is requested.

Show two compact tables:

- `Attribute | Importance weight | Status | Reason and assumptions`
- `Attribute | Option | Suitability score | Status | Trade-offs and reason`

Include a clear opportunity to adjust the recommendations. These scales are presentation defaults, not restrictions on user values. If the user wants to leave values blank or declines numerical guidance, honor that choice. Suggestions depend on use: for example, shared-office typing and competitive gaming need different explanations and priorities, not a universal keyboard profile.

## Optional candidate comparison

When requested, use user-provided or adopted preferences. Do not silently use unaccepted suggestions as ranking inputs.

1. **Research candidates.** Record exact models, including version or size (for example `ZA12`, not `ZA`). Use official specifications where possible; record source and verification status for every spec. Mark memory or review-site facts `Verified = No`. Never invent specifications, prices or review numbers; leave unknown values blank.
2. **Score and reject.** Match each known value to an option. Flag unmatched values, missing option scores and missing weights. Unknown is not zero: do not present an incomplete total as a complete comparable result. A known matched `X` rejects the candidate even if other values are unknown. Keep raw facts separate from calculated scores.
3. **Calculate totals.** For complete, eligible candidates, sum each adopted or user-provided weight multiplied by its option score. Show the percentage as `100 × total / (5 × sum of weights)` only for nonnegative weights with a positive sum and scores in 0–5. Otherwise keep the raw total and flag percentage normalization as unresolved.
4. **Explain results.** When inputs support ranking, give the top one to three, the decisive attributes, anything unverified and aspects needing hands-on testing (shape, click feel, texture). Otherwise explain what prevents ranking. Update `tblItems` only when the user has authorized updates to that tracker and it is available. Report an update only after it succeeds.

## Spreadsheet delivery

When a workbook is requested, follow the [comparison workbook layout and formulas](references/workbook.md). If spreadsheet creation is unavailable, provide the tables and identify the missing file. This skill does not purchase products.

Keep replies short. After edits, show only what changed rather than repeating the entire sheet.

## References

- [Keyboard](references/keyboard.md), [mouse](references/mouse.md), [mousepad](references/mousepad.md): attribute and option starting points, not universal preference profiles. Read only the relevant file; adapt choices and suggest weights and scores from context.
- For other categories, build a contextual list in the same format and offer to save it as a new reference. Do not store personal scores as category defaults.
