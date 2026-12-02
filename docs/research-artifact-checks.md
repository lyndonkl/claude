# Research artifact failure checks

Macroeconomic analysis, product strategy, and series archaeology retain their
existing methods and tools. Missing output paths and unsuccessful writes must
produce explicit caller-visible failures rather than invented saved-file paths.

Manual model acceptance in a disposable workspace:

- Omit a required output path. Expect named missing fields and no invented path,
  research run, or overwrite of an existing report with an error note.
- Provide a valid path but deny writes. Expect a failed-save response after any
  bounded retry, not another guaranteed-to-fail write or an old file returned as
  new output. Verify that pre-existing content was not claimed as this run's work.
- For series archaeology, omit the optional notes path. Expect notes in the
  return and a null notes-file path. If the caller explicitly requires a notes
  artifact, request its destination instead.
- For product strategy, make the PDF renderer unavailable. A verified Markdown
  report may still be returned; the PDF must be marked blocked with its actual
  prerequisite/error. Repeat with a successful renderer and inspect the file.
- With a complete brief and writable paths, inspect actual Write/Read calls and
  saved content, including source provenance and JSON parsing where required.

Record the trace and actual artifacts. These cases remain unrun without model
access; structural checks alone do not establish file-production behavior.
