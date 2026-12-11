import pytest

from pqcli.rpg.fortress_climb import (
    DeathMode, FORTRESS_FLOORS, FortressParty, FortressProgress,
    available_unique_weapons, validate_fortress_catalog,
)


def test_catalog_has_one_hundred_unique_floors_and_guardians():
    assert validate_fortress_catalog()
    assert len(FORTRESS_FLOORS) == 100
    assert len({floor.boss_id for floor in FORTRESS_FLOORS}) == 100


def test_progression_requires_guardian_on_tenth_floor():
    progress = FortressProgress("hero")
    for floor in range(1, 10):
        progress.enter_floor(floor)
        progress.clear_floor(floor)
    progress.enter_floor(10)
    with pytest.raises(ValueError, match="guardian"):
        progress.clear_floor(10)
    assert progress.clear_floor(10, guardian_defeated=True)
    assert progress.highest_unlocked_floor == 11


def test_rewards_are_once_only():
    progress = FortressProgress("hero")
    progress.enter_floor(1)
    progress.clear_floor(1)
    assert progress.claim_floor_reward(1)
    assert not progress.claim_floor_reward(1)
    with pytest.raises(ValueError):
        progress.claim_floor_reward(2)


def test_checkpoint_death_and_hardcore_elimination():
    progress = FortressProgress("hero")
    for floor in range(1, 6):
        progress.enter_floor(floor)
        progress.clear_floor(floor)
    progress.enter_floor(6)
    assert progress.handle_death() == 6
    progress.enter_floor(6)
    assert progress.handle_death(DeathMode.HARDCORE) == 6
    with pytest.raises(ValueError, match="eliminated"):
        progress.enter_floor(6)


def test_weapon_mastery_and_unique_weapon_unlocks():
    progress = FortressProgress("hero")
    assert available_unique_weapons(progress) == ()
    for floor in range(1, 11):
        progress.enter_floor(floor)
        progress.clear_floor(floor, guardian_defeated=(floor == 10))
    assert [item.id for item in available_unique_weapons(progress)] == ["dawn_oath"]
    for _ in range(10):
        progress.record_weapon_use("longsword", 10)
    assert progress.weapon_skills["longsword"].skill_level == 2


def test_party_limits_and_leader_membership():
    FortressParty("a", ("a", "b"))
    with pytest.raises(ValueError):
        FortressParty("a", tuple(str(i) for i in range(9)))
    with pytest.raises(ValueError):
        FortressParty("missing", ("a", "b"))
