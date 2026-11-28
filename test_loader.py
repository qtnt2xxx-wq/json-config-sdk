import unittest
import os
import json
from json_config.loader import ConfigManager

class TestConfigManager(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_config.json"
        sample_data = {
            "app": {
                "name": "TestApp",
                "debug": False,
                "port": 8080
            }
        }
        with open(self.test_file, "w") as f:
            json.dump(sample_data, f)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_load_and_get(self):
        cm = ConfigManager(self.test_file)
        self.assertEqual(cm.get("app.name"), "TestApp")
        self.assertEqual(cm.get("app.port"), 8080)
        self.assertFalse(cm.get("app.debug"))
        self.assertEqual(cm.get("app.missing", "default"), "default")

    def test_dot_notation(self):
        cm = ConfigManager(self.test_file)
        self.assertEqual(cm.config.app.name, "TestApp")
        self.assertEqual(cm.config.app.port, 8080)

    def test_env_overrides(self):
        os.environ["APP_APP__PORT"] = "9090"
        os.environ["APP_APP__DEBUG"] = "true"
        os.environ["APP_APP__RATIO"] = "3.14"
        try:
            cm = ConfigManager(self.test_file, env_prefix="APP_")
            self.assertEqual(cm.get("app.port"), 9090)
            self.assertTrue(cm.get("app.debug"))
            self.assertEqual(cm.get("app.ratio"), 3.14)
        finally:
            os.environ.pop("APP_APP__PORT", None)
            os.environ.pop("APP_APP__DEBUG", None)
            os.environ.pop("APP_APP__RATIO", None)

if __name__ == "__main__":
    unittest.main()
