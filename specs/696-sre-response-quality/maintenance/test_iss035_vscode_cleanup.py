"""Synthetic ISS035 safety tests; all writes/unlinks stay in new own-repo fixtures.

No real shared-root cleanup, private log body, service, network or package use.
The real fixed plan is read only as public metadata. Service checks are mocked
in fixture runs; inode-reference checks inspect proc metadata, never memory.
"""

import contextlib
import importlib.util
import io
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("cleanup", HERE / "iss035_vscode_cleanup.py")
cleanup = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cleanup)


class CleanupSafetyTests(unittest.TestCase):
    """Prove default no-delete and explicit scope/change/reference failure gates."""

    def setUp(self):
        """Create harmless old fixtures under orchestration, not the real targets."""
        self.temp = tempfile.TemporaryDirectory(prefix=".iss035-test-", dir=HERE)
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.roots = {"cache": base / "cache", "signatures": base / "cache/.trash",
                      "logs": base / "logs"}
        for path in self.roots.values():
            path.mkdir(parents=True, exist_ok=True)
        self.plan = {"directories": {}, "files": []}
        for key, name, _ in cleanup.load_plan()["files"]:
            path = self.roots[key] / name
            path.write_bytes(b"harmless synthetic fixture\n")
            os.utime(path, (1600000000, 1600000000))
            self.plan["files"].append([key, name, cleanup.file_identity(path.lstat())])
        self.plan["directories"] = {
            key: cleanup.directory_identity(path.stat()) for key, path in self.roots.items()
        }
        self.live = self.roots["logs"] / "ahp-fixture-agent-host-12-current.jsonl"
        self.live.write_bytes(b"synthetic current diagnostic\n")
        self.protected = base / "installed-extension-and-recovery-must-remain"
        self.protected.write_bytes(b"synthetic protected data\n")
        self.first = self.roots["cache"] / self.plan["files"][0][1]
        self.output = io.StringIO()

    def invoke(self, apply=False, sleep_effect=None, service_error=None):
        """Run actual orchestration on patched fixture roots; never real deletion."""
        with (patch.object(cleanup, "ROOTS", self.roots),
              patch.object(cleanup, "load_plan", return_value=self.plan),
              patch.object(cleanup.time, "sleep", side_effect=sleep_effect),
              patch.object(cleanup, "verify_services", side_effect=service_error),
              contextlib.redirect_stdout(self.output)):
            return cleanup.run(apply=apply)

    def test_digest_pinned_exact_scope(self):
        """Actual metadata plan contains 10 archive and 20 old trace entries only."""
        rows = cleanup.load_plan()["files"]
        self.assertEqual(len(rows), 30)
        self.assertEqual(sum(row[0] == "logs" for row in rows), 20)
        self.assertTrue(all("-agent-host-12-" not in row[1] for row in rows))
        with patch.object(cleanup, "MANIFEST_SHA256", "wrong"):
            with self.assertRaises(RuntimeError):
                cleanup.load_plan()

    def test_check_default_never_unlinks(self):
        """Default plan/stability checks cannot consume the removal permission."""
        with patch.object(cleanup.os, "unlink") as unlink:
            self.assertEqual(self.invoke(), 0)
            unlink.assert_not_called()
        self.assertTrue(self.first.exists())
        self.assertIn("CHECK_PASSED_NO_DELETION", self.output.getvalue())

    def test_apply_exact_thirty_preserves_current_and_other_files(self):
        """Explicit apply removes only approved fixtures; live trace growth allowed."""
        self.assertEqual(self.invoke(apply=True, sleep_effect=self.grow_current_during_wait), 0)
        self.assertTrue(self.live.is_file())
        self.assertTrue(self.protected.is_file())
        self.assertEqual(len(list(self.roots["logs"].iterdir())), 1)
        self.assertEqual(list(self.roots["signatures"].iterdir()), [])
        self.assertIn('"deleted_files": 30', self.output.getvalue())

    def test_changed_fingerprint_blocks_before_first_unlink(self):
        """Modified/replaced same-name files never inherit the old file's consent."""
        self.first.write_bytes(b"changed synthetic fixture\n")
        self.assertEqual(self.invoke(apply=True), 1)
        self.assertTrue(self.first.exists())
        self.assertIn('"deleted_files": 0', self.output.getvalue())

    def test_open_target_fd_blocks_deletion(self):
        """A held descriptor is detected by inode even with no target body read."""
        with self.first.open("rb"):
            self.assertEqual(self.invoke(apply=True), 1)
        self.assertTrue(self.first.exists())
        self.assertIn("open FD", self.output.getvalue())

    def test_target_symlink_cannot_escape(self):
        """Replacing an approved path with a symlink preserves the linked file."""
        self.first.unlink()
        self.first.symlink_to(self.protected)
        self.assertEqual(self.invoke(apply=True), 1)
        self.assertTrue(self.protected.is_file())
        self.assertTrue(self.first.is_symlink())

    def test_new_old_group_rotation_blocks_before_any_delete(self):
        """Old group resuming activity adds a sibling and invalidates the plan."""
        name = next(row[1] for row in self.plan["files"] if "-agent-host-10-" in row[1])
        extra = self.roots["logs"] / (cleanup.trace_group(name) + ".999.jsonl")
        extra.write_bytes(b"synthetic resumed logging\n")
        self.assertEqual(self.invoke(apply=True), 1)
        self.assertTrue(self.first.exists())
        self.assertTrue(extra.exists())

    def test_service_drift_blocks_before_any_delete(self):
        """Maintenance cannot silently proceed after a backend/frontend drift."""
        self.assertEqual(self.invoke(apply=True, service_error=RuntimeError("service drift")), 1)
        self.assertTrue(self.first.exists())
        self.assertIn('"deleted_files": 0', self.output.getvalue())

    def test_changes_during_stability_window_block(self):
        """A writer that opens/closes per append is caught by metadata changes."""
        self.assertEqual(self.invoke(apply=True, sleep_effect=self.modify_during_wait), 1)
        self.assertTrue(self.first.exists())
        self.assertIn('"deleted_files": 0', self.output.getvalue())

    def test_new_cache_download_blocks(self):
        """An installer changing the cache inventory prevents concurrent cleanup."""
        new_download = self.roots["cache"] / "new-download-in-progress"
        new_download.write_bytes(b"synthetic downloading package\n")
        self.assertEqual(self.invoke(apply=True), 1)
        self.assertTrue(new_download.exists())
        self.assertTrue(self.first.exists())

    def test_partial_unlink_failure_reports_exact_count(self):
        """An I/O error stops once, never retries or expands beyond remaining rows."""
        real_unlink = os.unlink
        with patch.object(cleanup.os, "unlink", side_effect=self.unlink_once_then_fail(real_unlink)):
            self.assertEqual(self.invoke(apply=True), 1)
        self.assertFalse(self.first.exists())
        self.assertIn('"deleted_files": 1', self.output.getvalue())
        self.assertTrue(self.live.is_file())
        self.assertTrue(self.protected.is_file())

    def unlink_once_then_fail(self, real_unlink):
        """Build a fixture-only fault injector; the second unlink never executes."""
        calls = 0

        def unlink(name, *, dir_fd=None):
            """Perform one real fixture unlink, then simulate a filesystem failure."""
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError("synthetic unlink failure")
            return real_unlink(name, dir_fd=dir_fd)

        return unlink

    def grow_current_during_wait(self, _seconds):
        """Normal current-group log appends must not freeze its mtime or body."""
        self.live.write_bytes(b"synthetic current diagnostic keeps growing\n")

    def modify_during_wait(self, _seconds):
        """Simulate a synthetic intermittent writer, without holding an open FD."""
        self.first.write_bytes(b"changed during synthetic wait\n")


if __name__ == "__main__":
    unittest.main()
