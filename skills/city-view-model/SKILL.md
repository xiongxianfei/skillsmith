---
name: city-view-model
description: Organize a city into a reusable profile or linked workbook covering places, food, culture, geography and timing. Use scenario views to illustrate how those records fit together.
---

# 5+1 City View Model

Describe a city through six views, each answering one question, all built from a small set of linked tables. The method borrows the idea of 4+1 architecture views: choose views by what people need to know, then use scenarios to test them.

## Views

| View | Question | Table |
|---|---|---|
| Place | What is there? | Places |
| Taste | What do I eat and drink? | Food |
| Culture | Why does it matter? | Culture |
| Space | Where is it? | Places (Area, Latitude, Longitude) |
| Time | When should I go? | Weather, plus Season and Best time columns |
| Scenarios (+1) | How do I use it all? | Scenarios |

See the [view definitions](references/views.md). Do not add views unless a scenario cannot be answered with these. Optional later views: Practical (money, language, transport, etiquette) and Costs.

## Workflow

1. **Scope.** Use the supplied city, trip purpose and interests. Ask about missing context only when it changes which records to collect.
2. **Collect items.** List places and food, then check for gaps with the user (for example drinks, sweets, workshops, markets).
3. **Build tables.** Use the [tables and ID relationships](references/tables.md). One row per item, unique IDs, tables linked by ID, never by retyped names.
4. **Score.** Record a traveler’s 1–5 priority score, or label a suggested score with its assumptions. Keep an undecided score blank. Preserve any imported research score, scale, source and ID separately.
5. **Visualize when requested.** Choose a [picture or one-page layout](references/pictures.md) that answers the reader’s question. Derive it from the tables and plot only places with sourced coordinates.
6. **Test with scenarios.** Write illustrative trips (for example "4-day first visit", "Food lover day"). Check each stop against its linked record. Illustrative scenarios test coverage. A feasible itinerary also needs verified opening hours, transfer times and commitments.

## Output defaults

- One Excel workbook named `City_City_Views.xlsx` (for example `Samarkand_City_Views.xlsx`), one sheet per table, plus an optional "Read me" sheet first. Use available spreadsheet tools. If file creation is unavailable, provide the linked tables and identify the missing workbook.
- Use the user’s destination and naming convention for the workbook and any requested exports.
- If the user asks for the one-page picture, build it from the tables and keep colors consistent: Must red, Nice amber, Optional gray.

## Rules

- Use the five core data sheets. Include Costs, a Read me sheet or a relationship table only when needed.
- Prices, hours, seasons and other changing facts should be checked with current sources, and the check date recorded.
- Leave missing numeric fields blank. Use Notes for missing evidence or verification dates.
