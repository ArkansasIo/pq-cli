"""Original 100-floor floating fortress progression system for Auto Battle."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class FloorStatus(str, Enum):
    LOCKED = "locked"
    AVAILABLE = "available"
    CLEARED = "cleared"


class DeathMode(str, Enum):
    CHECKPOINT = "checkpoint"
    HARDCORE = "hardcore"


@dataclass(frozen=True)
class FortressFloor:
    number: int
    name: str
    region: str
    level_min: int
    level_max: int
    boss_id: str
    boss_name: str
    checkpoint: str
    dungeon_id: str


def _make_floors() -> tuple[FortressFloor, ...]:
    regions = (
        ("Verdant Threshold", "verdant", 1),
        ("Copperwild Expanse", "copperwild", 12),
        ("Glasswater Reach", "glasswater", 24),
        ("Emberfall March", "emberfall", 36),
        ("Gloamwood Crown", "gloamwood", 48),
        ("Skyforge Bastion", "skyforge", 60),
        ("Frostveil Dominion", "frostveil", 72),
        ("Aetherglass Heights", "aetherglass", 84),
        ("Obsidian Meridian", "obsidian", 96),
        ("Astral Crown", "astral", 108),
    )
    floors = []
    for number in range(1, 101):
        region, key, level = regions[min((number - 1) // 10, 9)]
        boss_floor = number % 10 == 0 or number == 100
        boss_name = f"{region} Guardian" if boss_floor else f"{region} Warden {number:02d}"
        floors.append(FortressFloor(
            number=number,
            name=f"{region} — Floor {number}",
            region=region,
            level_min=level + ((number - 1) % 10) * 2,
            level_max=level + ((number - 1) % 10) * 2 + 8,
            boss_id=f"fortress_{key}_boss_{number:03d}",
            boss_name=boss_name,
            checkpoint=f"fortress_checkpoint_{((number - 1) // 5) * 5 + 1:03d}",
            dungeon_id=f"fortress_floor_{number:03d}",
        ))
    return tuple(floors)


FORTRESS_FLOORS = _make_floors()
FLOOR_BY_NUMBER = {floor.number: floor for floor in FORTRESS_FLOORS}


@dataclass
class WeaponSkillProgress:
    weapon_class: str
    skill_level: int = 1
    experience: int = 0
    unlocked_techniques: set[str] = field(default_factory=set)

    def grant_experience(self, amount: int) -> int:
        if amount < 0:
            raise ValueError("experience cannot be negative")
        self.experience += amount
        gained = 0
        while self.skill_level < 100 and self.experience >= self.skill_level * 100:
            self.experience -= self.skill_level * 100
            self.skill_level += 1
            gained += 1
        return gained


@dataclass
class FortressProgress:
    character_id: str
    highest_unlocked_floor: int = 1
    highest_cleared_floor: int = 0
    current_floor: int = 1
    cleared_floors: set[int] = field(default_factory=set)
    claimed_floor_rewards: set[int] = field(default_factory=set)
    checkpoint_floor: int = 1
    weapon_skills: dict[str, WeaponSkillProgress] = field(default_factory=dict)
    hardcore_eliminated: bool = False

    def enter_floor(self, floor_number: int) -> FortressFloor:
        self._ensure_active()
        if floor_number < 1 or floor_number > 100:
            raise ValueError("floor must be between 1 and 100")
        if floor_number > self.highest_unlocked_floor:
            raise ValueError("floor is locked; clear the previous guardian")
        self.current_floor = floor_number
        return FLOOR_BY_NUMBER[floor_number]

    def clear_floor(self, floor_number: int, *, guardian_defeated: bool = False) -> bool:
        self._ensure_active()
        if floor_number != self.current_floor:
            raise ValueError("only the active floor can be cleared")
        if floor_number % 10 == 0 and not guardian_defeated:
            raise ValueError("guardian floor requires its boss to be defeated")
        first_clear = floor_number not in self.cleared_floors
        self.cleared_floors.add(floor_number)
        self.highest_cleared_floor = max(self.highest_cleared_floor, floor_number)
        self.highest_unlocked_floor = min(100, max(self.highest_unlocked_floor, floor_number + 1))
        if floor_number % 5 == 0:
            self.checkpoint_floor = min(100, floor_number + 1)
        return first_clear

    def claim_floor_reward(self, floor_number: int) -> bool:
        self._ensure_active()
        if floor_number not in self.cleared_floors:
            raise ValueError("cannot claim a floor that has not been cleared")
        if floor_number in self.claimed_floor_rewards:
            return False
        self.claimed_floor_rewards.add(floor_number)
        return True

    def record_weapon_use(self, weapon_class: str, experience: int = 10) -> int:
        self._ensure_active()
        if not weapon_class.strip():
            raise ValueError("weapon class is required")
        skill = self.weapon_skills.setdefault(weapon_class, WeaponSkillProgress(weapon_class=weapon_class))
        return skill.grant_experience(experience)

    def handle_death(self, mode: DeathMode = DeathMode.CHECKPOINT) -> int:
        self._ensure_active()
        if mode == DeathMode.HARDCORE:
            self.hardcore_eliminated = True
            return self.current_floor
        self.current_floor = max(1, self.checkpoint_floor)
        return self.current_floor

    def _ensure_active(self) -> None:
        if self.hardcore_eliminated:
            raise ValueError("this hardcore character has been eliminated")


@dataclass(frozen=True)
class FortressParty:
    leader_id: str
    member_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.leader_id or not self.member_ids:
            raise ValueError("party requires a leader and members")
        if len(self.member_ids) > 8:
            raise ValueError("fortress parties are limited to eight players")
        if self.leader_id not in self.member_ids:
            raise ValueError("party leader must be a party member")
        if len(set(self.member_ids)) != len(self.member_ids):
            raise ValueError("party members must be unique")


@dataclass(frozen=True)
class UniqueWeaponDef:
    id: str
    name: str
    weapon_class: str
    required_floor: int
    passive: str
    skill_id: str


UNIQUE_WEAPON_CATALOG = (
    UniqueWeaponDef("dawn_oath", "Dawn Oath", "longsword", 10, "Gain a small barrier after a perfect guard.", "dawn_oath_guard"),
    UniqueWeaponDef("storm_requiem", "Storm Requiem", "rapier", 30, "Precision strikes build storm charge.", "storm_requiem_riposte"),
    UniqueWeaponDef("worldroot_edge", "Worldroot Edge", "greatsword", 50, "Heavy hits restore a portion of stamina.", "worldroot_cleave"),
    UniqueWeaponDef("nightglass", "Nightglass", "katana", 70, "Dodging through an attack empowers the next strike.", "nightglass_step"),
    UniqueWeaponDef("crown_of_dawn", "Crown of Dawn", "longsword", 100, "The final fortress relic; its passive scales with guardian clears.", "crown_finale"),
)


def available_unique_weapons(progress: FortressProgress) -> tuple[UniqueWeaponDef, ...]:
    return tuple(weapon for weapon in UNIQUE_WEAPON_CATALOG if progress.highest_cleared_floor >= weapon.required_floor)


def validate_fortress_catalog() -> bool:
    return (
        len(FORTRESS_FLOORS) == 100
        and len(FLOOR_BY_NUMBER) == 100
        and all(f.number == i for i, f in enumerate(FORTRESS_FLOORS, 1))
        and len({f.boss_id for f in FORTRESS_FLOORS}) == 100
    )
