# JSON Config Loader SDK

A lightweight, zero-dependency Python library for loading, validating, and managing hierarchical JSON configuration files with environment variable overrides and dot-notation access.

## Features
- **Hierarchical JSON Loading**: Load nested configuration files cleanly.
- **Environment Variable Overrides**: Automatically override configurations using environment variables with custom prefixes (e.g., `APP_DATABASE__PORT=5432`).
- **Dot-Notation Access**: Access nested config keys as attributes (`config.database.host`).
- **Zero External Dependencies**: Pure Python standard library.

## Installation
```bash
pip install .
```

## Quick Start
```python
from json_config.loader import ConfigManager

# Load from file and env vars
config = ConfigManager("config.json", env_prefix="APP_")

# Access values
host = config.get("database.host", "localhost")
port = config.config.database.port
```
