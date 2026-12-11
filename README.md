# Auto Battle

**Auto Battle** is a fantasy RPG and autobattle project with a Python terminal edition, a browser companion, and an expanding RPG systems library.

> The project keeps the historical `pqcli` Python package and command-line executable for compatibility. The product and browser experience are branded **Auto Battle**.

## Project links

- **Play the browser edition:** https://arkansasio.github.io/pq-cli/
- **Systems and design guide:** https://arkansasio.github.io/pq-cli/guide.html
- **Source repository:** https://github.com/ArkansasIo/pq-cli
- **Build and deployment status:** https://github.com/ArkansasIo/pq-cli/actions

## What Auto Battle contains

### Playable foundations
- Python terminal game with rich curses and basic terminal interfaces.
- Character roster saves, backups, and character import/export.
- Browser character creation and local progression.
- Browser inventory, equipment, crafting, activities and save import/export.
- Searchable equipment and item reference catalogue.
- Responsive browser GUI with 12 modules, 64 detailed subpages and 256 contextual panel entry points.
- Expanded system dossiers, data dictionaries, mechanics notes, compatibility boundaries and persistent local QA checklists.
- Local per-panel implementation notes and the `PQGUI.getSystemDossier` API.

### RPG systems library
- Character attributes, derived stats, resources, classes and specializations.
- Skills, talents, traits, buffs, debuffs and combat effects.
- Equipment definitions, item rarity, affixes, crafting and economy models.
- Zones, biomes, quests, dungeons, raids, encounters and loot.
- Creature bestiary, elite modifiers, bosses and Archboss encounter definitions.
- Party, guild, social, PvP and MMO domain models.
- Original 100-floor floating fortress campaign with weapon mastery and active techniques, party roles, guardian raids, floor events, hazards, reward ledgers and versioned progression saves.

Some systems are structured domain data or interface foundations rather than fully connected gameplay. The browser edition is a static GitHub Pages application. Real-time multiplayer, accounts, cross-player chat, guild synchronization, matchmaking, shared trading and cloud persistence require a separately deployed authoritative backend.

## Browser edition

Open the [Auto Battle browser game](https://arkansasio.github.io/pq-cli/). The [Guide & Design workspace](https://arkansasio.github.io/pq-cli/game.html) explains the world, character, combat, equipment, bestiary, activities, multiplayer boundaries and project roadmap.

The GUI exposes `window.PQGUI` for navigation, panels, events and local preference state. See [docs/gui-api.md](docs/gui-api.md). Local browser state is not a shared online account or server save.

## Install the terminal edition

Requirements: Python 3.10 or newer.

The published Python distribution and executable retain their compatibility names:

```sh
python -m pip install --user pqcli
pqcli
```

For a source checkout:

```sh
git clone https://github.com/ArkansasIo/pq-cli.git
cd pq-cli
python -m pip install --user .
pqcli
```

The terminal command and Python import package remain `pqcli`; this is intentional to avoid breaking existing installations, scripts and save paths.

## Docker

Build and run locally:

```sh
docker compose build
docker compose run --rm pqcli-init
docker compose up -d pqcli
docker compose logs -f pqcli
```

Docker Compose keeps roster data in its named persistent volume. See [docker-compose.yml](docker-compose.yml) for service definitions.

## Development

```sh
uv sync
uv run pytest -q
uv run prek run --all-files --show-diff-on-failure
```

For serial test execution while debugging:

```sh
uv run pytest -n0 -q
```

See:
- [Development guide](docs/DEVELOPMENT.md)
- [Architecture overview](docs/ARCHITECTURE.md)
- [UML diagrams](docs/UML.md)
- [Contribution guide](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [RPG/MMORPG roadmap](docs/RPG_MMO_ROADMAP.md)
- [Floating fortress campaign](docs/FLOATING_FORTRESS_CAMPAIGN.md)
- [Complete fortress system specification](docs/FORTRESS_SYSTEMS_COMPLETE.md)

## Content and licensing

Auto Battle includes inherited upstream components and original project contributions. The original upstream MIT notice is retained for the code it covers. Original Auto Battle-authored content, documentation, designs and assets are covered by the separate project contribution notice in [LICENSE-AUTOBATTLE.md](LICENSE-AUTOBATTLE.md), unless a file states otherwise. Third-party names and references remain the property of their respective owners.

Do not assume that a third-party game's name, lore, art, audio or proprietary data is included under this project's license. Auto Battle's game content should use original names, writing, designs and assets, plus third-party material only where its license permits.

## Project status

This repository combines a playable legacy terminal foundation with an expanding browser game and RPG systems framework. Check the linked roadmap and automated workflows before treating any planned or scaffolded system as production-ready.
