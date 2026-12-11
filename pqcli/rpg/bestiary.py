"""Original fantasy bestiary, regional spawns, boss encounters and Archboss events.

The content uses original creature names and mechanics while exposing familiar
ARPG/MMORPG systems: rarity tiers, elite affixes, telegraphs, phases, loot,
regional spawn tables, world-event scheduling and group scaling.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from enum import Enum
from typing import Iterable

from .compat import StrEnum


class CreatureFamily(StrEnum):
    BEAST = "beast"
    ABERRATION = "aberration"
    UNDEAD = "undead"
    HUMANOID = "humanoid"
    DRAGONKIN = "dragonkin"
    ELEMENTAL = "elemental"
    CONSTRUCT = "construct"
    DEMON = "demon"
    CELESTIAL = "celestial"
    PLANT = "plant"
    INSECT = "insect"
    GIANT = "giant"
    AQUATIC = "aquatic"
    SPIRIT = "spirit"


class CreatureRank(StrEnum):
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    ELITE = "elite"
    CHAMPION = "champion"
    BOSS = "boss"
    ARCHBOSS = "archboss"


class CreatureRole(StrEnum):
    SKIRMISHER = "skirmisher"
    BRUISER = "bruiser"
    TANK = "tank"
    RANGED = "ranged"
    CASTER = "caster"
    SUPPORT = "support"
    AMBUSHER = "ambusher"
    SUMMONER = "summoner"
    SIEGE = "siege"


class Habitat(StrEnum):
    FOREST = "forest"
    PLAINS = "plains"
    MOUNTAIN = "mountain"
    VOLCANIC = "volcanic"
    SWAMP = "swamp"
    DESERT = "desert"
    TUNDRA = "tundra"
    COAST = "coast"
    UNDERGROUND = "underground"
    RUINS = "ruins"
    SKY = "sky"
    VOID = "void"


class BossScale(StrEnum):
    SOLO = "solo"
    PARTY = "party"
    DUNGEON = "dungeon"
    RAID = "raid"
    WORLD = "world"
    ARCHBOSS = "archboss"


class EliteAffix(StrEnum):
    FRENZIED = "frenzied"
    VAMPIRIC = "vampiric"
    STONEBOUND = "stonebound"
    VOLATILE = "volatile"
    PLAGUED = "plagued"
    PHASEWALKER = "phasewalker"
    STORMCALLER = "stormcaller"
    SOUL_LINKED = "soul_linked"
    SUMMONING = "summoning"
    REFLECTIVE = "reflective"
    REGENERATING = "regenerating"
    GRAVITY_WARPED = "gravity_warped"


@dataclass(frozen=True)
class CreatureDef:
    id: str
    name: str
    family: CreatureFamily
    rank: CreatureRank
    role: CreatureRole
    habitats: tuple[Habitat, ...]
    level_min: int
    level_max: int
    health_factor: float = 1.0
    damage_factor: float = 1.0
    armor: float = 0.0
    experience: int = 10
    tamable: bool = False
    abilities: tuple[str, ...] = ()
    loot_tags: tuple[str, ...] = ()


@dataclass(frozen=True)
class BossMechanic:
    id: str
    name: str
    mechanic_type: str
    telegraph_seconds: float
    description: str
    counterplay: str
    damage_factor: float = 1.0
    phase: int = 1


@dataclass(frozen=True)
class BossPhaseDef:
    index: int
    trigger_hp: float | None
    name: str
    arena_change: str | None = None
    mechanics: tuple[str, ...] = ()
    add_creatures: tuple[str, ...] = ()
    enrage: bool = False


@dataclass(frozen=True)
class BossDef:
    id: str
    name: str
    title: str
    family: CreatureFamily
    scale: BossScale
    level: int
    recommended_players: int
    health_factor: float
    damage_factor: float
    habitats: tuple[Habitat, ...]
    mechanics: tuple[BossMechanic, ...]
    phases: tuple[BossPhaseDef, ...]
    loot_table: str
    respawn_seconds: int = 0
    contested: bool = False
    tags: tuple[str, ...] = ()


@dataclass(frozen=True)
class SpawnRule:
    creature_id: str
    weight: int
    min_count: int = 1
    max_count: int = 1
    rank_override: CreatureRank | None = None
    affixes: tuple[EliteAffix, ...] = ()


@dataclass(frozen=True)
class RegionDef:
    id: str
    name: str
    habitats: tuple[Habitat, ...]
    level_min: int
    level_max: int
    spawn_rules: tuple[SpawnRule, ...]
    rare_creatures: tuple[str, ...] = ()
    boss_ids: tuple[str, ...] = ()
    weather_events: tuple[str, ...] = ()


CREATURE_CATALOG: dict[str, CreatureDef] = {}


def _creature(
    creature_id: str, name: str, family: CreatureFamily, role: CreatureRole,
    habitats: tuple[Habitat, ...], low: int, high: int,
    rank: CreatureRank = CreatureRank.COMMON, hp: float = 1.0,
    damage: float = 1.0, tamable: bool = False,
    abilities: tuple[str, ...] = (), loot: tuple[str, ...] = (),
) -> None:
    CREATURE_CATALOG[creature_id] = CreatureDef(
        creature_id, name, family, rank, role, habitats, low, high, hp,
        damage, experience=max(5, low * 8), tamable=tamable,
        abilities=abilities, loot_tags=loot,
    )


# Regional wildlife, hostile factions, spirits, constructs and rare variants.
_CREATURE_ROWS = [
    ("mossback_stag", "Mossback Stag", CreatureFamily.BEAST, CreatureRole.SKIRMISHER, (Habitat.FOREST, Habitat.PLAINS), 1, 12, CreatureRank.COMMON, 1.0, .8, True, ("antler_charge",), ("hide", "horn")),
    ("thornmaw_wolf", "Thornmaw Wolf", CreatureFamily.BEAST, CreatureRole.SKIRMISHER, (Habitat.FOREST, Habitat.PLAINS), 3, 18, CreatureRank.COMMON, .8, 1.1, True, ("pack_howl", "bleed_bite"), ("fang", "hide")),
    ("granite_tusk", "Granite Tusk", CreatureFamily.BEAST, CreatureRole.TANK, (Habitat.MOUNTAIN, Habitat.PLAINS), 8, 25, CreatureRank.UNCOMMON, 2.8, 1.2, False, ("earth_trample",), ("tusk", "ore")),
    ("cinder_hawk", "Cinder Hawk", CreatureFamily.BEAST, CreatureRole.RANGED, (Habitat.VOLCANIC, Habitat.MOUNTAIN), 16, 35, CreatureRank.UNCOMMON, .9, 1.5, True, ("ember_dive",), ("feather", "ember")),
    ("gloom_panther", "Gloom Panther", CreatureFamily.BEAST, CreatureRole.AMBUSHER, (Habitat.FOREST, Habitat.SWAMP), 22, 48, CreatureRank.RARE, 1.6, 2.0, False, ("shadow_pounce", "fade"), ("claw", "shadow_essence")),
    ("saltfang_crocodile", "Saltfang Crocodile", CreatureFamily.AQUATIC, CreatureRole.BRUISER, (Habitat.SWAMP, Habitat.COAST), 10, 32, CreatureRank.UNCOMMON, 2.2, 1.3, False, ("undertow_grab",), ("scale", "tooth")),
    ("bog_witchling", "Bog Witchling", CreatureFamily.HUMANOID, CreatureRole.CASTER, (Habitat.SWAMP, Habitat.FOREST), 12, 38, CreatureRank.COMMON, .9, 1.4, False, ("hex_bolt", "mire_pool"), ("reagent",)),
    ("fen_blight_toad", "Fen Blight Toad", CreatureFamily.BEAST, CreatureRole.SUPPORT, (Habitat.SWAMP,), 18, 42, CreatureRank.UNCOMMON, 1.8, .8, False, ("spore_cloud", "venom_spit"), ("venom_sac",)),
    ("dune_reaver", "Dune Reaver", CreatureFamily.HUMANOID, CreatureRole.SKIRMISHER, (Habitat.DESERT,), 20, 45, CreatureRank.COMMON, 1.0, 1.2, False, ("sand_dash",), ("cloth", "coin")),
    ("glasswing_scorpion", "Glasswing Scorpion", CreatureFamily.INSECT, CreatureRole.AMBUSHER, (Habitat.DESERT,), 26, 52, CreatureRank.UNCOMMON, 1.4, 1.7, False, ("burrow_strike", "venom_sting"), ("chitin", "venom_sac")),
    ("sunken_oracle", "Sunken Oracle", CreatureFamily.ABERRATION, CreatureRole.CASTER, (Habitat.COAST, Habitat.UNDERGROUND), 35, 60, CreatureRank.RARE, 1.5, 1.8, False, ("tide_spear", "mind_surge"), ("pearl", "abyssal_ink")),
    ("reef_colossus", "Reef Colossus", CreatureFamily.AQUATIC, CreatureRole.TANK, (Habitat.COAST,), 42, 65, CreatureRank.ELITE, 5.0, 1.8, False, ("tidal_slam", "coral_guard"), ("coral_core",)),
    ("rimehorn_goat", "Rimehorn Goat", CreatureFamily.BEAST, CreatureRole.BRUISER, (Habitat.TUNDRA, Habitat.MOUNTAIN), 25, 55, CreatureRank.COMMON, 1.7, 1.3, True, ("frost_ram",), ("horn", "frost_hide")),
    ("whiteout_wraith", "Whiteout Wraith", CreatureFamily.UNDEAD, CreatureRole.CONTROLLER if hasattr(CreatureRole, "CONTROLLER") else CreatureRole.CASTER, (Habitat.TUNDRA,), 36, 65, CreatureRank.RARE, 1.2, 1.9, False, ("whiteout", "chill_touch"), ("wraith_ichor",)),
    ("obsidian_mason", "Obsidian Mason", CreatureFamily.CONSTRUCT, CreatureRole.TANK, (Habitat.VOLCANIC, Habitat.UNDERGROUND), 40, 70, CreatureRank.ELITE, 4.5, 1.6, False, ("molten_fist", "stone_shell"), ("obsidian", "core")),
    ("ashen_cultist", "Ashen Cultist", CreatureFamily.HUMANOID, CreatureRole.CASTER, (Habitat.VOLCANIC, Habitat.RUINS), 32, 68, CreatureRank.COMMON, 1.0, 1.5, False, ("ash_bolt", "sacrifice"), ("cinder_cloth",)),
    ("vault_sentinel", "Vault Sentinel", CreatureFamily.CONSTRUCT, CreatureRole.TANK, (Habitat.RUINS, Habitat.UNDERGROUND), 48, 78, CreatureRank.ELITE, 4.0, 2.0, False, ("sentinel_lance", "ward_pulse"), ("ancient_gear",)),
    ("crypt_bellkeeper", "Crypt Bellkeeper", CreatureFamily.UNDEAD, CreatureRole.SUMMONER, (Habitat.UNDERGROUND, Habitat.RUINS), 50, 80, CreatureRank.RARE, 2.0, 1.7, False, ("grave_bell", "raise_remains"), ("grave_dust",)),
    ("starved_mimic", "Starved Mimic", CreatureFamily.ABERRATION, CreatureRole.AMBUSHER, (Habitat.RUINS, Habitat.UNDERGROUND), 28, 72, CreatureRank.RARE, 2.4, 2.2, False, ("false_chest", "devour"), ("mimic_gland",)),
    ("skychain_drake", "Skychain Drake", CreatureFamily.DRAGONKIN, CreatureRole.BRUISER, (Habitat.SKY, Habitat.MOUNTAIN), 55, 85, CreatureRank.ELITE, 5.0, 2.3, False, ("chain_breath", "wing_gust"), ("drake_scale",)),
    ("stormglass_elemental", "Stormglass Elemental", CreatureFamily.ELEMENTAL, CreatureRole.CASTER, (Habitat.SKY, Habitat.MOUNTAIN), 58, 88, CreatureRank.RARE, 2.0, 2.5, False, ("lightning_lattice",), ("storm_shard",)),
    ("hollow_knight", "Hollow Knight", CreatureFamily.UNDEAD, CreatureRole.BRUISER, (Habitat.RUINS, Habitat.UNDERGROUND), 60, 90, CreatureRank.ELITE, 3.5, 2.1, False, ("shield_rush", "soul_cleave"), ("hollow_steel",)),
    ("rootbound_warden", "Rootbound Warden", CreatureFamily.PLANT, CreatureRole.TANK, (Habitat.FOREST, Habitat.SWAMP), 45, 80, CreatureRank.ELITE, 5.5, 1.8, False, ("root_cage", "spore_bloom"), ("living_bark",)),
    ("rift_stalker", "Rift Stalker", CreatureFamily.DEMON, CreatureRole.AMBUSHER, (Habitat.VOID, Habitat.RUINS), 70, 100, CreatureRank.RARE, 2.1, 3.0, False, ("rift_step", "reality_rend"), ("rift_fragment",)),
    ("void_chanter", "Void Chanter", CreatureFamily.ABERRATION, CreatureRole.SUPPORT, (Habitat.VOID,), 75, 100, CreatureRank.ELITE, 2.8, 2.2, False, ("null_song", "gravity_well"), ("void_ink",)),
    ("dawnwing_seraph", "Dawnwing Seraph", CreatureFamily.CELESTIAL, CreatureRole.SUPPORT, (Habitat.SKY, Habitat.RUINS), 68, 95, CreatureRank.RARE, 2.0, 2.0, False, ("radiant_aegis", "spear_of_dawn"), ("sun_fragment",)),
    ("ironroot_behemoth", "Ironroot Behemoth", CreatureFamily.GIANT, CreatureRole.SIEGE, (Habitat.FOREST, Habitat.MOUNTAIN), 80, 100, CreatureRank.CHAMPION, 8.0, 3.0, False, ("groundbreaker", "boulder_volley"), ("behemoth_bone",)),
    ("moonlit_lamia", "Moonlit Lamia", CreatureFamily.ABERRATION, CreatureRole.CASTER, (Habitat.SWAMP, Habitat.RUINS), 62, 92, CreatureRank.RARE, 1.7, 2.4, False, ("lunar_gaze", "coil_snare"), ("moon_silk",)),
    ("crownless_drake", "Crownless Drake", CreatureFamily.DRAGONKIN, CreatureRole.BRUISER, (Habitat.MOUNTAIN, Habitat.VOLCANIC), 85, 100, CreatureRank.CHAMPION, 9.0, 3.2, False, ("crownfire_breath", "tail_quake"), ("drake_heart",)),
    ("hive_matriarchling", "Hive Matriarchling", CreatureFamily.INSECT, CreatureRole.SUMMONER, (Habitat.UNDERGROUND, Habitat.SWAMP), 55, 88, CreatureRank.ELITE, 3.2, 1.9, False, ("hatch_swarm", "acid_fan"), ("royal_chitin",)),
]
for _row in _CREATURE_ROWS:
    _creature(*_row)


def _mechanic(mid: str, name: str, kind: str, telegraph: float,
              description: str, counter: str, damage: float = 1.0,
              phase: int = 1) -> BossMechanic:
    return BossMechanic(mid, name, kind, telegraph, description, counter, damage, phase)


MECHANIC_CATALOG: dict[str, BossMechanic] = {
    m.id: m for m in (
        _mechanic("cone_breath", "Cone Breath", "frontal_cone", 2.5, "A sweeping elemental cone.", "Move behind the boss or split the group."),
        _mechanic("marked_slam", "Marked Slam", "targeted_area", 3.0, "A marked player is struck by a delayed impact.", "Move the marker away from allies."),
        _mechanic("ring_collapse", "Ring Collapse", "safe_zone", 4.0, "The arena edge collapses inward.", "Move into the safe inner ring."),
        _mechanic("ground_runes", "Ground Runes", "rune_puzzle", 5.0, "Runes activate in a visible sequence.", "Stand on the matching safe rune."),
        _mechanic("soul_tether", "Soul Tether", "link", 2.0, "Two players are linked by a damaging tether.", "Separate to break the tether."),
        _mechanic("add_surge", "Add Wave", "adds", 2.0, "Adds enter from marked gates.", "Assign damage to priority adds."),
        _mechanic("meteor_grid", "Meteor Grid", "arena_hazard", 4.0, "Several floor tiles are targeted.", "Leave marked tiles before impact."),
        _mechanic("gravity_well", "Gravity Well", "pull", 2.5, "A gravity field pulls players inward.", "Use movement skills to escape the field."),
        _mechanic("healing_totem", "Restoration Totem", "interrupt", 1.5, "A totem channels healing into the boss.", "Interrupt or destroy the totem."),
        _mechanic("shield_break", "Aegis Break", "break_bar", 3.0, "A fortified shield must be depleted.", "Coordinate burst damage during the break window."),
        _mechanic("flood_tide", "Rising Tide", "arena_change", 5.0, "Water rises and removes low ground.", "Move to raised platforms."),
        _mechanic("enrage_pulse", "Enrage Pulse", "enrage", 2.0, "The boss gains escalating damage.", "Finish the encounter before the timer expires.", 1.5, 3),
    )
}


def _boss(boss_id: str, name: str, title: str, family: CreatureFamily,
          scale: BossScale, level: int, players: int, hp: float, damage: float,
          habitats: tuple[Habitat, ...], mechanic_ids: tuple[str, ...],
          phases: tuple[BossPhaseDef, ...], loot: str,
          respawn: int = 0, contested: bool = False,
          tags: tuple[str, ...] = ()) -> BossDef:
    return BossDef(
        boss_id, name, title, family, scale, level, players, hp, damage,
        habitats, tuple(MECHANIC_CATALOG[x] for x in mechanic_ids), phases,
        loot, respawn, contested, tags,
    )


BOSS_CATALOG: dict[str, BossDef] = {
    "mire_crowned_matron": _boss(
        "mire_crowned_matron", "Mire-Crowned Matron", "The Drowned Broodmother",
        CreatureFamily.ABERRATION, BossScale.DUNGEON, 24, 5, 18, 1.8,
        (Habitat.SWAMP,), ("flood_tide", "add_surge", "healing_totem"),
        (BossPhaseDef(1, 1.0, "Brood Awakening", mechanics=("add_surge",)),
         BossPhaseDef(2, .65, "Rising Mire", "sunken_pillars", ("flood_tide", "healing_totem"), ("fen_blight_toad",)),
         BossPhaseDef(3, .25, "Matron Unbound", mechanics=("add_surge", "enrage_pulse"), enrage=True)),
        "mire_matron_cache", 3600, tags=("swamp", "brood", "poison")),
    "kiln_colossus": _boss(
        "kiln_colossus", "The Kiln Colossus", "Heart of the Cinder Vault",
        CreatureFamily.CONSTRUCT, BossScale.DUNGEON, 48, 5, 25, 2.2,
        (Habitat.VOLCANIC, Habitat.UNDERGROUND), ("marked_slam", "meteor_grid", "shield_break"),
        (BossPhaseDef(1, 1.0, "Dormant Furnace", mechanics=("marked_slam",)),
         BossPhaseDef(2, .55, "Molten Core", "lava_channels", ("meteor_grid", "shield_break")),
         BossPhaseDef(3, .2, "Cataclysm Engine", mechanics=("meteor_grid", "enrage_pulse"), enrage=True)),
        "kiln_colossus_cache", 5400, tags=("construct", "fire", "vault")),
    "crypt_king": _boss(
        "crypt_king", "Ossuary King Veyr", "Sovereign of the Unquiet",
        CreatureFamily.UNDEAD, BossScale.DUNGEON, 62, 5, 32, 2.5,
        (Habitat.UNDERGROUND, Habitat.RUINS), ("ground_runes", "soul_tether", "add_surge"),
        (BossPhaseDef(1, 1.0, "Bone Throne", mechanics=("ground_runes",)),
         BossPhaseDef(2, .6, "Unquiet Court", mechanics=("soul_tether", "add_surge")),
         BossPhaseDef(3, .25, "Deathless Crown", mechanics=("ground_runes", "enrage_pulse"), enrage=True)),
        "ossuary_king_cache", 7200, tags=("undead", "crypt", "shadow")),
    "skychain_matriarch": _boss(
        "skychain_matriarch", "Skychain Matriarch", "Storm Above the Shattered Peaks",
        CreatureFamily.DRAGONKIN, BossScale.DUNGEON, 72, 5, 38, 2.8,
        (Habitat.SKY, Habitat.MOUNTAIN), ("cone_breath", "gravity_well", "marked_slam"),
        (BossPhaseDef(1, 1.0, "Chainbound", mechanics=("cone_breath",)),
         BossPhaseDef(2, .55, "Unfettered Flight", "broken_bridges", ("gravity_well", "marked_slam")),
         BossPhaseDef(3, .2, "Tempest Crown", mechanics=("cone_breath", "enrage_pulse"), enrage=True)),
        "skychain_matriarch_cache", 10800, tags=("dragon", "storm", "flying")),
    "rift_archon": _boss(
        "rift_archon", "The Rift Archon", "Voice Beyond the Veil",
        CreatureFamily.ABERRATION, BossScale.RAID, 85, 10, 65, 3.1,
        (Habitat.VOID, Habitat.RUINS), ("soul_tether", "ring_collapse", "gravity_well", "add_surge"),
        (BossPhaseDef(1, 1.0, "Veil Fracture", mechanics=("soul_tether", "add_surge")),
         BossPhaseDef(2, .7, "Folded Reality", "rotating_platforms", ("gravity_well", "ring_collapse")),
         BossPhaseDef(3, .35, "Unmaking", mechanics=("soul_tether", "enrage_pulse"), enrage=True)),
        "rift_archon_raid_cache", 86400, tags=("raid", "void", "reality")),
    "dawnforge_titan": _boss(
        "dawnforge_titan", "Dawnforge Titan", "The Last Light of Aster",
        CreatureFamily.CELESTIAL, BossScale.RAID, 90, 20, 85, 3.5,
        (Habitat.SKY, Habitat.RUINS), ("meteor_grid", "shield_break", "healing_totem", "ring_collapse"),
        (BossPhaseDef(1, 1.0, "Solar Bulwark", mechanics=("shield_break", "healing_totem")),
         BossPhaseDef(2, .66, "Falling Stars", "shattered_solar_dais", ("meteor_grid", "ring_collapse")),
         BossPhaseDef(3, .3, "Dawn's End", mechanics=("meteor_grid", "enrage_pulse"), enrage=True)),
        "dawnforge_titan_raid_cache", 86400, tags=("raid", "celestial", "light")),
    "tidegrave_leviathan": _boss(
        "tidegrave_leviathan", "Tidegrave Leviathan", "Beneath the Blackwater",
        CreatureFamily.AQUATIC, BossScale.WORLD, 92, 30, 110, 3.2,
        (Habitat.COAST,), ("flood_tide", "cone_breath", "marked_slam", "add_surge"),
        (BossPhaseDef(1, 1.0, "Deep Current", mechanics=("cone_breath", "add_surge")),
         BossPhaseDef(2, .65, "Drowning World", "flooded_shore", ("flood_tide", "marked_slam")),
         BossPhaseDef(3, .25, "Abyssal Maw", mechanics=("flood_tide", "enrage_pulse"), enrage=True)),
        "tidegrave_world_cache", 172800, contested=True, tags=("world", "aquatic", "siege")),
    "ironroot_primarch": _boss(
        "ironroot_primarch", "Ironroot Primarch", "The Walking Old-Growth",
        CreatureFamily.GIANT, BossScale.WORLD, 95, 30, 125, 3.4,
        (Habitat.FOREST, Habitat.MOUNTAIN), ("ground_runes", "add_surge", "marked_slam"),
        (BossPhaseDef(1, 1.0, "Rooted Colossus", mechanics=("ground_runes",)),
         BossPhaseDef(2, .6, "March of the Grove", "moving_root_arena", ("add_surge", "marked_slam")),
         BossPhaseDef(3, .25, "Worldroot Awakening", mechanics=("ground_runes", "enrage_pulse"), enrage=True)),
        "ironroot_world_cache", 172800, contested=True, tags=("world", "giant", "nature")),
    "crownless_ascendant": _boss(
        "crownless_ascendant", "Crownless Ascendant", "Wyrm of the First Ember",
        CreatureFamily.DRAGONKIN, BossScale.ARCHBOSS, 100, 50, 250, 4.2,
        (Habitat.VOLCANIC, Habitat.MOUNTAIN), ("cone_breath", "meteor_grid", "ring_collapse", "shield_break", "enrage_pulse"),
        (BossPhaseDef(1, 1.0, "Ember Sovereign", mechanics=("cone_breath", "shield_break")),
         BossPhaseDef(2, .7, "Skyfall Ruin", "collapsing_caldera", ("meteor_grid", "ring_collapse")),
         BossPhaseDef(3, .4, "Crown of Cinders", mechanics=("cone_breath", "add_surge")),
         BossPhaseDef(4, .15, "Final Extinction", mechanics=("meteor_grid", "enrage_pulse"), enrage=True)),
        "crownless_archboss_cache", 604800, contested=True, tags=("archboss", "dragon", "realm_event")),
    "worldroot_heart": _boss(
        "worldroot_heart", "Worldroot Heart", "The Ancient Beneath All Things",
        CreatureFamily.PLANT, BossScale.ARCHBOSS, 100, 50, 280, 3.8,
        (Habitat.FOREST, Habitat.SWAMP), ("ground_runes", "soul_tether", "add_surge", "ring_collapse"),
        (BossPhaseDef(1, 1.0, "Sleeping Root", mechanics=("ground_runes",)),
         BossPhaseDef(2, .7, "Rootbound Kingdom", "living_canopy", ("add_surge", "soul_tether")),
         BossPhaseDef(3, .4, "Heartwood Rupture", mechanics=("ring_collapse", "ground_runes")),
         BossPhaseDef(4, .15, "Green Apocalypse", mechanics=("add_surge", "enrage_pulse"), enrage=True)),
        "worldroot_archboss_cache", 604800, contested=True, tags=("archboss", "nature", "realm_event")),
    "nullstar_emperor": _boss(
        "nullstar_emperor", "Nullstar Emperor", "The Silence Between Worlds",
        CreatureFamily.ABERRATION, BossScale.ARCHBOSS, 100, 50, 320, 4.5,
        (Habitat.VOID,), ("gravity_well", "soul_tether", "meteor_grid", "ring_collapse", "enrage_pulse"),
        (BossPhaseDef(1, 1.0, "Null Court", mechanics=("soul_tether", "gravity_well")),
         BossPhaseDef(2, .66, "Broken Constellation", "shifting_void_islands", ("meteor_grid", "ring_collapse")),
         BossPhaseDef(3, .33, "Event Horizon", mechanics=("gravity_well", "soul_tether")),
         BossPhaseDef(4, .12, "Absolute Silence", mechanics=("ring_collapse", "enrage_pulse"), enrage=True)),
        "nullstar_archboss_cache", 604800, contested=True, tags=("archboss", "void", "realm_event")),
}


REGION_CATALOG: dict[str, RegionDef] = {
    "greenwake": RegionDef("greenwake", "Greenwake Marches", (Habitat.FOREST, Habitat.PLAINS), 1, 25,
        (SpawnRule("mossback_stag", 35, 2, 4), SpawnRule("thornmaw_wolf", 30, 2, 3),
         SpawnRule("granite_tusk", 12), SpawnRule("gloom_panther", 4, rank_override=CreatureRank.RARE),
         SpawnRule("rootbound_warden", 2, rank_override=CreatureRank.ELITE)),
        ("gloom_panther",), (), ("bloom_rain", "wolf_migration")),
    "mirefen": RegionDef("mirefen", "Mirefen Expanse", (Habitat.SWAMP,), 10, 45,
        (SpawnRule("saltfang_crocodile", 25), SpawnRule("bog_witchling", 28, 2, 3),
         SpawnRule("fen_blight_toad", 20), SpawnRule("moonlit_lamia", 5, rank_override=CreatureRank.RARE)),
        ("moonlit_lamia",), ("mire_crowned_matron",), ("thick_fog", "spore_bloom")),
    "redglass": RegionDef("redglass", "Redglass Barrens", (Habitat.DESERT,), 20, 55,
        (SpawnRule("dune_reaver", 35, 2, 4), SpawnRule("glasswing_scorpion", 24, 1, 2),
         SpawnRule("sunken_oracle", 3, rank_override=CreatureRank.RARE)),
        ("sunken_oracle",), (), ("sandstorm", "glassfall")),
    "rimefall": RegionDef("rimefall", "Rimefall Crown", (Habitat.TUNDRA, Habitat.MOUNTAIN), 25, 65,
        (SpawnRule("rimehorn_goat", 30, 2, 4), SpawnRule("whiteout_wraith", 8, rank_override=CreatureRank.RARE),
         SpawnRule("skychain_drake", 4, rank_override=CreatureRank.ELITE)),
        ("whiteout_wraith",), ("skychain_matriarch",), ("whiteout", "aurora")),
    "cinderdeep": RegionDef("cinderdeep", "Cinderdeep Caldera", (Habitat.VOLCANIC, Habitat.UNDERGROUND), 32, 75,
        (SpawnRule("ashen_cultist", 30, 2, 4), SpawnRule("obsidian_mason", 15),
         SpawnRule("crownless_drake", 3, rank_override=CreatureRank.CHAMPION)),
        ("crownless_drake",), ("kiln_colossus",), ("emberfall", "volcanic_surge")),
    "ossuary": RegionDef("ossuary", "Ossuary Underkingdom", (Habitat.UNDERGROUND, Habitat.RUINS), 45, 85,
        (SpawnRule("vault_sentinel", 18), SpawnRule("crypt_bellkeeper", 14),
         SpawnRule("starved_mimic", 8, rank_override=CreatureRank.RARE),
         SpawnRule("hollow_knight", 20, 2, 3)),
        ("starved_mimic",), ("crypt_king",), ("grave_whisper", "soul_eclipse")),
    "highaerie": RegionDef("highaerie", "Highaerie Reach", (Habitat.SKY, Habitat.MOUNTAIN), 55, 95,
        (SpawnRule("skychain_drake", 22), SpawnRule("stormglass_elemental", 18),
         SpawnRule("dawnwing_seraph", 6, rank_override=CreatureRank.RARE),
         SpawnRule("ironroot_behemoth", 2, rank_override=CreatureRank.CHAMPION)),
        ("dawnwing_seraph",), ("dawnforge_titan",), ("stormfront", "sunshower")),
    "nullreach": RegionDef("nullreach", "The Nullreach", (Habitat.VOID,), 70, 100,
        (SpawnRule("rift_stalker", 24), SpawnRule("void_chanter", 18),
         SpawnRule("hive_matriarchling", 8), SpawnRule("crownless_drake", 2)),
        ("rift_stalker",), ("rift_archon", "nullstar_emperor"), ("rift_tide", "gravity_anomaly")),
}


def get_creature(creature_id: str) -> CreatureDef:
    return CREATURE_CATALOG[creature_id]


def get_boss(boss_id: str) -> BossDef:
    return BOSS_CATALOG[boss_id]


def spawn_region(region_id: str, *, level: int, budget: int = 6,
                 rng: random.Random | None = None,
                 elite_chance: float = 0.06) -> list[tuple[CreatureDef, int, tuple[EliteAffix, ...]]]:
    """Weighted spawn roll returning creature, count and rolled elite affixes."""
    region = REGION_CATALOG[region_id]
    if not region.level_min <= level <= region.level_max:
        raise ValueError("Requested level is outside the region's level range")
    if budget < 1:
        raise ValueError("Spawn budget must be positive")
    if not 0.0 <= elite_chance <= 1.0:
        raise ValueError("elite_chance must be between 0 and 1")
    rng = rng or random.Random()
    rules = [rule for rule in region.spawn_rules
             if CREATURE_CATALOG[rule.creature_id].level_min <= level
             <= CREATURE_CATALOG[rule.creature_id].level_max]
    if not rules:
        raise ValueError("No creatures are eligible at this level")
    weights = [rule.weight for rule in rules]
    output = []
    for _ in range(budget):
        rule = rng.choices(rules, weights=weights, k=1)[0]
        creature = CREATURE_CATALOG[rule.creature_id]
        count = rng.randint(rule.min_count, rule.max_count)
        rank = rule.rank_override or creature.rank
        affixes: tuple[EliteAffix, ...] = ()
        if rank in (CreatureRank.ELITE, CreatureRank.CHAMPION) or rng.random() < elite_chance:
            affixes = (rng.choice(tuple(EliteAffix)),)
        if rank == CreatureRank.COMMON and affixes:
            # A rare elite roll promotes the spawned pack without mutating its template.
            pass
        output.append((creature, count, affixes))
    return output


def scale_boss(boss_id: str, *, party_size: int, player_level: int,
               difficulty: float = 1.0) -> dict[str, float]:
    """Deterministic boss budget estimate for an encounter director.

    HP scales sublinearly with group size to avoid linear zerg scaling.
    Difficulty is a positive multiplier supplied by the instance tier.
    """
    boss = BOSS_CATALOG[boss_id]
    if party_size < 1 or player_level < 1 or difficulty <= 0:
        raise ValueError("Party size, player level and difficulty must be positive")
    level_scale = max(.5, 1.0 + (player_level - boss.level) * .025)
    group_scale = 1.0 + (party_size - 1) ** .72 * .22
    return {
        "health": 100_000.0 * boss.health_factor * level_scale * group_scale * difficulty,
        "damage": 500.0 * boss.damage_factor * level_scale * difficulty,
        "recommended_players": float(boss.recommended_players),
    }


def eligible_bosses(region_id: str, player_level: int) -> list[BossDef]:
    region = REGION_CATALOG[region_id]
    return [BOSS_CATALOG[boss_id] for boss_id in region.boss_ids
            if BOSS_CATALOG[boss_id].level <= player_level + 5]


@dataclass
class ArchbossEvent:
    boss_id: str
    world_id: str
    scheduled_at: float
    window_seconds: int = 900
    state: str = "scheduled"
    participants: set[str] = field(default_factory=set)
    contribution: dict[str, float] = field(default_factory=dict)

    def join(self, player_id: str, *, now: float) -> bool:
        if self.state not in ("scheduled", "active"):
            return False
        if now < self.scheduled_at or now > self.scheduled_at + self.window_seconds:
            return False
        self.state = "active"
        self.participants.add(player_id)
        return True

    def record_contribution(self, player_id: str, amount: float) -> None:
        if player_id not in self.participants:
            raise ValueError("Player must join the event before contributing")
        if amount < 0:
            raise ValueError("Contribution cannot be negative")
        self.contribution[player_id] = self.contribution.get(player_id, 0.0) + amount

    def close(self, *, now: float) -> None:
        if now >= self.scheduled_at + self.window_seconds:
            self.state = "completed"


def bestiary_summary() -> dict[str, int]:
    return {
        "creatures": len(CREATURE_CATALOG),
        "bosses": len(BOSS_CATALOG),
        "archbosses": sum(b.scale == BossScale.ARCHBOSS for b in BOSS_CATALOG.values()),
        "regions": len(REGION_CATALOG),
        "mechanics": len(MECHANIC_CATALOG),
        "elite_affixes": len(EliteAffix),
    }
