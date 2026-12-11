# Bestiary, Bosses and Archboss Events

This is an original fantasy PvE content pack built on the existing enemy AI,
encounter templates, boss phase, loot and world systems. It does not copy
proprietary creature or boss rosters from other games.

## Included catalogs

- 30 original creature entries across 14 creature families and 12 habitats.
- 8 regional spawn tables with weighted, level-gated creature populations.
- 12 original dungeon, raid, world and Archboss encounters.
- 12 reusable boss mechanics with telegraphs and counterplay instructions.
- Multi-phase boss definitions with arena changes, add waves and enrage phases.
- 12 elite affixes for rare/elite creature variants.
- Group-size, level and difficulty boss budget scaling.
- Archboss event windows, participant registration and contribution tracking.

## Main API

```python
from pqcli.rpg.bestiary import (
    spawn_region, scale_boss, eligible_bosses, ArchbossEvent,
)

packs = spawn_region("greenwake", level=12, budget=8)
budget = scale_boss("crownless_ascendant", party_size=40, player_level=100)
unlocked = eligible_bosses("nullreach", player_level=100)

event = ArchbossEvent("crownless_ascendant", "realm-1", scheduled_at=5000)
event.join("player-123", now=5000)
event.record_contribution("player-123", 1200)
```

## Integration boundaries

Spawn rolls are deterministic when passed a seeded random generator. The
returned tuples contain a creature definition, pack count and elite affixes.
The runtime must instantiate those definitions into its existing Enemy/AI
objects, apply the affixes, and route death rewards through the loot service.

Boss health and damage values are encounter-budget estimates, not direct
combat-engine writes. Boss phase definitions reference mechanic IDs; the
encounter director should resolve telegraphs, movement checks, interrupts,
arena hazards, add spawns and phase transitions.

Archboss events track a schedule window and player contribution. A production
multiplayer deployment still needs authoritative server ownership, world-wide
event locking, anti-cheat validation, reward distribution and reconnect-safe
persistence. This module does not claim to implement those network services.
