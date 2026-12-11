"""Original endgame PvE content inspired by MMO and ARPG activity patterns.

All names, encounters and descriptions in this catalogue are original Auto Battle
content. The module provides data and progression rules; combat execution,
matchmaking and persistence are handled by their respective services.
"""
from __future__ import annotations

from dataclasses import dataclass
from .compat import StrEnum


class ActivityKind(StrEnum):
    DUNGEON = "dungeon"
    RAID = "raid"
    TRIAL = "trial"
    OPEN_WORLD = "open_world"
    SIEGE = "siege"
    RIFT = "rift"
    BOSS_HUNT = "boss_hunt"
    GAUNTLET = "gauntlet"


class DungeonMode(StrEnum):
    STORY = "story"
    NORMAL = "normal"
    HEROIC = "heroic"
    MYTHIC = "mythic"
    MYTHIC_PLUS = "mythic_plus"
    NIGHTMARE = "nightmare"


@dataclass(frozen=True)
class BossEncounterDef:
    id: str
    name: str
    role: str
    mechanics: tuple[str, ...]
    reward_tags: tuple[str, ...] = ("equipment", "materials")


@dataclass(frozen=True)
class DungeonDef:
    id: str
    name: str
    theme: str
    level_min: int
    level_max: int
    party_size: int
    bosses: tuple[BossEncounterDef, ...]
    modes: tuple[DungeonMode, ...] = (
        DungeonMode.STORY, DungeonMode.NORMAL, DungeonMode.HEROIC,
        DungeonMode.MYTHIC, DungeonMode.MYTHIC_PLUS,
    )
    key_level_cap: int = 30
    unlock_tier: int = 1


@dataclass(frozen=True)
class RaidWingDef:
    id: str
    name: str
    bosses: tuple[BossEncounterDef, ...]


@dataclass(frozen=True)
class RaidDef:
    id: str
    name: str
    theme: str
    level_min: int
    level_max: int
    group_min: int
    group_max: int
    wings: tuple[RaidWingDef, ...]
    difficulty_modes: tuple[str, ...] = ("story", "normal", "heroic", "mythic")
    unlock_tier: int = 2


@dataclass(frozen=True)
class DungeonAffixDef:
    id: str
    name: str
    description: str
    counterplay: str
    rotation_group: str = "weekly"


@dataclass(frozen=True)
class EndgameActivityDef:
    id: str
    name: str
    kind: ActivityKind
    description: str
    group_min: int
    group_max: int
    reward_tags: tuple[str, ...]
    cadence: str = "repeatable"


@dataclass(frozen=True)
class DungeonRun:
    dungeon_id: str
    mode: DungeonMode
    key_level: int = 0
    affix_ids: tuple[str, ...] = ()
    elapsed_seconds: int = 0
    deaths: int = 0
    bosses_defeated: tuple[str, ...] = ()
    completed: bool = False

    @property
    def timed(self) -> bool:
        return self.completed and self.elapsed_seconds > 0 and self.deaths >= 0


def _boss(prefix: str, name: str, role: str, *mechanics: str) -> BossEncounterDef:
    return BossEncounterDef(f"{prefix}-{name.lower().replace(' ', '-')}", name, role, tuple(mechanics))


