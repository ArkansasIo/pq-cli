from __future__ import annotations

import json
from typing import Any

from pqcli.rpg.database.mysql import MySQLCharacterStore


class Cursor:
    def __init__(self, row: Any = None) -> None:
        self.row, self.calls = row, []

    def execute(self, operation: str, params: tuple[Any, ...] = ()) -> None:
        self.calls.append((operation, params))

    def fetchone(self) -> Any:
        return self.row

    def close(self) -> None:
        pass


class Connection:
    def __init__(self, row: Any = None) -> None:
        self.c = Cursor(row)
        self.commits = 0
        self.rollbacks = 0

    def cursor(self) -> Cursor:
        return self.c

    def commit(self) -> None:
        self.commits += 1

    def rollback(self) -> None:
        self.rollbacks += 1


def test_mysql_put_uses_parameters_and_commits() -> None:
    db = Connection()
    MySQLCharacterStore(db).put(
        "char-1",
        {
            "account_id": "acct-1",
            "name": "Hero",
            "race": "human",
            "class_id": "warrior",
            "level": 12,
            "xp": 900,
        },
    )
    assert db.commits == 1
    assert db.c.calls[0][1][0:3] == ("char-1", "acct-1", "Hero")
    assert json.loads(db.c.calls[0][1][-1])["level"] == 12


def test_mysql_get_decodes_json_payload() -> None:
    db = Connection(('{"name":"Hero","level":9}',))
    assert MySQLCharacterStore(db).get("char-1") == {
        "name": "Hero",
        "level": 9,
    }


def test_mysql_get_missing_character() -> None:
    assert MySQLCharacterStore(Connection()).get("missing") is None
