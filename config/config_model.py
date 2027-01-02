from dataclasses import dataclass


# Represents the final validated maze configuration.
@dataclass
class Config:
    """Store all validated parameters required to generate a maze."""

    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool