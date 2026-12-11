# ruff: noqa: F401
"""RPG/MMORPG domain framework for pqcli.

The package is additive to the legacy Progress Quest simulation. Domain
systems can be adopted independently without changing the legacy save format.
"""

from .achievements import Achievement, AchievementBook
from .abilities import AbilityDef, AbilityKind, AbilityLoadout, AbilityState
from .bestiary import (
    BOSS_CATALOG, CREATURE_CATALOG, MECHANIC_CATALOG, REGION_CATALOG,
    ArchbossEvent, BossDef, BossMechanic, BossPhaseDef, BossScale,
    CreatureDef, CreatureFamily, CreatureRank, CreatureRole, EliteAffix,
    Habitat, RegionDef, SpawnRule, bestiary_summary, eligible_bosses,
    get_boss, get_creature, scale_boss, spawn_region,
)
from .character import Character
from .combat import Attack, CombatEngine, CombatResult
from .crafting import CraftingBook, Material, Recipe
from .economy import Market, MarketOrder, Wallet
from .development import (
    AFFIX_CATALOG, ARMY_UNIT_CATALOG, CLASS_CATALOG, EFFECT_CATALOG,
    SUBCLASS_CATALOG, TRAIT_CATALOG, ActiveStatus, AffixDef, Army, ArmyRole,
    ArmyStack, ArmyUnitDef, CharacterDevelopment, ClassDef, DamageDelivery,
    DamageSchool, EffectSpec, GearRoll, StatusController, SubclassDef,
    TraitDef, TraitProgress, catalog_summary,
)
from .effects import (
    ActiveEffect, CleanseType, EffectCategory, EffectDef, EffectHost,
    EffectKind, ImmunityKind, StackMode,
)
from .enemies import BossData, Enemy, EnemyRank, EnemyTier, spawn_enemy
from .enums import ClassId, DamageType, EquipmentSlot, RaceId, Rarity
from .equipment import (
    ArmorWeight, EquipmentManager, GearSet, ItemDef, ItemKind, Proc,
    SetBonus, StatTable, WeaponClass,
)
from .expansion_content import (
    ALL_GEAR, ARMOR, MONSTERS, WEAPONS, ContentRarity, GearDef, MonsterDef,
    get_monster, search_gear, search_monsters,
)
from .factions import Faction, ReputationBook
from .instances import Instance, InstanceService
from .items import Inventory, Item
from .mail import MailAttachment, MailMessage, MailService
from .multiplayer import FriendList, Guild, MemberRole, Party
from .persistence import encode_character, load_json, save_json
from .progression import (
    LEVEL_BANDS, LEVEL_MILESTONES, LEVEL_CAP, LevelBand, LevelMilestone,
    Progression, TalentNode, TalentTree, get_level_band, get_level_milestone,
    xp_required,
)
from .pvp import PvPRating, PvPSeason
from .quests import Objective, Quest, QuestLog
from .seasons import SeasonDef, SeasonProgress, SeasonReward
from .stat_framework import (
    CORE_ATTRIBUTE_IDS, HARD_CAPS, PVP_MULTIPLIERS, STAT_WEIGHTS,
    Cap, CoreAttribute, ResourceBars, ResourceId, Resistances, StatBlock,
    SubAttributes, SubStatCategory, SubStatId, boss_damage, boss_hp,
    damage_taken, encounter_power_budget, hit_chance, mitigation,
    power_units, proc_value,
)
from .stats import Attributes, CombatStats, ResourcePool
from .weapon_system import (
    CLASS_WEAPON_PROFICIENCIES, WEAPON_CLASS_CATALOG, WeaponCategory,
    WeaponClassDef, can_equip_weapon, weapon_class_summary,
    weapon_classes_for_class, validate_weapon_catalog,
)
from .world import Biome, World, Zone
from .world_tiers import (
    WORLD_TIERS, TOWER_FLOORS, TowerFloorDef, TowerProgress, WorldTierDef,
    WorldTierProgress, get_tower_floor, get_world_tier,
    validate_world_tower_catalogs,
)

__all__ = [name for name in globals() if not name.startswith("_")]

from .endgame_content import (
    ActivityKind, BossEncounterDef, DUNGEON_AFFIX_CATALOG, DUNGEON_CATALOG,
    ENDGAME_ACTIVITY_CATALOG, RAID_CATALOG, DungeonAffixDef, DungeonDef,
    DungeonMode, DungeonRun, EndgameActivityDef, RaidDef, RaidWingDef,
    dungeon_bosses, get_dungeon, get_raid, mythic_plus_affixes, raid_bosses,
    validate_endgame_catalogs,
)

from .professions import (
    PROFESSION_BY_ID, PROFESSION_CATALOG, PRIMARY_PROFESSIONS,
    SECONDARY_PROFESSIONS, TEMPERING_RECIPES, MasterworkState,
    ProfessionBook, ProfessionDef, ProfessionId, ProfessionProgress,
    ProfessionType, TemperedAffix, TemperingCategory, TemperingRecipe,
    TemperingState, profession_summary,
)

from .crafting_service import CraftingService, GearUpgradeRecord

from .fortress_climb import (
    FORTRESS_FLOORS, FLOOR_BY_NUMBER, UNIQUE_WEAPON_CATALOG, DeathMode,
    FloorStatus, FortressFloor, FortressParty, FortressProgress,
    UniqueWeaponDef, WeaponSkillProgress, available_unique_weapons,
    validate_fortress_catalog,
)

from .honors import (
    ADVENTURER_RANKS, ARENA_RANKS, GUILD_RANKS, PROFESSION_RANKS,
    RANK_BY_ID, RANK_CATALOG, TITLE_BY_ID, TITLE_CATALOG, HonorProgress,
    RankDef, RankTrack, TitleDef, titles_for_category,
)

from .weapon_skills import (
    TECHNIQUE_BY_ID, TECHNIQUE_CATALOG, WeaponLoadout, WeaponTechnique,
    techniques_for_weapon,
)
from .fortress_party import (
    RAID_ENCOUNTERS, FortressGroup, InviteStatus, PartyInvite, PartyRole,
    RaidEncounter, validate_raid_group,
)
from .fortress_events import (
    FORTRESS_EVENTS, HAZARD_CATALOG, OBJECTIVE_CATALOG, FloorHazard,
    FloorObjective, FortressEvent, HazardKind, ObjectiveProgress, event_for_floor,
)
from .fortress_rewards import (
    FloorRewardTable, FortressReward, RewardLedger, rewards_for_floor,
)

from .fortress_persistence import (
    FORTRESS_SAVE_SCHEMA, export_fortress_state, import_fortress_state,
)