DUNGEON_CATALOG: tuple[DungeonDef, ...] = (
    DungeonDef("drowned-archive", "The Drowned Archive", "Flooded library and tidal vaults", 20, 80, 5, (
        _boss("archive", "Siltbound Curator", "controller", "interrupt channel", "move from ink pools"),
        _boss("archive", "The Bell Diver", "bruiser", "dodge shockwave", "separate marked players"),
        _boss("archive", "Abyssal Index", "construct", "activate dry runes", "rotate safe platforms"))),
    DungeonDef("embervault-foundry", "Embervault Foundry", "Molten industrial forge", 60, 140, 5, (
        _boss("foundry", "Cinder Marshal", "tank", "frontal cleave", "add control"),
        _boss("foundry", "The Crucible Pair", "council", "split targets", "synchronize defeats"),
        _boss("foundry", "Heart of the Furnace", "elemental", "vent heat", "safe-lane rotation"))),
    DungeonDef("thornwake-hollow", "Thornwake Hollow", "Overgrown druidic catacombs", 100, 180, 5, (
        _boss("thornwake", "Briar Matron", "summoner", "control seedlings", "break root links"),
        _boss("thornwake", "Moss-Eaten Sentinel", "guardian", "face away", "interrupt regeneration"),
        _boss("thornwake", "The Verdant Maw", "beast", "clear spore clouds", "spread poison marks"))),
    DungeonDef("glass-moon-observatory", "Glass Moon Observatory", "Arcane observatory above the clouds", 150, 240, 5, (
        _boss("observatory", "Star Cartographer", "caster", "rotate constellations", "interrupt starfall"),
        _boss("observatory", "Prism Wardens", "council", "match color shields", "line of sight"),
        _boss("observatory", "Lunarch Engine", "construct", "align mirrors", "cross beam paths"))),
    DungeonDef("blacktide-bastion", "Blacktide Bastion", "Coastal fortress under siege", 200, 300, 5, (
        _boss("bastion", "Harpoon Captain", "ranged", "break tether", "avoid deck sweep"),
        _boss("bastion", "Siegebreaker Gorr", "bruiser", "use cover", "destroy siege engines"),
        _boss("bastion", "Admiral of the Deep", "commander", "assign soak groups", "navigate tidal surge"))),
    DungeonDef("hollow-crown-necropolis", "Hollow Crown Necropolis", "Royal crypt and soul engines", 260, 360, 5, (
        _boss("necropolis", "Graveglass Twins", "council", "balance health", "swap soul marks"),
        _boss("necropolis", "Pale Confessor", "healer", "interrupt ritual", "cleanse curse"),
        _boss("necropolis", "Crownless Regent", "undead", "manage fear", "destroy soul anchors"))),
    DungeonDef("skybreak-monastery", "Skybreak Monastery", "Floating martial temple", 320, 420, 5, (
        _boss("monastery", "Windstep Adept", "duelist", "track dash", "counter stance"),
        _boss("monastery", "The Sevenfold Disciple", "council", "interrupt in order", "shared health"),
        _boss("monastery", "Storm-Palm Master", "martial", "knockback recovery", "safe platform jumps"))),
    DungeonDef("ashen-gate-prison", "Ashen Gate Prison", "Planar prison and breach chambers", 380, 480, 5, (
        _boss("prison", "Chain Arbiter", "controller", "break chains", "rotate prisoners"),
        _boss("prison", "Rift Hound Alpha", "beast", "bait charge", "close rifts"),
        _boss("prison", "Warden of the Last Door", "warden", "assign portals", "interrupt execution"))),
    DungeonDef("eclipse-spire", "Eclipse Spire", "Lightless tower between realms", 460, 560, 5, (
        _boss("spire", "Umbral Cantor", "caster", "interrupt hymn", "move through light"),
        _boss("spire", "Eclipse Sentinels", "council", "separate opposite auras", "break guard"),
        _boss("spire", "The Black Sun", "void", "rotate eclipse zones", "collapse shadow clones"))),
    DungeonDef("worldroot-sanctum", "Worldroot Sanctum", "Ancient root network beneath creation", 540, 640, 5, (
        _boss("sanctum", "Rootbound Oracle", "seer", "share visions", "interrupt prophecy"),
        _boss("sanctum", "The Four Seasons", "council", "adapt to seasonal hazards", "swap elements"),
        _boss("sanctum", "Heartroot Colossus", "colossus", "break growth nodes", "survive arena shift"))),
    DungeonDef("aetherion-descent", "Aetherion Descent", "Descending celestial warship", 600, 700, 5, (
        _boss("aetherion", "Aether Lance", "construct", "reflect lance", "disable pylons"),
        _boss("aetherion", "Adjudicator Seraphel", "champion", "dodge judgment lines", "cleanse brand"),
        _boss("aetherion", "The Fallen Meridian", "celestial", "split into teams", "stabilize gravity"))),
    DungeonDef("abyssal-engine", "Abyssal Engine", "Endgame reality-forge beneath the world", 660, 720, 5, (
        _boss("abyss", "Nullsmith Kharos", "forgemaster", "interrupt hammerfall", "cool the anvils"),
        _boss("abyss", "The Unmaking Choir", "council", "silence linked singers", "share void damage"),
        _boss("abyss", "Axiom, Last Architect", "final boss", "solve rune sequence", "adapt to arena rewrite")), unlock_tier=9),
)


