# ARPG / MMORPG Domain Systems

The `pqcli.rpg` package contains an additive role-playing game domain layer.
It is intentionally separated from the original Progress Quest simulation so
existing characters and legacy save files continue to work.

## Systems included

| Area | Modules | Responsibility |
|---|---|---|
| Character and combat | `character`, `stats`, `stat_framework`, `combat`, `effects` | Attributes, resources, mitigation, damage, buffs, debuffs and status effects |
| Enemies and bosses | `enemies`, `expansion_content` | Enemy ranks, affixes, boss phases, telegraphs, bestiary and loot-themed content |
| Equipment and loot | `equipment`, `loot`, `expansion_content` | Gear slots, item power, PvE/PvP stat tables, rarity and affixes |
| Progression and builds | `progression`, `abilities`, `skills` | XP, level cap 720, attribute points, talent trees, cooldowns and loadouts |
| Quests and world | `quests`, `world` | Objective tracking, quest logs, biomes, zones and level-based zone lookup |
| Instances | `instances` | Dungeon / raid instance lifecycle and party association |
| Professions and economy | `crafting`, `economy` | Recipes, profession requirements, market listings and multi-currency wallets |
| Multiplayer social | `multiplayer`, `mail` | Party membership, guild roles, leadership, friends, blocks and player mail |
| Endgame and meta | `pvp`, `factions`, `achievements`, `seasons` | Rating ladders, reputation standings, achievements and seasonal reward tracks |
| Persistence | `persistence` | Versioned JSON snapshots for the new domain state |

## Integration boundary

These modules provide game rules and in-memory domain objects. They do **not**
claim to provide a production online MMO backend. Real multiplayer requires
an authoritative server, authentication, database transactions, matchmaking
transport, anti-cheat validation, rate limiting, observability and deployment
configuration. Keep those services outside the terminal game process.

The versioned `DomainSnapshot` is a JSON serialization boundary for new RPG
state. Do not replace or reinterpret the existing Progress Quest save format.
A migration should be explicit and versioned.

## Development

Run the focused tests:

```console
uv run pytest tests/rpg/test_mmorpg_systems.py -q
```

Run the full suite:

```console
uv run pytest
uv run ty check
```
