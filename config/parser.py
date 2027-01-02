from .config_line import ConfigLine
from .config_model import Config
from .validator import validate_config
from pathlib import Path


def parse_config_file(file_path: str) -> Config:
    """Parse and validate a maze configuration file."""

    configs: list[ConfigLine] = []

    with Path(file_path).open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            
            content: str = line.strip()
            if not content or content.startswith("#"):
                continue

            if "=" in content:
                key, value = content.split("=", 1)
            else:
                raise ValueError("Invalid configuration syntax")
                
            configs.append(ConfigLine(key.strip(), value.strip(), line_number))
    
    return validate_config(configs)
