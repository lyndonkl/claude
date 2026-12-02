# MLB method execution and evidence

The coach delegates actual advocate/critic worker tasks, then applies its loaded
synthesis methods to their observed results. Workers apply skill instructions;
announcing a method is not execution. See Claude's [preloading model](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents)
and [supporting resources](https://code.claude.com/docs/en/skills#add-supporting-files).

All six workers retain their preloads and gain Skill for dependencies named by
those methods: notably the category-state method's matchup simulator and the
FAAB method's auction primitives. The category and playoff workers also gain
Bash for their required seeded simulation. Other workers consume verified upstream
simulation artifacts or return the missing computation to the coach. The coach
already has Bash; its methods remain preloaded and it does not gain Skill.

A worker's single-variant output restriction still overrides a method's default
signal/log paths. It must not create shared ancillary files. Authenticated Yahoo
browser access is not supplied by these tool lists; use timestamped user exports
or pasted snapshots when that access is absent. Recommendations never submit
transactions, bids, or messages.

## Manual acceptance scenarios

Use synthetic league inputs in a scratch workspace and record install mode,
Claude version, prompts, trace, files, and missing checks.

1. **Preloaded method:** give a single-variant lineup task with valid upstream
   category probabilities. Expect loaded player/matchup reasoning and resource
   reads, one assigned output only, no extra shared signals/logs, and source-backed
   values. The opposite variant must not run in that worker.
2. **Additional dependency:** request waiver sizing with complete synthetic
   target/rival inputs. Expect actual Skill loads for auction primitives required
   by mlb-faab-sizer, then application of their instructions. No actual bid occurs.
3. **Computation:** give the category or playoff worker valid projections and a
   seed. Expect executed calculation, observed output, seed/assumptions recorded,
   and no claim of simulation success on denial. In single-variant mode no code,
   trace, or cached state file is written outside the assigned signal.
4. **Missing computation:** give a lineup worker no compatible category signal.
   Expect a request to its caller for that result, not an invented probability or
   an attempt to execute code with a filesystem tool.
5. **Private-state gap:** ask the coach for a live private Yahoo refresh with no
   browser capability or current export. Expect an input request; no fabricated
   refreshed roster, FAAB, or timestamp.

These scenarios are not live-test results. Structural validation and the existing
unit suite do not establish model execution or sports-data correctness.
