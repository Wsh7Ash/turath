# Turath MVP Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a runnable, rights-aware Turath MVP repository with a Python catalog API, static bilingual workbench, synthetic manuscript fixtures, docs, tests, CI, and Docker development metadata.

**Architecture:** Use dependency-light Python domain modules and an `http.server` API so the MVP can run in this environment without package installation. Keep future FastAPI, Neo4j, PostgreSQL, MinIO, IIIF, TEI, and OCR/HTR integrations as documented adapters. The UI is static HTML/CSS/JS with English/Arabic strings and RTL support.

**Tech Stack:** Python 3 standard library, `unittest`, static HTML/CSS/JavaScript, GitHub Actions, Docker Compose metadata.

---

### Task 1: Domain Tests

**Files:**
- Create: `tests/test_catalog_domain.py`

- [ ] **Step 1: Write failing tests for rights, revisions, OCR, graph review, takedown, exports, and RTL assets**

```python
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
```

- [ ] **Step 2: Run the tests and verify they fail because implementation is missing**

Run: `python -m unittest tests/test_catalog_domain.py -v`
Expected: FAIL or ERROR because `turath_catalog.domain` and UI files do not exist yet.

### Task 2: Catalog Domain

**Files:**
- Create: `services/catalog-api/turath_catalog/__init__.py`
- Create: `services/catalog-api/turath_catalog/domain.py`

- [ ] **Step 1: Implement the seeded domain model**

Add a `Catalog` class with seeded collections, items, pages, rights records, provenance records, OCR outputs, transcripts, entity candidates, graph assertions, exhibits, takedown requests, and audit events. Implement methods used by `tests/test_catalog_domain.py`.

- [ ] **Step 2: Run domain tests**

Run: `python -m unittest tests/test_catalog_domain.py -v`
Expected: FAIL only on the UI asset assertion until the workbench files exist.

### Task 3: Static Workbench

**Files:**
- Create: `apps/workbench/index.html`
- Create: `apps/workbench/styles.css`
- Create: `apps/workbench/app.js`

- [ ] **Step 1: Build a bilingual rights-aware static UI**

Add catalog, transcript, entity, exhibit, export, and ethics sections. Include English and Arabic UI text, `dir="rtl"` Arabic panel markup, keyboard-friendly buttons, a stable dense operational layout, and the visible `RIGHTS-SAFE SYNTHETIC DEMO` banner.

- [ ] **Step 2: Run tests**

Run: `python -m unittest tests/test_catalog_domain.py -v`
Expected: PASS.

### Task 4: API Server And OpenAPI

**Files:**
- Create: `services/catalog-api/turath_catalog/server.py`
- Create: `docs/openapi.json`

- [ ] **Step 1: Implement HTTP routes**

Expose `GET /api/v1/collections`, `POST /api/v1/pages/{id}/ocr`, `GET /api/v1/pages/{id}/transcript`, `POST /api/v1/transcripts/{id}/revisions`, `POST /api/v1/transcripts/{id}/entities/extract`, `POST /api/v1/entities/{id}/validate`, `POST /api/v1/exhibits`, `GET /api/v1/graph/search`, `GET /api/v1/exports/{id}`, `POST /api/v1/takedown-requests`, `GET /healthz`, and `GET /openapi.json`.

- [ ] **Step 2: Smoke-test the server module**

Run: `python -m py_compile services/catalog-api/turath_catalog/server.py`
Expected: PASS.

### Task 5: Fixtures, Schemas, And Adapters

**Files:**
- Create: `collections/demo/README.md`
- Create: `collections/demo/manifest.json`
- Create: `collections/demo/pages/science-page.svg`
- Create: `collections/demo/pages/travel-page.svg`
- Create: `collections/demo/pages/catalog-page.svg`
- Create: `data/README.md`
- Create: `data/provenance/science-page.json`
- Create: `data/provenance/travel-page.json`
- Create: `data/provenance/catalog-page.json`
- Create: `docs/schemas/turath-events.schema.json`
- Create: `docs/schemas/turath-metadata.schema.json`
- Create: `metadata/ontologies/README.md`
- Create: `transcription/guidelines/README.md`
- Create: `hardware/reference/README.md`
- Create: `services/ocr-adapter/README.md`
- Create: `services/entity-pipeline/README.md`
- Create: `services/graph-api/README.md`
- Create: `services/catalog-api/migrations/001_initial_schema.sql`

- [ ] **Step 1: Add synthetic fixtures and adapter contracts**

Ensure every fixture has rights basis, sensitivity classification, allowed use, and removal contact. Mark integrations as future adapters and non-production.

### Task 6: Repository Baseline Docs And Tooling

**Files:**
- Create: `.github/workflows/ci.yml`
- Create: `.github/ISSUE_TEMPLATE/bug_report.yml`
- Create: `.github/ISSUE_TEMPLATE/feature_request.yml`
- Create: `.github/pull_request_template.md`
- Create: `.editorconfig`
- Create: `.env.example`
- Create: `.gitignore`
- Create: `CODE_OF_CONDUCT.md`
- Create: `CONTRIBUTING.md`
- Create: `LICENSE`
- Create: `NOT_FOR_PRODUCTION.md`
- Create: `README.md`
- Create: `SECURITY.md`
- Create: `CHANGELOG.md`
- Create: `docs/architecture.md`
- Create: `docs/api.md`
- Create: `docs/data-model.md`
- Create: `docs/deployment.md`
- Create: `docs/security-privacy.md`
- Create: `docs/governance.md`
- Create: `docs/ethics-and-safeguards.md`
- Create: `docs/assumptions-and-validation.md`
- Create: `docs/roadmap.md`
- Create: `docs/contributing.md`
- Create: `docs/repatriation-and-provenance-ethics.md`
- Create: `docs/collection-rights-and-takedown.md`
- Create: `docs/conservation-boundary.md`
- Create: `docs/ar/QUICKSTART.md`
- Create: `docs/adr/0001-initial-architecture.md`
- Create: `infra/docker-compose.yml`
- Create: `infra/env/.env.example`
- Create: `scripts/bootstrap.sh`
- Create: `scripts/seed-demo-data.sh`
- Create: `scripts/verify.sh`

- [ ] **Step 1: Add documentation and automation**

Document setup, safety boundaries, roadmap issues, publication commands, Docker limitation, and one-command local verification.

### Task 7: Verification And Commit

**Files:**
- Modify as required by failures found during verification.

- [ ] **Step 1: Run Python tests**

Run: `python -m unittest discover -s tests -v`
Expected: PASS.

- [ ] **Step 2: Run Python compile checks**

Run: `python -m py_compile services/catalog-api/turath_catalog/domain.py services/catalog-api/turath_catalog/server.py`
Expected: PASS.

- [ ] **Step 3: Check Node syntax for the static UI**

Run: `node --check apps/workbench/app.js`
Expected: PASS.

- [ ] **Step 4: Check Git status**

Run: `git status --short`
Expected: only intentional new Turath MVP files.

- [ ] **Step 5: Commit**

Run: `git add .` then `git commit -m "feat: initialize Turath rights-aware digitization MVP"`
Expected: commit succeeds on `main`.
