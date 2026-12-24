"""Unit tests for the Enclosure Nullspace Tunnel ('Bullshit Tunnel') suite.

Verifies deterministic reproducibility, all seven pre-registered falsifiable
hypotheses (H1-H7), negative-control calibration, zero private path leaks,
and SHA256SUMS.txt integrity.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import unittest

from bullshit_tunnel.falsifier import run_all_hypotheses

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestEnclosureBullshitTunnel(unittest.TestCase):
    """Verify deterministic hypothesis outcomes and repository hygiene."""

    def test_01_all_seven_hypotheses_pass_and_reproduce(self) -> None:
        """Confirm H1-H7 pass and reproduce identically under fixed seed."""
        r1 = run_all_hypotheses(seed=20261220)
        r2 = run_all_hypotheses(seed=20261220)
        self.assertEqual(r1, r2)
        self.assertTrue(r1["summary"]["all_passed"])
        self.assertEqual(r1["summary"]["total_hypotheses"], 7)
        self.assertEqual(r1["summary"]["passed"], 7)
        self.assertFalse(r1["certifies_zero_unknowns"])

    def test_02_negative_control_present_and_passing(self) -> None:
        """Confirm H5 negative control prevents unfalsifiable claims."""
        rep = run_all_hypotheses(seed=20261220)
        h5 = [h for h in rep["hypotheses"] if h["hypothesis_id"] == "H5"][0]
        self.assertTrue(h5["is_negative_control"])
        self.assertTrue(h5["passed"])
        self.assertGreater(
            h5["metrics"]["short_escrow_5yr_3copy_survival"], 0.99
        )

    def test_03_sovereignty_consent_zero_extraction_invariant(self) -> None:
        """Confirm H6 enforces zero extraction and discloses offline anchor status."""
        rep = run_all_hypotheses(seed=20261220)
        h6 = [h for h in rep["hypotheses"] if h["hypothesis_id"] == "H6"][0]
        self.assertTrue(h6["passed"])
        self.assertEqual(h6["metrics"]["extracted_bits_without_consent"], 0)
        self.assertAlmostEqual(
            h6["metrics"]["zero_info_distortion_over_var_S"], 1.0, places=6
        )
        self.assertEqual(h6["metrics"]["external_reference_anchors_cited"], 4)
        self.assertFalse(h6["metrics"]["external_anchors_verified_by_harness"])
        h7 = [h for h in rep["hypotheses"] if h["hypothesis_id"] == "H7"][0]
        self.assertEqual(
            h7["metrics"]["simulation_type"], "synthetic_bernoulli_audit_model"
        )

    def test_04_sealed_evidence_matches_live_run(self) -> None:
        """Confirm sealed evidence JSON matches fresh deterministic run."""
        ev_path = ROOT / "evidence" / "bullshit_tunnel_falsifier_results.json"
        self.assertTrue(ev_path.is_file())
        sealed = json.loads(ev_path.read_text(encoding="utf-8"))
        fresh = run_all_hypotheses(seed=20261220)
        self.assertEqual(sealed, fresh)

    def test_05_zero_private_leaks_and_sha256sums_exact(self) -> None:
        """Verify zero private host paths and 100% SHA256SUMS.txt parity."""
        sums_path = ROOT / "SHA256SUMS.txt"
        self.assertTrue(sums_path.is_file())
        lines = [
            ln.strip()
            for ln in sums_path.read_text(encoding="utf-8").splitlines()
            if ln.strip()
        ]
        self.assertGreaterEqual(len(lines), 8)
        for line in lines:
            expected, rel = line.split("  ", 1)
            target = ROOT / rel
            self.assertTrue(target.is_file(), f"Missing pinned file: {rel}")
            raw = target.read_bytes()
            actual = hashlib.sha256(raw).hexdigest()
            self.assertEqual(actual, expected, f"Hash mismatch: {rel}")
            if target.suffix in {".py", ".md", ".json", ".toml", ".txt"}:
                text = raw.decode("utf-8", errors="ignore")
                leak_prefix = "/" + "home/"
                self.assertNotIn(
                    leak_prefix, text, f"Local path leak in {rel}"
                )


if __name__ == "__main__":
    unittest.main()
