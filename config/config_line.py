from dataclasses import dataclass


# Represents a single configuration entry read from the file.
@dataclass(frozen=True)
class ConfigLine:
    """Store a configuration key, its value and its original line number."""

    key: str
    value: str
    line_number: int