import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "services" / "catalog-api"))

from turath_catalog.domain import Catalog


class CatalogDomainTests(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog.seeded()

    def test_public_exhibit_requires_public_rights_and_provenance(self):
        restricted = self.catalog.create_exhibit("travel-account", ["page-travel-001"])
        self.assertEqual(restricted["status"], "blocked")
        self.assertIn("rights", restricted["reasons"][0])

        public = self.catalog.create_exhibit("science-showcase", ["page-science-001"])
        self.assertEqual(public["status"], "published")

    def test_transcript_revisions_preserve_history(self):
        revision = self.catalog.add_transcript_revision(
            "tx-science-001", "Corrected synthetic astrolabe reading.", "curator.demo"
        )
        transcript = self.catalog.get_transcript("page-science-001")
        self.assertEqual(revision["version"], 2)
        self.assertEqual(len(transcript["revisions"]), 2)

    def test_ocr_outputs_include_uncertainty(self):
        result = self.catalog.run_ocr("page-science-001")
        self.assertGreater(result["uncertainty"], 0)
        self.assertIn("requires_human_review", result)

    def test_graph_assertions_require_review_before_public(self):
        candidates = self.catalog.extract_entities("tx-science-001")
        assertion = self.catalog.validate_entity(candidates[0]["id"], "curator.demo")
        self.assertEqual(assertion["review_status"], "validated")
        public = self.catalog.public_graph()
        self.assertTrue(any(edge["source_id"] == assertion["id"] for edge in public["assertions"]))

    def test_takedown_hides_public_assets(self):
        self.catalog.create_exhibit("science-showcase", ["page-science-001"])
        self.catalog.request_takedown("page-science-001", "rights holder review", "rights@example.org")
        public = self.catalog.public_exhibits()
        self.assertEqual(public, [])

    def test_export_preserves_provenance_and_redacts_sensitive_location(self):
        export = self.catalog.export_package("item-science")
        self.assertEqual(export["rights"]["basis"], "synthetic")
        self.assertIn("provenance", export)
        self.assertNotIn("storage_location", export["item"])

    def test_workbench_has_arabic_rtl_support(self):
        index = ROOT / "apps" / "workbench" / "index.html"
        self.assertTrue(index.exists())
        content = index.read_text(encoding="utf-8")
        self.assertIn('dir="rtl"', content)
        self.assertIn("RIGHTS-SAFE SYNTHETIC DEMO", content)


if __name__ == "__main__":
    unittest.main()
