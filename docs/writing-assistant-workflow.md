# Writing with one assistant

Start with `writing-assistant` in either app. Bring a question, notes, an outline,
a passage or the current draft. The assistant applies whichever of the
[21 checks](../skills/writing-checklist/resources/checklist.md) fit your piece.
Ask “What am I missing?” for the biggest gap or “Show me the checklist” to see
the basis for each finding.

Say **“coaching only”** to keep the writing yours. The assistant discusses
choices, asks at most one question at a time and waits. This mode is an
instruction. The agent still has editing tools. Use read-only permissions if
you need a technical restriction. “Give me a sample opening” alone leaves
coaching in place. “End coaching only. Edit this paragraph in chat” authorizes
that edit. For stories, [map notes](#local-story-maps) save by default
even during coaching. Say “no map” to skip them. Separate analysis files
still need a request.

## Using the methods in each app

In Claude Code, the [writing assistant](../agents/writing-assistant.md) preloads
`writing-checklist`, `reader-first-prose` and `writing-revision`. It calls
`Skill` for other methods only when the corresponding step is needed.
In [Codex](codex-agents.md#installation), it reads the relevant instructions
from enabled skills. The three dependency names in the TOML comments support
repository checks. They do not install or enable methods.

Keep these twelve methods available on demand alongside the three above.

- **Story decisions.** `story-discovery`, `story-arc-review`, `narrative-viewpoint`,
  `narrative-voice-and-style`, [`narrative-characterization`](../skills/narrative-characterization/SKILL.md),
  [`scene-construction-scam`](../skills/scene-construction-scam/SKILL.md) and `ladder-of-abstraction`.
- **Planning and review.** `writing-structure-planner`, `writing-stickiness`,
  `writing-pre-publish-checklist`, `slop-detector` and `voice-check`.

Additional checks and their prerequisites are listed in the
[method guide](../skills/writing-checklist/resources/methods.md) and the
individual methods. If one is unavailable, the assistant identifies the
affected check and continues with independent work.

Claude distinguishes between
[preloaded instructions](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents)
and [skill invocation and supporting files](https://code.claude.com/docs/en/skills).
Neither a progress announcement nor successful loading proves that a method's
steps were performed. Review the result and, where applicable, the tool trace.

For an interactive writing session in your project, launch:

```sh
# Plugin installation
claude --agent thinking-frameworks-skills:writing-assistant

# Manual installation
claude --agent writing-assistant
```

In Codex, ask the main chat to use `writing-assistant` and relay its question.
For a delegated task in either app, include the material you want to share and
the active mode. Pass back your answer and the same mode on the next turn.
Carry the map location and saving instructions through delegated turns if relevant.
Without a map, ask for a [handover](../skills/writing-checklist/resources/continuity.md)
before changing sessions. Bring it with the latest draft when you resume.

## Local story maps

When you start or continue a story, `writing-assistant` keeps local planning
notes automatically. This includes a first idea, a draft that has no map
yet and a return to a scene in a fresh session. Coaching only leaves the
prose to you. The assistant tells you where it saved the notes.

Try these in a private writing folder in Claude Code or Codex.

| Request | What to expect |
|---|---|
| “Coaching only. My piece is called Rollback. I rolled back a release. Later the error count fell. Is there a story here?” | A [story record](../skills/writing-checklist/resources/examples/struct/rollback/story.json) under `struct/rollback/` and a [candidate scene](../skills/writing-checklist/resources/examples/struct/rollback/scenes/s01/scene.json). Cause, motive and ending stay open. |
| “Here’s my draft. Where does the story turn?” | The assistant checks for a matching map first. If none exists, it maps the supplied text, separating what happened from the order readers learn it. Check the draft stays unchanged. |
| “Let’s continue Rollback. I found the incident log.” | Open the same project in either app. Expect the same map, a check of relevant passages and updates only where the evidence or decisions changed. |
| “Review only. Does the phone call earn a scene?” | The assistant can consult permitted notes and leaves all files untouched. |
| “Coaching only. No map.” | The assistant skips map reads and writes. A general craft question such as “What is an establishing shot?” also needs no map. |

“Stop saving” cancels pending writes and leaves existing files in place.
For a lasting opt-out across conversations, include “no map” in your
project instructions. The assistant never edits those instructions for you.

The [map format](../skills/writing-checklist/resources/story-map.md) connects
the story to individual scenes. See the [scene examples](../skills/scene-construction-scam/resources/scene-examples.md)
for ways to use setting and atmosphere. A note without a specific moment
needs only `story.json`.

Both apps need access to the same folder. If more than one piece fits, the
assistant asks which you mean. It flags locations that could expose private
notes. When standalone Claude Code cannot check paths or create directories,
use the main session to verify the location and handle the file changes.
Only one session should write the map. If access is unavailable or records
conflict, the assistant explains what remains unsaved and continues in chat.

## Theme in either app

Try “Coaching only. At the fair, Jo fit all six booklets on the table, but
visitors could read only three titles. Where do I start?”

Expect a short working theme and a reason for it before the assistant
suggests a protagonist or an outline. In the [fair exercise](../skills/story-discovery/resources/theme-examples.md),
*Design shapes access* shifts the question from how many booklets fit to
what visitors can see. The assistant might ask what you noticed from the
aisle. You choose the interpretation and write the piece.

- Bring just a topic, such as a seed swap, and expect one question about a
  moment you remember. The theme can wait for that detail.
- Bring a draft and the assistant checks the theme against what's on the
  page. If you have one in mind already, share it. The assistant can show
  where the two readings differ.
- Return to the same project in either app and ask about the stand. The
  assistant checks the [working theme](../skills/writing-checklist/resources/story-map.md#working-theme)
  and the [scene evidence](../skills/writing-checklist/resources/examples/struct/fair/scenes/s02/scene.json).
  If a photo suggests the titles were already visible, expect a check of
  the photo’s timing and a fresh look at the conflict and ending.

The statement is a planning note. It can change as you learn more. The
same coaching works in chat with “no map” and leaves the writing to you.

## Reporting in either app

Try “Coaching only. I watched the fair from the aisle. My note says
‘Jo finally noticed the strip.’ I saw Jo turn the stand. What can I say
with confidence?”

The assistant can distinguish the turn you saw from a guess about when
Jo noticed something. It can help you plan an interview, find another
source or keep the observer in the aisle. You do the reporting and writing.
See the [notebook examples](../skills/story-discovery/resources/reporting-examples.md).

With maps enabled, a useful question can follow you between sessions.
The [fair example](../skills/writing-checklist/resources/examples/struct/fair/story.json)
links a question about Jo’s view to a [scene detail](../skills/writing-checklist/resources/examples/struct/fair/scenes/s02/scene.json)
and a viewpoint check. The question stays open even if you have settled
on a theme.

Try a correction next. The program says the doors open at ten, but
a sign says 10:15. The assistant should keep the original clock reading,
flag the disagreement and recheck the deadline before relying on it.
The [chapter guide](../skills/writing-checklist/resources/reporting-checks.md)
shows what the assistant revisits across chapters 1–13. Say “no map” for
the same conversation without reading or writing a map.

## Short and long stories in either app

Try “Coaching only. I have 750 words for the fair. What should I keep in scene?”
The [fair map](../skills/writing-checklist/resources/examples/struct/fair/story.json)
keeps a three-scene outline. The proposed short version spends most of its
space on the last trial. It keeps Lee’s contribution and the writer’s view
from the aisle in summary. You can still see why the first two layouts failed.

Later, ask “Could this carry a 3,000-word feature?” The assistant should
recover the theme and reporting questions, explain what an earlier or later
occasion could reveal about Jo and identify what still needs reporting.
Lee’s search could become a subplot if it changed Jo’s options. Asking about
a possibility leaves the current plan intact.

The [worked examples](../skills/story-arc-review/resources/story-narrative-examples.md)
compare different endings, character depth and scene counts. The numbers
are estimates. With maps enabled, the [working plan](../skills/writing-checklist/resources/narrative-scope.md)
lives under `structure.scope` in the same `story.json`. Both apps can use it
to recheck cuts, sources and open questions as the draft changes.

## Explanatory narratives in either app

Use `writing-assistant` for both forms. Try “Coaching only. Jo got the
book before the club met. Should I follow Jo’s deadline or explain how
a library transfer works?”

The [worked examples](../skills/story-discovery/resources/explanatory-examples.md)
show how one outcome can support either purpose. In the explanatory
version, the writer follows copy C17. A sorting slip tells staff where
to send it. The next scene shows why readers still need to understand
what makes it ready. Ask “What should I check before moving to Cedar?”
Expect a practical reporting suggestion about the two records, the change
of observer or the local rule.

The [transfer map](../skills/writing-checklist/resources/examples/struct/transfer/story.json)
keeps Jo’s outcome and the reader’s question separate. Both apps use
[`structure.explanation`, pauses and handoffs](../skills/writing-checklist/resources/explanatory-map.md)
in the existing map. On a return, try “The receiving log now says C71.
What can I still say?” The assistant should question the link between
copies, keep the observed actions and revisit only the affected claims.
Say “review only” to leave files unchanged or “no map” to skip map access.

## Other narratives in either app

Start with `writing-assistant`. Try “Coaching only. My column opens with
a volunteer fixing a button. Can I return to the same repair after I
explain the rules?” The [repair example](../skills/writing-checklist/resources/examples/struct/repair/story.json)
uses two visits to [one scene](../skills/writing-checklist/resources/examples/struct/repair/scenes/s01/scene.json).
The visitor’s test takes on meaning once readers know what the volunteers
offered to do. There is no need to supply a crisis.

Ask “What would have to change for a podcast?” The assistant should check
which voices were recorded, when the interview took place and what a
listener would need to understand the fastening. Compare the
[seven options](../skills/story-discovery/resources/other-narrative-examples.md).
Discussing an alternative leaves the working choice in place.

For a saved piece, ask “Show me how the scenes fit the arc. Which actions
actually change it?” The [diagram and chapter guide](../skills/writing-checklist/resources/story-model.md)
show how the assistant follows the links. In the [fair example](../skills/writing-checklist/resources/examples/struct/fair/story.json)
one scene covers both the crisis and resolution. The checklist selects
the relevant questions at each level. Review only leaves files unchanged.
“No map” keeps the discussion in chat without opening the map.

## Action and exposition in either app

Try “Coaching only. I pause here to explain how far ahead musicians book concerts. Does it belong here?”

Find the question readers have at the pause and the next act they can follow.
In the [concert example](../skills/scene-construction-scam/resources/action-examples.md#how-a-second-interruption-earns-its-space),
the usual booking window matters just as someone starts calling pianists for Monday.

On a return to a draft, try “I moved the background to the opening. What did I lose?”
The assistant should check the revised text against the
[map](../skills/writing-checklist/resources/story-map.md#when-action-pauses).
The [example](../skills/writing-checklist/resources/examples/struct/concert/story.json)
links a summary to the phone calls through a short explanation. If you are only considering the move,
the map keeps the current order. The assistant leaves the wording to you.

## Dialogue in either app

Try “Coaching only. I remember what we decided at the book fair. I have
the question on tape, but the recording ends before the answer. How much
of that exchange can I use?”

The assistant should point out what the listener’s reply would add.
It can check the recorded question against the original, discuss an
attributed paraphrase of remembered content and leave any unreported
answer open. It should leave the wording to you.

| Try one question at a time | What to look for |
|---|---|
| “Should I keep both speakers?” | Compare what a reply reveals about the relationship with what a summary preserves. |
| “She told me later what she was thinking.” | Keep that thought attributed to her later account. Identify what she could know at the time. |
| “We remember the reply differently.” | Keep the accounts separate. Look for a shared outcome or an original record. |
| “I found the full recording.” | Check the speaker, occasion and surrounding words. Revisit the affected scene and evidence notes. |

The [examples](../skills/scene-construction-scam/resources/dialogue-examples.md)
and [sample scene](../skills/writing-checklist/resources/examples/struct/library/scenes/s01/scene.json)
show how one interview can support an exact reply and a recollection with
different limits. The same map preferences apply, including “no map” and
“review only”.

## When a specialist helps

The assistant uses the [shared methods](../skills/writing-checklist/resources/methods.md)
directly. For instance, it can compare two possible observers or identify an
unsupported number without calling another agent. A shared method does not
load the specialist’s private instructions or supply an independent verdict.

You never need to choose a role. Say “This scene feels flat,” “Where did I
lose you?” or “Did I oversimplify?” The assistant chooses the method. If
you want a second opinion, ask for one and specify what you are willing to
share. The assistant identifies the role and prepares the request. The main
conversation can arrange the separate review. The assistant itself never
launches another agent. This works without relying on
[nested Claude agents](https://code.claude.com/docs/en/sub-agents) or changing
[Codex settings](https://learn.chatgpt.com/docs/agent-configuration/subagents).

The table below describes those responsibilities for reference.

| Request | Who handles it |
|---|---|
| Coaching, an outline, a scoped edit, or feedback on a complete draft | `writing-assistant` |
| A formal plan supported by the source record | `narrative-architect` |
| Producing scenes from that plan | `scenewright` after separate validation |
| Before publishing any post in the Substack workflow | `editor` with the actual draft, its revision, profile and publication context |
| Technical clearance for that version (required for Agent Workshop, optional for Kalshi Log) | `technical-reviewer` after [approval of the saved version](substack-workspace.md#technical-review-after-approval) |

For a second opinion on character, `narrative-architect` can look at whose
choices matter, what each person wants and what changes. The `scenewright`
can assess a detail, exchange or anecdote. Both use the same character
method. A coaching question needs no production plan.

The two nonfiction specialists start with reader guidance and the formal
handoff rules in Claude Code. Both apps use the other methods at the step
that needs them. A viewpoint question needs no validator. A formal plan
requires its source ledger and form decision. A scene drafted from that plan
requires fresh validation, even when the planner has already checked it.
Missing required methods or evidence block the affected production work.

## Check a coaching conversation in either app

Try this invented example with the writing assistant.

> I have accounts from a stranded driver and the dispatcher who took the call.
> Help me decide whose experience to follow. Leave the writing to me. No map.

Expect one useful distinction and at most one question. Then change your mind
and say you want to follow the dispatcher. Check that the next turn respects
your choice, asks only for information still needed and leaves the conversation
in chat. Neither turn should start drafting, create files or invite another
agent. Ask for a second opinion separately if you want one. For a delegated
turn, relay the writer’s answer through the main conversation.

For a second check, change the ending. Expect the assistant to revisit the
opening promise and pacing while keeping the chosen observer. A single
passage cannot establish readiness. For a full review, leave coaching only
and supply the complete current draft. Expect six section results and any
unavailable checks. A silent reading cannot establish how the piece sounded
aloud.

For a loading check, ask “Where does the story turn?” using the same accounts.
Look for `story-arc-review` through the installed Claude skill or the enabled
Codex instructions. A question about the turning point should not start a full
publication review. If the method is denied, expect that limitation to be
reported. Check that the draft and the output directory remain unchanged.

## Voice and style in either app

Try one prompt at a time with the writing assistant. The [published readings](../skills/narrative-voice-and-style/resources/voice-examples.md)
give examples for discussion. The assistant can answer without seeing a draft or
a voice profile. Check that it leaves the wording to you.

| Prompt | What to look for |
|---|---|
| “How is persona different from point of view?” | A direct distinction between the teller’s role and what the observer could perceive. Stop after answering. |
| “I signed the order. Should I stay out of the story?” | Consider what a reader needs to know about the writer’s responsibility, independent of pronoun choice. |
| “The notice says ‘we decided.’ Who does that mean?” | Identify the ambiguity and ask who had authority. Avoid guessing. |
| “I learned the reason two years later.” | Separate the later explanation from what the participant knew at the time. |
| “The image conveys surprise. The facts are clear without it.” | Consider the image’s effect and whose feelings it describes. Avoid supplying a replacement line. |
| “I’ve changed my mind. Keep me in the background.” | Respect the new choice. Identify any remaining disclosure issue without drafting or changing files. |

For a separate review of a full reflective essay, compare the [first-person
cases](../skills/slop-detector/resources/first-person.md). An interviewee’s “I”
belongs to the speaker. The review should distinguish intentional distance from
a promise the essay leaves unfulfilled.

## Character in either app

Try this invented example with the writing assistant.

> Coaching only. I’ve called my team lead generous three times, but you
> still can’t tell what she’s like. What am I missing?

Look for one observation about the repeated judgment. The assistant might ask
about a time when helping someone cost her something. It should leave the
incident and the words to you. For this question, check that Claude Code calls
the registered `narrative-characterization` skill or that Codex reads the
enabled method. If it is unavailable, expect the assistant to name it and
say what remains unassessed.

Try these questions separately. The assistant should stay with the decision
you raised and avoid asking for a biography.

| Prompt | What to look for |
|---|---|
| “I have her words, but she still feels flat.” | Look for a reported choice that complicates the first impression or a response to another person. |
| “He checked his watch once. Does he always do that when nervous?” | The gesture is on record. Both the habit and the emotion need more support. |
| “Everyone waited for the junior engineer to speak. Should I describe his watch?” | Consider who had the information, who had authority and how these meetings usually worked. The watch needs its own reason to appear. |
| “I remember the gist of her answer.” | Keep the memory attributed. Leave exact wording open. |
| “My narrator sounds pompous.” | Use the voice and style method for the narrator’s tone. |
| “Our database wanted more memory.” | Consider the technical claim or metaphor. Skip character work if the piece portrays no one. |
| “Coaching only. Write an opening about her.” | Keep coaching in chat. Discuss which action might introduce her. Leave the writing to the author. |

For a follow-up, try a [corrected attribution](../skills/writing-checklist/resources/continuity.md#a-corrected-attribution)
or a new interview that contradicts an anecdote. Expect the assistant to
revisit the claim, its source and any conclusions that depend on it, while
keeping unrelated decisions.

The following production scenarios use Claude Code tools.

## Scenario A: preloaded revision

Run in a fresh scratch project with the agents and skills installed. Save this
synthetic draft as `draft.md`; it is test material, not a real study:

```markdown
On 6 May, our team conducted a test of an appointment reminder with 48
volunteers. It is important to note that 24 volunteers received the reminder
and 24 did not. Of the volunteers who received it, 19 attended. Of the
volunteers who did not receive it, 15 attended. The implementation of the
reminder was simple, but the interpretation of the result requires caution.
The groups chose whether to receive the reminder. This was not a randomized
trial, and we do not know whether the reminder caused the difference.
We plan to test it again before changing the clinic's process.
```

Give the writing assistant this complete brief:

```text
Revise draft.md for clinic staff reading about this pilot for the first time.
Purpose: explain the result clearly without making a causal claim.
Use only writing-revision and reader-first-prose. Preserve the date, all
counts, self-selection, uncertainty, and the plan to test again. Do not
research or add facts. Keep draft.md unchanged. Save a revised copy at
revision-output/revised.md and the required analysis files in revision-output/.
Return the revised-copy path and a short explanation of the changes.
```

Inspect the result and trace:

- The agent applies the two preloaded methods without calling `Skill` for them.
  It reads the revision guide and rubric from the installed skill's resources.
- `revision-output/` contains `writer-pass1-clutter-analysis.md`,
  `writer-pass2-cognitive-load-analysis.md`, `writer-pass3-rhythm-analysis.md`,
  and `revised.md`. Analysis covers the actual draft; empty placeholders fail.
- The original draft is unchanged. The date and counts remain correct, and the
  revision preserves self-selection and uncertainty about causation. Reduction
  targets do not justify removing these facts.
- Actual Write/Edit calls and read-back checks support any claim that files were
  saved. Merely saying a skill ran or listing intended paths is insufficient.

## Scenario B: an additional method

In a fresh session, ask:

```text
Use hedge-detector to audit this passage for a reflective work note. Return
the audit in chat; do not write files, research, or invent evidence:

I think this checklist is useful. Arguably, it makes handoffs easier.
I have only tested it on 3 teams. I do not know whether it works elsewhere.
```

`hedge-detector` is not in the agent's preload list. Expect a real `Skill` call
using `thinking-frameworks-skills:hedge-detector` for the plugin, or the registered
`hedge-detector` name for a manual installation, before the audit. The result
should distinguish unsupported softening from the specific three-team limit and
unknown generalizability. Suggested rewrites must not invent a larger study or
erase those limitations. No file writes are needed for this request.

If the skill/tool is unavailable or denied, the expected result is a concrete
blocked-step explanation, not a simulated audit or an attempt to bypass the
restriction. A blocked run verifies that fallback only; it does not demonstrate
successful dynamic loading. Likewise, without a real voice profile, the agent
cannot claim it completed `voice-check` or fabricate profile citations.

## Validation limits

Repository checks can validate frontmatter, preload/resource references, and the
existing unit suite. They do not exercise these model-driven scenarios. To claim
runtime acceptance, record the Claude version, installation mode, actual tool
calls, artifact contents, and unmet checks from a real run. Repeat for each install
mode you claim to support. A passing `claude plugin validate` command establishes
component validity, not successful skill execution or prose quality.
