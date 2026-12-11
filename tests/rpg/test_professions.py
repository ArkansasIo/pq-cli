import pytest

from pqcli.rpg.professions import (
    PROFESSION_CATALOG, PRIMARY_PROFESSIONS, SECONDARY_PROFESSIONS,
    ProfessionBook, ProfessionId, ProfessionProgress, TemperingState,
    TEMPERING_RECIPES, MasterworkState, profession_summary,
)


def test_profession_catalog_has_eleven_primary_and_three_secondary():
    assert len(PROFESSION_CATALOG) == 14
    assert len(PRIMARY_PROFESSIONS) == 11
    assert len(SECONDARY_PROFESSIONS) == 3
    assert profession_summary()["total"] == 14


def test_primary_profession_limit_and_secondary_access():
    book = ProfessionBook()
    book.learn_profession(ProfessionId.ALCHEMY)
    book.learn_profession(ProfessionId.MINING)
    book.learn_profession(ProfessionId.COOKING)
    with pytest.raises(ValueError):
        book.learn_profession(ProfessionId.BLACKSMITHING)


def test_profession_skill_progression_caps_at_100():
    progress = ProfessionProgress(ProfessionId.MINING)
    assert progress.gain_experience(100) == 1
    assert progress.skill == 2
    assert progress.gain_experience(10_000_000) == 98
    assert progress.skill == 100
    assert progress.experience == 0


def test_tempering_checks_slot_attempts_and_consumes_materials():
    state = TemperingState(max_slots=2, max_attempts=5)
    recipe = next(r for r in TEMPERING_RECIPES if r.id == "keen-edge")
    materials = {"tempering-salts": 10, "refined-ore": 4}
    affix = state.temper(recipe, slot="weapon", profession_skill=1, materials=materials, roll=1)
    assert affix.value == recipe.max_value
    assert materials["tempering-salts"] == 6
    assert state.attempts_used == 1
    with pytest.raises(ValueError):
        state.temper(recipe, slot="chest", profession_skill=1, materials=materials)


def test_masterworking_ranks_and_critical_affix_upgrade():
    state = MasterworkState(base_affixes={"attack": 100.0, "critical": 20.0})
    materials = {"masterwork-core": 20}
    state.upgrade(materials)
    assert state.rank == 1
    assert state.bonuses["attack"] == 5.0
    state.upgrade(materials)
    state.upgrade(materials)
    before_invalid = dict(materials)
    with pytest.raises(ValueError):
        state.upgrade(materials, critical_affix="missing")
    assert materials == before_invalid
    critical = state.upgrade(materials, critical_affix="critical")
    assert state.rank == 4
    assert critical == {"critical": 25.0}
    assert state.bonuses["critical"] == 28.0
    for next_rank in range(5, 13):
        selected = "attack" if next_rank in (8, 12) else None
        state.upgrade(materials, critical_affix=selected)
    assert state.complete
    with pytest.raises(ValueError):
        state.upgrade(materials)
