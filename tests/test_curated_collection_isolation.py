"""Curated collections are not automatically incorporated in the public feed."""
import csv
import tempfile
import unittest
from pathlib import Path

from scripts.agentic_ai.sync_iocs import ROOT, FIELDS
from scripts.agentic_ai.publish_candidate_catalog import generate
from scripts.agentic_ai.test_migration_integration import optional_digest

APPROVED = ROOT / "data/agentic-ai/approved_iocs.csv"
NEMES = ROOT / "data/NemesIIS/nemesiis_iocs.csv"


class CuratedCollectionIsolationTests(unittest.TestCase):
    def test_optional_manual_source_absent_or_present(self):
        with tempfile.TemporaryDirectory() as d:
            manual = Path(d) / "manual.csv"
            self.assertIsNone(optional_digest(manual))
            manual.write_text("fixture")
            before = optional_digest(manual)
            self.assertIsNotNone(before)
            self.assertEqual(optional_digest(manual), before)
            manual.unlink()
            self.assertIsNone(optional_digest(manual))

    def test_curated_collection_schema_and_immutability(self):
        before = {p: p.read_bytes() for p in (APPROVED, NEMES)}
        for p in before:
            with p.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.DictReader(stream, strict=True)
                self.assertEqual(reader.fieldnames,
                    ["indicator", "indicator_type", "framework", "source", "published_date"])
                rows = list(reader)
                self.assertTrue(rows)
                self.assertTrue(all(None not in row and all(v is not None for v in row.values())
                                    for row in rows))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            src = p / "pending_review.csv"
            row = dict.fromkeys(FIELDS, "")
            row.update(indicator="1.1.1.1", indicator_type="ipv4",
                       framework="synthetic", classification="ioc_candidate", match_type="exact",
                       reported="2026-12-01", status="pending_review", recommended_action="review_only")
            with src.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerow(row)
            manual = p / "approved_iocs.csv"
            campaign = p / "NemesIIS" / "nemesiis_iocs.csv"
            campaign.parent.mkdir()
            fixture = "indicator,indicator_type,framework,source,published_date\n8.8.8.8,ipv4,fixture,fixture,2026-12-01\n"
            manual.write_text(fixture)
            campaign.write_text(fixture)
            out = p / "catalog.csv"
            report = generate(src, out)
            self.assertEqual(report["catalog_records"], 1)
            self.assertEqual(report["promoted"], 0)
            self.assertNotIn("8.8.8.8", out.read_text())
            self.assertEqual(manual.read_text(), fixture)
            self.assertEqual(campaign.read_text(), fixture)
        self.assertEqual({p: p.read_bytes() for p in before}, before)
