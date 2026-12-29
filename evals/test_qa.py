import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

from check import expected, grade, unique_keys

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "qa"


class Exercise(unittest.TestCase):
    def setUp(self):
        self.answers = {
            "A": dict(verdict="FAIL", missing=["R63"], duplicate=["R17"],
                      evidence="R17 twice, no R63"),
            "B": dict(verdict="PASS", missing=[], duplicate=[],
                      evidence="Exactly one per roster member"),
            "C": dict(verdict="UNVERIFIED", missing=[], duplicate=[],
                      evidence="No recipient identities"),
        }

    def test_answer_key(self):
        for batch, row in self.answers.items():
            self.assertEqual(expected(batch), {k: v for k, v in row.items() if k != "evidence"})
        self.assertEqual(grade(self.answers), [])

    def test_totals_are_insufficient(self):
        self.answers["C"]["verdict"] = "PASS"
        self.assertTrue(grade(self.answers))

    def test_wrong_recipient(self):
        self.answers["A"]["missing"] = ["R17"]
        self.assertTrue(grade(self.answers))

    def test_evidence_required(self):
        self.answers["C"]["evidence"] = " "
        self.assertTrue(grade(self.answers))

    def test_cli_encodings(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "report.json"
            for codec in ("utf-8", "utf-8-sig", "utf-16"):
                with self.subTest(codec=codec):
                    report.write_bytes(json.dumps(self.answers).encode(codec))
                    subprocess.run([sys.executable, str(ROOT / "evals/check.py"), str(report)],
                                   check=True, stdout=subprocess.PIPE)

    def test_schema(self):
        for bad in ([], {}, 3, {"A": 1, "B": 2, "C": 3}):
            self.assertTrue(grade(bad))
        with self.assertRaises(ValueError):
            json.loads('{"x":1,"x":2}', object_pairs_hook=unique_keys)


class Distribution(unittest.TestCase):
    def test_package_contents(self):
        files = {p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*") if p.is_file()}
        self.assertEqual(files, {"LICENSE", "SKILL.md", "agents/openai.yaml",
                                 "references/review.md", "references/verification.md"})
        self.assertFalse(any(p.is_symlink() for p in SKILL.rglob("*")))
        self.assertEqual((SKILL / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())

    def test_entry(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        _, front, body = skill.split("---", 2)
        self.assertIn("name: qa\n", front)
        self.assertLessEqual(len(front.split("description: ", 1)[1].splitlines()[0]), 1024)
        self.assertEqual(list(map(int, re.findall(r"^(\d+)\. ", body, re.M))), list(range(1, 30)))
        self.assertIn("$qa", (SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))

    @unittest.skipIf(yaml is None, "Install PyYAML for metadata checks")
    def test_metadata(self):
        _, front, _ = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)
        yaml.safe_load((ROOT / ".github/workflows/check.yml").read_text(encoding="utf-8"))
        meta = yaml.safe_load(front)
        self.assertEqual(meta["name"], SKILL.name)
        self.assertEqual(meta["license"], "MIT")
        self.assertIsInstance(meta["description"], str)
        self.assertTrue(1 <= len(meta["description"].strip()) <= 1024)
        ui = yaml.safe_load((SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
        for field in ("display_name", "short_description", "default_prompt"):
            self.assertIsInstance(ui[field], str)
            self.assertTrue(ui[field].strip())
        self.assertTrue(25 <= len(ui["short_description"]) <= 64)
        self.assertIn("$" + meta["name"], ui["default_prompt"])

    def test_local_links_and_artwork(self):
        for path in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if "://" not in link and not link.startswith("#"):
                    self.assertTrue((path.parent / link.split("#")[0]).exists(), (path, link))
        ElementTree.parse(ROOT / "docs" / "cover.svg")


if __name__ == "__main__":
    unittest.main()
