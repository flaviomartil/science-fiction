"""Unit tests for SQLite WAL storage, JSON-LD export, and policy guardrails."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from science_fiction.engine import run_full_demo
from science_fiction.policy import (
    ActionIntent,
    PolicyViolationError,
    compute_payload_digest,
    ensure_contained_path,
    verify_action_intent,
)
from science_fiction.storage import LabNotebookStore, to_jsonld


class TestStorageAndPolicy(unittest.TestCase):
    def test_sqlite_wal_store_and_verify(self) -> None:
        bundle = run_full_demo(seed=2026)
        assert bundle.plan and bundle.result and bundle.lab_entry
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "lab.sqlite3"
            store = LabNotebookStore(db_path)
            store.record_plan(bundle.plan)
            store.record_run(bundle.result)
            store.record_lab_entry(bundle.lab_entry)
            ver = store.verify_integrity()
            self.assertTrue(ver["ok"])
            self.assertEqual(ver["plans_checked"], 1)
            self.assertGreaterEqual(ver["events_logged"], 3)

    def test_jsonld_canonical_context(self) -> None:
        bundle = run_full_demo(seed=2026)
        doc = to_jsonld(bundle)
        self.assertIn("@context", doc)
        self.assertEqual(doc["@type"], "scifi:PreregisteredDossier")
        self.assertIn("scifi:canonicalSha256", doc)

    def test_policy_readonly_and_containment(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payload = {"hello": "world"}
            digest = compute_payload_digest(payload)
            target = root / "out.json"
            intent = ActionIntent("write_report", str(target), digest, dry_run=False)
            with self.assertRaises(PolicyViolationError):
                verify_action_intent(intent, payload, allow_write=False, workspace_root=root)

            resolved = verify_action_intent(intent, payload, allow_write=True, workspace_root=root)
            self.assertEqual(resolved, target.resolve())

            with self.assertRaises(PolicyViolationError):
                ensure_contained_path(root.parent / "escape.txt", root)


if __name__ == "__main__":
    unittest.main()
