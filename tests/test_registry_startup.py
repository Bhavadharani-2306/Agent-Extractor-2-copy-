from __future__ import annotations

import io
import tempfile
import unittest
from pathlib import Path

import app as app_module
from registry import MasterRegistry


class RegistryStartupTests(unittest.TestCase):
    def test_creates_registry_database_and_backups_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            registry_dir = Path(temp_dir) / "registry"

            registry, error = app_module._initialize_registry(registry_dir)

            self.assertIsNone(error)
            self.assertIsInstance(registry, MasterRegistry)
            self.assertTrue((registry_dir / "master_registry.sqlite3").is_file())
            self.assertTrue((registry_dir / "backups").is_dir())

    def test_unwritable_registry_falls_back_to_preview_matching(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            registry_dir = Path(temp_dir) / "not-a-directory"
            registry_dir.write_text("block directory creation", encoding="utf-8")
            registry, error = app_module._initialize_registry(registry_dir)
            original_registry = app_module.REGISTRY
            original_error = app_module.REGISTRY_ERROR
            app_module.REGISTRY = registry
            app_module.REGISTRY_ERROR = error

            try:
                client = app_module.app.test_client()
                page = client.get("/")
                self.assertIn(
                    f"Registry folder is not writable: {registry_dir}".encode(),
                    page.data,
                )
                self.assertIn(b"preview mode", page.data)

                inspected = client.post(
                    "/api/inspect",
                    data={
                        "file": (
                            io.BytesIO(
                                b"Agent Name\nACME LOGISTICS\nACME LOGISTICS INDIA\n"
                            ),
                            "agents.csv",
                        )
                    },
                    content_type="multipart/form-data",
                )
                self.assertEqual(inspected.status_code, 200, inspected.get_json())
                extracted = client.post(
                    "/api/extract",
                    json={
                        "file_id": inspected.get_json()["file_id"],
                        "agent_column": "Agent Name",
                        "preview_only": False,
                    },
                )
                self.assertEqual(extracted.status_code, 200, extracted.get_json())
                self.assertEqual(extracted.get_json()["registry"]["groups"], 0)
            finally:
                app_module.REGISTRY = original_registry
                app_module.REGISTRY_ERROR = original_error


if __name__ == "__main__":
    unittest.main()
