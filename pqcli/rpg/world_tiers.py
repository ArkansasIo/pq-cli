"""Nine world difficulty tiers and a 100-floor tower progression.

This module is additive: it does not change legacy character saves. Tier and
floor state can be persisted by the caller alongside a character profile.
"""
from __future__ import annotations

from dataclasses import dataclass, field

WORLD_TIER_CAP = 9
TOWER_FLOOR_CAP = 100
CHARACTER_LEVEL_CAP = 720


@dataclass(frozen=True)
class WorldTierDef:
    tier: int
    name: str
    recommended_level_min: int
    recommended_level_max: int
    enemy_health_multiplier: float
    enemy_damage_multiplier: float
    xp_multiplier: float
    loot_multiplier: float
    unlock_level: int
    unlock_tier: int
    description: str


WORLD_TIERS: tuple[WorldTierDef, ...] = tuple(
    WorldTierDef(
        tier=i,
        name=(
            "Adventurer", "Veteran", "Champion", "Nightmare", "Torment",
            "Mythic", "Ascendant", "Eternal", "Abyssal"
        )[i - 1],
        recommended_level_min=(i - 1) * 80 + 1,
        recommended_level_max=i * 80,
        enemy_health_multiplier=(1.0, 1.35, 1.8, 2.5, 3.5, 5.0, 7.0, 10.0, 14.0)[i - 1],
        enemy_damage_multiplier=(1.0, 1.15, 1.35, 1.6, 1.9, 2.25, 2.65, 3.1, 3.6)[i - 1],
        xp_multiplier=(1.0, 1.1, 1.25, 1.45, 1.7, 2.0, 2.35, 2.75, 3.2)[i - 1],
        loot_multiplier=(1.0, 1.1, 1.25, 1.45, 1.7, 2.0, 2.4, 2.9, 3.5)[i - 1],
        unlock_level=1 if i == 1 else (i - 1) * 80,
        unlock_tier=i - 1,
        description=(
            "A baseline journey through the realm." if i == 1 else
            f"A higher-difficulty realm tier with stronger enemies and improved reward scaling."
        ),
    )
    for i in range(1, WORLD_TIER_CAP + 1)
)


def get_world_tier(tier: int) -> WorldTierDef:
    if not 1 <= tier <= WORLD_TIER_CAP:
        raise ValueError(f"world tier must be between 1 and {WORLD_TIER_CAP}")
    return WORLD_TIERS[tier - 1]


@dataclass
class WorldTierProgress:
    current_tier: int = 1
    unlocked_tiers: set[int] = field(default_factory=lambda: {1})

    def __post_init__(self) -> None:
        if self.current_tier not in self.unlocked_tiers:
            raise ValueError("current world tier must be unlocked")
        if any(t < 1 or t > WORLD_TIER_CAP for t in self.unlocked_tiers):
            raise ValueError("unlocked world tier is out of range")

    def unlock_next(self, character_level: int, boss_trial_complete: bool) -> int:
        next_tier = self.current_tier + 1
        if next_tier > WORLD_TIER_CAP:
            raise ValueError("maximum world tier already reached")
        definition = get_world_tier(next_tier)
        if character_level < definition.unlock_level:
            raise ValueError("character level requirement not met")
        if not boss_trial_complete:
            raise ValueError("world tier boss trial must be completed")
        self.unlocked_tiers.add(next_tier)
        return next_tier

    def select(self, tier: int) -> None:
        if tier not in self.unlocked_tiers:
            raise ValueError("world tier is locked")
        self.current_tier = tier


@dataclass(frozen=True)
class TowerFloorDef:
    floor: int
    chapter: int
    name: str
    recommended_level: int
    enemy_power: float
    boss_floor: bool
    clear_reward: str
    unlock_floor: int


TOWER_FLOORS: tuple[TowerFloorDef, ...] = tuple(
    TowerFloorDef(
        floor=n,
        chapter=(n - 1) // 10 + 1,
        name=(
            f"Floor {n:02d} — Gate of Trials" if n % 10 == 1 else
            "Floor {:02d} — {}".format(n, "Guardian's Reach" if n % 10 == 5 else "Shattered Halls")
        ),
        recommended_level=min(CHARACTER_LEVEL_CAP, max(1, (n - 1) * 7 + 1)),
        enemy_power=round(1.0 + (n - 1) * 0.12, 2),
        boss_floor=n % 10 == 0,
        clear_reward=(
            "Tower chapter cache and guardian trophy" if n % 10 == 0 else
            "Tower marks and progression cache"
        ),
        unlock_floor=n - 1,
    )
    for n in range(1, TOWER_FLOOR_CAP + 1)
)


def get_tower_floor(floor: int) -> TowerFloorDef:
    if not 1 <= floor <= TOWER_FLOOR_CAP:
        raise ValueError(f"tower floor must be between 1 and {TOWER_FLOOR_CAP}")
    return TOWER_FLOORS[floor - 1]


@dataclass
class TowerProgress:
    highest_unlocked_floor: int = 1
    highest_cleared_floor: int = 0
    current_floor: int = 1
    cleared_floors: set[int] = field(default_factory=set)
    claimed_floors: set[int] = field(default_factory=set)

    def __post_init__(self) -> None:
        if not 1 <= self.highest_unlocked_floor <= TOWER_FLOOR_CAP:
            raise ValueError("highest unlocked floor is out of range")
        if not 0 <= self.highest_cleared_floor <= TOWER_FLOOR_CAP:
            raise ValueError("highest cleared floor is out of range")
        if not 1 <= self.current_floor <= self.highest_unlocked_floor:
            raise ValueError("current floor must be unlocked")
        if any(f < 1 or f > TOWER_FLOOR_CAP for f in self.cleared_floors | self.claimed_floors):
            raise ValueError("tower floor progress contains an invalid floor")
        if not self.claimed_floors.issubset(self.cleared_floors):
            raise ValueError("cannot claim a floor that has not been cleared")

    def enter(self, floor: int) -> TowerFloorDef:
        if floor > self.highest_unlocked_floor:
            raise ValueError("tower floor is locked")
        self.current_floor = floor
        return get_tower_floor(floor)

    def clear_current(self) -> int:
        floor = self.current_floor
        self.cleared_floors.add(floor)
        self.highest_cleared_floor = max(self.highest_cleared_floor, floor)
        if floor < TOWER_FLOOR_CAP:
            self.highest_unlocked_floor = max(self.highest_unlocked_floor, floor + 1)
        return floor

    def claim_reward(self, floor: int) -> str:
        if floor not in self.cleared_floors:
            raise ValueError("tower floor must be cleared before claiming its reward")
        if floor in self.claimed_floors:
            raise ValueError("tower floor reward already claimed")
        self.claimed_floors.add(floor)
        return get_tower_floor(floor).clear_reward


def validate_world_tower_catalogs() -> None:
    assert len(WORLD_TIERS) == WORLD_TIER_CAP
    assert [x.tier for x in WORLD_TIERS] == list(range(1, WORLD_TIER_CAP + 1))
    assert len(TOWER_FLOORS) == TOWER_FLOOR_CAP
    assert [x.floor for x in TOWER_FLOORS] == list(range(1, TOWER_FLOOR_CAP + 1))
    assert all(x.recommended_level_min <= x.recommended_level_max for x in WORLD_TIERS)
    assert all(x.chapter == (x.floor - 1) // 10 + 1 for x in TOWER_FLOORS)


validate_world_tower_catalogs()
