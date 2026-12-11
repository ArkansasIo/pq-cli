"""Character XP, level progression, talent trees and prestige.

Level progression is a domain service and does not alter legacy PQ save data.
"""
from __future__ import annotations

from dataclasses import dataclass, field

LEVEL_CAP = 720
ATTRIBUTE_POINTS_PER_LEVEL = 5
TALENT_POINTS_PER_LEVEL = 1



LEVEL_BAND_SIZE = 60
LEVEL_BAND_COUNT = LEVEL_CAP // LEVEL_BAND_SIZE


@dataclass(frozen=True)
class LevelBand:
    band: int
    name: str
    level_min: int
    level_max: int
    feature_unlock: str


_LEVEL_BAND_NAMES = (
    "The First Steps", "The Awakening", "The Ascendant Path", "The Veteran March",
    "The Heroic Age", "The Mythic Crucible", "The Sovereign Era", "The Eternal War",
    "The Celestial Reach", "The Godforged Path", "The Beyond", "The Final Horizon",
)
_LEVEL_BAND_UNLOCKS = (
    "Core class, equipment and campaign progression",
    "Advanced class skills and specialization milestones",
    "Expanded talent branches and advanced dungeons",
    "Veteran encounters, profession mastery and tier trials",
    "Heroic dungeons, raid wings and advanced gear upgrades",
    "Mythic encounters, advanced affixes and build keystones",
    "Sovereign trials, high-tier crafting and endgame activities",
    "Eternal encounters, pinnacle equipment and tower challenges",
    "Celestial trials and highest-grade specialization paths",
    "Godforged encounters and ultimate crafting mastery",
    "Beyond-capstone challenges and rare collection pursuits",
    "Level 720 capstone, final progression milestones and prestige eligibility",
)
LEVEL_BANDS: tuple[LevelBand, ...] = tuple(
    LevelBand(i, _LEVEL_BAND_NAMES[i - 1], (i - 1) * LEVEL_BAND_SIZE + 1,
              i * LEVEL_BAND_SIZE, _LEVEL_BAND_UNLOCKS[i - 1])
    for i in range(1, LEVEL_BAND_COUNT + 1)
)


@dataclass(frozen=True)
class LevelMilestone:
    level: int
    title: str
    unlock: str


LEVEL_MILESTONES: tuple[LevelMilestone, ...] = tuple(
    LevelMilestone(level, title, unlock)
    for level, title, unlock in (
        (10, "Initiate", "First character mastery milestone"),
        (25, "Adept", "Advanced skill and talent milestone"),
        (50, "Veteran", "Veteran challenge access"),
        (60, "Pathfinder", "Complete the first 60-level progression band"),
        (120, "Champion", "Second progression band milestone"),
        (180, "Hero", "Third progression band milestone"),
        (240, "Warlord", "Fourth progression band milestone"),
        (300, "Paragon", "Fifth progression band milestone"),
        (360, "Mythkeeper", "Sixth progression band milestone"),
        (420, "Sovereign", "Seventh progression band milestone"),
        (480, "Eternal", "Eighth progression band milestone"),
        (540, "Celestial", "Ninth progression band milestone"),
        (600, "Godforged", "Tenth progression band milestone"),
        (660, "Transcendent", "Eleventh progression band milestone"),
        (720, "Aelorian Ascendant", "Level capstone and prestige eligibility"),
    )
)


def get_level_band(level: int) -> LevelBand:
    if not 1 <= level <= LEVEL_CAP:
        raise ValueError(f"level must be between 1 and {LEVEL_CAP}")
    return LEVEL_BANDS[(level - 1) // LEVEL_BAND_SIZE]


def get_level_milestone(level: int) -> LevelMilestone | None:
    if not 1 <= level <= LEVEL_CAP:
        raise ValueError(f"level must be between 1 and {LEVEL_CAP}")
    return next((milestone for milestone in LEVEL_MILESTONES if milestone.level == level), None)

def xp_required(level: int) -> int:
    if level < 1:
        raise ValueError("level must be at least 1")
    return 0 if level == 1 else int(500 * (level - 1) ** 2.35)


@dataclass(frozen=True)
class TalentNode:
    id: str
    name: str
    max_rank: int = 1
    prerequisites: tuple[str, ...] = ()
    required_level: int = 1


@dataclass
class TalentTree:
    nodes: dict[str, TalentNode] = field(default_factory=dict)

    def add(self, node: TalentNode) -> None:
        self.nodes[node.id] = node

    def invest(self, node_id: str, progression: "Progression") -> int:
        node = self.nodes[node_id]
        current = progression.talents.get(node_id, 0)
        if progression.level < node.required_level:
            raise ValueError("required level not reached")
        if current >= node.max_rank:
            raise ValueError("talent is already at maximum rank")
        if any(progression.talents.get(req, 0) < 1 for req in node.prerequisites):
            raise ValueError("talent prerequisites are not met")
        progression.spend_talent_points()
        progression.talents[node_id] = current + 1
        return current + 1


@dataclass
class Progression:
    level: int = 1
    xp: int = 0
    unspent_attribute_points: int = 0
    unspent_talent_points: int = 0
    total_attribute_points: int = 0
    total_talent_points: int = 0
    talents: dict[str, int] = field(default_factory=dict)
    prestige: int = 0

    def __post_init__(self) -> None:
        if not 1 <= self.level <= LEVEL_CAP or self.xp < 0:
            raise ValueError("invalid progression state")

    @property
    def talent_points(self) -> int:
        return self.unspent_talent_points

    @talent_points.setter
    def talent_points(self, value: int) -> None:
        if value < 0:
            raise ValueError("talent points cannot be negative")
        self.unspent_talent_points = value

    @property
    def level_band(self) -> LevelBand:
        return get_level_band(self.level)

    @property
    def xp_into_level(self) -> int:
        return max(0, self.xp - xp_required(self.level))

    @property
    def xp_for_next_level(self) -> int:
        return xp_required(self.level + 1) - xp_required(self.level) if self.level < LEVEL_CAP else 0

    @property
    def level_progress(self) -> float:
        needed = self.xp_for_next_level
        return min(1.0, self.xp_into_level / needed) if needed else 1.0

    @property
    def xp_to_next(self) -> int:
        return max(0, xp_required(self.level + 1) - self.xp) if self.level < LEVEL_CAP else 0

    def grant_xp(self, amount: int) -> int:
        if amount < 0:
            raise ValueError("XP reward cannot be negative")
        if self.level == LEVEL_CAP:
            return 0
        self.xp += amount
        gained = 0
        while self.level < LEVEL_CAP and self.xp >= xp_required(self.level + 1):
            self.level += 1
            gained += 1
        self.unspent_attribute_points += gained * ATTRIBUTE_POINTS_PER_LEVEL
        self.unspent_talent_points += gained * TALENT_POINTS_PER_LEVEL
        self.total_attribute_points += gained * ATTRIBUTE_POINTS_PER_LEVEL
        self.total_talent_points += gained * TALENT_POINTS_PER_LEVEL
        return gained

    def spend_attribute_points(self, amount: int) -> None:
        if amount <= 0 or amount > self.unspent_attribute_points:
            raise ValueError("invalid attribute point spend")
        self.unspent_attribute_points -= amount

    def spend_talent_points(self, amount: int = 1) -> None:
        if amount <= 0 or amount > self.unspent_talent_points:
            raise ValueError("invalid talent point spend")
        self.unspent_talent_points -= amount

    def spend(self, tree: TalentTree, node_id: str) -> bool:
        try:
            tree.invest(node_id, self)
        except (KeyError, ValueError):
            return False
        return True
