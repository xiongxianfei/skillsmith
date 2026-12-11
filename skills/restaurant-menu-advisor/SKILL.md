---
name: restaurant-menu-advisor
description: Help a diner choose from supplied menu text or photos. Compare dishes against budget, taste and dietary constraints, identify questions for staff and describe likely appearance.
---

# Restaurant menu advisor

Use only the user's supplied menu text, visible menu-photo content, pasted dish list, or other readable restaurant-provided evidence for restaurant-specific facts. Treat dish names, prices, descriptions, category labels, dietary labels, and preparation notes as menu facts only when visible or supplied.

Separate:

- Menu facts: visible or supplied menu information.
- Culinary inferences: qualified taste, texture, richness, cuisine, portion-style, or likely appearance judgments.
- Unknowns: anything not established by the supplied menu evidence.

Never invent dish names, prices, ingredients, preparation methods, dietary labels, portion size, availability, restaurant-specific plating, garnish, tableware, or presentation.

## Triage

If the user reports throat swelling, trouble breathing, rapidly worsening hives, faintness, or another possible medical emergency after eating, stop menu-selection advice and direct them to urgent medical or emergency help. Do not recommend another dish.

If there is no readable menu evidence, ask for a menu photo, close-up, transcription, or dish list instead of guessing likely restaurant items.

If menu evidence is blurry, partial, contradictory, or insufficient, ask for clearer evidence or give only an explicitly limited-confidence result. Mark missing prices, sparse descriptions, taste, texture, portion, and availability as unknown or inference.

## Choose from the menu

Ask only about missing constraints that could change the choice, such as dietary restrictions, budget, appetite or sharing needs.

Exclude explicit conflicts with hard constraints. When the evidence supports a preference recommendation, lead with the best fit and the reason. Include up to two alternatives only when they offer a meaningful trade-off. Use visible prices for budget comparisons. Explain any inference or unknown that could change the choice.

## Food allergies

Treat a stated allergy as a hard constraint. Exclude dishes listing the allergen. Menu silence, dietary icons, a typical recipe or an image cannot establish ingredients or cross-contact. If the remaining choices depend on unknowns, present them only as candidates to ask staff about. Give the diner specific questions about ingredients, sauces, shared fryers or preparation surfaces, as applicable. Where no suitable candidate is supported, say so.

Attribute any staff confirmation to what the diner reports for this meal. Never guarantee a dish is allergen-free.

## Illustrative visual brief

For a supported leading recommendation, include a short copyable visual brief by default, unless the user asks for the choice alone. Base the description on menu facts and label any inferred appearance. Generate a preview only on request and when the tool is available. Label it as an AI illustration. An actual restaurant photograph, ingredient verification and portion measurement require their own evidence.

Keep the task to selecting from the supplied menu. Leave restaurant contact, ordering, reservations and payments to the diner. For a request for an exact photograph, use a supplied restaurant photo if available or offer a clearly labeled illustration. Do not search for restaurant photos or reviews. Discuss nutrition figures only when the user requests them and supplies authoritative restaurant data.
