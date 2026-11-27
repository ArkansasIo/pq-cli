"""RPG/MMORPG domain framework for pqcli.

The modules in this package are deliberately independent of the legacy
Progress Quest simulation so they can be adopted incrementally.
"""

from .achievements import Achievement, AchievementBook
from .factions import Faction, ReputationBook
from .mail import MailAttachment, MailMessage, MailService
from .pvp import PvPRating, PvPSeason
from .abilities import AbilityDef, AbilityKind, AbilityLoadout, AbilityState
from .crafting import CraftingBook, Material, Recipe
from .economy import Market, MarketOrder, Wallet
from .instances import Instance, InstanceService
from .multiplayer import FriendList, Guild, MemberRole, Party
from .persistence import encode_character, load_json, save_json
from .progression import Progression, TalentNode, TalentTree, xp_required
from .quests import Objective, Quest, QuestLog
from .seasons import SeasonDef, SeasonProgress, SeasonReward
from .world import Biome, World, Zone
from .combat import CombatEngine, CombatResult
from .effects import EffectDef, EffectHost
from .enemies import BossData, Enemy, EnemyRank, EnemyTier, spawn_enemy
from .enums import ClassId, RaceId
from .equipment import EquipmentManager, ItemDef, ItemKind
from .stat_framework import (
    CoreAttribute, ResourceBars, ResourceId, Resistances, StatBlock,
    SubAttributes, SubStatCategory, SubStatId, damage_taken, hit_chance,
    mitigation, power_units,
)
from .stats import Attributes, CombatStats, ResourcePool
from .expansion_content import (
    ALL_GEAR,
    ARMOR,
    MONSTERS,
    WEAPONS,
    ContentRarity,
    GearDef,
    MonsterDef,
    get_monster,
    search_gear,
    search_monsters,
)

__all__ = [
    "Achievement",
    "AchievementBook",
    "Faction",
    "ReputationBook",
    "MailAttachment",
    "MailMessage",
    "MailService",
    "PvPRating",
    "PvPSeason",
    "AbilityDef",
    "AbilityKind",
    "AbilityLoadout",
    "AbilityState",
    "CraftingBook",
    "Material",
    "Recipe",
    "Market",
    "MarketOrder",
    "Wallet",
    "Instance",
    "InstanceService",
    "FriendList",
    "Guild",
    "MemberRole",
    "Party",
    "encode_character",
    "load_json",
    "save_json",
    "Progression",
    "TalentNode",
    "TalentTree",
    "xp_required",
    "Objective",
    "Quest",
    "QuestLog",
    "SeasonDef",
    "SeasonProgress",
    "SeasonReward",
    "Biome",
    "World",
    "Zone",
    "ALL_GEAR",
    "ARMOR",
    "MONSTERS",
    "WEAPONS",
    "ContentRarity",
    "GearDef",
    "MonsterDef",
    "get_monster",
    "search_gear",
    "search_monsters",
    "Attributes", "BossData", "Character", "ClassId", "CombatEngine",
    "CombatResult", "CombatStats", "CoreAttribute", "EffectDef",
    "EffectHost", "Enemy", "EnemyRank", "EnemyTier", "EquipmentManager",
    "Inventory", "Item", "ItemDef", "ItemKind", "RaceId", "Resistances",
    "ResourceBars", "ResourceId", "ResourcePool", "StatBlock",
    "SubAttributes", "SubStatCategory", "SubStatId", "damage_taken",
    "hit_chance", "mitigation", "power_units", "spawn_enemy",
]from .achievements import Achievement, AchievementBook
from .abilities import AbilityDef, AbilityKind, AbilityLoadout, AbilityState
from .character import Character
from .combat import CombatEngine, CombatResult
from .crafting import CraftingBook, Material, Recipe
from .economy import Market, MarketOrder, Wallet
from .effects import EffectDef, EffectHost
from .enemies import BossData, Enemy, EnemyRank, EnemyTier, spawn_enemy
from .enums import ClassId, RaceId
from .equipment import EquipmentManager, ItemDef, ItemKind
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
from .progression import Progression, TalentNode, TalentTree, xp_required
from .pvp import PvPRating, PvPSeason
from .quests import Objective, Quest, QuestLog
from .seasons import SeasonDef, SeasonProgress, SeasonReward
from .stat_framework import (
    CoreAttribute, ResourceBars, ResourceId, Resistances, StatBlock,
    SubAttributes, SubStatCategory, SubStatId, damage_taken, hit_chance,
    mitigation, power_units,
)
from .stats import Attributes, CombatStats, ResourcePool
from .world import Biome, World, Zone


__all__ = [
    "Achievement",
    "AchievementBook",
    "Faction",
    "ReputationBook",
    "MailAttachment",
    "MailMessage",
    "MailService",
    "PvPRating",
    "PvPSeason",
    "AbilityDef",
    "AbilityKind",
    "AbilityLoadout",
    "AbilityState",
    "CraftingBook",
    "Material",
    "Recipe",
    "Market",
    "MarketOrder",
    "Wallet",
    "Instance",
    "InstanceService",
    "FriendList",
    "Guild",
    "MemberRole",
    "Party",
    "encode_character",
    "load_json",
    "save_json",
    "Progression",
    "TalentNode",
    "TalentTree",
    "xp_required",
    "Objective",
    "Quest",
    "QuestLog",
    "SeasonDef",
    "SeasonProgress",
    "SeasonReward",
    "Biome",
    "World",
    "Zone",
    "ALL_GEAR",
    "ARMOR",
    "MONSTERS",
    "WEAPONS",
    "ContentRarity",
    "GearDef",
    "MonsterDef",
    "get_monster",
    "search_gear",
    "search_monsters",
    "Attributes", "BossData", "Character", "ClassId", "CombatEngine",
    "CombatResult", "CombatStats", "CoreAttribute", "EffectDef",
    "EffectHost", "Enemy", "EnemyRank", "EnemyTier", "EquipmentManager",
    "Inventory", "Item", "ItemDef", "ItemKind", "RaceId", "Resistances",
    "ResourceBars", "ResourceId", "ResourcePool", "StatBlock",
    "SubAttributes", "SubStatCategory", "SubStatId", "damage_taken",
    "hit_chance", "mitigation", "power_units", "spawn_enemy",
]
