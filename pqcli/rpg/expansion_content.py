"""Original fantasy expansion content for pqcli.

The catalog is deliberately data-driven and deterministic. It adds a large
bestiary and equipment pool without replacing the original Progress Quest
word lists or changing save-file formats. Names and visual direction are
original dark-fantasy/MMORPG homages, not copied game assets.
"""
from __future__ import annotations

from dataclasses import dataclass
from .compat import StrEnum
class ContentRarity(StrEnum):
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"
    MYTHIC = "mythic"


@dataclass(frozen=True, slots=True)
class MonsterDef:
    id: str
    name: str
    family: str
    level: int
    rank: str
    role: str
    biome: str
    description: str
    loot_theme: str
    is_boss: bool = False


@dataclass(frozen=True, slots=True)
class GearDef:
    id: str
    name: str
    category: str
    slot: str
    rarity: ContentRarity
    required_level: int
    attack: int = 0
    armor: int = 0
    magic_resist: int = 0
    weight: str = "medium"
    set_name: str = ""
    affixes: tuple[str, ...] = ()


_FAMILIES = [
    ("Ashen", "undead", "crypt", "grave dust"),
    ("Gloam", "shadow", "haunted_wood", "void shard"),
    ("Cinder", "demon", "volcanic", "ember core"),
    ("Frost", "elemental", "glacier", "frost crystal"),
    ("Mire", "beast", "swamp", "venom sac"),
    ("Iron", "construct", "ruins", "iron fragment"),
    ("Thorn", "plant", "forest", "living resin"),
    ("Dread", "aberration", "deep_cavern", " eldritch eye"),
    ("Storm", "dragonkin", "highlands", "storm scale"),
    ("Sunken", "aquatic", "coast", "tide pearl"),
    ("Blood", "vampire", "catacomb", "blood essence"),
    ("Runic", "arcane", "mage_tower", "rune dust"),
    ("Grim", "giant", "mountains", "giant bone"),
    ("Hollow", "spirit", "ruins", "soul mote"),
    ("Briar", "fae", "enchanted_grove", "faerie pollen"),
    ("Obsidian", "drake", "volcanic", "obsidian scale"),
    ("Rot", "fungal", "swamp", "spore cluster"),
    ("Silver", "celestial", "sky_realm", "star silver"),
    ("Rift", "void", "rift", "rift residue"),
    ("Dusk", "humanoid", "badlands", "war token"),
    ("Marrow", "skeleton", "crypt", "bone shard"),
    ("Blight", "insect", "badlands", "chitin plate"),
    ("Tempest", "elemental", "highlands", "charged mote"),
    ("Wyrm", "dragon", "mountains", "wyrm scale"),
    ("Deep", "aberration", "deep_cavern", "deep pearl"),
    ("Ember", "fire", "volcanic", "ember ash"),
    ("Moon", "lycan", "forest", "moon fang"),
    ("Grave", "undead", "catacomb", "grave coin"),
    ("Crystal", "golem", "glacier", "crystal heart"),
    ("Abyssal", "demon", "rift", "abyssal ichor"),
    ("Thundering", "beast", "highlands", "thunder horn"),
    ("Coral", "aquatic", "coast", "coral shard"),
    ("Pale", "spectral", "haunted_wood", "ectoplasm"),
    ("Verdant", "plant", "forest", "verdant seed"),
    ("Ancient", "titan", "ruins", "titan fragment"),
]
_CREATURES = [
    ("Wisp", "caster", "a drifting mote that hunts stray magic"),
    ("Stalker", "assassin", "a patient hunter that strikes from cover"),
    ("Maw", "brute", "a hulking predator with a crushing bite"),
    ("Sentinel", "tank", "an armored guardian bound to forgotten ground"),
    ("Hexer", "controller", "a curse-weaver that distorts the battlefield"),
    ("Ravager", "brute", "a relentless charger with brutal momentum"),
    ("Skirmisher", "assassin", "a quick raider that circles its prey"),
    ("Seer", "support", "a ritualist that empowers nearby allies"),
    ("Colossus", "tank", "a towering threat that shakes the earth"),
    ("Matriarch", "summoner", "a brood leader that calls lesser creatures"),
]
_BOSS_FORMS = ["Overlord", "Dreadlord", "World Eater", "Eternal Regent", "The Unbound"]

def _slug(value: str) -> str:
    return "_".join(value.lower().replace("'", "").split())


def _build_monsters() -> tuple[MonsterDef, ...]:
    result: list[MonsterDef] = []
    for family_index, (prefix, family, biome, loot) in enumerate(_FAMILIES):
        for creature_index, (creature, role, description) in enumerate(_CREATURES):
            index = family_index * len(_CREATURES) + creature_index
            level = 1 + (index * 7) % 120
            rank = ("normal", "veteran", "elite", "champion")[index % 4]
            result.append(MonsterDef(
                id=f"mob_{index + 1:03d}",
                name=f"{prefix} {creature}",
                family=family,
                level=level,
                rank=rank,
                role=role,
                biome=biome,
                description=f"{description.capitalize()}. {prefix} variants are known for unusual resilience.",
                loot_theme=loot.strip(),
            ))
    # Fifteen named boss variants make the 350-entry bestiary include bosses.
    for index in range(15):
        prefix, family, biome, loot = _FAMILIES[index * 2]
        form = _BOSS_FORMS[index % len(_BOSS_FORMS)]
        result[index] = MonsterDef(
            id=f"boss_{index + 1:03d}",
            name=f"{prefix} {form}",
            family=family,
            level=35 + index * 6,
            rank="boss",
            role=("brute", "caster", "tank", "summoner", "controller")[index % 5],
            biome=biome,
            description=f"A major {family} encounter with phase-based attacks and a guarded treasure hoard.",
            loot_theme=loot.strip(),
            is_boss=True,
        )
    return tuple(result)


