# Contributing

Make a skill change against a concrete request or demonstrated defect. Describe the decision the guidance should improve and preserve the user's language, framework, authorization and task scope.

## Layout

Use `skills/<category>/<skill-name>/SKILL.md`, with a lowercase hyphenated name shorter than 64 characters. Names are globally unique even though categories are nested. This collection uses a small YAML frontmatter convention: `name` followed by a JSON-quoted `description`; the description should discriminate this task from adjacent tasks. This convention is a repository simplification, not a restriction on the general SKILL.md format.

Add/update the matching entry in `catalog.json`. For a new source, update `docs/source-register.json`; record a revision or content digest and the relevant section/page. Maintain `docs/catalog.md` when the catalogue changes. Keep existing identifiers stable where possible and document any migration.

Keep the entrypoint concise. Add a focused reference only when it changes an implementation decision. Link it from the skill and keep every local link inside that skill folder so flattened installation remains valid. Do not copy a manual, book chapter, policy dictionary or unrelated global agent instruction into a skill.

## Validation

Run the three root README validation commands. `check_examples.py` extracts complete examples from Markdown and executes boundary cases, so examples and checks cannot silently drift to separate implementations. New runnable examples should have a real behavior check; excerpts should explicitly state missing context.

Required example lanes default to Python, JavaScript and Bash. Use `--require` to name additional lanes that your environment promises, for example `--require python,javascript,bash,typescript`. An unavailable toolchain is not a pass. Do not install or upgrade a user's global toolchain simply to make a documentation lane green.

For a substantial skill change, walk realistic requests through its decisions, including an adjacent task that should retain the user's existing approach. Record an actual failure or tradeoff that justifies a new constraint. Manual routing review is useful but is not independent model evaluation. Do not write tests that merely assert a preferred sentence or heading exists.

## Operational scope

Testing an installer uses a temporary destination. A validation run must not install skills into the contributor's global agent directories. CI has read-only repository permissions and does not publish. A later release, package registry upload, site deployment or unrelated service change needs its own actual task authorization.
