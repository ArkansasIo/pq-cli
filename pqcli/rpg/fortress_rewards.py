"""Deterministic reward tables and claim tracking for fortress progression."""
from __future__ import annotations
from dataclasses import dataclass, field

@dataclass(frozen=True)
class FortressReward:
    id: str
    name: str
    quantity: int
    reward_type: str

@dataclass(frozen=True)
class FloorRewardTable:
    floor: int
    first_clear: tuple[FortressReward, ...]
    repeat_clear: tuple[FortressReward, ...]

def rewards_for_floor(floor: int) -> FloorRewardTable:
    if floor < 1 or floor > 100:
        raise ValueError("floor must be between 1 and 100")
    tier = (floor - 1) // 10 + 1
    first = [
        FortressReward(f"floor_{floor:03d}_sigil", f"Fortress Sigil T{tier}", 2 + tier, "currency"),
        FortressReward(f"floor_{floor:03d}_cache", f"Floor {floor} Supply Cache", 1, "cache"),
    ]
    if floor % 10 == 0:
        first.append(FortressReward(f"floor_{floor:03d}_guardian", f"Guardian Crest {tier}", 1, "relic_material"))
    repeat = (FortressReward(f"floor_{floor:03d}_marks", "Exploration Marks", 1 + tier, "currency"),)
    return FloorRewardTable(floor, tuple(first), repeat)

@dataclass
class RewardLedger:
    claimed_first_clears: set[int] = field(default_factory=set)
    repeat_claim_counts: dict[int, int] = field(default_factory=dict)

    def claim_first_clear(self, floor: int, cleared_floors: set[int]) -> tuple[FortressReward, ...]:
        if floor not in cleared_floors:
            raise ValueError("floor must be cleared before rewards can be claimed")
        table = rewards_for_floor(floor)
        if floor in self.claimed_first_clears:
            return ()
        self.claimed_first_clears.add(floor)
        return table.first_clear

    def claim_repeat(self, floor: int, cleared_floors: set[int], daily_limit: int = 3) -> tuple[FortressReward, ...]:
        if floor not in cleared_floors:
            raise ValueError("floor must be cleared before rewards can be claimed")
        table = rewards_for_floor(floor)
        if daily_limit < 0:
            raise ValueError("daily limit cannot be negative")
        count = self.repeat_claim_counts.get(floor, 0)
        if count >= daily_limit:
            return ()
        self.repeat_claim_counts[floor] = count + 1
        return table.repeat_clear
