"""Class ability definitions, cooldowns, costs and talent-compatible loadouts."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from .enums import ClassId, DamageType


class AbilityKind(str, Enum):
    ACTIVE = "active"
    PASSIVE = "passive"
    ULTIMATE = "ultimate"


@dataclass(frozen=True)
class AbilityDef:
    id: str
    name: str
    class_id: ClassId
    kind: AbilityKind = AbilityKind.ACTIVE
    damage_type: DamageType = DamageType.PHYSICAL
    power: float = 1.0
    resource_cost: int = 0
    cooldown: float = 0.0
    cast_time: float = 0.0
    range_units: float = 1.0
    tags: tuple[str, ...] = ()


@dataclass
class AbilityState:
    ability_id: str
    cooldown_remaining: float = 0.0

    def tick(self, seconds: float) -> None:
        if seconds < 0:
            raise ValueError("time step cannot be negative")
        self.cooldown_remaining = max(0.0, self.cooldown_remaining - seconds)

    def activate(self, definition: AbilityDef, available_resource: int) -> int:
        if self.cooldown_remaining > 0:
            raise ValueError("ability is on cooldown")
        if available_resource < definition.resource_cost:
            raise ValueError("not enough resource")
        self.cooldown_remaining = definition.cooldown
        return available_resource - definition.resource_cost


@dataclass
class AbilityLoadout:
    slots: int = 8
    equipped: dict[int, str] = field(default_factory=dict)

    def equip(self, slot: int, ability_id: str) -> None:
        if not 0 <= slot < self.slots:
            raise ValueError("loadout slot is out of range")
        if ability_id in self.equipped.values() and self.equipped.get(slot) != ability_id:
            raise ValueError("ability is already equipped")
        self.equipped[slot] = ability_id

    def unequip(self, slot: int) -> str | None:
        return self.equipped.pop(slot, None)


def validate_class_ability(ability: AbilityDef, class_id: ClassId) -> None:
    if ability.class_id != class_id:
        raise ValueError("ability does not belong to this class")
