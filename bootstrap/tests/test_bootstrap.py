import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "bootstrap.py"
TEMP_ROOT = Path(__file__).resolve().parent


class BootstrapTest(unittest.TestCase):
    def run_cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *arguments],
            check=False,
            capture_output=True,
            text=True,
        )

    def test_lists_profiles(self) -> None:
        result = self.run_cli("--list-profiles")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("react-web:", result.stdout)

    def test_materializes_only_requested_agent_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory(dir=TEMP_ROOT) as directory:
            target = Path(directory)
            arguments = (
                "--profile",
                "react-web",
                "--target",
                str(target),
                "--agents",
                "cursor",
            )

            first = self.run_cli(*arguments)
            second = self.run_cli(*arguments)

            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertTrue(
                (target / ".cursor/skills/react-ui/SKILL.md").is_file()
            )
            self.assertTrue(
                (target / ".cursor/skills/headroom/SKILL.md").is_file()
            )
            self.assertFalse((target / ".claude").exists())
            manifest = json.loads(
                (target / ".developer-ai/manifest.json").read_text()
            )
            self.assertEqual(manifest["agents"], ["cursor"])
            self.assertIn("headroom", manifest["required_skills"])
            self.assertIn("headroom", manifest["skills"])
            self.assertTrue(
                (
                    target / ".developer-ai/standards/tooling/INDEX.md"
                ).is_file()
            )
            self.assertIn("0 cambios aplicados", second.stdout)

    def test_dry_run_does_not_create_target(self) -> None:
        with tempfile.TemporaryDirectory(dir=TEMP_ROOT) as directory:
            target = Path(directory) / "new-project"

            result = self.run_cli(
                "--profile",
                "react-web",
                "--target",
                str(target),
                "--dry-run",
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse(target.exists())

    def test_refuses_to_overwrite_existing_file(self) -> None:
        with tempfile.TemporaryDirectory(dir=TEMP_ROOT) as directory:
            target = Path(directory)
            agents_file = target / "AGENTS.md"
            agents_file.write_text("project-specific\n")

            result = self.run_cli(
                "--profile", "react-web", "--target", str(target)
            )

            self.assertEqual(result.returncode, 1)
            self.assertEqual(agents_file.read_text(), "project-specific\n")
            self.assertFalse((target / ".developer-ai").exists())


if __name__ == "__main__":
    unittest.main()
