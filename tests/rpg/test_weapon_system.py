from pqcli.rpg import (
    CLASS_WEAPON_PROFICIENCIES,
    WEAPON_CLASS_CATALOG,
    WeaponClass,
    can_equip_weapon,
    weapon_class_summary,
    weapon_classes_for_class,
    validate_weapon_catalog,
)


def test_weapon_catalog_has_exactly_23_weapon_classes() -> None:
    assert len(WeaponClass) == 23
    assert len(WEAPON_CLASS_CATALOG) == 23
    validate_weapon_catalog()


def test_every_character_class_has_weapon_proficiencies() -> None:
    assert len(CLASS_WEAPON_PROFICIENCIES) >= 12
    for class_id, proficiencies in CLASS_WEAPON_PROFICIENCIES.items():
        assert proficiencies
        assert weapon_classes_for_class(class_id)


def test_weapon_proficiency_checks() -> None:
    assert can_equip_weapon("warrior", WeaponClass.GREATSWORD)
    assert can_equip_weapon("mage", WeaponClass.STAFF)
    assert can_equip_weapon("rogue", WeaponClass.DAGGER)
    assert not can_equip_weapon("mage", WeaponClass.GREATSWORD)
    assert not can_equip_weapon("unknown_class", WeaponClass.BOW)


def test_weapon_definitions_include_build_metadata() -> None:
    for weapon in WEAPON_CLASS_CATALOG.values():
        assert weapon.description
        assert weapon.primary_attributes
        assert weapon.damage_profile
        assert weapon.character_classes
        assert weapon.mastery_stats


def test_weapon_catalog_summary() -> None:
    summary = weapon_class_summary()
    assert summary["weapon_classes"] == 23
    assert summary["character_classes"] == len(CLASS_WEAPON_PROFICIENCIES)
    assert summary["proficiency_links"] > 23
