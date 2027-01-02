from .config_model import Config
from .config_line import ConfigLine
from .config_exceptions import (
    ConfigDuplicateKeyError,
    ConfigUnknownKeyError,
    ConfigMissingKeyError,
    ConfigInvalidValueError,
    ConfigInvalidDimensionsError,
    ConfigInvalidCoordinatesError,
    ConfigSameEntryExitError
)


# Configuration keys accepted by the application.
ALLOWED_KEYS: set[str] = {
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT",
}

# Configuration keys that must be present in the file.
REQUIRED_KEYS: set[str] = {
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT",
}


# ----------------------------------------------------------------
# General configuration validation
# ----------------------------------------------------------------

def validate_duplicates(configs: list[ConfigLine]) -> None:
    """Check that no configuration key appears more than once."""

    seen: set[str] = set()

    for config in configs:
        if config.key in seen:
            raise ConfigDuplicateKeyError(config.key, config.line_number)

        seen.add(config.key)


def validate_keys(configs: list[ConfigLine]) -> None:
    """Check that every configuration key is recognized."""

    for config in configs:
        if config.key not in ALLOWED_KEYS:
            raise ConfigUnknownKeyError(config.key, config.line_number)


def validate_required_keys(configs: list[ConfigLine]) -> None:
    """Check that all mandatory configuration keys are present."""

    all_keys: set[str] = set()

    for config in configs:
        all_keys.add(config.key)

    missing_keys: set[str] = REQUIRED_KEYS.difference(all_keys)

    if missing_keys:
        raise ConfigMissingKeyError(missing_keys)


# ----------------------------------------------------------------
# Value conversion
# ----------------------------------------------------------------

def convert_integer(value: str, key: str, line_number: int) -> int:
    """Convert a configuration string into an integer."""

    try:
        return int(value)
    except ValueError as error:
        raise ConfigInvalidValueError(key, value, line_number) from error


def convert_coordinates(
    value: str,
    key: str,
    line_number: int
) -> tuple[int, int]:
    """Convert a coordinate string into an (x, y) tuple."""

    coordinates: list[str] = value.split(",")

    if len(coordinates) != 2:
        raise ConfigInvalidValueError(key, value, line_number)

    x = convert_integer(coordinates[0], key, line_number)
    y = convert_integer(coordinates[1], key, line_number)

    return x, y


def convert_boolean(value: str, key: str, line_number: int) -> bool:
    """Convert a configuration string into a boolean."""

    normalized: str = value.lower()

    if normalized == "true":
        return True

    if normalized == "false":
        return False

    raise ConfigInvalidValueError(key, value, line_number)


# ----------------------------------------------------------------
# Configuration value extraction
# ----------------------------------------------------------------

def extract_dimensions(configs: list[ConfigLine]) -> tuple[int, int]:
    """Extract and convert the maze width and height."""

    width: int = 0
    height: int = 0

    for config in configs:
        if config.key == "WIDTH":
            width = convert_integer(
                config.value,
                config.key,
                config.line_number
            )

        if config.key == "HEIGHT":
            height = convert_integer(
                config.value,
                config.key,
                config.line_number
            )

    return width, height


def extract_entry_exit(
    configs: list[ConfigLine]
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Extract and convert the entry and exit coordinates."""

    entry: tuple[int, int]
    exit: tuple[int, int]

    for config in configs:
        if config.key == "ENTRY":
            entry = convert_coordinates(
                config.value,
                config.key,
                config.line_number
            )

        elif config.key == "EXIT":
            exit = convert_coordinates(
                config.value,
                config.key,
                config.line_number
            )

    return entry, exit


def extract_output_file(configs: list[ConfigLine]) -> str:
    """Extract the output file path from the configuration."""

    for config in configs:
        if config.key == "OUTPUT_FILE":
            if not config.value.strip():
                raise ConfigInvalidValueError(
                    config.key,
                    config.value,
                    config.line_number
                )

            return config.value


def extract_perfect(configs: list[ConfigLine]) -> bool:
    """Extract and convert the PERFECT setting."""

    for config in configs:
        if config.key == "PERFECT":
            if not config.value.strip():
                raise ConfigInvalidValueError(
                    config.key,
                    config.value,
                    config.line_number
                )

            return convert_boolean(
                config.value,
                config.key,
                config.line_number
            )


# ----------------------------------------------------------------
# Specific configuration validation
# ----------------------------------------------------------------

def validate_dimensions(width: int, height: int) -> None:
    """Check that the maze dimensions are positive."""

    if width < 1 or height < 1:
        raise ConfigInvalidDimensionsError(width, height)


def validate_coordinates(
    coordinates: tuple[int, int],
    width: int,
    height: int,
    key: str,
    value: str,
    line_number: int
) -> None:
    """Check that coordinates are inside the maze boundaries."""

    x, y = coordinates

    if x < 0 or x >= width or y < 0 or y >= height:
        raise ConfigInvalidCoordinatesError(
            key,
            value,
            line_number,
            width,
            height
        )


def validate_entry_exit(
    entry: tuple[int, int],
    exit: tuple[int, int]
) -> None:
    """Check that entry and exit are different coordinates."""

    if entry == exit:
        raise ConfigSameEntryExitError(entry)


# ----------------------------------------------------------------
# Main configuration validation
# ----------------------------------------------------------------

def validate_config(configs: list[ConfigLine]) -> Config:
    """Validate the configuration and build the final Config object."""

    # Validate the configuration structure.
    validate_duplicates(configs)
    validate_keys(configs)
    validate_required_keys(configs)

    # Extract and validate the maze dimensions.
    width, height = extract_dimensions(configs)
    validate_dimensions(width, height)

    # Extract and validate the entry and exit coordinates.
    entry, exit = extract_entry_exit(configs)

    for config in configs:
        if config.key == "ENTRY":
            validate_coordinates(
                entry, width, height,
                config.key, config.value, config.line_number
            )

        elif config.key == "EXIT":
            validate_coordinates(
                exit, width, height,
                config.key, config.value, config.line_number
            )

    validate_entry_exit(entry, exit)

    # Extract the remaining configuration values.
    output_file_name: str = extract_output_file(configs)
    perfect = extract_perfect(configs)

    # Build and return the validated configuration.
    return Config(
        width,
        height,
        entry,
        exit,
        output_file_name,
        perfect
    )
