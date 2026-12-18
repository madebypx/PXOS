"""Tests for the optional PXOS Hierarchical Swarm addon (`pxos add hierarchy`).

Covers template integrity, opt-in CLI install, idempotence, and proof that a
workspace that never opts in sees nothing from the addon.
"""

import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from pxos.cli import ADDONS, install_addon, main

REPO_ROOT = Path(__file__).resolve().parent.parent
HIER_DIR = REPO_ROOT / "templates" / "addons" / "hierarchy"
TEMPLATES = [
    HIER_DIR / "rules" / "hierarchy.md",
    HIER_DIR / ".ai" / "hierarchy" / "HIERARCHY.md",
    HIER_DIR / ".ai" / "hierarchy" / "FRONT_PACKAGE.md",
    HIER_DIR / ".ai" / "hierarchy" / "RETURN_PROTOCOL.md",
]


class TestHierarchyTemplates(unittest.TestCase):
    def test_templates_exist_and_nonempty(self):
        for f in TEMPLATES:
            self.assertTrue(f.exists(), f"Missing: {f}")
            self.assertGreater(f.stat().st_size, 0)

    def test_package_mirror_matches(self):
        for f in TEMPLATES:
            mirror = REPO_ROOT / "pxos" / f.relative_to(REPO_ROOT)
            self.assertTrue(mirror.exists(), f"Missing package mirror: {mirror}")
            self.assertEqual(f.read_bytes(), mirror.read_bytes())

    def test_content_invariants(self):
        h = (HIER_DIR / ".ai/hierarchy/HIERARCHY.md").read_text(encoding="utf-8")
        for role in ("Coordinator", "Front-lead", "Builder", "Reviewer"):
            self.assertIn(role, h)
        self.assertIn("recommends", h)
        r = (HIER_DIR / ".ai/hierarchy/RETURN_PROTOCOL.md").read_text(encoding="utf-8")
        for prefix in ("DONE:", "BLOCKED:", "ESCALATE:"):
            self.assertIn(prefix, r)
        p = (HIER_DIR / ".ai/hierarchy/FRONT_PACKAGE.md").read_text(encoding="utf-8")
        for word in ("Card", "Done when", "Evidence", "Limits", "Builders"):
            self.assertIn(word, p)

    def test_no_vendor_specific_names(self):
        for f in TEMPLATES:
            text = f.read_text(encoding="utf-8").lower()
            for banned in ("axis", "regente", "px hq", "px-hq", "madebypx"):
                self.assertNotIn(banned, text, f"{banned!r} leaked into {f.name}")

    def test_no_hard_rules(self):
        for f in TEMPLATES:
            text = f.read_text(encoding="utf-8").lower()
            for banned in ("must not merge", "is blocked from", "hard gate"):
                self.assertNotIn(banned, text)


class TestHierarchyCLI(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp(prefix="pxos_test_hier_")
        self.old_cwd = os.getcwd()
        os.chdir(self.test_dir)

    def tearDown(self):
        os.chdir(self.old_cwd)
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_registered(self):
        self.assertIn("hierarchy", ADDONS)

    def test_install_creates_files(self):
        install_addon("hierarchy", force=False)
        for name in ("HIERARCHY.md", "FRONT_PACKAGE.md", "RETURN_PROTOCOL.md"):
            self.assertTrue(Path(".ai/hierarchy", name).exists())

    def test_install_preserves_user_files(self):
        p = Path(".ai/hierarchy/HIERARCHY.md")
        p.parent.mkdir(parents=True)
        p.write_text("# mine\n", encoding="utf-8")
        install_addon("hierarchy", force=False)
        self.assertEqual(p.read_text(encoding="utf-8"), "# mine\n")

    def test_force_overwrites(self):
        p = Path(".ai/hierarchy/HIERARCHY.md")
        p.parent.mkdir(parents=True)
        p.write_text("# mine\n", encoding="utf-8")
        install_addon("hierarchy", force=True)
        self.assertIn("pxos:hierarchy-version", p.read_text(encoding="utf-8"))

    def test_ide_rules_block(self):
        Path("CLAUDE.md").write_text("# User\n", encoding="utf-8")
        install_addon("hierarchy", force=False, ide="claude")
        text = Path("CLAUDE.md").read_text(encoding="utf-8")
        self.assertIn("# User", text)
        self.assertIn("<!-- pxos:hierarchy:start -->", text)

    def test_init_flag_installs(self):
        with mock.patch.object(sys, "argv", ["pxos", "init", "--hierarchy"]):
            main()
        self.assertTrue(Path(".ai/hierarchy/HIERARCHY.md").exists())


class TestNotActivatedSeesNothing(unittest.TestCase):
    """A user who never opts in must get zero hierarchy files or text."""

    def setUp(self):
        self.test_dir = tempfile.mkdtemp(prefix="pxos_test_casual_")
        self.old_cwd = os.getcwd()
        os.chdir(self.test_dir)

    def tearDown(self):
        os.chdir(self.old_cwd)
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def _tree_text(self):
        out = {}
        for p in Path(".").rglob("*"):
            if p.is_file():
                out[str(p)] = p.read_text(encoding="utf-8", errors="ignore").lower()
        return out

    def test_default_init_has_no_hierarchy(self):
        with mock.patch.object(sys, "argv", ["pxos", "init", "--full", "--ide", "claude"]):
            main()
        self.assertFalse(Path(".ai/hierarchy").exists())
        for name, text in self._tree_text().items():
            self.assertNotIn("hierarchy", text, f"hierarchy leaked into {name}")
            self.assertNotIn("front-lead", text, f"front-lead leaked into {name}")

    def test_other_addons_do_not_pull_hierarchy(self):
        for addon in ("evidence", "maestri", "skills"):
            install_addon(addon, force=False, ide="claude")
        self.assertFalse(Path(".ai/hierarchy").exists())
        for name, text in self._tree_text().items():
            self.assertNotIn("front-lead", text, f"front-lead leaked into {name}")

    def test_core_rules_do_not_mention_addon(self):
        for rel in ("templates/rules/pxos.md", "templates/.ai/AI_BASE.md"):
            text = (REPO_ROOT / rel).read_text(encoding="utf-8").lower()
            self.assertNotIn("hierarchy", text)
            self.assertNotIn("front-lead", text)


if __name__ == "__main__":
    unittest.main()
