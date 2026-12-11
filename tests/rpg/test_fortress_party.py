import pytest
from pqcli.rpg.fortress_party import FortressGroup, PartyRole, RAID_ENCOUNTERS, validate_raid_group

def ready_group(size=4):
    group = FortressGroup("leader", capacity=8)\n    group.members["leader"] = PartyRole.TANK
    for index in range(1, size):
        player = f"player-{index}"
        group.invite("leader", player)
        group.respond(player, True, PartyRole.HEALER if index == 1 else PartyRole.DAMAGE)
    for player in group.members:
        group.set_ready(player, True)
    return group

def test_party_invite_acceptance_and_ready_check():
    group = FortressGroup("leader")
    group.invite("leader", "friend")
    group.respond("friend", True, PartyRole.SUPPORT)
    assert group.all_ready is False
    group.set_ready("leader", True)
    group.set_ready("friend", True)
    assert group.all_ready is True

def test_party_permissions_and_capacity():
    group = ready_group(8)
    with pytest.raises(ValueError, match="leader"):
        group.invite("player-1", "other")
    with pytest.raises(ValueError, match="full"):
        group.invite("leader", "other")

def test_raid_composition_and_ready_validation():
    group = ready_group(4)
    validate_raid_group(group, RAID_ENCOUNTERS[0])
    missing_healer = FortressGroup("one", capacity=4)
    for player in ("two", "three", "four"):
        missing_healer.invite("one", player)
        missing_healer.respond(player, True, PartyRole.DAMAGE)
    for player in missing_healer.members:
        missing_healer.set_ready(player, True)
    with pytest.raises(ValueError, match="healer"):
        validate_raid_group(missing_healer, RAID_ENCOUNTERS[0])
