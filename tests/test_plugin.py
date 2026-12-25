"""Structure checks for the public plugin."""

from __future__ import annotations

import json
import re
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "plugin" / "skills"
EXPECTED = {
    "resume-full-review", "resume-bullet-coach", "behavioral-story-coach", "oa-drill",
    "coding-interview-prep", "design-interview-prep", "company-interview-brief",
}


def frontmatter(path: Path) -> dict[str, str]:
    block = path.read_text(encoding="utf-8").split("---\n")[1]
    return dict(line.split(": ", 1) for line in block.strip().splitlines())


class PluginTest(unittest.TestCase):
    def test_no_case_insensitive_collisions_in_git(self) -> None:
        tracked = subprocess.run(
            ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout.splitlines()
        lowered = [p.lower() for p in tracked]
        self.assertEqual([], sorted({p for p in lowered if lowered.count(p) > 1}))

    def test_only_the_flagship_skills_ship(self) -> None:
        self.assertEqual(EXPECTED, {p.name for p in SKILLS.iterdir() if p.is_dir()})

    def test_frontmatter_fits_claude_code_and_claude_ai(self) -> None:
        for name in EXPECTED:
            meta = frontmatter(SKILLS / name / "SKILL.md")
            with self.subTest(skill=name):
                self.assertEqual({"name", "description"}, set(meta))
                self.assertEqual(name, meta["name"])
                self.assertTrue(meta["description"].startswith("Use when"))
                self.assertLessEqual(len(meta["description"]), 1024)

    def test_live_test_rule_is_in_the_description(self) -> None:
        """A rule only in the body does nothing when the skill does not load."""
        for name in ("oa-drill", "coding-interview-prep", "design-interview-prep"):
            with self.subTest(skill=name):
                self.assertIn("ALWAYS load this skill before replying", frontmatter(SKILLS / name / "SKILL.md")["description"])

    def test_referenced_files_exist(self) -> None:
        for name in EXPECTED:
            body = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
            for ref in re.findall(r"(?:references/[\w-]+\.md|scripts/\w+\.py)", body):
                with self.subTest(skill=name, ref=ref):
                    self.assertTrue((SKILLS / name / ref).is_file())

    def test_skills_do_not_advertise(self) -> None:
        for path in SKILLS.rglob("*.md"):
            self.assertNotIn("pathwise", path.read_text(encoding="utf-8").lower(), str(path))

    def test_manifest_names_agree(self) -> None:
        plugin = json.loads((ROOT / "plugin/.claude-plugin/plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])
        self.assertEqual("./plugin", market["plugins"][0]["source"])

    def test_zips_have_the_skill_folder_at_the_root(self) -> None:
        with tempfile.TemporaryDirectory() as out:
            subprocess.run(["python3", str(ROOT / "scripts/build_zips.py"), "--out", out], check=True)
            for name in EXPECTED:
                with zipfile.ZipFile(Path(out) / f"{name}.zip") as archive:
                    names = archive.namelist()
                shipped = {f"{name}/{p.relative_to(SKILLS / name).as_posix()}" for p in (SKILLS / name).rglob("*.*")}
                self.assertEqual(shipped, set(names))
                self.assertTrue(all(n.startswith(f"{name}/") for n in names))


if __name__ == "__main__":
    unittest.main()
