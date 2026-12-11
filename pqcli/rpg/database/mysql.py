"""MySQL 8 DB-API repositories; mysql-connector-python is optional."""

from __future__ import annotations

import json
from typing import Any, Protocol


class CursorLike(Protocol):
    def execute(self, operation: str, params: tuple[Any, ...] = ()) -> Any: ...

    def fetchone(self) -> Any: ...

    def close(self) -> None: ...


class ConnectionLike(Protocol):
    def cursor(self) -> CursorLike: ...

    def commit(self) -> None: ...

    def rollback(self) -> None: ...


class MySQLCharacterStore:
    """Persistent character store using parameterized MySQL statements."""

    def __init__(self, connection: ConnectionLike) -> None:
        self.connection = connection

    def put(self, character_id: str, payload: dict[str, Any]) -> None:
        cursor = self.connection.cursor()
        try:
            cursor.execute(
                """INSERT INTO characters
                   (id, account_id, name, race_id, class_id, level, experience, data_json)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                   ON DUPLICATE KEY UPDATE name=VALUES(name), level=VALUES(level),
                   experience=VALUES(experience), data_json=VALUES(data_json)""",
                (
                    character_id,
                    str(payload["account_id"]),
                    str(payload["name"]),
                    str(payload.get("race", "human")),
                    str(payload.get("class_id", "warrior")),
                    int(payload.get("level", 1)),
                    int(payload.get("xp", 0)),
                    json.dumps(payload, separators=(",", ":")),
                ),
            )
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise
        finally:
            cursor.close()

    def get(self, character_id: str) -> dict[str, Any] | None:
        cursor = self.connection.cursor()
        try:
            cursor.execute(
                "SELECT data_json FROM characters WHERE id=%s", (character_id,)
            )
            row = cursor.fetchone()
            if row is None:
                return None
            value = row[0] if not isinstance(row, dict) else row["data_json"]
            return json.loads(value) if isinstance(value, str) else dict(value)
        finally:
            cursor.close()

    def delete(self, character_id: str) -> None:
        cursor = self.connection.cursor()
        try:
            cursor.execute(
                "DELETE FROM characters WHERE id=%s", (character_id,)
            )
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise
        finally:
            cursor.close()


class MySQLAccountRepository:
    """Account persistence; password hashes only, never plaintext passwords."""

    def __init__(self, connection: ConnectionLike) -> None:
        self.connection = connection

    def create(
        self, account_id: str, username: str, password_hash: str
    ) -> None:
        cursor = self.connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO accounts(id,username,password_hash) VALUES(%s,%s,%s)",
                (account_id, username, password_hash),
            )
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise
        finally:
            cursor.close()
