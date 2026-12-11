# Comparison workbook

When a sheet is requested, use one sheet per item type. Columns: `Model | Row | <attribute 1> | <attribute 2> | ... | Total`, then optional `Source` and `Verified`. The `Row` column lets the user filter. Three header rows, then two rows per model:

| Model | Row | Shape | Weight (g) | Total |
|---|---|---|---|---|
| Header | Weight | 3 | 2 | |
| Header | Options | Symmetrical / Right-handed / Left-handed | <50 / 50–60 / >60–70 / >70 | |
| Header | Option score | 4 / 5 / 1 | 2 / 5 / 4 / 0 | |
| Model A | Value | Symmetrical | 58 | |
| Model A | Score | 4 | 5 | 22 (88%) |

Numbers above illustrate the format; they are not defaults. The interval `>60–70` means greater than 60 and at most 70.

- **Weight row:** user-provided or adopted importance weights. Negative weights remain allowed under the existing contract.
- **Options row:** mutually exclusive choices separated by ` / `; numeric ranges cover every realistic value.
- **Option score row:** user-provided or adopted scores in Options order, usually 0–5. `X` means reject when a model's value matches that option. Do not invent exclusions or preset Must/Prefer scores.
- **Value row:** raw facts, with unknowns blank and sources and verification status recorded.
- **Score row:** look up each Value using Options and Option score. Show `Total` only on Score rows. Apply the [candidate scoring rules](../SKILL.md#optional-candidate-comparison) for totals, rejection, incomplete inputs and percentage eligibility. The example total is `3 × 4 + 2 × 5 = 22` out of 25.

## Building the file

Preserve the layout above: an Excel table with filterable `Row`, highlighted Option score cells, and Score lookups (for example `INDEX`/`MATCH` with `TEXTSPLIT` or helper ranges). Use exact matches for labels. For numeric ranges, compare values with the lower and upper bounds, including their endpoint rules. Test each boundary and a fractional input. Use `SUMPRODUCT(weights, scores)` for numeric totals, with guards for rejection, missing inputs and unresolved normalization. Keep suggestion/adoption status explicit alongside the sheet without changing its core layout. Do not claim file creation or tracker updates that did not occur.
