"""Versioned serialization helpers for fortress character progression."""
from __future__ import annotations

from typing import Any

from .fortress_climb import FortressProgress, WeaponSkillProgress
from .fortress_rewards import RewardLedger
from .weapon_skills import WeaponLoadout


FORTRESS_SAVE_SCHEMA = 1


def export_fortress_state(
    progress: FortressProgress,
    *,
    reward_ledger: RewardLedger | None = None,
    weapon_loadouts: dict[str, WeaponLoadout] | None = None,
) -> dict[str, Any]:
    """Return JSON-compatible state; callers must still authenticate its owner."""
    return {
        "schema_version": FORTRESS_SAVE_SCHEMA,
        "character_id": progress.character_id,
        "highest_unlocked_floor": progress.highest_unlocked_floor,
        "highest_cleared_floor": progress.highest_cleared_floor,
        "current_floor": progress.current_floor,
        "cleared_floors": sorted(progress.cleared_floors),
        "claimed_floor_rewards": sorted(progress.claimed_floor_rewards),
        "checkpoint_floor": progress.checkpoint_floor,
        "hardcore_eliminated": progress.hardcore_eliminated,
        "weapon_skills": {
            key: {
                "skill_level": value.skill_level,
                "experience": value.experience,
                "unlocked_techniques": sorted(value.unlocked_techniques),
            }
            for key, value in progress.weapon_skills.items()
        },
        "reward_ledger": {
            "claimed_first_clears": sorted(
                reward_ledger.claimed_first_clears
            ) if reward_ledger else [],
            "repeat_claim_counts": dict(
                reward_ledger.repeat_claim_counts
            ) if reward_ledger else {},
        },
        "weapon_loadouts": {
            key: {
                "weapon_class": value.weapon_class,
                "mastery": value.mastery,
                "stamina": value.stamina,
                "cooldowns": dict(value.cooldowns),
                "equipped_techniques": list(value.equipped_techniques),
            }
            for key, value in (weapon_loadouts or {}).items()
        },
    }


