"""Weapon mastery, weapon families and class proficiency rules."""
from __future__ import annotations

from dataclasses import dataclass
from .compat import StrEnum

from .equipment import WeaponClass


class WeaponCategory(StrEnum):
    MARTIAL = "martial"
    RANGED = "ranged"
    ARCANE = "arcane"


@dataclass(frozen=True)
class WeaponClassDef:
    id: WeaponClass
    name: str
    category: WeaponCategory
    description: str
    primary_attributes: tuple[str, ...]
    damage_profile: tuple[str, ...]
    range_type: str
    character_classes: tuple[str, ...]
    mastery_stats: tuple[str, ...]


# Character class IDs align with development.CLASS_CATALOG.
WEAPON_CLASS_CATALOG: dict[str, WeaponClassDef] = {
    "greatsword": WeaponClassDef(WeaponClass.GREATSWORD, "Greatsword", WeaponCategory.MARTIAL, "Heavy two-handed blade with committed strikes.", ("strength", "constitution"), ("physical",), "melee_heavy", ("warrior", "guardian", "paladin"), ("physical_power", "stagger_damage", "poise")),
    "longsword": WeaponClassDef(WeaponClass.LONGSWORD, "Longsword", WeaponCategory.MARTIAL, "Balanced blade for guards, counters and combinations.", ("strength", "dexterity"), ("physical",), "melee", ("warrior", "guardian", "paladin", "ranger"), ("physical_power", "accuracy", "parry_chance")),
    "shortsword": WeaponClassDef(WeaponClass.SHORTSWORD, "Shortsword", WeaponCategory.MARTIAL, "Fast compact blade for dual wielding and close defense.", ("dexterity", "strength"), ("physical",), "melee", ("warrior", "rogue", "ranger", "monk"), ("attack_speed", "accuracy", "crit_chance")),
    "rapier": WeaponClassDef(WeaponClass.RAPIER, "Rapier", WeaponCategory.MARTIAL, "Precision thrusting weapon for timing and critical strikes.", ("dexterity", "luck"), ("physical",), "melee", ("rogue", "ranger", "bard"), ("accuracy", "crit_chance", "armor_pen")),
    "katana": WeaponClassDef(WeaponClass.KATANA, "Katana", WeaponCategory.MARTIAL, "Single-edge blade emphasizing precision and bleed.", ("dexterity", "strength"), ("physical", "bleed"), "melee", ("warrior", "rogue", "ranger", "monk"), ("crit_damage", "attack_speed", "armor_pen")),
    "scimitar": WeaponClassDef(WeaponClass.SCIMITAR, "Scimitar", WeaponCategory.MARTIAL, "Curved agile sword for flowing multi-hit attacks.", ("dexterity", "strength"), ("physical",), "melee", ("warrior", "rogue", "ranger", "bard"), ("attack_speed", "evasion", "crit_chance")),
    "axe": WeaponClassDef(WeaponClass.AXE, "Axe", WeaponCategory.MARTIAL, "One-handed chopping weapon with armor pressure.", ("strength",), ("physical", "bleed"), "melee", ("warrior", "guardian", "ranger"), ("physical_power", "armor_pen", "stagger_damage")),
    "greataxe": WeaponClassDef(WeaponClass.GREATAXE, "Greataxe", WeaponCategory.MARTIAL, "Two-handed execution weapon for heavy cleaves.", ("strength", "constitution"), ("physical", "bleed"), "melee_heavy", ("warrior", "guardian"), ("physical_power", "crit_damage", "stagger_damage")),
    "mace": WeaponClassDef(WeaponClass.MACE, "Mace", WeaponCategory.MARTIAL, "Blunt weapon effective against armor and stagger.", ("strength", "constitution"), ("physical",), "melee", ("warrior", "guardian", "paladin", "cleric"), ("physical_power", "stagger_damage", "armor_pen")),
    "warhammer": WeaponClassDef(WeaponClass.WARHAMMER, "Warhammer", WeaponCategory.MARTIAL, "Heavy crushing weapon that breaks poise.", ("strength", "constitution"), ("physical",), "melee_heavy", ("warrior", "guardian", "paladin"), ("physical_power", "stagger_damage", "poise")),
    "spear": WeaponClassDef(WeaponClass.SPEAR, "Spear", WeaponCategory.MARTIAL, "Reach weapon for thrusts and defensive spacing.", ("strength", "dexterity"), ("physical",), "melee_reach", ("warrior", "guardian", "ranger", "paladin"), ("accuracy", "physical_power", "parry_chance")),
    "polearm": WeaponClassDef(WeaponClass.POLEARM, "Polearm", WeaponCategory.MARTIAL, "Long-reach weapon for sweeping control and formation combat.", ("strength", "dexterity"), ("physical",), "melee_reach", ("warrior", "guardian", "ranger"), ("stagger_damage", "physical_power", "threat")),
    "dagger": WeaponClassDef(WeaponClass.DAGGER, "Dagger", WeaponCategory.MARTIAL, "Light precision weapon for ambushes and poisons.", ("dexterity", "luck"), ("physical", "poison", "bleed"), "melee", ("rogue", "ranger", "bard", "monk"), ("attack_speed", "crit_chance", "life_steal")),
    "fist": WeaponClassDef(WeaponClass.FIST, "Fist Weapons", WeaponCategory.MARTIAL, "Paired hand weapons for combos and martial techniques.", ("dexterity", "wisdom"), ("physical",), "melee", ("warrior", "rogue", "monk"), ("attack_speed", "evasion", "crit_chance")),
    "scythe": WeaponClassDef(WeaponClass.SCYTHE, "Scythe", WeaponCategory.MARTIAL, "Sweeping reaper weapon for decay and soul magic.", ("strength", "intelligence"), ("physical", "shadow", "bleed"), "melee_reach", ("warrior", "warlock", "necromancer", "druid"), ("physical_power", "spell_power", "life_steal")),
    "bow": WeaponClassDef(WeaponClass.BOW, "Bow", WeaponCategory.RANGED, "Drawn projectile weapon for precision ranged damage.", ("dexterity", "wisdom"), ("physical", "nature"), "ranged", ("ranger", "rogue", "warrior"), ("accuracy", "crit_chance", "attack_speed")),
    "crossbow": WeaponClassDef(WeaponClass.CROSSBOW, "Crossbow", WeaponCategory.RANGED, "Mechanical ranged weapon with armor-piercing bolts.", ("dexterity", "intelligence"), ("physical",), "ranged", ("ranger", "rogue", "engineer"), ("physical_power", "armor_pen", "accuracy")),
    "gun": WeaponClassDef(WeaponClass.GUN, "Firearms", WeaponCategory.RANGED, "Pistols, rifles and hand cannons.", ("dexterity", "intelligence"), ("physical", "fire"), "ranged", ("engineer", "ranger", "rogue"), ("accuracy", "crit_damage", "physical_power")),
    "throwing": WeaponClassDef(WeaponClass.THROWING, "Throwing Weapons", WeaponCategory.RANGED, "Thrown blades, axes, darts and projectiles.", ("dexterity", "luck"), ("physical", "poison"), "ranged_short", ("rogue", "ranger", "warrior", "monk"), ("attack_speed", "accuracy", "crit_chance")),
    "staff": WeaponClassDef(WeaponClass.STAFF, "Staff", WeaponCategory.ARCANE, "Two-handed focus for elemental channeling and wards.", ("intelligence", "spirit"), ("arcane", "fire", "frost", "lightning", "nature"), "spell_focus", ("mage", "druid", "cleric", "warlock", "necromancer"), ("spell_power", "cast_speed", "elemental_mastery")),
    "wand": WeaponClassDef(WeaponClass.WAND, "Wand", WeaponCategory.ARCANE, "One-handed precision focus for quick casts.", ("intelligence", "dexterity"), ("arcane", "fire", "frost", "lightning"), "spell_focus", ("mage", "warlock", "cleric", "bard", "necromancer"), ("spell_power", "cast_speed", "crit_chance")),
    "tome": WeaponClassDef(WeaponClass.TOME, "Tome", WeaponCategory.ARCANE, "Spellbook focus for prepared magic and rituals.", ("intelligence", "wisdom"), ("arcane", "holy", "shadow"), "spell_focus", ("mage", "cleric", "warlock", "bard", "necromancer"), ("spell_power", "mana_efficiency", "cdr")),
    "catalyst": WeaponClassDef(WeaponClass.CATALYST, "Catalyst", WeaponCategory.ARCANE, "Ritual focus for faith, spirit and essence magic.", ("spirit", "wisdom"), ("holy", "shadow", "nature", "blood", "chaos"), "spell_focus", ("cleric", "druid", "warlock", "necromancer", "monk"), ("healing_power", "control_power", "spell_power")),
}

