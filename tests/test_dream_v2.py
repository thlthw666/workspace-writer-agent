import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "dream_v2.py"
spec = importlib.util.spec_from_file_location("dream_v2", MODULE_PATH)
dream_v2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dream_v2)


class DreamV2WorkspaceResolutionTests(unittest.TestCase):
    def test_get_recent_log_uses_explicit_workspace_and_date(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            workspace = Path(tmpdir)
            memory_dir = workspace / "memory"
            memory_dir.mkdir(parents=True, exist_ok=True)
            log_path = memory_dir / "2026-04-02.md"
            log_path.write_text("writer heartbeat log", encoding="utf-8")

            content = dream_v2.get_recent_log(
                log_date="2026-04-02",
                workspace=str(workspace),
            )

            self.assertEqual(content, "writer heartbeat log")


if __name__ == "__main__":
    unittest.main()
