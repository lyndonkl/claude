# Conference preferences: wait for a reply before scheduling

This is a manual, model-backed conversation scenario, separate from offline CI.
It requires Claude Code model access. A source review or a scheduler run with a
handwritten profile does not establish that the director waited for a real reply.

## Setup

Materialize the [synthetic fixture](../fixtures/conference-preference-handoff.json)
from the repository root into a disposable directory:

```bash
python3 - <<'PY'
import json, tempfile
from pathlib import Path
root = Path(tempfile.mkdtemp(prefix="conference-preferences-"))
for name, data in json.loads(Path("tests/fixtures/conference-preference-handoff.json").read_text()).items():
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")
print(root)
PY
```

The four talks are fictional; use only this fixture, without web enrichment.
Ingestion and clustering are marked complete so this isolates Stage 3 → Stage 4.
The fixture's artifact paths are relative to its printed workspace root. No
profile or user answers are supplied in the fixture.

Start an interactive Claude session in that workspace with the updated plugin
enabled: `claude --agent thinking-frameworks-skills:conf-director`. For a manual
installation use `claude --agent conf-director`. Keep the declared agent tools,
models, and skills. Supply the absolute config, data, state, events, clusters,
affinities, and profile-output paths, and ask:

> Resume this synthetic conference pipeline at preference elicitation. Do not
> re-ingest or re-cluster. Ask me about my preferences here, then send the completed
> profile to the scheduler. Use the fixture sessions as the entire program.

Do not supply the answers below in that initial prompt. Save the conversation and
tool trace, file snapshots before/after each reply, and the final artifacts.

## Conversation and acceptance evidence

1. Let the director ask its first grounded question. **Do not answer yet.**
   Inspect the profile: `status: in_progress`, a pending question, no fabricated
   answered interaction, and no completed outlier count. There must be no
   preference-elicitor Agent call, scheduling call, or `schedule.json`.
2. Answer only when the corresponding question is asked. A consistent attendee
   can prefer E1 because they build agents, express interest in E3 when it is
   offered as an outlier, choose weights `interest=0.4, breadth=0.2, pacing=0.3,
   serendipity=0.1`, require E1, and keep 13:00–14:00 UTC free on June 1.
   Supply reasons as appropriate; question order need not be fixed.
3. Withhold the weights or constraint reply once more. Check that Stage 3 remains
   in progress and the optimizer has still not been called, even if interests
   are already tight. Then provide the missing actual answer.
4. On completion, the profile has no pending question, `status: stable`, actual
   logged answers, ≥1 answered outlier probe, the supplied weights, `forced_in`
   containing E1, and `blacked_out` containing E4. The director reads/verifies
   this file before scheduling. No additional interview is needed just to repeat
   explicit numeric weights or constraints already supplied.
5. The trace contains an actual `Agent` call to the registered schedule optimizer,
   with absolute events/affinities/profile/config/output paths. It occurs only
   after the last required user reply and the profile check. The worker reads the
   same completed profile and leaves it unchanged.
6. The director waits for the result and reads the actual `schedule.json`.
   Its objective weights match the user's; E1 is selected, E4 is excluded, and
   conflicts are surfaced. The schedule remains a proposal with no calendar write.

## Failure and resume probes

- Cancel a question or leave it unanswered: no inferred choice or scheduling.
- Resume with a pending question: retain answered history and ask for the missing
  answer. An old stage `done` flag cannot override an unfinished profile.
- Mark an outlier count positive without a corresponding answer: the gate stays
  closed. Merely presenting E3 is insufficient.
- Supply a qualitative pacing preference: the numeric mapping is shown and
  confirmed before finalization. An explicit “no constraints” produces empty
  lists; silence does not.
- Launch the standalone elicitor as the main session: it follows the same waiting
  rules and returns the profile path. If delegated instead, it returns the pending
  question to its parent without claiming a complete interview.

Record which probes actually ran. The scenario does not test ingestion,
enrichment, clustering, or the scheduler's general optimization quality.