CLASS_WEAPON_PROFICIENCIES: dict[str, frozenset[str]] = {
    class_id: frozenset(key for key, definition in WEAPON_CLASS_CATALOG.items() if class_id in definition.character_classes)
    for class_id in ("warrior", "guardian", "rogue", "ranger", "mage", "cleric", "warlock", "bard", "monk", "druid", "necromancer", "engineer", "paladin")
}

def can_equip_weapon(character_class_id: str, weapon_class: WeaponClass | str) -> bool:
    weapon_id = weapon_class.value if isinstance(weapon_class, WeaponClass) else str(weapon_class)
    return weapon_id in CLASS_WEAPON_PROFICIENCIES.get(character_class_id, frozenset())

def weapon_classes_for_class(character_class_id: str) -> tuple[WeaponClassDef, ...]:
    allowed = CLASS_WEAPON_PROFICIENCIES.get(character_class_id, frozenset())
    return tuple(item for key, item in WEAPON_CLASS_CATALOG.items() if key in allowed)

def weapon_class_summary() -> dict[str, int]:
    return {"weapon_classes": len(WEAPON_CLASS_CATALOG), "character_classes": len(CLASS_WEAPON_PROFICIENCIES), "proficiency_links": sum(map(len, CLASS_WEAPON_PROFICIENCIES.values()))}

def validate_weapon_catalog() -> None:
    if {item.value for item in WeaponClass} != set(WEAPON_CLASS_CATALOG):
        raise ValueError("WeaponClass enum and catalog are out of sync")
    if any(not definition.character_classes for definition in WEAPON_CLASS_CATALOG.values()):
        raise ValueError("Every weapon class must have at least one compatible class")
    if any(not weapons for weapons in CLASS_WEAPON_PROFICIENCIES.values()):
        raise ValueError("Every character class must have at least one weapon proficiency")

validate_weapon_catalog()
