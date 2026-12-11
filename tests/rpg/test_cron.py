from pqcli.rpg.server.cron import Job


def test_job_runs_immediately_then_waits_for_interval() -> None:
    calls: list[str] = []
    job = Job("test", 10, lambda: calls.append("run"))
    assert job.tick(100.0) is True
    assert job.tick(105.0) is False
    assert job.tick(110.0) is True
    assert calls == ["run", "run"]


def test_job_rejects_nonpositive_interval() -> None:
    try:
        Job("bad", 0, lambda: None)
    except ValueError as exc:
        assert "positive" in str(exc)
    else:
        raise AssertionError("expected invalid interval error")
