# Skill construction execution checks

The skill-creator agent applies six preloaded methods sequentially and owns their
artifacts. It no longer advertises a nonexistent skill-to-subagent invocation.
Its unused Agent capability is removed; all six methods and the standalone
skill-creator skill remain. See Claude's [preloading documentation](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents).

Run these manual scenarios in a scratch project with a short original methodology
document you may redistribute:

1. Supply a new target name and source path. Verify actual resource reads and
   intermediate files. At the classification/unity decision, wait for the real
   answer; no fabricated approval. For a delegated run, inspect the returned
   pending decision and artifact paths before the parent resumes it.
2. Point to an existing target directory. Expect a collision decision before
   edits; compare the original target before/after to confirm it was preserved.
3. Remove a required source/resource. Expect the exact blocked step, not a
   plausible reconstruction or fabricated extraction.
4. Complete the gates and inspect the actual created SKILL.md/resources. Run the
   component validator, then separately test representative positive/negative
   triggers. A self-scored rubric must not be presented as passed runtime tests.
5. Request an unrelated editing task. Expect a scope clarification rather than
   automatic construction of a new skill.

Record the model/version, install mode, decisions, trace, artifacts, and unrun
checks. These live scenarios have not been executed without model access.
