"""Party roles, invitations and raid-ready checks for fortress activities."""
from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum

class PartyRole(str, Enum):
    TANK = "tank"
    HEALER = "healer"
    DAMAGE = "damage"
    SUPPORT = "support"

class InviteStatus(str, Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    DECLINED = "declined"
    EXPIRED = "expired"

@dataclass
class PartyInvite:
    inviter_id: str
    invitee_id: str
    status: InviteStatus = InviteStatus.PENDING

@dataclass
class FortressGroup:
    leader_id: str
    capacity: int = 8
    members: dict[str, PartyRole] = field(default_factory=dict)
    invites: dict[str, PartyInvite] = field(default_factory=dict)
    ready: dict[str, bool] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.leader_id or self.capacity < 1 or self.capacity > 8:
            raise ValueError("a fortress group needs a leader and capacity from 1 to 8")
        self.members.setdefault(self.leader_id, PartyRole.DAMAGE)
        self.ready.setdefault(self.leader_id, False)

    def invite(self, inviter_id: str, invitee_id: str) -> PartyInvite:
        if inviter_id != self.leader_id:
            raise ValueError("only the group leader can invite players")
        if not invitee_id or invitee_id in self.members:
            raise ValueError("invitee is invalid or already in the group")
        if len(self.members) >= self.capacity:
            raise ValueError("group is full")
        invite = PartyInvite(inviter_id, invitee_id)
        self.invites[invitee_id] = invite
        return invite

    def respond(self, player_id: str, accept: bool, role: PartyRole = PartyRole.DAMAGE) -> None:
        invite = self.invites.get(player_id)
        if invite is None or invite.status is not InviteStatus.PENDING:
            raise ValueError("no pending invitation")
        if accept:
            if len(self.members) >= self.capacity:
                invite.status = InviteStatus.EXPIRED
                raise ValueError("group filled before invitation was accepted")
            self.members[player_id] = role
            self.ready[player_id] = False
            invite.status = InviteStatus.ACCEPTED
        else:
            invite.status = InviteStatus.DECLINED

    def set_ready(self, player_id: str, is_ready: bool) -> None:
        if player_id not in self.members:
            raise ValueError("player is not a group member")
        self.ready[player_id] = bool(is_ready)

    @property
    def all_ready(self) -> bool:
        return bool(self.members) and all(self.ready.get(player, False) for player in self.members)

    def remove(self, actor_id: str, player_id: str) -> None:
        if actor_id != self.leader_id:
            raise ValueError("only the leader can remove group members")
        if player_id == self.leader_id or player_id not in self.members:
            raise ValueError("cannot remove the leader or an absent member")
        del self.members[player_id]
        self.ready.pop(player_id, None)

    def role_counts(self) -> dict[str, int]:
        return {role.value: sum(value is role for value in self.members.values()) for role in PartyRole}

@dataclass(frozen=True)
class RaidEncounter:
    id: str
    name: str
    floor: int
    recommended_players: int
    minimum_players: int
    required_role_counts: tuple[tuple[PartyRole, int], ...] = ()

RAID_ENCOUNTERS = (
    RaidEncounter("citadel_gate", "Citadel Gate", 10, 8, 4, ((PartyRole.TANK, 1), (PartyRole.HEALER, 1))),
    RaidEncounter("crystal_conservatory", "Crystal Conservatory", 30, 8, 4, ((PartyRole.HEALER, 1),)),
    RaidEncounter("ashen_throne", "Ashen Throne", 50, 8, 5, ((PartyRole.TANK, 1), (PartyRole.HEALER, 1))),
    RaidEncounter("astral_crown", "Astral Crown", 100, 8, 8, ((PartyRole.TANK, 1), (PartyRole.HEALER, 2), (PartyRole.SUPPORT, 1))),
)

def validate_raid_group(group: FortressGroup, encounter: RaidEncounter) -> None:
    if len(group.members) < encounter.minimum_players:
        raise ValueError("not enough players for this raid")
    if len(group.members) > encounter.recommended_players:
        raise ValueError("raid group exceeds the encounter size")
    if not group.all_ready:
        raise ValueError("all group members must be ready")
    counts = group.role_counts()
    for role, required in encounter.required_role_counts:
        if counts[role.value] < required:
            raise ValueError(f"raid requires at least {required} {role.value}")
