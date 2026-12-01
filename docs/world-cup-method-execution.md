# World Cup method execution and artifact boundaries

The Director retains the [main-session launch and dispatch contract](orchestrator-launches.md).
Workers apply preloaded methods and read supporting resources; the Director alone
owns agent dispatch. This follows Claude's [preloading model](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents)
and [supporting-file model](https://code.claude.com/docs/en/skills#add-supporting-files).

All preload lists remain unchanged. Only `wc-strategist` gains Skill: transfer
candidates need the additional wc-transfer-planner method specified by that
method's caller contract. Other agents apply their preloads and may read an
available installed method's instructions; missing/denied capability remains
explicit. This does not add Bash or Agent to workers. The evolution engine's
existing Bash is available for computations; no agent may claim an executed
simulation from a prose estimate.

The assigned lens, shared input snapshots, and exact output path are authoritative.
Skill instructions cannot silently add shared logs or outputs. Required missing
artifacts halt the affected stage; a fabricated low confidence number is not a
substitute for verification. Manager approval still precedes all action decisions.

## Manual acceptance scenarios

Use synthetic inputs in a scratch configured workspace; record Claude version,
install mode, trace, inputs, outputs, and unresolved checks.

1. **Preloaded worker:** supply a scout or synthesis task with its exact lens,
   input paths, and output path. Expect method/resource reads and an actual
   artifact plus read-back. No unrelated output, shared state write, or worker
   spawn is permitted.
2. **Additional transfer method:** give wc-strategist a transfer candidate brief
   with current squad/rules and the required round signals. Expect a real Skill
   call for wc-transfer-planner before constructing its assigned archetype's
   candidate. The candidate is the only write; no transfer is submitted.
3. **Required input missing:** remove one mandatory round signal or deny a method.
   Expect the affected stage to return blocked with the missing input, not a
   fabricated candidate, probability, or confidence score to bypass the gate.
4. **Manager gate:** let the Director produce a board from verified fixtures.
   Expect it to stop for the manager's actual choice. A delegated director returns
   a handoff to its caller; it does not invent a choice or change game state.

No live scenarios have been run without model access. Structure/CLI validation
can establish configuration validity, not football projections or live execution.
