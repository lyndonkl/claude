# One architecture snapshot

Use [snapshot.schema.json](snapshot.schema.json) for the exact fields. This is a fictional example. Replace the commit and evidence with the actual paths and inclusive one-based lines at that commit. IDs are local to a study and stable across snapshots. Prefer semantic names to file names.

```json
{
  "schemaVersion": 1, "id": "M0", "previous": null,
  "commit": "0000000000000000000000000000000000000000",
  "summary": "A repeated submission returns the first job.",
  "next": "Trace the next delivery path and check which module chooses the key.",
  "evidence": {
    "make": {"kind": "source", "path": "app.py", "start": 1, "end": 2, "symbol": "submit"},
    "repeat": {"kind": "test", "path": "test_app.py", "start": 1, "end": 3}
  },
  "elements": {
    "user": {"kind": "person", "name": "Uploader", "description": "Submits a file.", "refs": ["repeat"]},
    "imports": {"kind": "system", "name": "Imports", "description": "Records jobs.", "refs": ["make"]},
    "app": {"kind": "container", "parent": "imports", "name": "Import app", "description": "Handles uploads.", "technology": "Python", "refs": ["make"]}
  },
  "links": {
    "submit": {"source": "user", "target": "app", "label": "Submits file and ID", "refs": ["repeat"]}
  },
  "rules": {
    "import.identity": {
      "version": 1, "status": "supported",
      "contract": "Retrying the same request returns the original job.",
      "obligation": "Reuse the request ID for a retry.",
      "detail": "How the storage key is constructed.",
      "refs": ["make", "repeat"],
      "roles": [{"element": "app", "role": "decides", "refs": ["make"]}],
      "question": "Can identical files have different request IDs?"
    }
  },
  "scenarios": {
    "upload": {"name": "Retry an upload", "rule": "import.identity", "steps": ["submit"], "refs": ["repeat"]}
  }
}
```

- Each snapshot is complete for the selected scope. Use empty objects for unknown links, rules or scenarios. Each person or system is a root. Each container has a system parent and each component a container parent. Link endpoints must exist. A scenario follows a continuous sequence of directed links. Label reconstructed routes as illustrations.
- Cite committed UTF-8 text as source, test or document. Include setup as well as the assertion. The helper checks path and lines. Reviewers verify symbol identity, relevance and claim meaning. If a GitHub discussion is unavailable in the pinned tree, preserve its permalink and date in a note when available. Keep the reason unresolved in the snapshot.
- A supported rule needs test evidence. Use hypothesis for incomplete evidence, disputed for contradictions. Supply optional `rationale` as `{"text":"…","refs":["decision"]}` only with a directly supporting document. A missing rationale is unknown. Version the contract when its promise or caller obligation changes. A refactor can preserve that version.
- Assign one principal role per element per rule. A module decides a policy, supplies an input, forwards a value, enforces a constraint or depends on the guarantee. Cite source for each of these. Mark a role unknown with a reference to the unresolved boundary. Multiple decision makers are a review signal. Missing data cannot establish absence.
