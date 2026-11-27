"""Character XP, level progression, talent trees and prestige.

Level progression is a domain service and does not alter legacy PQ save data.
"""
from __future__ import annotations

from dataclasses import dataclass, field

LEVEL_CAP = 720
ATTRIBUTE_POINTS_PER_LEVEL = 5
TALENT_POINTS_PER_LEVEL = 1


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
