# Math coach execution checks

The math coach applies its preloaded teaching methods directly, reads supporting
resources, and uses Skill only for needed additional methods. Its existing tools
and preloads remain unchanged. See Claude's [preloading model](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents).

Manual scenarios, requiring model access:

- Ask for a worked 2×2 matrix example using the preloaded walkthrough. Inspect
  resource reads, preserved input values, and an explanation rather than an
  unnecessary Skill call or a claimed independent worker.
- Ask for `d3-visualization` as an additional method. Inspect a real registered
  Skill call before its workflow is applied. Deny that call in a second run and
  expect an explicit limitation, not a simulated invocation.
- Ask for a matplotlib plot in a scratch location. Verify the actual command,
  file, and output inspection. Missing matplotlib must not yield a fake saved
  image or a fabricated successful run.
- Delegate a lesson that needs the learner's answer. Expect the pending question
  returned to the parent, not an invented student response or mastery claim.
- Ask an unrelated task. Expect scope clarification instead of forcing a lesson.

Record model/version, install mode, trace, artifacts, and failures. Structural
checks do not execute these scenarios; live acceptance remains unrun.
