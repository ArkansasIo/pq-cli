"""Extensible ARPG/MMORPG character development and army systems.

Original implementation inspired by broad genre conventions (loot affixes,
buildcraft, seasonal progression and tactical army roles), not copied game data.
All catalogs are data-driven so a game can rebalance them without changing APIs.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .compat import StrEnum
from .stats import Attributes


class DamageSchool(StrEnum):
    PHYSICAL = "physical"
    FIRE = "fire"
    FROST = "frost"
    LIGHTNING = "lightning"
    ARCANE = "arcane"
    HOLY = "holy"
    SHADOW = "shadow"
    POISON = "poison"
    NATURE = "nature"
    BLEED = "bleed"
    CHAOS = "chaos"
    TRUE = "true"


class DamageDelivery(StrEnum):
    DIRECT = "direct"
    DAMAGE_OVER_TIME = "damage_over_time"
    AREA = "area"
    CHAIN = "chain"
    REFLECTED = "reflected"
    EXECUTE = "execute"
    THORNS = "thorns"


class Archetype(StrEnum):
    TANK = "tank"
    BRUISER = "bruiser"
    ASSASSIN = "assassin"
    RANGER = "ranger"
    SPELLCASTER = "spellcaster"
    HEALER = "healer"
    SUPPORT = "support"
    SUMMONER = "summoner"
    HYBRID = "hybrid"


@dataclass(frozen=True)
class ClassDef:
    id: str
    name: str
    archetype: Archetype
    primary_attributes: tuple[str, ...]
    resource: str
    description: str
    subclasses: tuple[str, ...]


CLASS_CATALOG: dict[str, ClassDef] = {
    "warrior": ClassDef("warrior", "Warrior", Archetype.BRUISER, ("strength", "constitution"), "rage", "A frontline weapon specialist who converts pressure into momentum.", ("vanguard", "berserker", "weapon_master")),
    "guardian": ClassDef("guardian", "Guardian", Archetype.TANK, ("constitution", "willpower"), "resolve", "A defensive anchor built around mitigation, shields and threat.", ("bulwark", "warden", "oathkeeper")),
    "rogue": ClassDef("rogue", "Rogue", Archetype.ASSASSIN, ("dexterity", "luck"), "energy", "A mobile striker who exploits openings, poisons and precision.", ("assassin", "trickster", "shadow_dancer")),
    "ranger": ClassDef("ranger", "Ranger", Archetype.RANGER, ("dexterity", "wisdom"), "focus", "A ranged hunter with traps, marks and wilderness techniques.", ("marksman", "beast_master", "stalker")),
    "mage": ClassDef("mage", "Mage", Archetype.SPELLCASTER, ("intelligence", "spirit"), "mana", "A flexible caster specializing in elemental and arcane control.", ("elementalist", "chronomancer", "spellblade")),
    "cleric": ClassDef("cleric", "Cleric", Archetype.HEALER, ("wisdom", "spirit"), "faith", "A restorative channeler with protective rites and radiant damage.", ("oracle", "templar", "lifebinder")),
    "warlock": ClassDef("warlock", "Warlock", Archetype.SUMMONER, ("intelligence", "willpower"), "soul", "A risk-reward caster who commands curses, echoes and summoned allies.", ("hexbinder", "soul_eater", "voidcaller")),
    "bard": ClassDef("bard", "Bard", Archetype.SUPPORT, ("charisma", "dexterity"), "inspiration", "A tactical performer who empowers allies and disrupts foes.", ("battle_minstrel", "trick_chanter", "lorekeeper")),
    "monk": ClassDef("monk", "Monk", Archetype.HYBRID, ("dexterity", "wisdom"), "chi", "A disciplined close-range combatant using flow and focus.", ("striker", "mystic", "iron_body")),
    "druid": ClassDef("druid", "Druid", Archetype.HYBRID, ("wisdom", "vitality"), "nature", "A nature adept with shapeshifting, healing and elemental control.", ("shapeshifter", "stormcaller", "grove_keeper")),
    "necromancer": ClassDef("necromancer", "Necromancer", Archetype.SUMMONER, ("intelligence", "spirit"), "essence", "A summoner who commands spirits, bone magic and decay.", ("bone_savant", "grave_lord", "blood_ritualist")),
    "engineer": ClassDef("engineer", "Artificer", Archetype.SUPPORT, ("intelligence", "dexterity"), "gadget_charge", "A tactical inventor using devices, turrets and battlefield tools.", ("artillerist", "field_medic", "machinist")),
}


@dataclass(frozen=True)
class SubclassDef:
    id: str
    name: str
    class_id: str
    passive: str
    bonuses: dict[str, float]
    signature_effect: str


SUBCLASS_CATALOG: dict[str, SubclassDef] = {}
for _class in CLASS_CATALOG.values():
    for _index, _subclass_id in enumerate(_class.subclasses):
        _names = {
            "vanguard": "Vanguard", "berserker": "Berserker", "weapon_master": "Weapon Master",
            "bulwark": "Bulwark", "warden": "Warden", "oathkeeper": "Oathkeeper",
            "assassin": "Assassin", "trickster": "Trickster", "shadow_dancer": "Shadow Dancer",
            "marksman": "Marksman", "beast_master": "Beast Master", "stalker": "Stalker",
            "elementalist": "Elementalist", "chronomancer": "Chronomancer", "spellblade": "Spellblade",
            "oracle": "Oracle", "templar": "Templar", "lifebinder": "Lifebinder",
            "hexbinder": "Hexbinder", "soul_eater": "Soul Eater", "voidcaller": "Voidcaller",
            "battle_minstrel": "Battle Minstrel", "trick_chanter": "Trick Chanter", "lorekeeper": "Lorekeeper",
            "striker": "Striker", "mystic": "Mystic", "iron_body": "Iron Body",
            "shapeshifter": "Shapeshifter", "stormcaller": "Stormcaller", "grove_keeper": "Grove Keeper",
            "bone_savant": "Bone Savant", "grave_lord": "Grave Lord", "blood_ritualist": "Blood Ritualist",
            "artillerist": "Artillerist", "field_medic": "Field Medic", "machinist": "Machinist",
        }
        _primary = _class.primary_attributes[_index % len(_class.primary_attributes)]
        SUBCLASS_CATALOG[_subclass_id] = SubclassDef(
            _subclass_id, _names[_subclass_id], _class.id,
            f"Improves {_primary.replace('_', ' ')}-based combat decisions.",
            {_primary: 2.0 + _index, "cooldown_reduction": 0.02 * _index},
            f"{_subclass_id}_signature",
        )


@dataclass(frozen=True)
class TraitDef:
    id: str
    name: str
    category: str
    description: str
    bonuses: dict[str, float]
    max_rank: int = 5
    prerequisites: tuple[str, ...] = ()


TRAIT_CATALOG: dict[str, TraitDef] = {
    "iron_vitality": TraitDef("iron_vitality", "Iron Vitality", "defense", "Increase maximum health.", {"max_hp_pct": 0.03}),
    "unyielding": TraitDef("unyielding", "Unyielding", "defense", "Gain armor while above half health.", {"armor_pct": 0.04}, prerequisites=("iron_vitality",)),
    "keen_edge": TraitDef("keen_edge", "Keen Edge", "offense", "Improve critical strike chance.", {"crit_chance": 0.01}),
    "executioner": TraitDef("executioner", "Executioner", "offense", "Deal more damage to low-health targets.", {"execute_damage": 0.04}, prerequisites=("keen_edge",)),
    "arcane_memory": TraitDef("arcane_memory", "Arcane Memory", "magic", "Improve skill resource efficiency.", {"resource_cost_reduction": 0.02}),
    "deep_reserves": TraitDef("deep_reserves", "Deep Reserves", "magic", "Increase maximum resource.", {"max_resource_pct": 0.04}, prerequisites=("arcane_memory",)),
    "fieldcraft": TraitDef("fieldcraft", "Fieldcraft", "utility", "Improve gathering and exploration rewards.", {"gathering_yield": 0.03}),
    "battle_command": TraitDef("battle_command", "Battle Command", "leadership", "Improve allied unit damage and morale.", {"army_damage": 0.025, "army_morale": 2.0}),
    "fortune": TraitDef("fortune", "Fortune", "meta", "Improve quality-roll and treasure odds.", {"magic_find": 0.02}),
    "steadfast_mind": TraitDef("steadfast_mind", "Steadfast Mind", "resistance", "Improve crowd-control resistance.", {"tenacity": 0.04}),
}


@dataclass
class TraitProgress:
    ranks: dict[str, int] = field(default_factory=dict)

    def invest(self, trait_id: str, rank: int = 1) -> int:
        trait = TRAIT_CATALOG.get(trait_id)
        if trait is None:
            raise KeyError(f"Unknown trait: {trait_id}")
        if rank < 1:
            raise ValueError("Rank increase must be positive")
        missing = [key for key in trait.prerequisites if self.ranks.get(key, 0) < 1]
        if missing:
            raise ValueError(f"Missing trait prerequisites: {', '.join(missing)}")
        current = self.ranks.get(trait_id, 0)
        updated = min(trait.max_rank, current + rank)
        self.ranks[trait_id] = updated
        return updated

    def bonuses(self) -> dict[str, float]:
        result: dict[str, float] = {}
        for trait_id, rank in self.ranks.items():
            trait = TRAIT_CATALOG[trait_id]
            for key, value in trait.bonuses.items():
                result[key] = result.get(key, 0.0) + value * rank
        return result


@dataclass(frozen=True)
class AffixDef:
    id: str
    name: str
    tier: str
    slot_types: tuple[str, ...]
    stats: dict[str, float]
    group: str


AFFIX_CATALOG: dict[str, AffixDef] = {
    "of_the_bear": AffixDef("of_the_bear", "of the Bear", "common", ("weapon", "armor"), {"strength": 4, "vitality": 4}, "attribute"),
    "of_the_fox": AffixDef("of_the_fox", "of the Fox", "common", ("weapon", "armor"), {"dexterity": 4, "luck": 2}, "attribute"),
    "of_the_sage": AffixDef("of_the_sage", "of the Sage", "rare", ("weapon", "armor", "jewelry"), {"intelligence": 5, "wisdom": 3}, "attribute"),
    "keen": AffixDef("keen", "Keen", "rare", ("weapon",), {"crit_chance": 0.035}, "offense"),
    "devastating": AffixDef("devastating", "Devastating", "epic", ("weapon",), {"crit_damage": 0.18}, "offense"),
    "vampiric": AffixDef("vampiric", "Vampiric", "epic", ("weapon",), {"life_steal": 0.04}, "sustain"),
    "fortified": AffixDef("fortified", "Fortified", "rare", ("armor", "jewelry"), {"armor": 45, "damage_reduction": 0.025}, "defense"),
    "of_the_tempest": AffixDef("of_the_tempest", "of the Tempest", "legendary", ("weapon",), {"lightning_damage": 0.12, "attack_speed": 0.05}, "elemental"),
    "of_the_ancient_oath": AffixDef("of_the_ancient_oath", "of the Ancient Oath", "mythic", ("armor", "jewelry"), {"max_hp_pct": 0.08, "tenacity": 0.06}, "defense"),
    "of_the_hollow_king": AffixDef("of_the_hollow_king", "of the Hollow King", "mythic", ("weapon",), {"shadow_damage": 0.16, "execute_damage": 0.08}, "elemental"),
}


@dataclass
class GearRoll:
    base_id: str
    slot_type: str
    affixes: list[str] = field(default_factory=list)
    sockets: list[str] = field(default_factory=list)
    temper_rank: int = 0
    masterwork_rank: int = 0

    def add_affix(self, affix_id: str) -> None:
        affix = AFFIX_CATALOG.get(affix_id)
        if affix is None:
            raise KeyError(f"Unknown affix: {affix_id}")
        if self.slot_type not in affix.slot_types:
            raise ValueError(f"{affix.name} cannot roll on {self.slot_type}")
        if affix_id not in self.affixes:
            self.affixes.append(affix_id)

    def stat_bonuses(self) -> dict[str, float]:
        result: dict[str, float] = {}
        for affix_id in self.affixes:
            for key, value in AFFIX_CATALOG[affix_id].stats.items():
                result[key] = result.get(key, 0.0) + value
        scale = 1.0 + max(0, self.temper_rank) * 0.025 + max(0, self.masterwork_rank) * 0.04
        return {key: value * scale for key, value in result.items()}


@dataclass(frozen=True)
class EffectSpec:
    id: str
    name: str
    kind: str
    school: DamageSchool | None = None
    duration: float = 0.0
    magnitude: float = 0.0
    stat: str | None = None
    stack_limit: int = 1
    tick_interval: float = 0.0
    tick_power: float = 0.0
    crowd_control: bool = False


EFFECT_CATALOG: dict[str, EffectSpec] = {
    "battle_fury": EffectSpec("battle_fury", "Battle Fury", "buff", duration=10, magnitude=.20, stat="physical_power"),
    "arcane_surge": EffectSpec("arcane_surge", "Arcane Surge", "buff", duration=12, magnitude=.25, stat="spell_power"),
    "stone_skin": EffectSpec("stone_skin", "Stone Skin", "buff", duration=10, magnitude=.25, stat="damage_reduction"),
    "renewal": EffectSpec("renewal", "Renewal", "buff", duration=12, tick_interval=3, tick_power=20),
    "haste": EffectSpec("haste", "Haste", "buff", duration=8, magnitude=.18, stat="attack_speed"),
    "burning": EffectSpec("burning", "Burning", "debuff", DamageSchool.FIRE, 6, .0, stack_limit=4, tick_interval=2, tick_power=18),
    "venom": EffectSpec("venom", "Venom", "debuff", DamageSchool.POISON, 12, .0, stack_limit=5, tick_interval=3, tick_power=12),
    "deep_wound": EffectSpec("deep_wound", "Deep Wound", "debuff", DamageSchool.BLEED, 8, .0, stack_limit=5, tick_interval=2, tick_power=16),
    "frost_slow": EffectSpec("frost_slow", "Frost Slow", "debuff", DamageSchool.FROST, 5, .35, stat="move_speed"),
    "armor_break": EffectSpec("armor_break", "Armor Break", "debuff", duration=8, magnitude=.25, stat="armor"),
    "stun": EffectSpec("stun", "Stun", "debuff", duration=2, crowd_control=True),
    "silence": EffectSpec("silence", "Silence", "debuff", duration=3, crowd_control=True),
    "root": EffectSpec("root", "Root", "debuff", duration=3, crowd_control=True),
    "fear": EffectSpec("fear", "Fear", "debuff", duration=2.5, crowd_control=True),
    "vulnerable": EffectSpec("vulnerable", "Vulnerable", "debuff", duration=6, magnitude=.15, stat="damage_taken"),
    "exposed": EffectSpec("exposed", "Exposed", "debuff", duration=6, magnitude=.12, stat="resistance"),
}


@dataclass
class ActiveStatus:
    effect_id: str
    remaining: float
    stacks: int = 1


@dataclass
class StatusController:
    active: dict[str, ActiveStatus] = field(default_factory=dict)
    cc_diminishing_returns: int = 0

    def apply(self, effect_id: str, *, boss_immune: bool = False) -> bool:
        spec = EFFECT_CATALOG.get(effect_id)
        if spec is None:
            raise KeyError(f"Unknown effect: {effect_id}")
        if spec.crowd_control and boss_immune:
            return False
        current = self.active.get(effect_id)
        if spec.crowd_control:
            scale = (1.0, 0.5, 0.25, 0.0)[min(self.cc_diminishing_returns, 3)]
            self.cc_diminishing_returns += 1
            if scale == 0:
                return False
        else:
            scale = 1.0
        if current:
            current.remaining = max(current.remaining, spec.duration * scale)
            current.stacks = min(spec.stack_limit, current.stacks + 1)
        else:
            self.active[effect_id] = ActiveStatus(effect_id, spec.duration * scale)
        return True

    def tick(self, seconds: float) -> list[tuple[str, float]]:
        if seconds < 0:
            raise ValueError("Time step cannot be negative")
        events: list[tuple[str, float]] = []
        for effect_id, status in list(self.active.items()):
            spec = EFFECT_CATALOG[effect_id]
            status.remaining -= seconds
            if spec.tick_interval and spec.tick_power:
                events.append((effect_id, spec.tick_power * status.stacks * seconds / spec.tick_interval))
            if status.remaining <= 0:
                del self.active[effect_id]
        if not self.active:
            self.cc_diminishing_returns = max(0, self.cc_diminishing_returns - 1)
        return events

    def cleanse(self, kinds: tuple[str, ...] = ("debuff",)) -> int:
        removed = [key for key in self.active if EFFECT_CATALOG[key].kind in kinds]
        for key in removed:
            del self.active[key]
        return len(removed)


@dataclass
class CharacterDevelopment:
    level: int = 1
    class_id: str = "warrior"
    subclass_id: str = "vanguard"
    attributes: Attributes = field(default_factory=Attributes)
    unspent_attribute_points: int = 0
    traits: TraitProgress = field(default_factory=TraitProgress)
    gear: list[GearRoll] = field(default_factory=list)
    statuses: StatusController = field(default_factory=StatusController)
    mastery: dict[str, int] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.class_id not in CLASS_CATALOG:
            raise ValueError(f"Unknown class: {self.class_id}")
        if self.subclass_id not in SUBCLASS_CATALOG or SUBCLASS_CATALOG[self.subclass_id].class_id != self.class_id:
            raise ValueError("Subclass must belong to the selected class")

    def level_up(self, levels: int = 1) -> int:
        if levels < 1:
            raise ValueError("Levels gained must be positive")
        gained = min(levels, 999 - self.level)
        self.level += gained
        self.unspent_attribute_points += gained * 5
        return gained

    def allocate(self, attribute: str, points: int) -> int:
        if attribute not in self.attributes.as_dict():
            raise KeyError(f"Unknown attribute: {attribute}")
        if points < 1 or points > self.unspent_attribute_points:
            raise ValueError("Allocation exceeds available attribute points")
        setattr(self.attributes, attribute, getattr(self.attributes, attribute) + points)
        self.unspent_attribute_points -= points
        return self.unspent_attribute_points

    def change_subclass(self, subclass_id: str) -> None:
        subclass = SUBCLASS_CATALOG.get(subclass_id)
        if subclass is None or subclass.class_id != self.class_id:
            raise ValueError("Subclass must belong to the selected class")
        self.subclass_id = subclass_id

    def derived_bonuses(self) -> dict[str, float]:
        result = self.traits.bonuses()
        subclass = SUBCLASS_CATALOG[self.subclass_id]
        for key, value in subclass.bonuses.items():
            result[key] = result.get(key, 0.0) + value
        for gear in self.gear:
            for key, value in gear.stat_bonuses().items():
                result[key] = result.get(key, 0.0) + value
        return result

    def snapshot(self) -> dict[str, Any]:
        return {
            "level": self.level, "class": self.class_id, "subclass": self.subclass_id,
            "attributes": self.attributes.as_dict(),
            "unspent_attribute_points": self.unspent_attribute_points,
            "traits": dict(self.traits.ranks), "bonuses": self.derived_bonuses(),
            "gear": [{"base_id": g.base_id, "slot_type": g.slot_type, "affixes": list(g.affixes)} for g in self.gear],
            "active_effects": {k: {"remaining": v.remaining, "stacks": v.stacks} for k, v in self.statuses.active.items()},
        }


class ArmyRole(StrEnum):
    INFANTRY = "infantry"
    CAVALRY = "cavalry"
    ARCHER = "archer"
    ARTILLERY = "artillery"
    SUPPORT = "support"
    SCOUT = "scout"
    MONSTER = "monster"


@dataclass(frozen=True)
class ArmyUnitDef:
    id: str
    name: str
    role: ArmyRole
    tier: int
    power: int
    health: int
    upkeep: int
    counters: tuple[str, ...] = ()


ARMY_UNIT_CATALOG: dict[str, ArmyUnitDef] = {
    "militia": ArmyUnitDef("militia", "Militia", ArmyRole.INFANTRY, 1, 8, 90, 1, ("scout",)),
    "shield_guard": ArmyUnitDef("shield_guard", "Shield Guard", ArmyRole.INFANTRY, 2, 12, 180, 2, ("cavalry",)),
    "ranger_company": ArmyUnitDef("ranger_company", "Ranger Company", ArmyRole.ARCHER, 2, 18, 85, 2, ("cavalry",)),
    "lancer_cavalry": ArmyUnitDef("lancer_cavalry", "Lancer Cavalry", ArmyRole.CAVALRY, 3, 25, 160, 4, ("archer", "artillery")),
    "siege_engine": ArmyUnitDef("siege_engine", "Siege Engine", ArmyRole.ARTILLERY, 3, 42, 110, 5, ("infantry",)),
    "field_medic": ArmyUnitDef("field_medic", "Field Medic", ArmyRole.SUPPORT, 2, 4, 95, 3, ("infantry",)),
    "gryphon_riders": ArmyUnitDef("gryphon_riders", "Gryphon Riders", ArmyRole.CAVALRY, 4, 38, 220, 7, ("artillery", "scout")),
    "ancient_colossus": ArmyUnitDef("ancient_colossus", "Ancient Colossus", ArmyRole.MONSTER, 5, 70, 650, 15, ("infantry", "cavalry")),
}


@dataclass
class ArmyStack:
    unit_id: str
    count: int
    veterancy: int = 0

    @property
    def strength(self) -> int:
        unit = ARMY_UNIT_CATALOG[self.unit_id]
        return max(0, self.count) * unit.power * (1 + max(0, self.veterancy) * 0.05)


@dataclass
class Army:
    name: str
    commander_charisma: int = 10
    morale: int = 100
    supply: int = 100
    units: list[ArmyStack] = field(default_factory=list)

    def add_units(self, unit_id: str, count: int) -> None:
        if unit_id not in ARMY_UNIT_CATALOG:
            raise KeyError(f"Unknown army unit: {unit_id}")
        if count < 1:
            raise ValueError("Unit count must be positive")
        stack = next((u for u in self.units if u.unit_id == unit_id), None)
        if stack:
            stack.count += count
        else:
            self.units.append(ArmyStack(unit_id, count))

    def upkeep_per_day(self) -> int:
        return sum(ARMY_UNIT_CATALOG[u.unit_id].upkeep * u.count for u in self.units)

    def combat_power(self) -> float:
        morale = max(0.0, min(1.5, self.morale / 100))
        supply = 0.5 + max(0.0, min(1.0, self.supply / 100)) * 0.5
        leadership = 1.0 + max(0, self.commander_charisma - 10) * 0.01
        return sum(u.strength for u in self.units) * morale * supply * leadership

    def casualties(self, losses: dict[str, int]) -> int:
        total = 0
        for unit_id, loss in losses.items():
            stack = next((u for u in self.units if u.unit_id == unit_id), None)
            if stack is None or loss < 0:
                continue
            actual = min(stack.count, loss)
            stack.count -= actual
            total += actual
        self.units = [u for u in self.units if u.count > 0]
        return total


def catalog_summary() -> dict[str, int]:
    """Stable counts for UI, diagnostics and content completeness checks."""
    return {
        "classes": len(CLASS_CATALOG),
        "subclasses": len(SUBCLASS_CATALOG),
        "traits": len(TRAIT_CATALOG),
        "affixes": len(AFFIX_CATALOG),
        "effects": len(EFFECT_CATALOG),
        "damage_schools": len(DamageSchool),
        "army_units": len(ARMY_UNIT_CATALOG),
    }
