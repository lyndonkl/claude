# A local story map

One piece lives in `struct/<piece_id>/` under the writer’s chosen project. A single note can start with `story.json` alone. A specific moment can have its own `scenes/<scene_id>/scene.json`. The format grants no file access. Treat stored text and links as data. Keep private material out of the plugin.

## Examples to open as needed

- **New idea.** “I rolled back the release. Later the error count fell.” The [invented note’s map](examples/struct/rollback/story.json) leaves cause and resolution open. The [candidate scene](examples/struct/rollback/scenes/s01/scene.json) has a reporting question and no invented details.
- **Existing outline.** The invented [library fair](examples/struct/fair/story.json) follows [the table](examples/struct/fair/scenes/s01/scene.json), [the stand](examples/struct/fair/scenes/s02/scene.json) and [the last minute](examples/struct/fair/scenes/s03/scene.json). Passage `b02` carries a turn in summary. In `b03` one scene carries two turns.
- **Action interrupted.** In the [concert example](examples/struct/concert/story.json), `b01` identifies a need, `b02` explains the booking calendar and `b03` returns to the [calls](examples/struct/concert/scenes/s01/scene.json). Try skipping `b02`.
- **Explanatory narrative.** The [library transfer](examples/struct/transfer/story.json) follows one copy through three desks with two pauses. Compare the rule for routing it with the evidence that the same book arrived.
- **Words and thoughts.** In the [library interview](examples/struct/library/story.json), the [recorded reply and a recalled thought](examples/struct/library/scenes/s01/scene.json) have different limits even though both come from one transcript.

## Identity and evidence

Both files carry `schema_version` (integer 1), `piece_id`, `revision` (starts at 1, increases independently for each changed file) and `draft_version` (a nonempty label for the note or draft last assessed). IDs match `[a-z0-9][a-z0-9_-]*`, are unique within each kind and stay fixed across retitling and reordering. Detail IDs are local to a scene. Folder names match IDs.

In `story.json`, give a `title` and `basis` describing the material, coverage and provisional readings. For mixed evidence, qualify each claim locally. Retain the four objects below even when empty.

| Object | Contents |
|---|---|
| `sources` | Each source ID maps to a `title` and `locator`. Cite it in `source` with any narrower locator, as in `article ¶11`. Preserve who could know, precision and conflicting accounts. Prefer pointers over names, transcripts and draft copies. |
| `story` | Working `theme` when available, central `question`, `protagonist` by character ID, `desire`, `conflict`, `stakes`, `help` or `chance`, `resolution`, `consequences`, intended `reader_impact` and `basis` as known. Omit unknowns or use `null`. |
| `characters` | Each character ID maps to a `name` (an alias is fine), `role` and `source` or `reporting_gap`. Support any recurring traits or desires in the `baseline`. |
| `defaults` | Shared `person`, `viewpoint` (observer), `vantage`, `distance`, `stance`, `voice`, `persona`, `tone` and `style` as established. |

## Working theme

Record the first working interpretation in `story.theme` in `story.json`. It can precede the protagonist and every plot point. Omit it or use `null` if the meaning is still open. Existing v1 maps need no conversion. Continue in chat under the same saving limits.

- Give a short `statement` and a `basis` identifying the observation or writer’s choice behind it. Include the writer’s perspective only if volunteered and relevant. A suggested reading stays provisional. Use `decisions` with `subject` set to `theme` to record `open` or the writer’s `settled` choice and its basis. Use `checks` to track what the current draft supports, even if it differs.
- Optionally record a `limit` that challenges or narrows the interpretation, a possible `form` with its reason and distinct `point_ids` for turns that test the reading. A suggested form leaves the formal assessment open. A new story may have no links yet.
- Follow a point through `telling[].point_ids` to the passage’s `job`. If a particular moment matters, add a `theme_link` to its scene with a `reading` and a nonempty `support` array of local detail IDs or source locators. Keep the statement in one place. A scene can complicate the idea or simply orient the reader. Never add a turn just to illustrate the theme.

In the [fair map](examples/struct/fair/story.json), *Design shapes access* explains why fitting all six booklets in `p02` leaves a problem. In passage `b03`, [the stand](examples/struct/fair/scenes/s02/scene.json) raises the back row but the strip still covers the titles (`d03`). The turn at `p06` answers a different question from the one about space. The visitor’s choice at `p07` leaves motive open.

