# City Itinerary Builder — input and canonical record

## Independent inputs

The skill accepts (a) user-supplied arrival/departure/hotel/commitment details and (b) attraction and food inventories from any credible source. Structured files are optional; a pasted checklist can be normalized into the canonical JSON model. Do not require sibling skill installation.

Research records should provide **stable IDs, a full descriptive primary category, priority/score, place identity, source evidence, estimated visit duration**, and verification status. Food-to-venue records should additionally provide the food ID, venue ID and **pair-level** suitability evidence. A dish has no coordinates of its own. **Research score and trip-specific selection status remain separate.**

## From research JSON to itinerary places

Use either or both research files directly. Build the itinerary before running the renderer, which accepts only itinerary JSON. Checklist and My Maps CSVs are review aids.

- In `attractions.json`, use the selected `attractions[]` record’s `attraction_id` as the block’s `research_id`. Keep its full `primary_category` and leave unknown ratings, `weighted_score`, `priority_tier` and `estimated_minutes` null.
- In `food_research.json`, follow `foods[].food_id` through the selected `food_venue_matches[]` entry to `venues[].venue_id`. Use the venue’s physical `place_id`. The pairing’s `match_id` can serve as the block’s `research_id` to trace both records and the dish-specific evidence. Keep food and match scores separate. Treat menu availability as provisional unless verified.

Normalize locations in `places[]` without editing the research records or their sources.

- Attraction coordinates arrive as numbers or `null`. Venue coordinates can be CSV strings. Trim and parse numeric strings as JSON numbers, treating blanks as `null`. Never substitute zero.
- Keep coordinates only when `location_status` is `verified`, the pair identifies the selected place and both numbers are finite and in range (latitude ±90°, longitude ±180°). Require and copy `location_source_url` and `location_verified_at`. Preserve precision limits in block notes. A site center does not establish an entrance.
- Otherwise set **both** coordinates to `null`. Use `provisional` for a candidate address awaiting review and `unlocated` for missing or `ambiguous` locations. Flag partial, invalid, conflicting or unsupported pairs for review. If the physical place itself is unresolved, omit the block’s `place_id` and explain what needs confirmation in its `notes`.

## Optional commentary input

`travel-storytelling-guide` can supply `stories.json` (version 1.0) with `stories[]`
containing `story_id`, `subject_type`, `subject_id`, evidence-linked `claims`,
`pre_trip` and `on_location` text, and `limitations`. Match an attraction story by
`attraction_id`; match a food story by `food_id`, then resolve the selected venue
separately. A null subject ID requires explicit reconciliation, never name-only
attachment to an assumed branch. One place can have multiple stories.

Keep the story files as optional companions to the itinerary. Do not overwrite
research records or silently lengthen visit blocks. The existing renderer and
itinerary JSON are unchanged; automatic playback, GPS triggers and embedded story
panels are not implemented. Without the storytelling skill, supplied scripts remain
usable and ordinary itinerary generation continues unchanged.

## Canonical JSON (version 1.0)

See the [example itinerary](../assets/samarkand_itinerary_example.json).

- `version`: `"1.0"`.
- `trip`: `id`, `city`, `country`, `timezone` (IANA), `start_date`, `end_date` (`YYYY-MM-DD`), and planning `status` (`draft`, `reviewed`, or `final_plan`). An omitted status defaults to `draft`. Record reservations on individual blocks.
- `places[]`: `place_id`, `name`, `primary_category` (full name), optional `address`, `latitude`, `longitude`, `location_status` (`verified`, `provisional`, `unlocated`), `location_source_url`, `location_verified_at`. Both coordinates or neither. Verified coordinates require a source and date.
- `days[]`: `date` and chronological `blocks[]` with unique `block_id`, `start` and `end` in local `HH:MM`, `kind` (`arrival`, `departure`, `attraction`, `food`, `rest`, `transfer`, `appointment`, `lodging`, `other`), `title`, optional `place_id`, optional `research_id`, `state` (`planned`, `selected`, `completed`, `skipped`), `booking_status` (`confirmed`, `pending`, `unverified`, `not_required`), and optional `notes`.
- `legs[]`: `from_block_id`, `to_block_id`, `mode` (`walking`, `driving`, `cycling`, `transit`, `other`), optional `duration_minutes`, `distance_meters`, `route_geometry` (GeoJSON `LineString`), `source_url`, `verified_at`. Duration/distance/geometry may be non-null **only when supported by source and verification date**.

Trip-specific constraints should be represented as real itinerary blocks (for example, a confirmed restaurant reservation with `booking_status="confirmed"`). Retain separate sensitive booking details privately; do not leak them into shared infographic outputs.

## Coherence requirements

`place_id` denotes the **physical place**, not the food or an appointment. When Siyob Bazaar is linked to both attraction and dining records, use one place record. Keep stable research IDs in `research_id` on blocks so itinerary decisions remain traceable. Locations may be `unlocated` yet still schedulable as provisional—do not silently plot them.

Each local endpoint must identify one instant in the trip zone. Version 1.0 cannot encode a skipped time or distinguish repeated times when clocks change. Flag an affected plan for clarification before validation. Use minute-resolution local time blocks and split cross-midnight events across days. For multi-time-zone trips, create a city-specific plan per zone or explicitly resolve each leg before localizing.

A sourced journey must fit in one uninterrupted window between the end of its first block and the start of its second on the same day. Measure elapsed time across clock changes. Intervening activities, including rest and appointments, split the window. Explicit `transfer` blocks and activities marked `skipped` leave that time available. Recheck the leg after any schedule change.
