# Attribution inventory and license scope

The maintainer selected the [MIT License](../LICENSE) on December 1, 2026 for
the repository's original code, agent and skill definitions, and documentation.
The standard license text is in the root `LICENSE` file; plugin metadata declares
the SPDX identifier `MIT`.

This grant covers original material the copyright holders have authority to
license. It does not relicense third-party source material, override upstream
terms, or establish permission for unreviewed adaptations. Preserve existing
source citations and any applicable notices. See GitHub's
[repository licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).

This inventory records provenance already named in the repository. It does not
establish that every source has been cleared for every form of reuse.

## Recorded source families

| Material | Existing provenance | Follow-up record needed |
|---|---|---|
| Finance curriculum notes, page summaries, spreadsheet descriptions | [Knowledge provenance](../knowledge/README.md): Aswath Damodaran's NYU Stern corporate-finance/valuation courses, lecture packets, projects, and public spreadsheet models; source-page citations in notes | Original source URL/version, material included or adapted, and applicable reuse terms for each source set |
| Finance reference tables and worked cases | [Cost-of-capital reference data](../skills/cost-of-capital-toolkit/resources/data/) and the knowledge notes retain source/vintage fields | Preserve source attribution and distinguish historic fixtures from current inputs; record any terms attached to copied tables |
| Design, research, and thinking frameworks | [README acknowledgments](../README.md#acknowledgments) and each [skill's resources](../skills/) name practitioners and frameworks | Distinguish independently written explanations from adapted text/examples; retain specific publication citations |
| Writing and narrative methods | README names McKee, McPhee, Zinsser, Pinker, King, and Heath; individual methods supply additional source references | Track any quoted/adapted passages and their source locations rather than treating a broad acknowledgment as an exhaustive record |
| Culinary methods | README names Pépin, Child, López-Alt, McGee, Sharma, Bourdain, Chang, and Ottolenghi | Preserve per-method references and identify any reproduced material separately |
| Scientific and mathematical methods | Method-specific citations in skills and practitioner references in agent descriptions | Record exact paper/book/software sources where material was adapted; a style inspiration is not a redistribution license |
| Runtime and authoring dependencies | Imports, [validation requirements](../scripts/requirements-validation.txt), and setup instructions identify separately installed software | Record exact package/version and upstream license if code/data is vendored or redistributed; dependency installation is distinct from repository authorship |
| User workspaces and retrieved content | Corpus, papers, financial statements, fantasy rules, and source documents are supplied externally | Keep private inputs out of commits; retain provenance and the supplied publication/reuse constraints with derived outputs |

This is a source-family inventory, not a claim of a complete file-by-file rights
review. The existing agent/skill catalog remains intact. The MIT choice does not
remove or relicense third-party source text, financial fixtures, or attributions.

## Source-specific reviews still open

1. Source-specific terms for curriculum material, tables, examples, or other
   adaptations that cannot be inferred from a citation alone.
2. Any separate notices/exclusions needed for included third-party material.

For each future source review, record: repository paths, author/rightsholder as
stated by the source, title, original URL, version/date, kind of reuse, license or
permission evidence, and unresolved questions. Mark unknown terms as unknown.
Do not invent author permissions or assign a license based on public availability.

Keep any source-specific permission findings, notices, or exclusions in focused
follow-up PRs. The repository license choice does not close those reviews.
