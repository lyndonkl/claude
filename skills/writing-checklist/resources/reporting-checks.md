# When to check the reporting

Follow the [saving limits](continuity.md#permission-and-location) for every [story map](story-map.md#reporting-questions). With “no map”, use only the conversation and authorized material. With “review only”, leave files unchanged. Select the rows that could change the current decision. Leave the checklist in the background.

## When the writer brings material

1. **First note or new story.** Read the permitted material. Recover or propose a working theme first if the material supports one. Identify the observation that most affects it. Ask what the note means before relying on a shorthand term, missing subject, unclear time or implied cause. Keep a lone topic open.
2. **Existing draft.** Check the authorized text against its sources. A draft establishes what appears on the page. For a reported event, find the independent record or flag a gap. Keep the observed order on the page separate from what happened. Do not reconstruct missing notes from polished prose.
3. **Returning to a scene.** Read the matching global map first. Follow the passage and points to the scene, then follow their `question_ids` and those on the relevant details and checks. Reopen only permitted source material. Recheck timing and access before relying on the saved reading. An older map can start with its existing sources and gaps.

## Where earlier decisions depend on reporting

| Chapter and moment to check | Global record in `story.json` | At the scene or passage |
|---|---|---|
| 1. Story, before choosing a protagonist or ending | Check `story.protagonist`, desire, conflict, help, resolution and consequences. Whose account supports each? | Look for a specific choice in `characters` and `details`. Keep a missing outcome separate from an ongoing situation. |
| 2. Structure, before calling an event a turn | Compare `structure.points`, phases, `climax_point` and `telling`. Did an option change, or did readers just learn about it? | Check `sequence` against dated evidence and the passage’s `point_ids`. Preserve disputed order and keep a proposed reorder separate. |
| 3. Point of view, when placing or moving the observer | Compare `defaults.viewpoint`, person, vantage and distance with actual access. | Check `overrides`, `override_reason` and each detail’s `access`. A later account cannot move a witness into the room. |
| 4. Voice and style, before using a reaction or image | Check `defaults` for stance, persona, tone and style. Identify the writer’s role and any later reflection. | Keep the reporter’s impression separate from a subject’s feeling. Check a local shift in voice or a metaphor that implies cause. |
| 5. Character, before generalizing from one choice | Check the person’s `baseline` against separate occasions and exceptions. | Compare local wants and actions with an anecdote, gesture or attributed account. A habit or motive needs its own support. |
| 6. Scene, when choosing scene over summary | Check the passage’s `form`, `job` and source. Can the record sustain a scene? | Locate entry, setting and exit. Check detail sources and the support for `texture` and `atmosphere`. Mark where reconstruction begins. |
| 7. Action, at a lead, time jump or interruption | Compare point times with `time_cue` and the passages on both sides of a `pause`. | Compare `detail_ids` with the recorded `sequence`. Distinguish scheduled, observed and estimated time. Check the first verb after a gap. |
| 8. Dialogue, before quoting or implying a thought | Check what each passage reveals and when. Keep interview and event dates distinct in `sources`. | Check the detail’s `account` for person, occasion, kind, basis and treatment. A recording of a recollection preserves the interview words. It cannot certify the earlier exchange. |
| 9. Theme, at the first interpretation and any contrary detail | Test `story.theme`, its limits, form and linked points against what the writer values and what the record shows. | Check `theme_link.support`. Keep troublesome details and reconsider the reading before proposing a cut. |
| 10. Reporting, on intake and whenever a source changes | Trace `reporting` questions to `sources` and affected checks. Identify exactly what an answer could change. | Link a question to the relevant detail or candidate scene. Keep limits on use and the boundary of observation visible. |
| 11. Story narratives, when choosing length or revising | Compare [`structure.scope`](narrative-scope.md) with `story.theme`, the writer’s decisions, linked questions and source limits. Recheck the reason for each cut or expansion. | Can the scene support a fuller portrait? Does a summary preserve attribution and uncertainty? Check each subplot against its sources and where it rejoins the action. |
| 12. Explanatory narratives, on entry, return or revision | Check [`structure.explanation`](explanatory-map.md) against theme, form, scope and original reporting. Distinguish the evidence for a rule from the evidence for this trip. | Follow `pause` to both actions. Check each `handoff` against outgoing and incoming records, the new observer, time and place. Reopen unsupported connections. |
| 13. Other narratives, on a change of form or medium | Read the [chapter configuration](story-model.md), form decision and frame. Check what the larger claim needs beyond one person’s experience. | Identify source, date and access for each image, recording or recollection. Check the speaker, context, edits and return. Keep demonstrations and later narration distinct from evidence of the original event. |

## When the record changes

Follow the affected question or source through claims, character choices, plot points, passages and relevant scenes. A single answer can affect several checks. Where the scope permits, find other uses of the same ID, including ones outside the current scene. Flag unexamined dependencies. Mark prior findings `revisit`, preserve disagreements and settled writer decisions, then recheck only what changed. Keep chronology intact when only the interpretation changed.

At whole-draft review, ask whether any remaining uncertainty materially changes what the piece claims. Identify the passage and recommend a narrower claim, attributed summary, omission or further reporting. An unavailable reply can stay out of a story. An unsupported quotation still in the text blocks readiness. Use the existing final review process. A map entry alone can never clear a claim.

## One change in practice

Suppose the fair program lists 10 a.m. and a dated sign lists 10:15. Reopen `q02` as `disputed` with both locators. Check which notice applied that day. The observed clock reading in `s03` survives. Reconsider the deadline in `p05`, the time cue in `b04`, the pacing check and any claim about urgency. If a correction establishes 10:15, record the answer before reassessing the affected text. The titles visible at `p06` and the question about Jo’s viewpoint remain independent.
