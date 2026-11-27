from pqcli.rpg.stat_framework import (
    HARD_CAPS,
    CoreAttribute,
    ResourceBars,
    ResourceId,
    Resistances,
    StatBlock,
    SubStatId,
    damage_taken,
    hit_chance,
    mitigation,
    power_units,
)
from pqcli.rpg.enums import DamageType


def test_master_core_attribute_vocabulary_is_available() -> None:
    assert {item.value for item in CoreAttribute} == {
        "str", "dex", "con", "int", "wis", "vit", "spi", "lck", "wil", "cha"
    }


def test_stat_block_recomputes_attributes_and_resources() -> None:
    block = StatBlock(level=10)
    block.recompute()
    assert block.sub.get(SubStatId.PHYSICAL_POWER) > 0
    assert block.resources.maxima["hp"] > 0
    assert block.resources.maxima["mp"] > 0


def test_resource_bars_support_multiple_resource_types() -> None:
    bars = ResourceBars()
    bars.set_max(ResourceId.HP, 100)
    bars.set_max(ResourceId.AETHER, 40)
    bars.restore(ResourceId.HP, 100)
    bars.restore(ResourceId.AETHER, 25)
    assert bars.spend(ResourceId.AETHER, 10)
    assert bars.get(ResourceId.AETHER) == 15


def test_damage_formulas_and_resistance_immunity() -> None:
    assert 0.05 <= hit_chance(100, 100) <= 0.95
    assert mitigation(100, 10) > 0
    assert damage_taken(100, 0, 0.25, 1) == 75
    resist = Resistances(immunity={DamageType.FIRE})
    assert resist.apply(100, DamageType.FIRE) == 0


def test_pvp_caps_and_item_power_are_configured() -> None:
    assert HARD_CAPS[SubStatId.CRIT_CHANCE].for_context(True) == 0.40
    assert power_units({"strength": 10}) > 0
