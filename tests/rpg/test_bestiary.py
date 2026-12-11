import random

import pytest

from pqcli.rpg.bestiary import (
    BOSS_CATALOG, CREATURE_CATALOG, EliteAffix, REGION_CATALOG, ArchbossEvent,
    BossScale, bestiary_summary, eligible_bosses, scale_boss, spawn_region,
)


def test_bestiary_catalogs_and_archbosses():
    summary = bestiary_summary()
    assert summary["creatures"] >= 25
    assert summary["bosses"] >= 10
    assert summary["archbosses"] >= 3
    assert summary["regions"] >= 7
    assert all(b.mechanics and b.phases for b in BOSS_CATALOG.values())
    assert all(b.scale == BossScale.ARCHBOSS for b in BOSS_CATALOG.values()
               if "archboss" in b.tags)


def test_region_spawns_are_seeded_and_valid():
    first = spawn_region("greenwake", level=10, budget=8, rng=random.Random(7))
    second = spawn_region("greenwake", level=10, budget=8, rng=random.Random(7))
    assert first == second
    assert len(first) == 8
    assert all(creature.id in CREATURE_CATALOG and count >= 1
               for creature, count, _ in first)


def test_region_level_and_budget_validation():
    with pytest.raises(ValueError):
        spawn_region("greenwake", level=99)
    with pytest.raises(ValueError):
        spawn_region("greenwake", level=5, budget=0)


def test_elite_affixes_are_known():
    for region in REGION_CATALOG.values():
        for rule in region.spawn_rules:
            assert rule.creature_id in CREATURE_CATALOG
            assert rule.weight > 0
    assert len(EliteAffix) >= 10


def test_boss_scaling_increases_for_larger_groups_and_difficulty():
    small = scale_boss("crownless_ascendant", party_size=10, player_level=100)
    large = scale_boss("crownless_ascendant", party_size=50, player_level=100)
    hard = scale_boss("crownless_ascendant", party_size=50, player_level=100,
                      difficulty=2)
    assert large["health"] > small["health"]
    assert hard["health"] == pytest.approx(large["health"] * 2)
    assert hard["damage"] == pytest.approx(large["damage"] * 2)


def test_boss_unlock_by_region_and_level():
    assert eligible_bosses("nullreach", 100)
    assert not eligible_bosses("nullreach", 20)


def test_archboss_event_window_and_contribution():
    event = ArchbossEvent("crownless_ascendant", "world-1", scheduled_at=100)
    assert not event.join("p1", now=99)
    assert event.join("p1", now=100)
    event.record_contribution("p1", 250)
    assert event.contribution["p1"] == 250
    with pytest.raises(ValueError):
        event.record_contribution("p2", 1)
    event.close(now=100 + event.window_seconds)
    assert event.state == "completed"


def test_all_region_refs_resolve():
    for region in REGION_CATALOG.values():
        for rule in region.spawn_rules:
            assert rule.creature_id in CREATURE_CATALOG
        for boss_id in region.boss_ids:
            assert boss_id in BOSS_CATALOG