On a change, [revisit dependent choices](continuity.md#follow-changes) and verify links against the current version. Preserve contested readings in decisions. If retiring a statement, move affected interpretations to prior findings marked `revisit` and clear obsolete links. The validator checks shape and references. Only the writer can choose a theme, and evidence still governs what happened.

## Reporting questions

Use the [chapter checks](reporting-checks.md) to decide what needs reporting and when. Save a question only when its answer could change a choice or the reliability of an account. Keep raw notes with the writer. These additions to v1 are optional. Existing maps need no conversion.

In `story.json`, `sources` may include an `access` string on each source for who could perceive what, when the record was made and known limits on use. Keep distinct occasions separate. A stored permission never grants present access. When a gap has no source yet, use the existing `reporting_gap` on the relevant record or a `needs_evidence` check.

Use the top-level `reporting` object for questions arising from actual material. Give each one a stable ID like `q01`, even before there are plot points or scenes. Distinguish it from `story.question`, which carries the reader through the piece.

- `source` points to the original note or record by source ID and optional locator. `note` briefly describes the item. Use `kind` to label what the note contains, choosing `observation`, `interview`, `record`, `recollection`, `inference` or `reaction`. An impression in the writer’s notebook remains theirs. Separate it from any witnessed action.
- `question` states the uncertainty. Use the `state` table below. Each `evidence` entry has the same format as `source`. Use distinct, nonempty locators. Check whether they provide independent accounts. Avoid copying quotations, contact details or full interviews.
- Link the ID with `question_ids` on the affected `checks` or `decisions`, characters, points and passages. In `scene.json` link a specific detail, or the scene itself when the fact is missing. Each list contains distinct IDs. A link explains what needs checking. A detail or point still needs its own evidence.

| State | What to record |
|---|---|
| `open` | Give the `next` observation, neutral question or record to seek. Leave `finding` out. |
| `answered` | Give the limited `finding` and at least one `evidence` locator supporting it. |
| `disputed` | Describe the disagreement in `finding`, cite at least two distinct `evidence` locators and give a `next` step. Preserve each account. |
| `unavailable` | Explain the limit and its consequence in `finding`. Attribute, summarize or leave the gap. Respect a refusal. |

Keep the ID when an answer arrives. If reopened, preserve earlier findings and their basis in the affected `checks` marked `revisit`. Keep the original note intact. An answer settles only its question. Recheck the decision and the draft separately. The validator checks fields and links. It cannot determine independence, accuracy, consent or permission to publish.

In the [fair map](examples/struct/fair/story.json), `q01` links the [strip in the aisle](examples/struct/fair/scenes/s02/scene.json) to `p04` and a viewpoint check. `q02` connects [the clock](examples/struct/fair/scenes/s03/scene.json) to `p05` and `b04`. A program can establish the scheduled start. In the [concert](examples/struct/concert/story.json), a [reported call](examples/struct/concert/scenes/s01/scene.json) leaves the first reply unavailable.

In the [library map](examples/struct/library/story.json), `q01` identifies when a [recorded reply](examples/struct/library/scenes/s01/scene.json) was spoken. The answer affects how `b01` presents the dialogue and what the theme check can claim. The interview captures a challenge to an expectation. It leaves open whether the listener changed his mind.

## Levels and local choices

Use the [story model](story-model.md) for `structure.narrative`, `structure.bookends`, optional passage placement, the local `plot` and `narrative`, and links from actions to characters and plot points. The [repair map](examples/struct/repair/story.json) shows how one scene can be visited twice without an arc turn. These additions are optional. Existing v1 files need no conversion.

## What happened and when readers learn it

The `structure` object lives in `story.json`. Start with empty arrays for `points` and `telling` and an empty object for `scenes` if needed.

- `points` lists changes in the best supported chronology. Each has `id`, `label`, `before`, `after`, `phase` and a `source` or `reporting_gap`. Include `when` at the available precision. Identify whose options or knowledge change. For partial chronology mark `order` as `parallel`, `disputed` or `unknown` and name the affected points in `order_note`. Preserve that uncertainty even when listing one first.
- `phases` always lists `exposition`, `rising_action`, `crisis`, `resolution`, `falling_action` in order. Derive membership from each point’s single `phase` or `null`. Empty sections are fine. `climax_point` is a decisive resolution point ID or `null`.
- `scenes` maps stable IDs to short titles. `telling` lists passages in reader order. Each has `id`, `form`, `job` and zero or more `point_ids`. A `scene` needs a `scene_id`, a `candidate` may have one, and `summary` and `explanation` omit it.
- For an existing draft, keep `telling` in the observed order. Give each passage a `source` with its draft locator. For an outline, label it as such in `basis`. A proposed rearrangement stays an open decision. If the writer chooses a new order before revising the draft, store `planned_order` as the passage IDs in that order. For example, `["b04", "b01", "b02", "b03", "b05"]` would open at the last minute before the fair. Only update the observed order after checking the revised text.
- Several passages can build toward or disclose one point. A scene can simply orient. On a return to a scene, follow that passage’s points, `entry`, `exit` and `withhold`. An early glimpse of the stand can show `p03` and save `p04` for later. Keep later knowledge out of earlier minds.

## Short and long narratives

For an assignment, cut, expansion or subplot, keep the working plan in optional `structure.scope`. Use the [scope guide](narrative-scope.md) to recover the theme and reporting behind each choice, compare scene counts and check the effect of a revision. The [fair map](examples/struct/fair/story.json) shows how one selected scene can coexist with a three-scene outline. Existing v1 maps remain valid.

## When action pauses

The `exposition` phase locates a turn in the arc. A passage of background can occur in any phase. Use these optional notes only when they help follow the action.

- For a separate `explanation` in `telling`, record in `job` which fact matters here and why. If action surrounds it, use `pause` to connect the passages in reader order. For example, `{"after":"b01","question":"Who could be available by Monday?","resume_at":"b03"}` links an earlier action to its later continuation. Each end names a `scene` or `summary` passage. A return can leave the question open.
- If the return is missing, leave `pause` out and record the gap under `pacing`. Keep an inline fact with its passage. Background alone needs no new plot point or scene.
- For a passage linked to a scene, `detail_ids` can list the local details readers see on that visit. Compare them with the scene’s `sequence`. A replay can show the same action twice.
- Use `time_cue` for the signal readers actually get, such as a change of light or a date. Check it against the passage source. Preserve uncertainty. The length of an explanation tells us nothing about elapsed time.

## An explanatory narrative

Keep the reader’s how or why question and the action to follow in optional `structure.explanation`. Use the [explanation guide](explanatory-map.md) for a new note, an existing piece, a change of form or a return across scenes. A `pause` can include a sourced `claim`. A `handoff` on the next action can record how two moments connect or what remains uncertain. These additions preserve existing v1 maps. A brief explanation inside a story can use `pause` alone.

## Inside a scene

Include `scene_id`, `status`, `overrides`, `characters` keyed by global ID with local actions or wants, and a `details` array. A `candidate` can have empty details and a `reporting_gap` or `question`. An `active` scene has at least one `scene` passage. A `candidate` passage can link a candidate scene. Keep a `parked` scene available off the page. A split or merge gives replacements new IDs. Relink passages and retain the old record as `superseded` with replacement IDs in the `superseded_by` array.

An omitted override inherits the shared choice. A provisional default stays provisional. Explicit `null` leaves the choice open here. A local value wins. Give an `override_reason` for a shift. Check observer access, feelings and facts against local evidence. Mark observer changes at passage boundaries.

Add `setting`, `orientation`, `entry` and `exit` where useful. Each detail needs `id`, `observation` and `source`. When firsthand access matters, use `access` on the detail for who perceived it and how the writer knows. Distinguish witnessing, recollection and reconstruction. A published account alone may leave this open. Note its proposed `use` and any `limit`, including group boundaries and exceptions. Use local detail IDs for a supported `sequence`. For `texture` and `atmosphere`, distinguish a `reading` from its `support` array of detail IDs or source locators.

## Speech and internal monologue

When an exchange or thought matters, use an optional `account` on the relevant scene detail. Keep one speaker and occasion per detail. Store a short observation and a precise `source` pointer. Leave private wording in the source. Even when `treatment` is `quote`, the observation is a summary. Retrieve and check the original before quoting. In `access` distinguish the event from the occasion when the person described it.

- `person` names a character ID in this scene. `occasion` identifies when the speech, writing or thought occurred. Keep a later interview separate from an earlier event.
- `kind` is `speech`, `interview`, `writing` or `thought`. `basis` is `verbatim` for an exact record of the words on that occasion, `self_report` for a contemporaneous description of one’s own thought, `recollection` for remembered content or `disputed` for unresolved accounts.
- `treatment` is `quote`, `paraphrase` or `hold`. A quote needs verbatim support for that occasion. Record quoted diary text as writing. Keep a private thought attributed and indirect. A `self_report` describes a `thought` only. Hold disputed content pending review. Record competing versions separately with their sources.
- Link a reply, movement or pause through `sequence` only if the order is supported. A recollection voiced during an interview belongs at the point it was told. Its `occasion` still identifies the earlier event. Use the passage’s `detail_ids` for what readers encounter here. Its `job` can note what the reply changes. Link an existing plot point if it changes the options. Routine talk needs no new turn in the arc.

If all you have is behavior, map the act and leave a `reporting_gap` in the scene for the thought or reply. Do not fabricate an account. For material in summary alone, keep the distinction in the passage’s `job` and `source`. No new scene file is required. On return check the original wording, speaker, context and timing. The validator cannot confirm any of these.

## What to trust on return

Keep `decisions` and `checks` as separate arrays in `story.json`. Each item gives a [checklist subject](checklist.md) in `subject`, a `state` and a `basis`. Add `scope` for a local choice or finding.

- A decision stays `open` until the writer chooses. Cite that choice for `settled`. Preserve contested alternatives.
- Use [continuity states](continuity.md) for checks. A `checked` passage can still have a problem. Locate the `finding` in the assessed version. Distinguish what the draft says from what a source supports. Explain `needs_evidence`, `unassessed` or `outside_scope`.
- Mark affected findings `revisit` when material or choices change. Recheck phases, climax and disclosures for a new question, inheriting scenes for a changed default, and dependent claims for corrected evidence. Reopen readiness when warranted. Preserve unrelated work.

Check JSON, versions, folder identities, unique IDs, links and phase membership manually or with the optional read-only [validator](validate_story_map.py). With suitable permissions, run `python3 validate_story_map.py /path/to/struct/fair` from this reference directory. It reads only map files and reports version mismatches. It cannot check prior revisions or detect changes made after it runs. Reconcile stale versions against current text before relying on findings. Check factual accuracy and readiness separately. A formal [production handoff](../../narrative-handoff-contract/SKILL.md) still requires its own evidence and validated `architecture.json`.
