#!/usr/bin/env python3
"""Unit tests for craft-trace/assets/scan.py. Stdlib only."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ASSETS = Path(__file__).resolve().parent
sys.path.insert(0, str(ASSETS))

import scan  # noqa: E402


class ScanHelpers(unittest.TestCase):
    def test_empty_catch_same_line(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "a.ts"
            src.write_text("try { f() } catch (e) {}\n", encoding="utf-8")
            names = {s["name"] for s in scan.scan_repo(root)["signals"]}
            self.assertIn("empty-catch", names)

    def test_rethrow_is_not_swallowed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "a.ts"
            src.write_text("try { f() } catch (e) { throw e; }\n", encoding="utf-8")
            names = {s["name"] for s in scan.scan_repo(root)["signals"]}
            self.assertNotIn("empty-catch", names)
            self.assertNotIn("swallowed-catch", names)

    def test_except_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "a.py"
            src.write_text("try:\n    f()\nexcept Exception:\n    pass\n", encoding="utf-8")
            names = {s["name"] for s in scan.scan_repo(root)["signals"]}
            self.assertIn("swallowed-except", names)

    def test_env_secret_not_flagged(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "a.ts"
            src.write_text('const apiKey = process.env.API_KEY;\n', encoding="utf-8")
            cats = {s["category"] for s in scan.scan_repo(root)["signals"]}
            self.assertNotIn("secrets", cats)

    def test_placeholder_secret_not_flagged(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = root / "a.py"
            src.write_text('password = "changeme-placeholder"\n', encoding="utf-8")
            names = {s["name"] for s in scan.scan_repo(root)["signals"]}
            self.assertNotIn("hardcoded-secret", names)

    def test_skips_node_modules(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            nested = root / "node_modules" / "pkg"
            nested.mkdir(parents=True)
            (nested / "x.ts").write_text("catch (e) {}\n", encoding="utf-8")
            self.assertEqual(scan.scan_repo(root)["signal_count"], 0)


class FixtureRepos(unittest.TestCase):
    def test_costume_piece_flags_the_tells(self) -> None:
        result = scan.scan_repo(ASSETS / "fixtures" / "costume_piece")
        names = {s["name"] for s in result["signals"]}
        self.assertIn("empty-catch", names)
        self.assertIn("any-escape", names)
        self.assertIn("hardcoded-secret", names)
        self.assertIn("tautology", names)
        self.assertIn("ai-comment", names)
        self.assertIn("swallowed-except", names)
        inv = result["inventory"]
        self.assertTrue(inv["has_readme"])
        self.assertGreaterEqual(inv["source_files"], 3)
        self.assertGreaterEqual(inv["test_files"], 1)
        self.assertGreaterEqual(inv["auth_named_files"], 1)

    def test_craft_piece_stays_quiet_on_failure_types_secrets(self) -> None:
        result = scan.scan_repo(ASSETS / "fixtures" / "craft_piece")
        names = {s["name"] for s in result["signals"]}
        self.assertNotIn("empty-catch", names)
        self.assertNotIn("swallowed-catch", names)
        self.assertNotIn("any-escape", names)
        self.assertNotIn("hardcoded-secret", names)
        self.assertNotIn("tautology", names)
        inv = result["inventory"]
        self.assertTrue(inv["has_readme"])
        self.assertGreaterEqual(inv["test_files"], 1)
        self.assertGreaterEqual(inv["source_files"], 2)


if __name__ == "__main__":
    unittest.main()
