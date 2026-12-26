# How the story fits together

Use this guide to locate a decision. The [checklist configuration](story-model.json) maps each chapter to the levels it can affect, the [checks](checklist.md) to consider and the methods available in [the guide](methods.md). Read the relevant row, choose the one check that helps and consult its method as needed. The configuration grants no permissions. Keep it in the skill. Save only the writer’s own choices and evidence in the [local map](story-map.md).

## The arc and the page

Structure is a property of the arc. In `story.json`, `structure` holds that property directly. It also indexes the scenes and records their order on the page. A vignette may have no arc points at all. Keep the five phase names available and leave unsupported parts empty.

```mermaid
flowchart TD
    W["Piece · theme, purpose, evidence"] --> A["Arc · structure"]
    A --> H["Exposition · Rising action · Crisis · Resolution · Falling action"]
    H -->|group by phase| P["Plot point · what changed direction?"]
    A --> T["Passages · what readers encounter"]
    T -->|disclose| P
    T -->|visit| S["Scene · setting and local plot"]
    W --> C["Character · shared identity"]
    C -->|local role| S
    S --> D["Actions · movement, words, response"]
    D -->|may cause| P
```

A section can include many scenes. A single scene can span several sections. A return can reveal something withheld on the first visit. Use references to the same scene instead of making a copy for every phase.

## Thirteen chapters, one checklist

| Chapter | What belongs at the broader level | What to examine locally |
|---|---|---|
| 1. Story | The central question, protagonist, want, conflict, resolution and impact | Who wants what here? Which attempt meets resistance? A local outcome can leave the main question open. |
| 2. Structure | Five phases, plot points, climax and disclosure order | Trace each visit to a scene. A scene has its own entry, movement and exit. |
| 3. Point of view | Default person, observer, vantage and distance | Who could perceive this act at that time? Record changes of observer. |
| 4. Voice and style | Narrator, stance, persona and tone | Inspect the effect of a phrase, metaphor or shift of voice here. Distinguish a participant’s speech. |
| 5. Character | Identity, role, recurring desire and evidence across occasions | Link local wants, gestures, status, speech and choices to the same person. |
| 6. Scene | Which moments to show, summarize or revisit | Keep setting, time, texture, atmosphere, characters, local plot and supporting details in one scene. |
| 7. Action | The lead, causal sequence, pacing and changes of direction | Trace observed movements, time cues, interruptions and consequential actions. |
| 8. Dialogue | Which exchanges change the options or what the audience knows | Preserve speaker, occasion, exactness and source. A thought or quote needs its own evidence. |
| 9. Theme | A working statement, limits and the points that test it | Read `theme_link` against actual details. Keep contrary observations. |
| 10. Reporting | Sources, access and questions shared across the piece | Follow `question_ids` to the evidence for a person, moment, handoff or recording. |
| 11. Story narratives | Length, action line, subplot connections and the cost of cuts | Decide which scene, character detail and action would be lost in summary. |
| 12. Explanatory narratives | A question and a continuous thread | Which act raises it? Check the explanation, transfer and return to action. |
| 13. Other narratives | The piece’s form, frame, recurring column or medium | Decide what this scene contributes and which evidence a reader, viewer or listener can use. |

### Which levels can each chapter affect?

A dot marks a level worth considering when that chapter is relevant. Pick the most useful connection. For example, a change in viewpoint may affect one action or the whole piece. A passage is one visit in reading order. The same scene can have several visits.

| Chapter | Piece | Arc | Phase | Point | Passage | Scene | Character | Action |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1. Story | ● | ● |  | ● |  | ● | ● | ● |
| 2. Structure |  | ● | ● | ● | ● | ● |  |  |
| 3. Point of view | ● |  |  |  | ● | ● | ● | ● |
| 4. Voice and style | ● |  |  |  | ● | ● | ● |  |
| 5. Character | ● |  |  |  |  | ● | ● | ● |
| 6. Scene |  |  | ● |  | ● | ● | ● | ● |
| 7. Action |  | ● |  | ● | ● | ● | ● | ● |
| 8. Dialogue |  |  |  | ● | ● | ● | ● | ● |
| 9. Theme | ● | ● |  | ● |  | ● | ● | ● |
| 10. Reporting | ● | ● | ● | ● | ● | ● | ● | ● |
| 11. Story narratives |  | ● | ● | ● | ● | ● | ● | ● |
| 12. Explanatory narratives |  | ● |  | ● | ● | ● | ● | ● |
| 13. Other narratives | ● | ● |  |  | ● | ● | ● | ● |

## Follow a phase down to an action

