"""Compatibility helpers for the supported Python versions."""

from enum import Enum

try:
    from enum import StrEnum as StrEnum
except ImportError:  # Python 3.10
    class StrEnum(str, Enum):
        """String enum backport with Python 3.11-style string conversion."""

        def __str__(self) -> str:
            return str(self.value)
