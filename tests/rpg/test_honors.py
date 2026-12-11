import pytest

from pqcli.rpg.honors import (
    ADVENTURER_RANKS, ARENA_RANKS, GUILD_RANKS, PROFESSION_RANKS,
    HonorProgress, RankTrack, RANK_CATALOG, TITLE_CATALOG,
)


def test_rank_tracks_have_expected_ladders_and_starting_ranks():
    assert len(ADVENTURER_RANKS) == 13
    assert len(ARENA_RANKS) == 10
    assert len(GUILD_RANKS) == 7
    assert len(PROFESSION_RANKS) == 7
    progress = HonorProgress()
    assert progress.rank(RankTrack.ADVENTURER).name == "Unranked"
    assert progress.rank(RankTrack.ARENA).name == "Unrated"


def test_rank_points_promote_without_cross_track_contamination():
    progress = HonorProgress()
    progress.add_points(RankTrack.ADVENTURER, 450)
    progress.add_points(RankTrack.ARENA, 750)
    assert progress.rank(RankTrack.ADVENTURER).name == "Veteran"
    assert progress.rank(RankTrack.ARENA).name == "Gold"
    assert progress.points(RankTrack.GUILD) == 0


def test_rank_points_reject_negative_awards():
    with pytest.raises(ValueError):
        HonorProgress().add_points(RankTrack.GUILD, -1)


def test_title_unlocks_require_all_metrics_and_are_idempotent():
    progress = HonorProgress()
    assert progress.unlock_eligible_titles({"level": 10}) == ("the-awakened",)
    assert progress.unlock_eligible_titles({"level": 10}) == ()
    assert "the-veteran" not in progress.unlocked_titles
    unlocked = progress.unlock_eligible_titles({"level": 720, "dungeons_cleared": 100})
    assert "aelorian-ascendant" in unlocked
    assert "deep-delver" in unlocked


def test_titles_must_be_unlocked_before_equipping():
    progress = HonorProgress()
    with pytest.raises(ValueError):
        progress.equip_title("godforged")
    progress.unlock_eligible_titles({"level": 600})
    progress.equip_title("godforged")
    assert progress.active_title.name == "Godforged"
    progress.equip_title(None)
    assert progress.active_title is None


def test_catalog_ids_are_unique():
    assert len({r.id for r in RANK_CATALOG}) == len(RANK_CATALOG)
    assert len({t.id for t in TITLE_CATALOG}) == len(TITLE_CATALOG)
    assert len(TITLE_CATALOG) >= 30
