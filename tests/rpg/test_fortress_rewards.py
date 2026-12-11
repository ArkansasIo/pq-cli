import pytest
from pqcli.rpg.fortress_rewards import RewardLedger, rewards_for_floor

def test_first_clear_rewards_are_once_only():
    ledger = RewardLedger()
    assert ledger.claim_first_clear(10, {10})
    assert ledger.claim_first_clear(10, {10}) == ()
    assert len(rewards_for_floor(10).first_clear) == 3

def test_repeat_rewards_obey_daily_limit():
    ledger = RewardLedger()
    assert ledger.claim_repeat(1, {1}, daily_limit=2)
    assert ledger.claim_repeat(1, {1}, daily_limit=2)
    assert ledger.claim_repeat(1, {1}, daily_limit=2) == ()
    with pytest.raises(ValueError):
        ledger.claim_repeat(2, {1})

def test_rewards_validate_floor_range():
    with pytest.raises(ValueError):
        rewards_for_floor(0)


def test_invalid_reward_claim_does_not_mutate_ledger():
    ledger = RewardLedger()
    with pytest.raises(ValueError):
        ledger.claim_first_clear(101, {101})
    with pytest.raises(ValueError):
        ledger.claim_repeat(101, {101})
    assert ledger.claimed_first_clears == set()
    assert ledger.repeat_claim_counts == {}