def import_fortress_state(
    payload: dict[str, Any],
) -> tuple[FortressProgress, RewardLedger, dict[str, WeaponLoadout]]:
    """Validate and rebuild local state. Online servers must revalidate claims."""
    if not isinstance(payload, dict):
        raise ValueError("fortress save must be an object")
    if payload.get("schema_version") != FORTRESS_SAVE_SCHEMA:
        raise ValueError("unsupported fortress save schema")
    character_id = payload.get("character_id")
    if not isinstance(character_id, str) or not character_id.strip():
        raise ValueError("character id is required")

    progress = FortressProgress(character_id)
    integer_fields = (
        "highest_unlocked_floor",
        "highest_cleared_floor",
        "current_floor",
        "checkpoint_floor",
    )
    for field_name in integer_fields:
        value = payload.get(field_name, getattr(progress, field_name))
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{field_name} must be an integer")
        if field_name == "highest_cleared_floor":
            valid = 0 <= value <= 100
        else:
            valid = 1 <= value <= 100
        if not valid:
            raise ValueError(f"{field_name} is outside its valid range")
        setattr(progress, field_name, value)

    def floor_set(field_name: str) -> set[int]:
        raw = payload.get(field_name, [])
        if not isinstance(raw, list):
            raise ValueError(f"{field_name} must be a list")
        if any(
            isinstance(item, bool) or not isinstance(item, int)
            or item < 1 or item > 100 for item in raw
        ):
            raise ValueError(f"{field_name} contains an invalid floor")
        return set(raw)

    progress.cleared_floors = floor_set("cleared_floors")
    progress.claimed_floor_rewards = floor_set("claimed_floor_rewards")
    if not progress.claimed_floor_rewards.issubset(progress.cleared_floors):
        raise ValueError("reward claims must refer to cleared floors")
    if progress.highest_cleared_floor != max(progress.cleared_floors, default=0):
        raise ValueError("highest cleared floor does not match clear history")
    if progress.highest_unlocked_floor < min(
        100, progress.highest_cleared_floor + 1
    ):
        raise ValueError("unlocked floor conflicts with clear history")
    if progress.current_floor > progress.highest_unlocked_floor:
        raise ValueError("current floor is not unlocked")
    eliminated = payload.get("hardcore_eliminated", False)
    if not isinstance(eliminated, bool):
        raise ValueError("hardcore_eliminated must be a boolean")
    progress.hardcore_eliminated = eliminated

    raw_skills = payload.get("weapon_skills", {})
    if not isinstance(raw_skills, dict):
        raise ValueError("weapon skills must be an object")
    for weapon_class, raw in raw_skills.items():
        if not isinstance(weapon_class, str) or not isinstance(raw, dict):
            raise ValueError("invalid weapon skill record")
        level = raw.get("skill_level", 1)
        experience = raw.get("experience", 0)
        if isinstance(level, bool) or not isinstance(level, int) or not 1 <= level <= 100:
            raise ValueError("weapon skill level must be between 1 and 100")
        if isinstance(experience, bool) or not isinstance(experience, int) or experience < 0:
            raise ValueError("weapon skill experience cannot be negative")
        techniques = raw.get("unlocked_techniques", [])
        if not isinstance(techniques, list) or any(not isinstance(x, str) for x in techniques):
            raise ValueError("unlocked techniques must be a string list")
        progress.weapon_skills[weapon_class] = WeaponSkillProgress(
            weapon_class, level, experience, set(techniques)
        )

    ledger_data = payload.get("reward_ledger", {})
    if not isinstance(ledger_data, dict):
        raise ValueError("reward ledger must be an object")
    ledger = RewardLedger()
    first = ledger_data.get("claimed_first_clears", [])
    repeats = ledger_data.get("repeat_claim_counts", {})
    if not isinstance(first, list) or not isinstance(repeats, dict):
        raise ValueError("invalid reward ledger data")
    if any(isinstance(x, bool) or not isinstance(x, int) or x not in progress.cleared_floors for x in first):
        raise ValueError("first-clear claims must refer to cleared floors")
    ledger.claimed_first_clears = set(first)
    if not ledger.claimed_first_clears.issubset(progress.cleared_floors):
        raise ValueError("first-clear claims must refer to cleared floors")
    for key, count in repeats.items():
        try:
            floor = int(key)
        except (TypeError, ValueError) as exc:
            raise ValueError("repeat reward floor keys must be integers") from exc
        if floor not in progress.cleared_floors or isinstance(count, bool) or not isinstance(count, int) or count < 0:
            raise ValueError("invalid repeat reward count")
        ledger.repeat_claim_counts[floor] = count

    raw_loadouts = payload.get("weapon_loadouts", {})
    if not isinstance(raw_loadouts, dict):
        raise ValueError("weapon loadouts must be an object")
    loadouts: dict[str, WeaponLoadout] = {}
    for key, raw in raw_loadouts.items():
        if not isinstance(key, str) or not isinstance(raw, dict):
            raise ValueError("invalid weapon loadout")
        mastery, stamina = raw.get("mastery", 1), raw.get("stamina", 100)
        if isinstance(mastery, bool) or not isinstance(mastery, int) or not 1 <= mastery <= 100:
            raise ValueError("weapon loadout mastery must be between 1 and 100")
        if isinstance(stamina, bool) or not isinstance(stamina, int) or not 0 <= stamina <= 100:
            raise ValueError("weapon loadout stamina must be between 0 and 100")
        weapon_class = raw.get("weapon_class")
        techniques = raw.get("equipped_techniques", [])
        cooldowns = raw.get("cooldowns", {})
        if not isinstance(weapon_class, str) or not isinstance(techniques, list) or not isinstance(cooldowns, dict):
            raise ValueError("invalid weapon loadout fields")
        loadout = WeaponLoadout(weapon_class, mastery, stamina)
        for technique_id in techniques:
            loadout.equip(technique_id)
        for technique_id, turns in cooldowns.items():
            if isinstance(turns, bool) or not isinstance(turns, int) or turns < 0:
                raise ValueError("cooldowns must be non-negative integers")
            if technique_id not in loadout.equipped_techniques:
                raise ValueError("cooldown refers to a technique that is not equipped")
            if turns:
                loadout.cooldowns[technique_id] = turns
        loadouts[key] = loadout

    return progress, ledger, loadouts
