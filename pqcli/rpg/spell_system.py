"""Typed spell catalogue, spellbook loadouts and validated casting rules."""
from __future__ import annotations
from dataclasses import dataclass, field
from .compat import StrEnum

class SpellSchool(StrEnum):
    ABJURATION="abjuration"; CONJURATION="conjuration"; DIVINATION="divination"
    ENCHANTMENT="enchantment"; EVOCATION="evocation"; ILLUSION="illusion"
    NECROMANCY="necromancy"; TRANSMUTATION="transmutation"; CHRONOMANCY="chronomancy"
    BLOOD="blood"; NATURE="nature"; RUNIC="runic"; CELESTIAL="celestial"
    INFERNAL="infernal"; VOID="void"; STORM="storm"

class SpellForm(StrEnum):
    DAMAGE="damage"; HEALING="healing"; SHIELD="shield"; CONTROL="control"
    SUMMON="summon"; MOBILITY="mobility"; UTILITY="utility"; HYBRID="hybrid"

class SpellDelivery(StrEnum):
    PROJECTILE="projectile"; BEAM="beam"; CONE="cone"; LINE="line"; AREA="area"
    AURA="aura"; WARD="ward"; TRAP="trap"; RITUAL="ritual"

class SpellResource(StrEnum):
    MANA="mana"; FAITH="faith"; SOUL="soul"; ESSENCE="essence"; NATURE="nature"
    CHI="chi"; INSPIRATION="inspiration"; RAGE="rage"; FOCUS="focus"
    HEALTH="health"; NONE="none"

class SpellEffect(StrEnum):
    BURN="burn"; CHILL="chill"; FREEZE="freeze"; SHOCK="shock"; ROOT="root"
    STUN="stun"; SILENCE="silence"; SLOW="slow"; WEAKEN="weaken"
    VULNERABLE="vulnerable"; ARMOR_BREAK="armor_break"; POISON="poison"
    BLEED="bleed"; CURSE="curse"; FEAR="fear"; CHARM="charm"; TAUNT="taunt"
    CLEANSE="cleanse"; REGENERATION="regeneration"; SHIELD="shield"
    HASTE="haste"; IMMUNITY="immunity"; LEECH="leech"; MARK="mark"

@dataclass(frozen=True)
class SpellDef:
    id: str
    name: str
    school: SpellSchool
    form: SpellForm
    delivery: SpellDelivery
    resource: SpellResource
    resource_cost: int
    min_level: int
    cooldown_seconds: float
    power: float
    effects: tuple[SpellEffect, ...] = ()
    description: str = ""

    def __post_init__(self) -> None:
        if not self.id.strip() or not self.name.strip():
            raise ValueError("spell id and name are required")
        if self.resource_cost < 0 or self.min_level < 1:
            raise ValueError("spell cost cannot be negative and level must be positive")
        if self.cooldown_seconds < 0 or self.power < 0:
            raise ValueError("spell cooldown and power cannot be negative")
        if self.resource is SpellResource.NONE and self.resource_cost:
            raise ValueError("resource-free spells cannot have a resource cost")

SPELL_CATALOG = (
    SpellDef("spell_warding_rune","Warding Rune",SpellSchool.ABJURATION,SpellForm.SHIELD,SpellDelivery.WARD,SpellResource.MANA,12,1,8,1.2,(SpellEffect.SHIELD,),"Raise a protective rune."),
    SpellDef("spell_solar_lance","Solar Lance",SpellSchool.CELESTIAL,SpellForm.DAMAGE,SpellDelivery.PROJECTILE,SpellResource.FAITH,18,8,5,2.1,(SpellEffect.BURN,),"Launch radiant fire."),
    SpellDef("spell_void_snare","Void Snare",SpellSchool.VOID,SpellForm.CONTROL,SpellDelivery.TRAP,SpellResource.ESSENCE,22,12,12,0.8,(SpellEffect.ROOT,SpellEffect.VULNERABLE),"Anchor a foe in void energy."),
    SpellDef("spell_tempest_chain","Tempest Chain",SpellSchool.STORM,SpellForm.DAMAGE,SpellDelivery.LINE,SpellResource.MANA,25,15,7,2.4,(SpellEffect.SHOCK,),"Arc lightning through enemies."),
    SpellDef("spell_blood_price","Blood Price",SpellSchool.BLOOD,SpellForm.HYBRID,SpellDelivery.AURA,SpellResource.HEALTH,10,18,15,2.8,(SpellEffect.LEECH,),"Trade vitality for a draining aura."),
    SpellDef("spell_wild_recovery","Wild Recovery",SpellSchool.NATURE,SpellForm.HEALING,SpellDelivery.AREA,SpellResource.NATURE,20,5,10,2.0,(SpellEffect.REGENERATION,),"Restore allies with living energy."),
    SpellDef("spell_hourglass_step","Hourglass Step",SpellSchool.CHRONOMANCY,SpellForm.MOBILITY,SpellDelivery.AURA,SpellResource.MANA,16,25,14,1.0,(SpellEffect.HASTE,),"Accelerate the caster."),
    SpellDef("spell_grave_call","Grave Call",SpellSchool.NECROMANCY,SpellForm.SUMMON,SpellDelivery.RITUAL,SpellResource.SOUL,30,30,30,2.5,(),"Call a spectral guardian."),
    SpellDef("spell_mirror_double","Mirror Double",SpellSchool.ILLUSION,SpellForm.UTILITY,SpellDelivery.AURA,SpellResource.MANA,14,10,20,1.0,(SpellEffect.MARK,),"Create a decoy and mark threats."),
    SpellDef("spell_mind_lull","Mind Lull",SpellSchool.ENCHANTMENT,SpellForm.CONTROL,SpellDelivery.CONE,SpellResource.INSPIRATION,16,12,16,1.0,(SpellEffect.SLOW,),"Dull nearby foes."),
    SpellDef("spell_arcane_burst","Arcane Burst",SpellSchool.EVOCATION,SpellForm.DAMAGE,SpellDelivery.AREA,SpellResource.MANA,20,1,6,1.8,(),"Detonate an arcane charge."),
    SpellDef("spell_waygate","Waygate",SpellSchool.CONJURATION,SpellForm.MOBILITY,SpellDelivery.RITUAL,SpellResource.MANA,35,35,60,1.0,(),"Open a short-lived gate."),
    SpellDef("spell_true_sight","True Sight",SpellSchool.DIVINATION,SpellForm.UTILITY,SpellDelivery.AURA,SpellResource.FOCUS,8,4,25,1.0,(SpellEffect.MARK,),"Reveal hidden enemies."),
    SpellDef("spell_stone_skin","Stone Skin",SpellSchool.TRANSMUTATION,SpellForm.SHIELD,SpellDelivery.WARD,SpellResource.MANA,15,7,18,1.5,(SpellEffect.SHIELD,),"Harden the target's skin."),
    SpellDef("spell_infernal_brand","Infernal Brand",SpellSchool.INFERNAL,SpellForm.DAMAGE,SpellDelivery.BEAM,SpellResource.SOUL,24,20,9,2.6,(SpellEffect.CURSE,SpellEffect.BURN),"Brand a target with infernal fire."),
    SpellDef("spell_rune_shatter","Rune Shatter",SpellSchool.RUNIC,SpellForm.DAMAGE,SpellDelivery.LINE,SpellResource.ESSENCE,18,14,8,2.2,(SpellEffect.ARMOR_BREAK,),"Break armor with runic force."),
)
SPELL_BY_ID = {spell.id: spell for spell in SPELL_CATALOG}

