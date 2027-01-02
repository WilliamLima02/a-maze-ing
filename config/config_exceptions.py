# ----------------------------------------------------------------
# Base configuration exception
# ----------------------------------------------------------------

class ConfigError(Exception):
    """Base exception for all configuration-related errors."""


# ----------------------------------------------------------------
# Configuration structure errors
# ----------------------------------------------------------------

class ConfigDuplicateKeyError(ConfigError):
    """Raised when a configuration key appears more than once."""

    def __init__(self, key: str, line_number: int) -> None:
        self.key = key
        self.line_number = line_number

        super().__init__(
            f"Duplicate configuration key '{key}' at line {line_number}"
        )


class ConfigUnknownKeyError(ConfigError):
    """Raised when an unrecognized configuration key is found."""

    def __init__(self, key: str, line_number: int) -> None:
        self.key = key
        self.line_number = line_number

        super().__init__(
            f"Unknown configuration key '{key}' at line {line_number}"
        )


class ConfigMissingKeyError(ConfigError):
    """Raised when one or more required configuration keys are missing."""

    def __init__(self, missing_keys: set[str]) -> None:
        self.missing_keys = missing_keys

        keys = ", ".join(sorted(missing_keys))

        super().__init__(
            f"Missing required configuration keys: {keys}"
        )


# ----------------------------------------------------------------
# Configuration value errors
# ----------------------------------------------------------------

class ConfigInvalidValueError(ConfigError):
    """Raised when a configuration value has an invalid format or type."""

    def __init__(self, key: str, value: str, line_number: int) -> None:
        self.key = key
        self.value = value
        self.line_number = line_number

        super().__init__(
            f"Invalid value '{value}' for '{key}' at line {line_number}"
        )


# ----------------------------------------------------------------
# Maze dimensions and coordinate errors
# ----------------------------------------------------------------

class ConfigInvalidDimensionsError(ConfigError):
    """Raised when the maze dimensions are invalid."""

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height

        super().__init__(
            f"Invalid maze dimensions: width={width}, height={height}"
        )


class ConfigInvalidCoordinatesError(ConfigError):
    """Raised when coordinates are outside the maze boundaries."""

    def __init__(
        self,
        key: str,
        value: str,
        line_number: int,
        width: int,
        height: int
    ) -> None:
        self.key = key
        self.value = value
        self.line_number = line_number
        self.width = width
        self.height = height

        super().__init__(
            f"Coordinates '{value}' for '{key}' are outside "
            f"maze boundaries ({width}x{height}) at line {line_number}"
        )


class ConfigSameEntryExitError(ConfigError):
    """Raised when entry and exit refer to the same maze coordinate."""

    def __init__(self, coordinates: tuple[int, int]) -> None:
        self.coordinates = coordinates

        super().__init__(
            f"Entry and exit cannot be the same coordinate: {coordinates}"
        )
