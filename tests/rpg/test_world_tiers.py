import pytest

from pqcli.rpg.world_tiers import (
    WORLD_TIERS, TOWER_FLOORS, TowerProgress, WorldTierProgress,
    get_tower_floor, get_world_tier,
)


def test_nine_world_tiers_have_monotonic_difficulty_and_rewards():
    assert len(WORLD_TIERS) == 9
    assert [tier.tier for tier in WORLD_TIERS] == list(range(1, 10))
    assert all(a.enemy_health_multiplier < b.enemy_health_multiplier for a, b in zip(WORLD_TIERS, WORLD_TIERS[1:]))
    assert all(a.enemy_damage_multiplier < b.enemy_damage_multiplier for a, b in zip(WORLD_TIERS, WORLD_TIERS[1:]))
    assert all(a.loot_multiplier < b.loot_multiplier for a, b in zip(WORLD_TIERS, WORLD_TIERS[1:]))


def test_world_tier_unlock_requires_level_and_boss_trial():
    progress = WorldTierProgress()
    with pytest.raises(ValueError):
        progress.unlock_next(character_level=79, boss_trial_complete=True)
    with pytest.raises(ValueError):
        progress.unlock_next(character_level=80, boss_trial_complete=False)
    assert progress.unlock_next(character_level=80, boss_trial_complete=True) == 2
    progress.select(2)
    assert progress.current_tier == 2


def test_world_tier_selection_rejects_locked_tiers():
    with pytest.raises(ValueError):
        WorldTierProgress().select(9)
    with pytest.raises(ValueError):
        get_world_tier(10)


def test_tower_has_100_floors_and_ten_chapters():
    assert len(TOWER_FLOORS) == 100
    assert TOWER_FLOORS[0].chapter == 1
    assert TOWER_FLOORS[9].boss_floor
    assert TOWER_FLOORS[99].chapter == 10
    assert TOWER_FLOORS[99].boss_floor
    assert get_tower_floor(100).floor == 100


def test_tower_progression_unlocks_sequentially_and_claims_once():
    progress = TowerProgress()
    with pytest.raises(ValueError):
        progress.enter(2)
    progress.enter(1)
    assert progress.clear_current() == 1
    assert progress.highest_unlocked_floor == 2
    with pytest.raises(ValueError):
        progress.claim_reward(2)
    reward = progress.claim_reward(1)
    assert reward
    with pytest.raises(ValueError):
        progress.claim_reward(1)
    progress.enter(2)
    progress.clear_current()
    assert progress.highest_cleared_floor == 2


def test_tower_progress_rejects_claims_without_clear_and_invalid_state():
    with pytest.raises(ValueError):
        TowerProgress(claimed_floors={1})
    with pytest.raises(ValueError):
        TowerProgress(highest_unlocked_floor=101)
