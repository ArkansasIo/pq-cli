import pytest
from pqcli.rpg.weapon_skills import WeaponLoadout, techniques_for_weapon

def test_weapon_technique_requires_matching_weapon_and_mastery():
    loadout = WeaponLoadout("longsword", mastery=1)
    with pytest.raises(ValueError, match="mastery"):
        loadout.equip("longsword_guard_break")
    loadout.equip("longsword_rising_arc")
    with pytest.raises(ValueError, match="match"):
        loadout.equip("rapier_threading_thrust")

def test_technique_use_spends_stamina_and_enforces_cooldown():
    loadout = WeaponLoadout("rapier")
    loadout.equip("rapier_threading_thrust")
    assert loadout.use("rapier_threading_thrust") == 1.2
    assert loadout.stamina == 90
    with pytest.raises(ValueError, match="cooldown"):
        loadout.use("rapier_threading_thrust")
    loadout.advance_turn()
    assert loadout.use("rapier_threading_thrust") == 1.2

def test_loadout_limit_and_stamina_recovery():
    loadout = WeaponLoadout("longsword", mastery=100)
    for item in ("longsword_rising_arc", "longsword_guard_break", "longsword_oath_counter"):
        loadout.equip(item)
    loadout.equip("longsword_sunbreak")
    with pytest.raises(ValueError, match="full"):
        loadout.equip("longsword_finale")
    loadout.stamina = 95
    assert loadout.recover_stamina(20) == 5
    with pytest.raises(ValueError):
        loadout.recover_stamina(-1)

def test_weapon_technique_catalog_filters_mastery():
    assert len(techniques_for_weapon("longsword", 1)) == 1
    assert len(techniques_for_weapon("longsword", 50)) == 3


def test_weapon_loadout_rejects_invalid_initial_state():
    with pytest.raises(ValueError, match="mastery"):
        WeaponLoadout("longsword", mastery=0)
    with pytest.raises(ValueError, match="stamina"):
        WeaponLoadout("longsword", stamina=101)
    with pytest.raises(ValueError, match="capacity"):
        WeaponLoadout("longsword", max_equipped=0)
