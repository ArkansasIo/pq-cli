import pytest

from pqcli.rpg.fortress_climb import FortressProgress
from pqcli.rpg.fortress_persistence import (
    export_fortress_state,
    import_fortress_state,
)
from pqcli.rpg.fortress_rewards import RewardLedger
from pqcli.rpg.weapon_skills import WeaponLoadout


def test_fortress_state_round_trip_preserves_progress_and_loadouts():
    progress = FortressProgress("hero")
    progress.cleared_floors.update({1, 2, 3})
    progress.highest_cleared_floor = 3
    progress.highest_unlocked_floor = 4
    progress.claimed_floor_rewards.add(1)
    progress.record_weapon_use("longsword", 250)
    ledger = RewardLedger(claimed_first_clears={1}, repeat_claim_counts={2: 2})
    loadout = WeaponLoadout("longsword", mastery=60)
    loadout.equip("longsword_rising_arc")
    loadout.equip("longsword_sunbreak")
    payload = export_fortress_state(
        progress, reward_ledger=ledger, weapon_loadouts={"main": loadout}
    )
    restored, restored_ledger, restored_loadouts = import_fortress_state(payload)
    assert restored.highest_cleared_floor == 3
    assert restored.weapon_skills["longsword"].skill_level == 2
    assert restored_ledger.repeat_claim_counts == {2: 2}
    assert restored_loadouts["main"].equipped_techniques == [
        "longsword_rising_arc", "longsword_sunbreak"
    ]


def test_import_rejects_invalid_floor_and_reward_history():
    payload = export_fortress_state(FortressProgress("hero"))
    payload["current_floor"] = 101
    with pytest.raises(ValueError, match="current_floor"):
        import_fortress_state(payload)
    payload = export_fortress_state(FortressProgress("hero"))
    payload["claimed_floor_rewards"] = [2]
    with pytest.raises(ValueError, match="cleared floors"):
        import_fortress_state(payload)


def test_import_rejects_untrusted_loadout_and_schema():
    payload = export_fortress_state(FortressProgress("hero"))
    payload["weapon_loadouts"] = {
        "main": {
            "weapon_class": "longsword",
            "mastery": 1,
            "stamina": 100,
            "equipped_techniques": ["rapier_threading_thrust"],
            "cooldowns": {},
        }
    }
    with pytest.raises(ValueError):
        import_fortress_state(payload)
    payload["schema_version"] = 999
    with pytest.raises(ValueError, match="schema"):
        import_fortress_state(payload)


def test_import_rejects_locked_current_floor_and_non_boolean_elimination():
    payload = export_fortress_state(FortressProgress("hero"))
    payload["current_floor"] = 2
    with pytest.raises(ValueError, match="not unlocked"):
        import_fortress_state(payload)
    payload = export_fortress_state(FortressProgress("hero"))
    payload["hardcore_eliminated"] = "false"
    with pytest.raises(ValueError, match="boolean"):
        import_fortress_state(payload)
