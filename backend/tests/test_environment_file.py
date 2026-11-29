import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.core import config


class EnvironmentFileTests(unittest.TestCase):
    def test_bom_quotes_and_explicitly_empty_environment_values(self):
        with tempfile.TemporaryDirectory() as directory:
            env_path = Path(directory) / ".env"
            env_path.write_text(
                "BOM_TEST=yes\nPRESERVED=file-value\nQUOTED=\"'literal'\"\n",
                encoding="utf-8-sig",
            )
            with patch.object(config, "ENV_PATH", env_path), patch.dict(os.environ, {"PRESERVED": ""}, clear=True):
                config.load_env_file()
                self.assertEqual(os.environ["PRESERVED"], "")
                self.assertEqual(os.environ["QUOTED"], "'literal'")
                self.assertEqual(os.environ["BOM_TEST"], "yes")