_WEAPON_BASES = [
    ("sword", "Longsword", "main_hand"), ("greatsword", "Greatsword", "main_hand"),
    ("great_axe", "Great Axe", "main_hand"), ("war_axe", "War Axe", "main_hand"),
    ("spear", "Spear", "main_hand"), ("halberd", "Halberd", "main_hand"),
    ("dagger", "Dagger", "main_hand"), ("twinblade", "Twinblade", "main_hand"),
    ("mace", "War Mace", "main_hand"), ("flail", "Flail", "main_hand"),
    ("scythe", "Reaper Scythe", "main_hand"), ("bow", "Longbow", "ranged"),
    ("crossbow", "Repeater Crossbow", "ranged"), ("staff", "Sorcerer's Staff", "main_hand"),
    ("wand", "Runic Wand", "main_hand"), ("tome", "Spell Tome", "off_hand"),
    ("shield", "Tower Shield", "off_hand"), ("claw", "War Claws", "main_hand"),
    ("fist", "Rune Fist", "main_hand"), ("whip", "Chain Whip", "main_hand"),
    ("lance", "Cavalry Lance", "main_hand"), ("katana", "Curved Katana", "main_hand"),
    ("sabre", "Duelist Sabre", "main_hand"), ("scepter", "War Scepter", "main_hand"),
    ("relic", "Ancient Relic", "off_hand"),
]
_WEAPON_EPITHETS = ["of Embers", "of the Last Oath", "of Gloaming", "of Storms", "of the Deep"]

def _build_weapons() -> tuple[GearDef, ...]:
    result = []
    for i in range(250):
        key, base, slot = _WEAPON_BASES[i % len(_WEAPON_BASES)]
        tier = i // 25
        rarity = list(ContentRarity)[min(5, (tier + 1) // 2)]
        level = 1 + tier * 12 + (i % 10)
        prefix = ["Worn", "Tempered", "Runed", "Dreadforged", "Eclipsed",
                  "Starfallen", "Kingsworn", "Abyssal", "Eternal", "Ascendant"][tier]
        name = f"{prefix} {base} { _WEAPON_EPITHETS[i % len(_WEAPON_EPITHETS)] }"
        result.append(GearDef(
            id=f"weapon_{i + 1:03d}", name=name, category="weapon",
            slot=slot, rarity=rarity, required_level=level,
            attack=35 + level * 18 + (i % 7) * 11,
            magic_resist=level // 3 if slot == "off_hand" else 0,
            affixes=("keen", "of the vanguard") if i % 3 == 0 else
                    (("spellwoven", "of cinders") if i % 3 == 1 else ("unyielding",)),
        ))
    return tuple(result)


_ARMOR_BASES = [
    ("head", "Helm"), ("chest", "Cuirass"), ("hands", "Gauntlets"),
    ("legs", "Greaves"), ("feet", "Sabatons"),
]
_ARMOR_STYLES = [
    ("Ironroot", "heavy"), ("Duskwoven", "light"), ("Stormguard", "medium"),
    ("Graveward", "heavy"), ("Moonveil", "light"), ("Ashen Oath", "medium"),
    ("Blackglass", "heavy"), ("Thornwatch", "medium"), ("Starfall", "light"),
    ("Wyrmhide", "medium"),
]

def _build_armor() -> tuple[GearDef, ...]:
    result = []
    for i in range(400):
        slot, piece = _ARMOR_BASES[i % len(_ARMOR_BASES)]
        style, weight = _ARMOR_STYLES[(i // 5) % len(_ARMOR_STYLES)]
        tier = i // 40
        rarity = list(ContentRarity)[min(5, (tier + 1) // 2)]
        level = 1 + tier * 12 + (i % 8)
        result.append(GearDef(
            id=f"armor_{i + 1:03d}", name=f"{style} {piece}",
            category="armor", slot=slot, rarity=rarity,
            required_level=level, armor=24 + level * (3 if weight == "heavy" else 2),
            magic_resist=8 + level * (2 if weight == "light" else 1),
            weight=weight, set_name=style,
            affixes=("fortified", "of the sentinel") if weight == "heavy" else
                    (("warding", "of the sage") if weight == "light" else ("balanced",)),
        ))
    return tuple(result)


MONSTERS = _build_monsters()
WEAPONS = _build_weapons()
ARMOR = _build_armor()
ALL_GEAR = WEAPONS + ARMOR

def get_monster(monster_id: str) -> MonsterDef:
    return next(monster for monster in MONSTERS if monster.id == monster_id)

def search_monsters(*, family: str | None = None, biome: str | None = None,
                    boss_only: bool = False) -> tuple[MonsterDef, ...]:
    return tuple(m for m in MONSTERS
                 if (family is None or m.family == family)
                 and (biome is None or m.biome == biome)
                 and (not boss_only or m.is_boss))

def search_gear(*, category: str | None = None,
                rarity: ContentRarity | None = None,
                slot: str | None = None) -> tuple[GearDef, ...]:
    return tuple(item for item in ALL_GEAR
                 if (category is None or item.category == category)
                 and (rarity is None or item.rarity == rarity)
                 and (slot is None or item.slot == slot))
