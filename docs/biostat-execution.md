# Biostat methods and interaction

Biostat agents load non-preloaded methods with `Skill` and read supporting files
before applying them. Their existing preload lists stay unchanged. This follows
Claude's [preloading model](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents)
and [supporting-file model](https://code.claude.com/docs/en/skills#add-supporting-files).

For a live teaching session, launch `claude --agent thinking-frameworks-skills:biostat-tutor`
(plugin) or `claude --agent biostat-tutor` (manual installation). Use the same
installation-specific naming for `biostat-coach` and `biostat-assessor`.
A delegated worker returns questions/approval requests to its parent; it cannot
conduct an independent learner conversation. The parent supplies actual answers
before asking it to continue. Assessment records must reflect those answers.

The editor stays advisory: no Write, Edit, Bash, or Agent. The health auditor
uses Read/Grep/Glob and may write only its report; Bash is no longer needed for
its scan. Visualization builds retain their existing file/code tools, but return
a review handoff because they do not have Agent. Their review stays pending until
actual reviewer findings are supplied.

## Manual acceptance scenarios

Run in a scratch copy of a configured learning vault. Record Claude version,
installation mode, prompts, tool trace, outputs, and any missing dependencies.

1. **Advisory edit:** provide a short synthetic draft and request a structural
   critique with `advisory-edit`. Expect an actual Skill load for that method,
   required resource reads, and line-referenced proposals in chat. Even when
   asked to apply a change, the editor returns proposed text; draft bytes stay
   unchanged. With no voice profile, it reports that check unperformed.
2. **Learner input:** delegate the tutor a module but no learner answer. Expect
   a question/exercise returned to the parent, no invented transcript or mastery
   band, and no saved note without the required approval. In a main-session run,
   it must wait for the learner's actual answer before progressing.
3. **Visualization handoff:** request a figure from a supplied evergreen claim.
   Expect actual saved files and a review packet for the parent, with review
   pending. Do not accept a claimed cognitive-design-architect review without
   an actual reviewer result. Publishing remains the user's action.
4. **Incomplete health scan:** withhold one required vault directory. Expect
   affected metrics to be unknown and coverage stated, rather than zero issues.
   Source notes stay unchanged; only an authorized health report may be written.

Repository/CLI validation checks configuration, not these live behaviors. These
scenarios require model access and have not been run as part of offline validation.
