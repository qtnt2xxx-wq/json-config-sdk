import json
import os
from typing import Any, Dict, Optional

class DotDict(dict):
    """A dictionary that supports dot notation access."""
    def __getattr__(self, item: str) -> Any:
        try:
            value = self[item]
            if isinstance(value, dict) and not isinstance(value, DotDict):
                self[item] = DotDict(value)
            return self[item]
        except KeyError as e:
            raise AttributeError(f"'DotDict' object has no attribute '{item}'") from e

    def __setattr__(self, key: str, value: Any) -> None:
        self[key] = value

class ConfigManager:
    """Manages hierarchical JSON configurations with environment variable overrides."""
    def __init__(self, filepath: Optional[str] = None, env_prefix: str = "APP_"):
        self.env_prefix = env_prefix
        self._data: Dict[str, Any] = {}
        if filepath and os.path.exists(filepath):
            self.load_file(filepath)
        self.load_env_overrides()

    def load_file(self, filepath: str) -> None:
        with open(filepath, "r", encoding="utf-8") as f:
            self._data = json.load(f)

    def load_env_overrides(self) -> None:
        prefix = self.env_prefix.lower()
        for key, val in os.environ.items():
            if key.lower().startswith(prefix):
                config_key = key[len(prefix):]
                parts = config_key.lower().split("__")
                self._set_nested(self._data, parts, val)

    def _set_nested(self, d: dict, keys: list, value: str) -> None:
        for key in keys[:-1]:
            if key not in d or not isinstance(d[key], dict):
                d[key] = {}
            d = d[key]
        
        # Try casting value to int, float, or bool if applicable
        parsed_value: Any = value
        if value.lower() == "true":
            parsed_value = True
        elif value.lower() == "false":
            parsed_value = False
        else:
            try:
                if "." in value:
                    parsed_value = float(value)
                else:
                    parsed_value = int(value)
            except ValueError:
                pass
        
        d[keys[-1]] = parsed_value

    def get(self, path: str, default: Any = None) -> Any:
        parts = path.split(".")
        curr = self._data
        for p in parts:
            if isinstance(curr, dict) and p in curr:
                curr = curr[p]
            else:
                return default
        return curr

    @property
    def config(self) -> DotDict:
        return DotDict(self._data)
