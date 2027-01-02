---
name: architecture-views
description: Explain a recorded Git milestone with C4 diagrams, a responsibility matrix, a change comparison or one rule's AI context. Use after architecture-history records the snapshot.
---

# Choose a view for one question

Use the installed `architecture-history` helper and its existing private database. Resolve `H` to the absolute path of that skill's `resources/history.py`. It requires Git, Python 3.12, SQLite and jsonschema 4.18 through 4.x. Use `recall ID` to locate the scope IDs. Keep the milestone and selected rule visible across views. If the data is missing, name the missing record and return to reconstruction. Do not fill gaps with current code.

Append one of these argument lists to `python3 -B "$H" --repo "$REPO" --db "$DB"`. Replace the example IDs with the actual ones.

| Reader's question | Arguments | What to check |
|---|---|---|
| Who interacts with this software? | `view M0 context imports` | Focus on one system and direct neighbors. |
| Where does it run and store data? | `view M0 containers imports` | Separate runtime applications and stores. |
| Which parts of one application collaborate? | `view M1 components app` | Use a container ID. Check neighboring dependencies. |
| What happens on a retry? | `view M0 scenario upload` | Follow the numbered steps. An illustrated path needs a trace to establish runtime order. |
| Where is the same decision made twice? | `view M1 matrix` | Read down one rule column. Inspect each deciding module's evidence. |
| What changed since the parent? | `view M1 changes` | Inspect structural, contract, role, scenario and source-binding changes separately. |
| What should an agent inspect? | `packet M1 import.identity` | Read the scoped JSON with exact evidence excerpts. Never pass the full database to a blind exercise. |

The diagrams use Mermaid flowcharts with C4 levels and labeled arrows. Higher levels collapse endpoints. A relationship between two groups cannot establish a complete execution path. Pair a comparison with the same node names and order where possible. The JSON comparison covers selected fields. Check the source diff for edits within unchanged line ranges and the snapshots for changes in rationale or uncertainty.

For a code-level question show the symbol and test from the packet. A diagram is rarely needed there. Distinguish a caller supplying an identifier from a caller deciding its storage representation. For a missing role show “unknown”. A forwarding layer may still own authorization or compatibility. Use the smallest view that lets the reader answer the question and cite the revision. If requested, save derived output in the private study directory. Keep generated diagrams disposable.
