# Contributing to Auto Battle

## Before making changes

- Read [the architecture overview](docs/ARCHITECTURE.md) and [UML diagrams](docs/UML.md).
- Preserve the `pqcli` import package, command and legacy save compatibility unless a migration is explicitly included.
- Keep browser-only behaviour separate from server-authoritative multiplayer claims.
- Use original names, writing, art and game data. Respect third-party licenses and attribution.

## Development setup

```sh
uv sync
uv run pytest -q
uv run prek run --all-files --show-diff-on-failure
```

Run tests serially when debugging with `uv run pytest -n0 -q`.

## Implementation expectations

- Add tests for new rules, edge cases and regressions.
- Prefer deterministic domain logic and stable content IDs.
- Validate data at boundaries and avoid silently accepting malformed saves.
- Update the README, relevant system documentation and UML when behaviour or architecture changes.
- Do not commit credentials, private player data, generated secrets or unlicensed assets.
- Label UI scaffolds and planned backend services accurately.

## Pull request checklist

- [ ] Tests and applicable lint checks run.
- [ ] Existing CLI and save compatibility considered.
- [ ] Browser navigation and mobile layout checked when UI changes.
- [ ] Documentation and diagrams updated.
- [ ] License and asset provenance verified.
