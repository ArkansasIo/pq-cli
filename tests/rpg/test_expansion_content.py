from pqcli.rpg.expansion_content import (
    ALL_GEAR,
    ARMOR,
    MONSTERS,
    WEAPONS,
    ContentRarity,
    search_gear,
    search_monsters,
)


def test_expansion_catalog_has_requested_scale() -> None:
    assert len(MONSTERS) == 350
    assert sum(monster.is_boss for monster in MONSTERS) == 15
    assert len(WEAPONS) == 250
    assert len(ARMOR) == 400
    assert len(ALL_GEAR) == 650


def test_expansion_catalog_ids_are_unique() -> None:
    assert len({monster.id for monster in MONSTERS}) == len(MONSTERS)
    assert len({item.id for item in ALL_GEAR}) == len(ALL_GEAR)


def test_catalog_filters_return_matching_entries() -> None:
    bosses = search_monsters(boss_only=True)
    assert len(bosses) == 15
    assert all(monster.is_boss for monster in bosses)
    mythic = search_gear(rarity=ContentRarity.MYTHIC)
    assert mythic
    assert all(item.rarity is ContentRarity.MYTHIC for item in mythic)
