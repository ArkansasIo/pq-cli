from pqcli.rpg.endgame_content import (
    DUNGEON_AFFIX_CATALOG, DUNGEON_CATALOG, ENDGAME_ACTIVITY_CATALOG,
    RAID_CATALOG, DungeonMode, dungeon_bosses, get_dungeon, get_raid,
    mythic_plus_affixes, raid_bosses, validate_endgame_catalogs,
)


def test_original_dungeon_and_raid_catalogs_are_complete_and_valid():
    assert len(DUNGEON_CATALOG) == 90
    assert len({dungeon.id for dungeon in DUNGEON_CATALOG}) == 90
    assert sum(len(dungeon.bosses) for dungeon in DUNGEON_CATALOG) == 270
    assert all(len(dungeon.modes) >= 5 for dungeon in DUNGEON_CATALOG)
    assert len(RAID_CATALOG) >= 4
    assert validate_endgame_catalogs() == []
    assert all(len(dungeon.bosses) >= 3 for dungeon in DUNGEON_CATALOG)
    assert all(sum(len(wing.bosses) for wing in raid.wings) >= 6 for raid in RAID_CATALOG)


def test_dungeon_and_raid_lookup():
    dungeon = get_dungeon("drowned-archive")
    raid = get_raid("eclipse-of-axioms")
    assert dungeon is not None and dungeon.party_size == 5
    assert DungeonMode.MYTHIC_PLUS in dungeon.modes
    assert len(dungeon_bosses("drowned-archive")) == 3
    assert raid is not None and raid.group_max == 20
    assert len(raid_bosses("eclipse-of-axioms")) == 6
    assert get_dungeon("missing") is None
    assert get_raid("missing") is None


def test_mythic_plus_affixes_are_deterministic_and_bounded():
    assert mythic_plus_affixes(1) == ()
    assert len(mythic_plus_affixes(2)) == 1
    assert len(mythic_plus_affixes(20)) == 4
    assert all(affix in DUNGEON_AFFIX_CATALOG for affix in mythic_plus_affixes(20))


def test_mmo_and_arpg_endgame_activity_catalog():
    ids = {activity.id for activity in ENDGAME_ACTIVITY_CATALOG}
    assert {"archboss-incursion", "boonstone-conflict", "guild-castle-siege"} <= ids
    assert {"nightmare-seal-delves", "whisper-contracts", "helltide-surge",
            "infernal-gauntlet", "pinnacle-depths", "echoed-primordials"} <= ids



def test_ninety_dungeon_catalog_spans_all_nine_world_tiers():
    assert {dungeon.unlock_tier for dungeon in DUNGEON_CATALOG} == set(range(1, 10))
    assert min(dungeon.level_min for dungeon in DUNGEON_CATALOG) == 1
    assert max(dungeon.level_max for dungeon in DUNGEON_CATALOG) == 720
    assert len({boss.id for dungeon in DUNGEON_CATALOG for boss in dungeon.bosses}) == 270
    assert all(boss.mechanics for dungeon in DUNGEON_CATALOG for boss in dungeon.bosses)


def test_expansion_dungeon_lookup_and_five_player_party():
    dungeon = get_dungeon("voidreach-06")
    assert dungeon is not None
    assert dungeon.name == "Endless Meridian"
    assert dungeon.party_size == 5
    assert dungeon.unlock_tier == 9