1. Read `structure.phases` in order. For each phase find the `points` with that `phase`. Keep `null` unassigned. The climax, if known, is a resolution point. Falling action shows consequences.
2. Find the `telling` passages that reveal each point through `point_ids`. An optional `phase` on a passage with no points places an orienting scene or summary without creating a turn. An unplaced passage can stand alone. Keep summaries visible even when they have no scene.
3. Follow `scene_id` to one `scenes/<id>/scene.json`. Read its `plot.focus`, setting, entry, cast, ordered details and exit. On a second visit, respect that passage’s `detail_ids` and what the reader knows then. The optional `plot.turn_detail_id` locates the local change. A quiet scene can have no turn.
4. A sourced detail with `action.character_ids` identifies the local participants. Use the scene’s `characters` for their role here and the global `characters` for their baseline. Keep the verb and its source in the detail. `sequence` supplies known order. Leave order open if uncertain.
5. Trace an action’s optional `point_ids` back to the arc when the act changes the pursuit, available options or meaning of the main question. Write that consequence in the point’s `arc_effect` alongside `before` and `after`. A gesture, scene cut or delayed disclosure alone needs no new point. Use the passage’s `job` for what the audience learns.

In the [fair](examples/struct/fair/story.json) the crisis and resolution both visit [the final trial](examples/struct/fair/scenes/s03/scene.json) through `b04`. In `p05` Jo still has a choice. In `d02` Jo turns the stand. The result in `p06` answers the question about visibility. The visitor comes later, in a summary. A change to that summary need not change Jo’s action.

## What belongs to the whole piece or one scene?

Read `structure.narrative` first. Each choice is optional. A `basis` explains why the combination matters. Track an open or settled choice in `decisions` under `form`. Treat `story.theme.form` as a possible reading. The [scope](narrative-scope.md) and [explanatory question](explanatory-map.md) keep their existing jobs.

| Key | Options | What a scene receives |
|---|---|---|
| `mode` | `story` or `explanatory` | Inherits the emphasis unless changed locally. |
| `form` | `vignette`, `personal_essay` or `first_person_issue_essay` | Whole-piece context. Specify a local treatment only when it matters. |
| `frame` | `bookend` | Check the opening and return at their actual passages. |
| `series` | `column` | The recurring promise belongs to the piece. A scene can carry a particular installment’s point. |
| `medium` | `text`, `documentary_film` or `podcast` | Inherits the delivery medium. Verify what can actually be seen, heard or read. |

A local `narrative` in the scene supplies only the differences and its own `basis`. Omitted `mode` and `medium` inherit. Explicit `null` leaves that choice open locally. The other choices remain visible as context without making every scene an essay, column or frame. A local vignette can stand inside an explanation. Keep a passage’s `form` (scene, summary, explanation or candidate) distinct from these choices.

When a frame is supported, optional `structure.bookends` names two different passage IDs, `opening` and `return_at`, with a middle between them. Record what the middle changes in `change`. The same scene can anchor both. For a frame inside one scene, use its local entry, intervening details and exit. Never invent the second visit. Use the existing `reporting` links for unresolved questions.

In the [repair column](examples/struct/repair/story.json), read the [scene](examples/struct/repair/scenes/s01/scene.json) once. Two visits show different details. The middle changes what the loop test means. There is a local turn and no arc point. If adapting to a podcast, a later interview could tell listeners about the test. The still cannot supply sound.

## Return after a change

Use the [continuity rules](continuity.md). A new medium reopens checks on footage, audio, attribution and orientation. A new form reopens the opening, return, reflection, claims and ending. A local change affects every visit to the same scene. Check shared character claims or arc points only when their supporting evidence changes. Follow action links in both directions. If a point is retired, update its action, passage, theme and climax links together. Preserve the observations and earlier findings. Compare proposals in chat and save the working choice only within the writer’s limits.

## Optional read-only outline

For a local inspection, the existing validator can show the links as JSON. From this resource directory, try `python3 validate_story_map.py examples/struct/fair --outline`. The default check is unchanged. Keep `story-model.json` beside the validator. The assistant can read the same relationships directly in both apps without command access.

`visits_by_phase` groups passage IDs in current reading order. Optional `bookends` names the two framing visits. Follow them through `passages` to `scenes`. The unassigned group includes standalone passages and points with an open phase. A scene’s effective `narrative` shows inherited and local settings. The top level retains the whole piece’s choices. `revisit` lists scene IDs with stale draft versions. Treat identifiers as private. The index omits notes, prose and source text. A structural check cannot verify an interpretation or decide which moment matters.
