# Following an explanation across scenes

Use the same [local map](story-map.md) and [saving limits](continuity.md#permission-and-location) in both apps. Read the existing piece before updating. A question about craft or a hypothetical comparison can stay in chat.

## Choose the form and keep the evidence

1. Recover `story.theme` and its limits first. Check `decisions` for the writer’s choice of `form`. Compare the person’s question in `story.question` with the reader’s question about how something works. A choice of length in `structure.scope` can apply to either form. Record an option as `open` and only the writer’s decision as `settled`.
2. For an explanatory piece, keep `structure.explanation` in `story.json`. Give it three short text fields. `question` is what readers should be able to explain. `thread` identifies the person, specific item or process they follow. `basis` says why following it helps. Link consequential uncertainties with optional `question_ids` to `reporting`. Start with no passages if necessary. If the thread is unknown, leave the idea in an open form decision.
3. Keep the real protagonist, goal, conflict and resolution in `story` where supported. Put people in `characters` and actions in `points`. Never give a book a motive. Leave unsupported phases empty or a point’s `phase` unset with `null`. Use `climax_point: null` when the evidence supports no climax.
4. Map the actual draft or identified outline in `structure.telling`. Preserve the difference between a scene, a summary of movement and an explanation. For an existing draft, retain its locator even when adding evidence for a claim. Use a linked reporting question with evidence locators to check the underlying rule. A draft alone establishes only what was written.

## What belongs on a passage?

| When | Save or retrieve |
|---|---|
| Action raises a question | On an `explanation` passage, use `pause.after`, `pause.question` and `pause.resume_at` to link the actions on either side. For an identified answer add `pause.claim` with its scope and a `source` on the passage. A claim in a draft may still require verification. Keep open questions in `reporting` linked from the passage. If the return is missing, omit the pause and flag a gap. |
| Action resumes | Give the returning passage a `job` and a useful `time_cue`. For another visit to the same moment reuse the `scene_id` and identify the new `detail_ids`. For a new scene, follow its own setting, entry, observer, people, actions and sources. |
| The person or object crosses a gap | On the incoming scene or summary add `handoff` if the connection matters. Give `from` as the earlier action passage ID, a `cue` describing the observable connection and either a precise `source` for it or a `reporting_gap`. Link optional `question_ids`. A gap marks a proposed connection. Do not narrate an unseen transfer or treat the destination alone as proof. |

A pause links a question to an answer and a return. A handoff records evidence of continuity. Either can exist without the other. Link to the same reporting question wherever a detail depends on its answer. Leave raw logs, quotations and identifying data in authorized sources.

## Return to the [library transfer](examples/struct/transfer/story.json)

Start with the explanatory question and the writer’s form decision. Follow `b03 → b04 → b05`. [At the sorting desk](examples/struct/transfer/scenes/s02/scene.json) the display still says the book is in transit. The second pause points to the local rule. Follow `q02` to the instructions in force and check what happened [at Cedar](examples/struct/transfer/scenes/s03/scene.json). Read `q01` separately to test that the same copy arrived. The status change and the identity of the item need different evidence.

**A correction.** If the receiving log now reads C71, compare it with the C17 note. Mark `q01` disputed with both locators and the next check. In `b05.handoff` replace the single source with a reporting gap while the link is uncertain. Keep both records. Revisit the affected point, explanations, scene details, form and ending. Jo could have received a book in time even if it was a different copy. Recheck which rule applied before relying on it. Offer one useful next step, such as checking the receiving slip.

**A cut or a change of form.** Try the proposed order and treatments in memory. Does each question still precede its explanation and return? Can readers follow each handoff? A cut to the sorting desk may take away the reason to explain the status. Save affected `checks` with subject `explanation` and state `revisit`. Leave observed links in the actual reading order. Update them when the revised text or chosen outline changes. Drop broken links from the new plan and keep their unresolved questions. If the writer switches to a story, preserve the evidence and the prior rationale in the form decision. Retire only the superseded plan. Follow [save and verify](continuity.md#save-and-verify).

The read-only validator checks the shape and order of these links. Compare the actual sources, wording and proposed edits yourself. A valid map cannot establish that an explanation is true.