@dataclass(frozen=True)
class SpellCastResult:
    spell_id: str
    resource_spent: int
    cooldown_seconds: float
    power: float
    effects: tuple[SpellEffect, ...]

@dataclass
class Spellbook:
    known_spells: set[str] = field(default_factory=set)
    equipped_spells: list[str] = field(default_factory=list)
    resources: dict[SpellResource, int] = field(default_factory=dict)
    cooldowns: dict[str, float] = field(default_factory=dict)
    slot_capacity: int = 8

    def __post_init__(self) -> None:
        if self.slot_capacity < 1:
            raise ValueError("spell slot capacity must be positive")
        if len(self.equipped_spells) > self.slot_capacity:
            raise ValueError("equipped spells exceed slot capacity")
        if len(set(self.equipped_spells)) != len(self.equipped_spells):
            raise ValueError("equipped spells must be unique")
        if not set(self.equipped_spells).issubset(self.known_spells):
            raise ValueError("equipped spells must be learned")
        if any(value < 0 for value in self.resources.values()):
            raise ValueError("spell resources cannot be negative")

    def learn(self, spell_id: str) -> None:
        if spell_id not in SPELL_BY_ID:
            raise KeyError(spell_id)
        self.known_spells.add(spell_id)

    def equip(self, spell_id: str) -> None:
        if spell_id not in self.known_spells:
            raise ValueError("spell must be learned before equipping")
        if spell_id in self.equipped_spells:
            return
        if len(self.equipped_spells) >= self.slot_capacity:
            raise ValueError("spell loadout is full")
        self.equipped_spells.append(spell_id)

    def unequip(self, spell_id: str) -> None:
        if spell_id in self.equipped_spells:
            self.equipped_spells.remove(spell_id)

    def restore_resource(self, resource: SpellResource, amount: int) -> int:
        if amount < 0:
            raise ValueError("restore amount cannot be negative")
        self.resources[resource] = self.resources.get(resource, 0) + amount
        return self.resources[resource]

    def cast(self, spell_id: str, caster_level: int) -> SpellCastResult:
        if spell_id not in self.known_spells:
            raise ValueError("spell is not learned")
        if spell_id not in self.equipped_spells:
            raise ValueError("spell is not equipped")
        spell = SPELL_BY_ID[spell_id]
        if caster_level < spell.min_level:
            raise ValueError("caster level is too low")
        if self.cooldowns.get(spell_id, 0) > 0:
            raise ValueError("spell is on cooldown")
        available = self.resources.get(spell.resource, 0)
        if available < spell.resource_cost:
            raise ValueError("insufficient spell resource")
        self.resources[spell.resource] = available - spell.resource_cost
        if spell.cooldown_seconds:
            self.cooldowns[spell_id] = spell.cooldown_seconds
        return SpellCastResult(spell.id, spell.resource_cost, spell.cooldown_seconds, spell.power, spell.effects)

    def tick(self, seconds: float) -> None:
        if seconds < 0:
            raise ValueError("time step cannot be negative")
        self.cooldowns = {key: max(0.0, value-seconds) for key, value in self.cooldowns.items() if value-seconds > 0}
