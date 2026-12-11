import pytest
from pqcli.rpg.fortress_events import FORTRESS_EVENTS, ObjectiveProgress, event_for_floor

def test_event_catalog_and_floor_mapping():
    assert len(FORTRESS_EVENTS) == 10
    assert event_for_floor(1).floor_min == 1
    assert event_for_floor(100).floor_max == 100
    with pytest.raises(ValueError):
        event_for_floor(101)

def test_objective_progress_is_capped_and_idempotent():
    progress = ObjectiveProgress("seal_rifts")
    assert not progress.advance(2, 3)
    assert progress.advance(2, 3)
    assert not progress.advance(1, 3)
    assert progress.count == 3
    with pytest.raises(ValueError):
        progress.advance(-1, 3)
