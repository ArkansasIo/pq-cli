# Master Stats Framework Integration

This integration maps the supplied `MASTER_STATS_FRAMEWORK.md` into the existing
`pqcli.rpg` implementation. The uploaded document remains the design authority
for the requested stat vocabulary and balance intent; existing engine code is
reused rather than replaced.

## Runtime mapping

| Specification area | Existing implementation |
|---|---|
| STR, DEX, CON, INT, WIS, VIT, SPI, LCK, WIL, CHA | `stats.Attributes`, `stat_framework.CoreAttribute` |
| Derived physical, magical, defensive, recovery and tempo stats | `stat_framework.SubStatId`, `SubAttributes` |
| Base / derived / gear / PvP stat evaluation | `StatBlock.recompute()`, `SubAttributes.from_attributes()` |
| Modifier and conditional effect layer | `effects.EffectDef`, `EffectHost`, stack modes and CC diminishing returns |
| HP, MP, stamina and optional class resources | `ResourceId`, `ResourceBars` |
| Damage mitigation and accuracy | `hit_chance()`, `mitigation()`, `damage_taken()`, `Resistances` |
| PvE / PvP caps and conversions | `HARD_CAPS`, `PVP_MULTIPLIERS` |
| Gear score and item valuation | `STAT_WEIGHTS`, `power_units()`, equipment item-power functions |
| Boss and encounter scaling | `boss_hp()`, `boss_damage()`, `encounter_power_budget()` |

## Deterministic evaluation order

The supplied spec recommends a globally standardized order: base values,
flat additions, percentage additions, multipliers, conditional modifiers,
overrides, then caps/floors. New modifiers must preserve one documented order
across gear, talents, effects and encounter rules. Do not add a second,
competing stat pipeline.

## Important compatibility boundary

The repository already has a legacy `CombatStats` model. `StatBlock.combat_proxy()`
is the compatibility bridge for combat code that still consumes it. New
systems should use `StatBlock` as the richer source of truth and only create
the proxy at that boundary.

The existing damage enum is smaller than the full supplied damage taxonomy.
The uploaded taxonomy includes slash, pierce, blunt, fire, ice, lightning,
earth, wind, water, light, dark, arcane, void, chaos, poison, bleed, burn,
frost, shock, corruption, true, environmental, fall, percent-health, execute
and reflect damage. Add missing types through a backwards-compatible enum
extension before relying on them in saved content. Existing values must not
be renamed.

## Follow-up implementation areas

The specification describes more breadth than the current runtime fully
implements. In particular, audit and extend:
- per-damage-type flat/percent penetration and conversion;
- healing reduction, overheal conversion and critical healing;
- source-aware DoT/HoT snapshots and refresh semantics;
- immunity-piercing rules and configurable PvP/PvE caps;
- per-stat source breakdown and conditional modifier tracing;
- explicit server-authoritative validation around all player-originated changes.

Do not claim these are complete merely because the design specification lists
them. Add focused tests as each behavior is implemented.
