import pytest
from pqcli.rpg.spell_system import SPELL_CATALOG, SPELL_BY_ID, SpellResource, Spellbook


def test_catalog_has_unique_spells_for_all_schools():
    assert len(SPELL_CATALOG) == 16
    assert len(SPELL_BY_ID) == 16
    assert len({spell.school for spell in SPELL_CATALOG}) == 16


def test_spellbook_learn_equip_cast_and_cooldown():
    book = Spellbook(slot_capacity=2)
    book.learn("spell_arcane_burst")
    book.equip("spell_arcane_burst")
    book.restore_resource(SpellResource.MANA, 40)
    result = book.cast("spell_arcane_burst", 10)
    assert result.resource_spent == 20
    assert book.resources[SpellResource.MANA] == 20
    with pytest.raises(ValueError, match="cooldown"):
        book.cast("spell_arcane_burst", 10)
    book.tick(6)
    assert book.cast("spell_arcane_burst", 10).spell_id == "spell_arcane_burst"


def test_failed_casts_do_not_consume_resource():
    book = Spellbook()
    book.learn("spell_solar_lance")
    book.equip("spell_solar_lance")
    book.restore_resource(SpellResource.FAITH, 10)
    with pytest.raises(ValueError, match="level"):
        book.cast("spell_solar_lance", 1)
    assert book.resources[SpellResource.FAITH] == 30
    with pytest.raises(ValueError, match="insufficient"):
        book.cast("spell_solar_lance", 10)
    assert book.resources[SpellResource.FAITH] == 30


def test_spellbook_rejects_invalid_loadout():
    with pytest.raises(ValueError, match="capacity"):
        Spellbook(slot_capacity=0)
    with pytest.raises(ValueError, match="negative"):
        Spellbook(resources={SpellResource.MANA: -1})
