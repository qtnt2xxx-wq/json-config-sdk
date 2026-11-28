import os
import json

class DotDict(dict):
    """A dictionary that supports dot notation access."""
    def __getattr__(self, item):
        try:
            val = self[item]
            if isinstance(val, dict) and not isinstance(val, DotDict):
                val = DotDict(val)
                self[item] = val
            return val
        except KeyError as e:
            raise AttributeError(f"Config key not found: {e}")

    def __setattr__(self, key, value):
        self[key] = value

class ConfigManager:
    def __init__(self, filepath=None, env_prefix="APP_"):
        self.env_prefix = env_prefix
        self._data = DotDict()
        if filepath and os.path.exists(filepath):
            self.load_file(filepath)
        self.load_env()

    def load_file(self, filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = json.load(f)
            self._recursive_update(self._data, content)

    def _recursive_update(self, base_dict, update_dict):
        for k, v in update_dict.items():
            if isinstance(v, dict):
                if k not in base_dict or not isinstance(base_dict[k], dict):
                    base_dict[k] = {}
                self._recursive_update(base_dict[k], v)
            else:
                base_dict[k] = v

    def load_env(self):
        prefix_len = len(self.env_prefix)
        for env_key, env_val in os.environ.items():
            if env_key.startswith(self.env_prefix):
                parts = env_key[prefix_len:].lower().split('__')
                curr = self._data
                for part in parts[:-1]:
                    if part not in curr or not isinstance(curr[part], dict):
                        curr[part] = {}
                    curr = curr[part]
                # Try parsing JSON values (numbers, booleans, lists)
                try:
                    parsed_val = json.loads(env_val)
                except json.JSONDecodeError:
                    parsed_val = env_val
                curr[parts[-1]] = parsed_val

    def get(self, path, default=None):
        parts = path.split('.')
        curr = self._data
        for part in parts:
            if isinstance(curr, dict) and part in curr:
                curr = curr[part]
            else:
                return default
        return DotDict(curr) if isinstance(curr, dict) else curr

    @property
    def config(self):
        return DotDict(self._data)
