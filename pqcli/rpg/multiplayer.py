"""Offline-safe party, guild, social and matchmaking domain models.

These are domain rules only; networking, authentication and authoritative
server transport belong in a separate service layer.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class MemberRole(str, Enum):
    MEMBER = "member"
    OFFICER = "officer"
    LEADER = "leader"


@dataclass
class Party:
    leader_id: str
    max_members: int = 5
    members: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.members:
            self.members.append(self.leader_id)
        if self.leader_id not in self.members:
            raise ValueError("party leader must be a member")
        if len(self.members) > self.max_members:
            raise ValueError("party exceeds its member limit")

    def invite(self, player_id: str) -> None:
        if player_id in self.members:
            raise ValueError("player is already in the party")
        if len(self.members) >= self.max_members:
            raise ValueError("party is full")
        self.members.append(player_id)

    def leave(self, player_id: str) -> None:
        if player_id not in self.members:
            raise KeyError(player_id)
        if player_id == self.leader_id and len(self.members) > 1:
            raise ValueError("leader must transfer leadership before leaving")
        self.members.remove(player_id)


@dataclass
class Guild:
    id: str
    name: str
    leader_id: str
    members: dict[str, MemberRole] = field(default_factory=dict)
    treasury: int = 0

    def __post_init__(self) -> None:
        if not self.name.strip() or self.treasury < 0:
            raise ValueError("invalid guild name or treasury")
        self.members.setdefault(self.leader_id, MemberRole.LEADER)

    def add_member(self, player_id: str, actor_id: str) -> None:
        if self.members.get(actor_id) not in (MemberRole.LEADER, MemberRole.OFFICER):
            raise PermissionError("only leaders and officers may recruit")
        if player_id in self.members:
            raise ValueError("player is already in the guild")
        self.members[player_id] = MemberRole.MEMBER

    def promote(self, player_id: str, role: MemberRole, actor_id: str) -> None:
        if actor_id != self.leader_id:
            raise PermissionError("only the guild leader may change roles")
        if player_id not in self.members or player_id == self.leader_id:
            raise ValueError("invalid guild member")
        if role == MemberRole.LEADER:
            raise ValueError("use transfer_leadership to change leader")
        self.members[player_id] = role

    def transfer_leadership(self, player_id: str, actor_id: str) -> None:
        if actor_id != self.leader_id or player_id not in self.members:
            raise PermissionError("leadership transfer is not permitted")
        self.members[self.leader_id] = MemberRole.OFFICER
        self.leader_id = player_id
        self.members[player_id] = MemberRole.LEADER


@dataclass
class FriendList:
    owner_id: str
    friends: set[str] = field(default_factory=set)
    blocked: set[str] = field(default_factory=set)

    def add(self, player_id: str) -> None:
        if player_id == self.owner_id or player_id in self.blocked:
            raise ValueError("cannot add this player")
        self.friends.add(player_id)

    def block(self, player_id: str) -> None:
        self.friends.discard(player_id)
        self.blocked.add(player_id)
