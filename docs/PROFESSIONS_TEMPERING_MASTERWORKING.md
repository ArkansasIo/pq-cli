# Auto Battle — Professions, Tempering & Masterworking

## Profession roster

The profession framework contains 11 primary professions and 3 secondary professions. Characters may learn up to two primary professions by default; secondary professions are not restricted by that limit.

| Profession | Type | Core gameplay |
|---|---|---|
| Alchemy | Crafting | Potions, elixirs, flasks, transmutation |
| Blacksmithing | Crafting | Weapons, plate armor, shields, forge parts |
| Enchanting | Crafting | Disenchanting, weapon and armor enchantments |
| Engineering | Crafting | Gadgets, devices, repair tools, companions |
| Herbalism | Gathering | Herbs, flowers, roots, reagents |
| Inscription | Crafting | Glyphs, scrolls, runes, maps, codices |
| Jewelcrafting | Crafting | Gems, rings, amulets, gem settings |
| Leatherworking | Crafting | Leather/mail armor, armor kits |
| Mining | Gathering | Ore, stone, crystals, smelting |
| Skinning | Gathering | Hides, scales, bones, trophies |
| Tailoring | Crafting | Cloth armor, bags, banners, spellthreads |
| Cooking | Secondary | Meals, feasts, field rations |
| Fishing | Secondary | Fish, aquatic reagents, treasure |
| Archaeology | Secondary | Surveys, relic restoration, lore fragments |

Each profession has specializations, skill progression from 1–100, recipe learning and profession-specific outputs. The default character limit is two primary professions; secondary professions can be learned independently.

## Tempering

Tempering applies crafted affixes to eligible equipment using recipes and materials.

- Equipment has two tempering slots by default.
- Each tempering state has five attempts by default.
- Recipes specify eligible equipment slots, affix, value range, profession skill requirement and material costs.
- Tempering validates all requirements before consuming materials.
- The initial recipe library includes offensive, defensive, elemental, resource and utility affixes.
- Tempering is explicit and deterministic when a roll value is supplied, so tests and server simulations can reproduce outcomes.

## Masterworking

Masterworking upgrades an item's existing affixes through 12 ranks.

- Each rank consumes Masterwork Cores.
- Normal ranks add 5% of the original affix value to each base affix.
- Ranks 4, 8 and 12 are critical upgrades: the caller may select one existing affix to receive a 25% increase instead of the normal all-affix increase for that rank.
- The selected critical affix is tracked on the item state.
- Rank 12 is the cap; further upgrades are rejected.
- Tempering and masterworking state are separate, allowing both systems to coexist on an item.

## Service integration requirements

The module supplies catalog data and domain rules. The production crafting service must still connect these rules to inventory transactions, equipment persistence, recipe discovery, station requirements, market trade rules and server-authoritative item updates. A failed temper or masterwork operation must not consume materials; callers should perform the operation within a database transaction.
