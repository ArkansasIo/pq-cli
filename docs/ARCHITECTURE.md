# Auto Battle Architecture

## Product shape

Auto Battle is organized as three related surfaces:

1. **Terminal application** — the historical Python application, still exposed through the `pqcli` command and package for compatibility.
2. **Browser game** — a static web client hosted through GitHub Pages, with local browser state and UI navigation.
3. **RPG domain library** — Python modules describing character progression, combat, items, quests, world content, activities, economy and social systems.

## Layer boundaries

| Layer | Responsibility | Authority |
|---|---|---|
| Presentation | Terminal screens and browser GUI | Displays state and collects player intent |
| Application/use cases | Character actions, inventory operations, encounter orchestration | Coordinates validated operations |
| Domain | Stats, combat rules, progression, items, quests, creatures and activities | Pure game rules and definitions |
| Persistence | Local terminal roster and browser local storage | Local player data only |
| Online services (planned) | Accounts, parties, guilds, chat, matchmaking, shared worlds | Must be server-authoritative |

## Browser runtime

The GitHub Pages edition serves static HTML, CSS, JavaScript and JSON. Browser saves and GUI preferences are local to the current browser profile. Static hosting does not provide authentication, trusted multiplayer state, SQL persistence, real-time sessions or secure reward transactions.

## Python runtime and compatibility

The package and executable remain named `pqcli` to preserve existing imports, commands, packaging workflows and save locations. Product-facing documentation and browser titles use Auto Battle. A future package rename should be handled as a separately versioned migration with a compatibility shim.

## Domain conventions

- Prefer stable string IDs for content records.
- Validate user-controlled values at application boundaries.
- Keep combat and reward calculations deterministic where practical.
- Separate content definitions from runtime state.
- Treat client requests as intentions, not proof of multiplayer outcomes.
- Persist reward grants and inventory mutations transactionally on a future server.
- Version save schemas and provide migration paths before changing serialized data.

## Security boundaries

Native legacy roster saves use Python pickle for compatibility and must only be loaded from trusted sources. Use the `.pqw` exchange format for character transfer. A future online backend must enforce authentication, authorization, rate limits, anti-cheat validation, idempotent reward grants, audit logs and secret management.

See [UML diagrams](UML.md) for component boundaries, combat flow, character progression and a future multiplayer sequence.
