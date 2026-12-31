"""管理スクリプトの起動時に Python の最低要件を検査する。"""
import subprocess
import sys
import unittest
from pathlib import Path


class RuntimeTests(unittest.TestCase):
    def test_unsupported_python(self):
        scripts = Path(__file__).resolve().parents[2] / "scripts"
        for name in ("meta.py", "dispatch.py", "worker_exec.py", "collect-diff.py",
                     "check_ai_policy.py", "update_repository_status.py"):
            with self.subTest(name=name):
                result = subprocess.run(
                    [sys.executable, "-c",
                     "import runpy, sys; from pathlib import Path; "
                     "sys.path.insert(0, str(Path(sys.argv[1]).parent)); "
                     "sys.version_info = (3, 11, 0); "
                     "runpy.run_path(sys.argv[1], run_name='__main__')", str(scripts / name)],
                    capture_output=True, text=True, check=False,
                )
                self.assertEqual(result.returncode, 50, result.stderr)
                self.assertIn("Python 3.12", result.stderr)
