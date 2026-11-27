"""Seasonal progression, rotating objectives and reward track."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class SeasonReward:
    level: int
    reward_id: str
    premium: bool = False


@dataclass(frozen=True)
class SeasonDef:
    id: str
    name: str
    starts_at: int
    ends_at: int
    max_level: int = 100
    rewards: tuple[SeasonReward, ...] = ()

    def __post_init__(self) -> None:
        if self.ends_at <= self.starts_at or self.max_level < 1:
            raise ValueError("invalid season dates or level cap")
        if any(r.level < 1 or r.level > self.max_level for r in self.rewards):
            raise ValueError("season reward level is out of range")


@dataclass
class SeasonProgress:
    season_id: str
    xp: int = 0
    claimed_rewards: set[str] = field(default_factory=set)
    premium_unlocked: bool = False

    def level(self, xp_per_level: int = 1000, cap: int = 100) -> int:
        if xp_per_level < 1 or cap < 1:
            raise ValueError("invalid season progression parameters")
        return min(cap, self.xp // xp_per_level + 1)

    def grant_xp(self, amount: int) -> int:
        if amount < 0:
            raise ValueError("season XP cannot be negative")
        self.xp += amount
        return self.xp

    def claim(self, season: SeasonDef, reward_id: str, now: int) -> str:
        if season.id != self.season_id or not season.starts_at <= now < season.ends_at:
            raise ValueError("season is not active")
        reward = next((r for r in season.rewards if r.reward_id == reward_id), None)
        if reward is None:
            raise KeyError(reward_id)
        if reward.premium and not self.premium_unlocked:
            raise PermissionError("premium track is locked")
        if self.level(cap=season.max_level) < reward.level:
            raise ValueError("reward level has not been reached")
        if reward_id in self.claimed_rewards:
            raise ValueError("reward already claimed")
        self.claimed_rewards.add(reward_id)
        return reward_id
