# Finance script locations

The valuation coordinator resolves an absolute installed skills root and passes
it to workers as `skills_root`. It may be a plugin's skills directory, a manual
`.claude/skills` directory, or another caller-supplied installed location. It is
separate from the consumer workspace containing mandate and analysis artifacts.

Agent examples use `<skills>` as explanatory notation. Replace it with the real
path before execution and quote paths containing spaces. Do not type angle
brackets literally or assume that a relative script name resolves from the
consumer project. Supporting resources come from the same installation.

For example, from any consumer directory, set the actual installed root and run:

```sh
finance_skills_root="/absolute/path/to/installed/skills"
python3 "$finance_skills_root/dcf-valuation-engine/resources/dcf.py" selftest
```

This reuses the earlier portability work while preserving the retired readability
feature's removal. No financial model, fixture, or calculation rule changes.

## Acceptance

Offline: copy the relevant skill and sibling dependencies to a temporary path
containing spaces, run its selftest by absolute path from another working
directory, and verify that results match. A missing root/script must fail before
the analysis gate; it must not silently fall back to a maintainer path.

Live: inspect a coordinator/worker trace for the same `skills_root` handoff,
quoted real script paths, actual command results, and artifact checks. The
offline portability check does not prove this model behavior. Live acceptance
remains unrun without model access.