# Additional original dungeons expand the catalogue to exactly ninety.
# Each region contributes six distinct five-player instances. The generated
# records are fully materialized at import time and expose ordinary immutable
# DungeonDef/BossEncounterDef objects to the rest of the game.
_EXPANSION_REGIONS = (
    ("frostmere", "Frostmere Reach", "glacial", ("Rimewatch Keep", "Blueglass Vault", "Wintervein Hollow", "Frostbound Crypt", "Snowblind Bastion", "Aurora Sanctum")),
    ("sunscar", "Sunscar Expanse", "desert", ("Suncleft Temple", "Mirage Cistern", "Dunegrave Tomb", "Scorpion Crown", "Glasswind Prison", "Oasis of Ash")),
    ("redwaste", "The Redwaste", "badlands", ("Rustfang Quarry", "Bloodstone Hold", "Cindertrail Caverns", "Dustlord Sepulcher", "Ironroot Warren", "Red Banner Fortress")),
    ("moonfen", "Moonfen Marches", "haunted wetlands", ("Wispwater Chapel", "Drowned Bellworks", "Mirewatch Refuge", "Moonlit Barrows", "Bogmother's Den", "Sable Reed Monastery")),
    ("stormcoast", "Stormcoast", "tempest coast", ("Galehook Lighthouse", "Saltspire Garrison", "Thunderhead Vault", "Shipbreaker Warrens", "Tempest Reliquary", "Tidecaller Arena")),
    ("deepdelve", "The Deepdelve", "underground realm", ("Obsidian Mine", "Echoing Geode", "Underking's Court", "Crystal Maw", "Buried Foundry", "The Blind Labyrinth")),
    ("verdant", "Verdant Expanse", "ancient jungle", ("Vinecrown Ziggurat", "Emerald Canopy", "Basilisk Garden", "Serpent King's Nest", "Sunroot Temple", "The Roothollow")),
    ("highrealm", "The Highrealm", "skyborne ruins", ("Cloudpiercer Tower", "Skyglass Basilica", "Zephyr Bastion", "Fallen Star Dock", "Windcarved Archive", "The Aerie Below")),
    ("duskfall", "Duskfall Province", "gloaming frontier", ("Duskwatch Manor", "Gloamspire Prison", "Ravenfall Abbey", "Twilight Arsenal", "Black Lantern Vault", "The Last Procession")),
    ("soulreach", "Soulreach", "spirit realm", ("Ancestor's Gate", "Whispering Ossuary", "Pale River Shrine", "Soulbinder's Court", "Lanternless Catacomb", "The Mourning Hall")),
    ("dragonspine", "Dragonspine March", "draconic highlands", ("Wyrmrest Crag", "Scaleheart Cavern", "Ashwing Aerie", "Drakefall Citadel", "The Molten Roost", "Elderfang Crucible")),
    ("starfall", "Starfall Frontier", "astral wilderness", ("Cometfall Observatory", "Astral Bastion", "Meteoric Vault", "The Shardway", "Starlit Reliquary", "Nova Engine")),
    ("voidreach", "Voidreach", "outer void", ("Nullgate Citadel", "Unmaking Vault", "Blackstar Monastery", "The Fractured Choir", "Abyssglass Labyrinth", "Endless Meridian")),
)

