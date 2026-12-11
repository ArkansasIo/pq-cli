# Auto Battle — Endgame Dungeons, Raids & Activities

This is an original Auto Battle content catalogue. Its systems take inspiration from the broad activity patterns of large-scale MMORPGs and action RPGs; all encounter names, bosses, mechanics and descriptions here are original.

## Dungeon catalogue

The initial catalogue contains 12 five-player dungeons, each with three boss encounters and Story, Normal, Heroic, Mythic and Mythic+ modes. Level ranges span the existing 1–720 character progression.

| Dungeon | Recommended levels | Theme |
|---|---:|---|
| The Drowned Archive | 20–80 | Flooded library and tidal vaults |
| Embervault Foundry | 60–140 | Molten industrial forge |
| Thornwake Hollow | 100–180 | Overgrown catacombs |
| Glass Moon Observatory | 150–240 | Arcane observatory |
| Blacktide Bastion | 200–300 | Coastal fortress |
| Hollow Crown Necropolis | 260–360 | Royal crypt and soul engines |
| Skybreak Monastery | 320–420 | Floating martial temple |
| Ashen Gate Prison | 380–480 | Planar prison |
| Eclipse Spire | 460–560 | Lightless inter-realm tower |
| Worldroot Sanctum | 540–640 | Primordial root network |
| Aetherion Descent | 600–700 | Descending celestial warship |
| Abyssal Engine | 660–720 | Reality-forge endgame |

### Dungeon systems

- Party size: five; role composition is configurable rather than hard-coded.
- Modes: Story, Normal, Heroic, Mythic and Mythic+.
- Mythic+ keys: deterministic affix rotation, key level, timer, deaths, boss record and completion result.
- Encounter templates: trash packs, elite patrols, hazards, puzzles, gauntlets, council fights, split arenas and boss add cycles.
- Reward channels: equipment, crafting materials, upgrade resources, cosmetics, achievements and seasonal progression.
- Run records: instance ID, party roster, selected mode, key level, affixes, checkpoints, boss kills, deaths, elapsed time and reward eligibility.

## Raid catalogue

Four multi-wing raids provide six bosses each, with 10–20 player group sizes:

1. **Citadel of the First Flame** — Outer Ward and Flame Vault; levels 180–300.
2. **Tempest Crown** — Cloud Sea and The Crown; levels 300–420.
3. **The Shattered Worldroot** — Rootways and Heart Chamber; levels 420–560.
4. **Eclipse of Axioms** — Outer Reality and Axiom Core; levels 560–720.

Each boss dossier defines a role, mechanics, reward tags and room for phase scripting, telegraphs, add waves, enrage rules, wipe conditions and achievement challenges. Raid difficulty modes are Story, Normal, Heroic and Mythic.

## MMO-style world and guild activities

- **Archboss Incursion:** realm-wide boss event, scheduled windows, contribution credit and contested reward phases.
- **Boonstone Conflict:** guild and alliance objective control with capture and defense phases.
- **Riftstone Assault:** multi-team breach event with pylons and escalating waves.
- **Guild Castle Siege:** gates, siege engines, supply routes, capture points and defender respawns.

## ARPG-style endgame activities

- **Nightmare Seal Delves:** consumable dungeon keys select escalating variants and affixes.
- **Whisper Contracts:** rotating regional objectives and bounty progression.
- **Hellfire Surge:** timed hostile-region invasion with elite packs and reward chests.
- **Infernal Gauntlet:** wave survival with an end champion.
- **Pinnacle Depths:** solo/small-party push floors and checkpoint decisions.
- **Echoed Primordials:** rotating pinnacle bosses with entry materials and weekly reward eligibility.

## Difficulty, matchmaking and reward rules

1. Validate character level, world-tier unlock, activity unlock and party-size constraints before queue entry.
2. Match roles and item-power bands where possible; never silently remove a player's selected build.
3. Show mode, key level, affixes, expected duration, group size and loot eligibility before confirmation.
4. Use server-authoritative instance state for multiplayer: created → ready-check → active → completed/failed.
5. Award boss and completion rewards once per eligible character and lockout window; use idempotent reward claims.
6. Record personal contribution without allowing damage-only scoring to exclude support roles.
7. Keep PvE reward tables separate from PvP normalization and territory rewards.
8. Scale enemies from the existing world-tier and character-level systems; do not duplicate or override their formulas.

## Implementation boundary

The catalogue and validation helpers are implemented in `pqcli/rpg/endgame_content.py`. This is data and rules scaffolding, not a claim that live cross-server matchmaking, real-time siege simulation, raid combat scripts or server lockouts are already deployed. Those require integration with the combat, instance, party, persistence and backend services.
