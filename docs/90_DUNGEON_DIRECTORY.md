# Auto Battle — 90 Dungeon Directory

Auto Battle now defines **90 original five-player dungeons**, each with three boss encounters, five core difficulties (Story, Normal, Heroic, Mythic and Mythic+) and an unlock tier from 1–9. The catalogue spans character levels 1–720. Each instance has a distinct theme, three named bosses and encounter mechanics.

All names and encounters are original Auto Battle content. The catalogue uses broad MMO and action-RPG activity conventions without reproducing another game's protected maps, scripts or encounter text.

## Original launch dungeons (1–12)

1. The Drowned Archive
2. Embervault Foundry
3. Thornwake Hollow
4. Glass Moon Observatory
5. Blacktide Bastion
6. Hollow Crown Necropolis
7. Skybreak Monastery
8. Ashen Gate Prison
9. Eclipse Spire
10. Worldroot Sanctum
11. Aetherion Descent
12. Abyssal Engine

## Regional dungeon expansion (13–90)

Each region below contains six five-player instances. The source catalogue defines the level range, world-tier unlock, theme, and three boss dossiers for every entry.

### Frostmere Reach (13–18)
- Rimewatch Keep
- Blueglass Vault
- Wintervein Hollow
- Frostbound Crypt
- Snowblind Bastion
- Aurora Sanctum

### Sunscar Expanse (19–24)
- Suncleft Temple
- Mirage Cistern
- Dunegrave Tomb
- Scorpion Crown
- Glasswind Prison
- Oasis of Ash

### The Redwaste (25–30)
- Rustfang Quarry
- Bloodstone Hold
- Cindertrail Caverns
- Dustlord Sepulcher
- Ironroot Warren
- Red Banner Fortress

### Moonfen Marches (31–36)
- Wispwater Chapel
- Drowned Bellworks
- Mirewatch Refuge
- Moonlit Barrows
- Bogmother's Den
- Sable Reed Monastery

### Stormcoast (37–42)
- Galehook Lighthouse
- Saltspire Garrison
- Thunderhead Vault
- Shipbreaker Warrens
- Tempest Reliquary
- Tidecaller Arena

### The Deepdelve (43–48)
- Obsidian Mine
- Echoing Geode
- Underking's Court
- Crystal Maw
- Buried Foundry
- The Blind Labyrinth

### Verdant Expanse (49–54)
- Vinecrown Ziggurat
- Emerald Canopy
- Basilisk Garden
- Serpent King's Nest
- Sunroot Temple
- The Roothollow

### The Highrealm (55–60)
- Cloudpiercer Tower
- Skyglass Basilica
- Zephyr Bastion
- Fallen Star Dock
- Windcarved Archive
- The Aerie Below

### Duskfall Province (61–66)
- Duskwatch Manor
- Gloamspire Prison
- Ravenfall Abbey
- Twilight Arsenal
- Black Lantern Vault
- The Last Procession

### Soulreach (67–72)
- Ancestor's Gate
- Whispering Ossuary
- Pale River Shrine
- Soulbinder's Court
- Lanternless Catacomb
- The Mourning Hall

### Dragonspine March (73–78)
- Wyrmrest Crag
- Scaleheart Cavern
- Ashwing Aerie
- Drakefall Citadel
- The Molten Roost
- Elderfang Crucible

### Starfall Frontier (79–84)
- Cometfall Observatory
- Astral Bastion
- Meteoric Vault
- The Shardway
- Starlit Reliquary
- Nova Engine

### Voidreach (85–90)
- Nullgate Citadel
- Unmaking Vault
- Blackstar Monastery
- The Fractured Choir
- Abyssglass Labyrinth
- Endless Meridian

## Shared dungeon systems

- Five-person party instances with role-aware group composition.
- Story, Normal, Heroic, Mythic and Mythic+ difficulty selection.
- Nine world-tier unlock bands and level recommendations through 720.
- Three bosses per dungeon, each with role identity and two encounter mechanics.
- Mythic+ keys, rotating affixes, timed completion, death tracking and records.
- Checkpoints, boss completion flags, first-clear rewards and repeatable loot eligibility are designed for integration with instance and persistence services.

## Implementation

The complete data catalogue is implemented in `pqcli/rpg/endgame_content.py` as `DUNGEON_CATALOG`. Tests verify exactly 90 unique dungeons, 270 unique boss records, level coverage and tier coverage. This is the content catalogue and validation layer; live encounter execution and online matchmaking still depend on the combat and backend services.
