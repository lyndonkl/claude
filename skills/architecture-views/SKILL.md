---
name: architecture-views
description: Generate a C4 view, responsibility matrix, change comparison or scoped JSON evidence for a saved milestone. Skip unsaved drafts, contract inference and redesign.
---

# Choose a view for one question

Use the installed `architecture-history` helper and its existing private database. Resolve `H` to the absolute path of that skill's `resources/history.py`. It requires Git, Python 3.12, SQLite and jsonschema 4.18 through 4.x. Use the requested milestone and scope IDs directly when known. Use `recall ID` only to find a missing scope ID. Keep the milestone and selected rule visible across views. If the data is missing, name the missing record and return to reconstruction. Do not fill gaps with current code.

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
| What should an independent reviewer see? | `packet M1 import.identity --review` | Give the neutral claim, obligation, original references and excerpts to the reviewer. |

Check the returned ID, full commit and rule against the assignment before sharing JSON. The review export omits author status, rationale text, role judgments, surrounding graph and notes. It includes references from the rule, its roles and rationale. Inspect the excerpts for missing setup and sensitive material. If a new candidate is still in chat, select the same fields by hand. Do not record a draft merely to produce a packet.

The diagrams use Mermaid flowcharts with C4 levels and labeled arrows. Higher levels collapse endpoints. A relationship between two groups cannot establish a complete execution path. Pair a comparison with the same node names and order where possible. The JSON comparison covers selected fields. Check the source diff for edits within unchanged line ranges and the snapshots for changes in rationale or uncertainty.

For a code-level question show the symbol and test from the packet. A diagram is rarely needed there. Distinguish a caller supplying an identifier from a caller deciding its storage representation. For a missing role show “unknown”. A forwarding layer may still own authorization or compatibility. Use the smallest view that lets the reader answer the question and cite the revision. If requested, save derived output in the private study directory. Keep generated diagrams disposable.
