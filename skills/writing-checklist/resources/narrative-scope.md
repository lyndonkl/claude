# Planning a short or long narrative

Use this when length or a second line of action affects the story. Follow the [map’s saving limits](continuity.md#permission-and-location). A general comparison or a “what if” stays in conversation. Keep the guidance in the background and offer the writer one consequential choice.

## Find the working story

1. Open the matching [story map](story-map.md). Check the draft version, `story.theme`, its supporting points and limits, the writer’s decisions and the current `structure.scope` if present. Which question did the writer undertake to answer? What would the proposed length allow them to show?
2. Follow affected passages in `structure.telling` to their points, characters and local scene files. Check `theme_link` against actual details. Follow relevant `question_ids` through `reporting` to the original permitted notes, including conflicting accounts. Check the current text. Stored interpretations and answers can go stale.
3. Compare the smallest honest sequence with the fuller account. Identify the scene a reader most needs to experience. For a cut, name the information or experience lost. For an expansion, name the evidence that earns it or the gap that still prevents it. Keep necessary attribution, exceptions and context at either length.

If access is missing, say what remains uncertain. Do not invent an observation to make a scene fit. A longer assignment can lead to more reporting or a shorter recommendation.

## Save one working plan

Use optional `structure.scope` in `story.json`. No new folder or schema change is needed. On a new piece, begin with the assignment when known. For an existing piece, first map what the draft actually contains. Leave the plan absent until there is a meaningful choice. A word count alone cannot settle it.

| Field | What belongs here |
|---|---|
| `scale`, `focus`, `basis` | `short` or `long` relative to the assignment, the central action or question, and the reason for this treatment including the trade-off. Include a time limit here for audio. |
| `target_words` | Optional positive integer for a real or proposed word budget. Omit it when the budget is unknown. |
| `choices` | Optional object keyed by existing passage IDs. Each entry needs `treatment` and `reason`. Omitted passages retain their current form. |
| `subplots` | Optional list of secondary efforts that rejoin or change the main action. See below. |
| `question_ids` | Optional links to reporting questions on the plan, an individual choice or a subplot. Keep the answers in `reporting`. |

Choose `scene` for an existing scene passage, `summary` for condensed action, `explanation` for context, `hold` to leave a passage out of this version, or `candidate` to mark a possibility. Keep an unconfirmed candidate tentative or on hold. For a hoped-for moment with no passage, save a reporting question first. Never add an imagined passage to an observed draft. Use optional `words` for a positive estimate on a choice other than `hold`.

Record the working choice under `decisions` with subject `scope`. Mark it `open` until the writer settles it. Keep an alternative to an agreed plan in conversation until the writer changes course. Save a relevant finding under `checks` with the same subject and its basis. A plan leaves the observed passages, source records, chronology, scene statuses and manuscript intact.

## Count and test the plan

- For the current outline or draft, count distinct `scene_id` values on `scene` passages. For the plan, apply choices in `planned_order` if present, otherwise in `telling` order. Count distinct IDs still in scene, report returns separately and keep candidates apart. Recompute when resuming. One passage may carry several turns.
- Sum estimated words once per passage, including returns. Compare with the target only after accounting for unestimated passages, attribution and transitions. Explain any shortfall or overrun. Neither a count nor an estimate establishes that a scene works.
- Read across cuts and changes of order. Check time cues, withheld information, viewpoint, explanations and their `pause` links, credit for help and any remaining subplot promises. Do readers still have enough information to understand the ending?

## Return to the library fair

The [fair outline](examples/struct/fair/story.json) has seven turns, five passages and three scenes. Its proposed 750-word plan keeps one full scene, `s03`. Four summaries use 270 words. The plan allows up to 480 for the last trial. The scope check leaves its actual length open until the writer checks the notes. A new conversation about cutting Lee’s part should recover the theme about access and follow `b03` to [the stand](examples/struct/fair/scenes/s02/scene.json). Detail `d03` and `q01` establish the writer’s view from the aisle. Jo’s view is open. Credit Lee in summary and preserve who could see the strip.

Suppose the start time is challenged. Follow `b04` and `p05` through `q02` to the clock in [the final trial](examples/struct/fair/scenes/s03/scene.json) and the two notices in the [reporting exercise](reporting-checks.md#one-change-in-practice). Mark affected scope and pacing checks `revisit`. Test an ending about visibility without a countdown. The turn still matters even if the deadline falls away. Keep the clock reading. Update the question, dependent choices and checks as evidence arrives.

## A possible second pursuit

Suppose later reporting establishes Lee’s search and which stand would fit. Imagine two new passages, `b06` and `b07`, showing that effort before Lee delivers the stand in `b03`. An outline could put them there directly. For a draft with those passages at the end, an agreed `planned_order` could move them. This hypothetical extension is absent from the fair map.

```json
{
  "id": "stand",
  "question": "Can Lee find a usable stand?",
  "passage_ids": ["b06", "b07"],
  "return_at": "b03",
  "effect": "Jo has a new way to raise the back row."
}
```

Give each subplot a unique `id`, a `question`, one or more distinct `passage_ids` in reading order, a separate later `return_at` passage and the `effect` on the main line. Check that each linked passage survives and can do its job. A single passage can develop an effort before its return. A helper’s appearance alone seldom warrants a subplot.

On a revision, recheck links and estimates against the changed text. Relink a split, merged or replaced passage. If a line no longer connects, keep the reason with the decision and take that line out of the working plan. Preserve the reporting and underlying scenes. Revisit only affected choices, questions, checks and scene files, then follow [save and verify](continuity.md#save-and-verify).