_BOSS_ROLES = ("guardian", "controller", "champion")
_BOSS_MECHANICS = (
    (("interrupt the marked cast", "break the ward pylons"), ("spread the shadow brands", "move out of the collapsing ring"), ("bait the charge into pillars", "focus the exposed core")),
    (("rotate the pressure valves", "avoid the sweeping hazard"), ("separate linked targets", "interrupt the shared channel"), ("stand in the matching rune", "destroy summoned anchors")),
    (("clear the corruption pools", "protect the cleansing channel"), ("swap the marked tank target", "stop the add ritual"), ("cross the arena during safe windows", "break the final shield")),
    (("dodge the line attack", "disable the side turrets"), ("share the pulse with assigned allies", "avoid the outer ring"), ("interrupt the enrage cast", "activate the safe platform")),
    (("bait the cone away from the party", "destroy the healing totem"), ("solve the three-symbol sequence", "interrupt the echo"), ("rotate the elemental wards", "survive the arena shift")),
    (("break the tether before it tightens", "move behind cover"), ("control the summoned pack", "interrupt the empowered enemy"), ("split into assigned groups", "disable the central focus")),
)


def _build_expansion_dungeons() -> tuple[DungeonDef, ...]:
    """Build 78 additional authored site variants with unique boss dossiers."""
    result: list[DungeonDef] = []
    for region_index, (region_id, region_name, theme, sites) in enumerate(_EXPANSION_REGIONS):
        for site_index, site_name in enumerate(sites):
            ordinal = region_index * len(sites) + site_index
            dungeon_id = f"{region_id}-{site_index + 1:02d}"
            level_min = min(1 + ordinal * 9, 694)
            level_max = min(720, level_min + 79)
            boss_names = (
                f"{site_name} Gate Sentinel",
                f"Keeper of {site_name}",
                f"{site_name} Heartwarden",
            )
            bosses = tuple(
                _boss(
                    dungeon_id, boss_name, _BOSS_ROLES[boss_index],
                    *_BOSS_MECHANICS[ordinal % len(_BOSS_MECHANICS)][boss_index],
                )
                for boss_index, boss_name in enumerate(boss_names)
            )
            result.append(DungeonDef(
                dungeon_id,
                site_name,
                f"{theme.title()} instance in {region_name}; {site_name.lower()} encounter complex",
                level_min,
                level_max,
                5,
                bosses,
                unlock_tier=min(9, 1 + ordinal // 9),
            ))
    return tuple(result)


DUNGEON_CATALOG = DUNGEON_CATALOG + _build_expansion_dungeons()


RAID_CATALOG: tuple[RaidDef, ...] = (
    RaidDef("citadel-of-the-first-flame", "Citadel of the First Flame", "War fortress built around a living star", 180, 300, 10, 20, (
        RaidWingDef("outer-ward", "Outer Ward", (
            _boss("citadel", "Gatebreaker Vuld", "siege boss", "destroy battering cores", "rotate defensive teams"),
            _boss("citadel", "Ashwing Matriarch", "dragon", "air phase", "spread flame brands"),
            _boss("citadel", "The Iron Tribunal", "council", "assign interrupts", "balance tribunal marks"))),
        RaidWingDef("flame-vault", "Flame Vault", (
            _boss("citadel", "Kilnheart Golem", "construct", "heat management", "move molten debris"),
            _boss("citadel", "Sister Cauter and Sister Pyre", "twin bosses", "synchronize kills", "swap elemental shields"),
            _boss("citadel", "High Pyromancer Othrys", "caster", "interrupt meteor rite", "soak runes"))))),
    RaidDef("tempest-crown", "Tempest Crown", "Storm palace suspended above a shattered sea", 300, 420, 10, 20, (
        RaidWingDef("cloud-sea", "Cloud Sea", (
            _boss("tempest", "Gale-Torn Leviathan", "leviathan", "ship positioning", "avoid undertow"),
            _boss("tempest", "The Thunderbound", "council", "ground lightning", "pair storm charges"),
            _boss("tempest", "Maelstrom Herald", "elemental", "rotate wind walls", "interrupt vortex"))),
        RaidWingDef("crown", "The Crown", (
            _boss("tempest", "Stormglass Avatar", "avatar", "shatter mirrors", "alternate safe zones"),
            _boss("tempest", "Queen Vaelora", "monarch", "share chain lightning", "phase adds"),
            _boss("tempest", "Crown of Endless Rain", "final boss", "control arena floods", "coordinate storm conduits"))))),
    RaidDef("shattered-worldroot", "The Shattered Worldroot", "Primordial grove fractured across timelines", 420, 560, 10, 20, (
        RaidWingDef("rootways", "Rootways", (
            _boss("worldroot", "Bark-Eater", "beast", "bait charge", "burn corrupted roots"),
            _boss("worldroot", "The Blooming Calamity", "plant", "manage spore stacks", "rotate growth lanes"),
            _boss("worldroot", "Chronoseed Keeper", "time mage", "resolve timeline echoes", "interrupt rewind"))),
        RaidWingDef("heart", "Heart Chamber", (
            _boss("worldroot", "Fourfold Seasonlords", "council", "elemental assignments", "shared vulnerability"),
            _boss("worldroot", "The Rootless King", "king", "break tether network", "manage arena collapse"),
            _boss("worldroot", "Worldroot Unbound", "final boss", "split timeline teams", "restore root anchors"))))),
    RaidDef("eclipse-of-axioms", "Eclipse of Axioms", "Final conflict at the edge of reality", 560, 720, 10, 20, (
        RaidWingDef("outer-reality", "Outer Reality", (
            _boss("axiom", "The Silent Equation", "construct", "solve pattern sequence", "interrupt reset"),
            _boss("axiom", "Nullstar Devourer", "void beast", "bait devour", "stabilize gravity wells"),
            _boss("axiom", "The Unwritten", "shapeshifter", "identify safe copies", "share marked damage"))),
        RaidWingDef("axiom-core", "Axiom Core", (
            _boss("axiom", "Architects in Discord", "council", "separate linked targets", "rotate reality fields"),
            _boss("axiom", "The Last Constant", "guardian", "break immutable shields", "coordinate relics"),
            _boss("axiom", "Axiom Ascendant", "final boss", "multi-arena phases", "team-specific objectives")))), unlock_tier=7),
)


DUNGEON_AFFIX_CATALOG: tuple[DungeonAffixDef, ...] = (
    DungeonAffixDef("volatile", "Volatile", "Defeated elites leave delayed energy bursts.", "Move out after each elite defeat."),
    DungeonAffixDef("rejuvenating", "Rejuvenating", "Enemy groups recover if left alive too long.", "Focus one target and interrupt recovery."),
    DungeonAffixDef("fractured-ground", "Fractured Ground", "Safe terrain shifts during major enemy casts.", "Watch floor markers and reposition early."),
    DungeonAffixDef("blood-price", "Blood Price", "Healing generates brief damage debts on the target.", "Stagger large heals and use mitigation."),
    DungeonAffixDef("empowered-guards", "Empowered Guards", "Guardians empower nearby lesser enemies.", "Separate priority targets from the pack."),
    DungeonAffixDef("echoing-bosses", "Echoing Bosses", "Boss abilities repeat as delayed echoes.", "Resolve the original mechanic, then its echo."),
    DungeonAffixDef("ashen-winds", "Ashen Winds", "Periodic arena-wide gusts alter movement.", "Use terrain cover and avoid edges."),
    DungeonAffixDef("rune-surge", "Rune Surge", "Runes periodically empower one enemy school.", "Swap target priority and interrupt the empowered caster."),
)


ENDGAME_ACTIVITY_CATALOG: tuple[EndgameActivityDef, ...] = (
    EndgameActivityDef("archboss-incursion", "Archboss Incursion", ActivityKind.OPEN_WORLD, "A realm-wide world boss with announced windows, contribution scoring and contested reward phases.", 1, 100, ("boss-cache", "rare-material", "guild-credit"), "scheduled"),
    EndgameActivityDef("boonstone-conflict", "Boonstone Conflict", ActivityKind.SIEGE, "Guild alliances contest a regional power stone through capture, defense and supply objectives.", 10, 100, ("territory-token", "guild-credit", "crafting-cache"), "scheduled"),
    EndgameActivityDef("riftstone-assault", "Riftstone Assault", ActivityKind.RIFT, "A coordinated breach event where teams stabilize pylons while defending against escalating waves.", 5, 30, ("rift-shard", "upgrade-material"), "repeatable"),
    EndgameActivityDef("guild-castle-siege", "Guild Castle Siege", ActivityKind.SIEGE, "Large-scale siege with gates, siege engines, capture points, supply routes and defender respawn rules.", 20, 100, ("siege-currency", "guild-hall-reward"), "weekly"),
    EndgameActivityDef("nightmare-seal-delves", "Nightmare Seal Delves", ActivityKind.DUNGEON, "Consumable seals open escalating dungeon variants with selected affixes and tiered rewards.", 1, 5, ("nightmare-cache", "glyph-xp", "crafting-material")),
    EndgameActivityDef("whisper-contracts", "Whisper Contracts", ActivityKind.OPEN_WORLD, "A rotating regional objective board that awards progress for bounties, events and elite hunts.", 1, 5, ("whisper-token", "cache")),
    EndgameActivityDef("helltide-surge", "Hellfire Surge", ActivityKind.OPEN_WORLD, "A timed hostile-region invasion with roaming elites, public objectives and earned reward chests.", 1, 20, ("surge-shard", "legendary-cache"), "scheduled"),
    EndgameActivityDef("infernal-gauntlet", "Infernal Gauntlet", ActivityKind.GAUNTLET, "A wave-based survival challenge with escalating enemy compositions and a final champion.", 1, 4, ("gauntlet-score", "masterwork-material")),
    EndgameActivityDef("pinnacle-depths", "Pinnacle Depths", ActivityKind.TRIAL, "A solo or small-party push activity with increasingly difficult floors and checkpoint choices.", 1, 4, ("depth-mark", "upgrade-cache")),
    EndgameActivityDef("echoed-primordials", "Echoed Primordials", ActivityKind.BOSS_HUNT, "A rotating set of high-threat bosses with entry materials, weekly reward eligibility and personal records.", 1, 5, ("boss-trophy", "unique-cache"), "weekly"),
)


def get_dungeon(dungeon_id: str) -> DungeonDef | None:
    return next((d for d in DUNGEON_CATALOG if d.id == dungeon_id), None)


def get_raid(raid_id: str) -> RaidDef | None:
    return next((r for r in RAID_CATALOG if r.id == raid_id), None)


def dungeon_bosses(dungeon_id: str) -> tuple[BossEncounterDef, ...]:
    dungeon = get_dungeon(dungeon_id)
    return dungeon.bosses if dungeon else ()


def raid_bosses(raid_id: str) -> tuple[BossEncounterDef, ...]:
    raid = get_raid(raid_id)
    return tuple(boss for wing in raid.wings for boss in wing.bosses) if raid else ()


def mythic_plus_affixes(key_level: int, *, rotation_size: int = 4) -> tuple[DungeonAffixDef, ...]:
    """Return deterministic rotating affixes; key levels below 2 have none."""
    if key_level < 2 or rotation_size <= 0:
        return ()
    eligible = DUNGEON_AFFIX_CATALOG
    count = min(rotation_size, len(eligible), 1 + key_level // 5)
    start = (key_level - 2) % len(eligible)
    return tuple(eligible[(start + offset) % len(eligible)] for offset in range(count))


def validate_endgame_catalogs() -> list[str]:
    errors: list[str] = []
    for label, entries in (("dungeon", DUNGEON_CATALOG), ("raid", RAID_CATALOG)):
        ids = [entry.id for entry in entries]
        if len(ids) != len(set(ids)):
            errors.append(f"duplicate {label} id")
        for entry in entries:
            if entry.level_min < 1 or entry.level_max > 720 or entry.level_min > entry.level_max:
                errors.append(f"invalid level range: {entry.id}")
    for dungeon in DUNGEON_CATALOG:
        if dungeon.party_size != 5 or len(dungeon.bosses) != 3:
            errors.append(f"invalid dungeon structure: {dungeon.id}")
        if len({boss.id for boss in dungeon.bosses}) != len(dungeon.bosses):
            errors.append(f"duplicate boss id in dungeon: {dungeon.id}")
    for raid in RAID_CATALOG:
        if not raid.wings or not raid.group_min <= raid.group_max <= 100:
            errors.append(f"invalid raid structure: {raid.id}")
        for wing in raid.wings:
            if not wing.bosses:
                errors.append(f"empty raid wing: {raid.id}/{wing.id}")
    return errors
