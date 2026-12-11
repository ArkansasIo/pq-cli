# Character Development, Combat and Army Systems

This repository now has an additive, data-driven expansion in
`pqcli.rpg.development`. It complements the existing `character`,
`stat_framework`, `effects`, `equipment` and `progression` modules.

## Catalogs

- 12 classes and 36 class-locked subclasses, each with archetype, primary
  attributes, resource identity, passive description and signature-effect key.
- 10 core attributes (STR, DEX, CON, INT, WIS, VIT, SPI, LCK, WIL, CHA).
  Existing stat framework sub-attributes cover offense, defense, tempo,
  sustain, control and meta/economy.
- 12 damage schools and 6 damage-delivery types.
- 10 trait nodes with rank limits, prerequisite checks and additive bonuses.
- 10 equipment affixes across weapons, armor and jewelry, including
  legendary/mythic tiers, sockets, tempering and masterworking multipliers.
- 16 original status definitions spanning buffs, DoTs, crowd control,
  vulnerability, armor break and resistance reduction.
- 8 army unit archetypes with tier, power, health, upkeep and counter tags.

## Character build API

```python
from pqcli.rpg.development import CharacterDevelopment, GearRoll

hero = CharacterDevelopment(class_id="warrior", subclass_id="vanguard")
hero.level_up(3)                  # five attribute points per level
hero.allocate("strength", 8)
hero.traits.invest("iron_vitality")
hero.traits.invest("unyielding")
weapon = GearRoll("oathbreaker", "weapon")
weapon.add_affix("keen")
weapon.add_affix("of_the_tempest")
hero.gear.append(weapon)
print(hero.snapshot())
```

## Status API

```python
from pqcli.rpg.development import StatusController

statuses = StatusController()
statuses.apply("burning")
statuses.apply("stun")            # crowd-control diminishing returns
damage_ticks = statuses.tick(2.0)
statuses.cleanse(("debuff",))
```

## Army API

```python
from pqcli.rpg.development import Army

army = Army("Northwatch", commander_charisma=16)
army.add_units("shield_guard", 80)
army.add_units("ranger_company", 35)
print(army.combat_power(), army.upkeep_per_day())
army.casualties({"shield_guard": 5})
```

## Audio and image assets

`docs/assets/audio/sound-engine.js` is an original, synthesized Web Audio
soundscape (no third-party samples): master volume, mute, UI feedback,
combat cues, ambient drone and a short original fanfare. Browsers require a
user gesture before audio can start.

`docs/assets/portraits/archetypes.svg` is a reusable original vector sprite
sheet for class/archetype UI portraits. It is an art placeholder asset intended
for tinting/cropping in the browser, not a finished character illustration set.

## Balance and integration notes

- Percentages are represented as fractions (0.10 = 10%).
- Character development is separate from the legacy CLI save schema; persist
  `CharacterDevelopment.snapshot()` through the existing persistence service
  when a save migration is designed.
- Status tick output is a simulation event estimate; a combat resolver must
  apply damage/healing to the target resource pool.
- Army combat power is a roster estimate, not a deterministic battle outcome.
- PvE/PvP normalization, encounter scaling, loot tables and effect timing
  should be resolved by the existing combat/stat services at integration time.
