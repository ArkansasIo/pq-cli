from pqcli.rpg.development import (
    AFFIX_CATALOG, ARMY_UNIT_CATALOG, CLASS_CATALOG, EFFECT_CATALOG,
    SUBCLASS_CATALOG, TRAIT_CATALOG, Army, CharacterDevelopment, GearRoll,
    StatusController, catalog_summary,
)


def test_catalogs_are_populated_and_subclasses_match_classes():
    assert len(CLASS_CATALOG) >= 10
    assert len(SUBCLASS_CATALOG) == len(CLASS_CATALOG) * 3
    assert len(TRAIT_CATALOG) >= 8
    assert len(AFFIX_CATALOG) >= 8
    assert len(EFFECT_CATALOG) >= 12
    assert len(ARMY_UNIT_CATALOG) >= 6


def test_level_up_allocation_and_trait_prerequisites():
    hero = CharacterDevelopment()
    assert hero.level_up(2) == 2
    assert hero.unspent_attribute_points == 10
    hero.allocate("strength", 4)
    assert hero.attributes.strength == 14
    assert hero.unspent_attribute_points == 6
    try:
        hero.traits.invest("unyielding")
    except ValueError:
        pass
    else:
        raise AssertionError("Trait prerequisites should be enforced")
    hero.traits.invest("iron_vitality")
    assert hero.traits.invest("unyielding") == 1


def test_gear_affixes_and_subclass_validation():
    gear = GearRoll("iron_sword", "weapon")
    gear.add_affix("keen")
    assert gear.stat_bonuses()["crit_chance"] > 0
    try:
        gear.add_affix("fortified")
    except ValueError:
        pass
    else:
        raise AssertionError("Armor affix should not roll on a weapon")
    hero = CharacterDevelopment()
    hero.change_subclass("berserker")
    try:
        hero.change_subclass("oracle")
    except ValueError:
        pass
    else:
        raise AssertionError("Subclass from another class should be rejected")


def test_status_effect_stacking_and_cc_diminishing_returns():
    statuses = StatusController()
    assert statuses.apply("burning")
    assert statuses.apply("burning")
    assert statuses.active["burning"].stacks == 2
    assert statuses.apply("stun")
    assert statuses.apply("stun")
    assert statuses.apply("stun")
    assert not statuses.apply("stun")


def test_army_upkeep_strength_and_casualties():
    army = Army("Northwatch", commander_charisma=15)
    army.add_units("militia", 100)
    army.add_units("ranger_company", 20)
    assert army.upkeep_per_day() == 140
    assert army.combat_power() > 0
    assert army.casualties({"militia": 12}) == 12
    assert next(u for u in army.units if u.unit_id == "militia").count == 88


def test_summary_reports_all_systems():
    summary = catalog_summary()
    assert summary["classes"] == 12
    assert summary["subclasses"] == 36
