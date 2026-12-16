## Preserve user changes

Never delete, overwrite, reset, or exclude user files or changes based on an assumption that they are generated or unnecessary. Before destructive cleanup or changing a file whose origin or purpose is uncertain, ask the user. When asked to stage or commit all changes, preserve and include all existing tracked and untracked changes.

## Tooling

Use mise for project tools and tasks. Run `mise install` to install the pinned Python and uv versions, `mise run setup` to create/update the environment with uv, and `mise run test` to run tests. Use `uv` for Python environments and dependencies; don't install project packages globally.

## Agent skills

### Issue tracker

Issues and specs live as markdown files under `issues/`. See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context domain docs. See `docs/agents/domain.md`.
