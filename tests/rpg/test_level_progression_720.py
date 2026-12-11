import pytest

from pqcli.rpg.progression import (
    LEVEL_BANDS,
    LEVEL_CAP,
    LEVEL_MILESTONES,
    Progression,
    get_level_band,
    get_level_milestone,
    xp_required,
)


def test_level_cap_and_twelve_progression_bands_cover_all_levels():
    assert LEVEL_CAP == 720
    assert len(LEVEL_BANDS) == 12
    assert LEVEL_BANDS[0].level_min == 1
    assert LEVEL_BANDS[-1].level_max == 720
    for level in range(1, LEVEL_CAP + 1):
        band = get_level_band(level)
        assert band.level_min <= level <= band.level_max


def test_level_band_boundaries_and_invalid_levels():
    assert get_level_band(1).band == 1
    assert get_level_band(60).band == 1
    assert get_level_band(61).band == 2
    assert get_level_band(720).band == 12
    with pytest.raises(ValueError):
        get_level_band(0)
    with pytest.raises(ValueError):
        get_level_band(721)


def test_level_milestones_are_ordered_and_level_720_is_capstone():
    assert [m.level for m in LEVEL_MILESTONES] == sorted(m.level for m in LEVEL_MILESTONES)
    assert get_level_milestone(720).title == "Aelorian Ascendant"
    assert get_level_milestone(719) is None
    with pytest.raises(ValueError):
        get_level_milestone(721)


def test_xp_progress_reports_current_level_and_next_level_requirement():
    progression = Progression()
    assert progression.level_band.band == 1
    assert progression.xp_into_level == 0
    assert progression.xp_for_next_level == xp_required(2)
    assert progression.xp_to_next == xp_required(2)
    assert progression.level_progress == 0.0
    progression.grant_xp(xp_required(2) // 2)
    assert progression.level == 1
    assert 0.0 < progression.level_progress < 1.0
    progression.grant_xp(xp_required(2) - progression.xp)
    assert progression.level == 2
    assert progression.xp_into_level == 0


def test_level_720_has_no_remaining_xp_requirement():
    progression = Progression(level=LEVEL_CAP, xp=xp_required(LEVEL_CAP))
    assert progression.xp_to_next == 0
    assert progression.xp_for_next_level == 0
    assert progression.level_progress == 1.0
    assert progression.grant_xp(100000) == 0
