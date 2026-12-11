# Rules data catalogues

The `rules/` directory contains versioned, machine-readable game data. Every catalogue declares a stable `catalog_id`, schema version, source/license metadata, and records with unique stable IDs.

## Catalogues
- `profiles.json`: SRD 5.2.1 and legacy 5.1 profile identifiers (metadata only).
- `abilities.json`: ability scores and check/save metadata.
- `combat.json`: action economy, turn phases, defenses and control policy.
- `character-options.json`: original species, backgrounds, classes and subclasses.
- `spells.json`: original spell definitions with school, delivery, resource and effects.
- `items.json`: original equipment and consumables.
- `loot-crafting.json`: materials, affixes and crafting recipes.
- `creatures.json`: original creature definitions.
- `encounters.json`: scalable encounter templates.
- `progression.json`: level bands and milestones.
- `quests-world.json`: original zones, factions and quest objectives.

Use `pqcli.rpg.rules_data.load_rules_catalog()` or `load_all_rules()`. The loader rejects unsupported schemas, missing license metadata, duplicate IDs, malformed records and path traversal. JSON is data, not executable rules. Paid sourcebook text and artwork are not included.
