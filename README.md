# Turath

Rights-aware manuscript cataloging, OCR/HTR, transcription, and cultural knowledge-graph workbench.

`RIGHTS-SAFE SYNTHETIC DEMO` - this repository is a runnable local MVP, not a production digitization system.

## Existing Prototype

The upstream `master` branch already contained a small Flask transcription prototype (`app.py`, `templates/`, `requirements.txt`, and `uploads/.gitkeep`). This PR preserves those files and adds a safer moonshot MVP layer around rights, provenance, takedown, uncertainty, and governance.

## Mission And Boundaries

Turath demonstrates how a cultural-heritage workbench can keep rights, provenance, uncertainty, review, takedown, and conservation boundaries visible in the workflow. It ships only synthetic manuscript-like fixtures.

The current MVP proves local workflow behavior. The moonshot vision remains future work: institutional collection adapters, IIIF/TEI export, graph reconciliation, trained OCR/HTR model interfaces, preservation governance, and expert-reviewed public exhibits.

## Architecture

```mermaid
flowchart LR
  Workbench[Static bilingual workbench] --> API[Catalog API]
  API --> Domain[Rights and review domain]
  Domain --> Fixtures[Synthetic fixtures and provenance]
  Domain --> Export[Metadata export package]
  Domain --> Graph[Validated graph assertions]
  Legacy[Existing Flask prototype] -. preserved .-> Repository[Repository]
  Adapters[Future adapters: FastAPI, PostgreSQL, Neo4j, IIIF, TEI, Kraken] -. documented only .-> API
```

## MVP Features

- Synthetic collection catalog with three manuscript-style fixtures.
- Rights and provenance intake records.
- Deterministic OCR/HTR fixture outputs with uncertainty.
- Versioned transcription revisions and review status.
- Entity candidate extraction with human validation gate.
- Public exhibit publishing blocked by rights, provenance, or takedown state.
- Export packages that preserve attribution, licensing, provenance, transcript revisions, and uncertainty.
- English/Arabic static workbench with RTL support and visible demo banner.

## Toolchain

| Tool | Purpose |
|---|---|
| Python 3 | Catalog domain, API server, tests |
| Node.js | JavaScript syntax check for static UI |
| Docker Compose | Metadata included; not locally verified in this workspace because Docker is not on PATH |
| Flask | Existing preserved prototype on `app.py` |

## Local Setup

Rights-aware MVP:

```powershell
cd F:\prjs\Projects\Archieve_2\projects1\turath
python -m unittest discover -s tests -v
$env:PYTHONPATH="services/catalog-api"; python -m turath_catalog.server
```

Open `apps/workbench/index.html` directly in a browser for the static UI.

Existing Flask prototype:

```bash
pip install -r requirements.txt
python app.py
```

## Environment Variables

See `.env.example`.

## API Examples

- `GET http://127.0.0.1:8080/healthz`
- `GET http://127.0.0.1:8080/api/v1/collections`
- `POST http://127.0.0.1:8080/api/v1/pages/page-science-001/ocr`
- `GET http://127.0.0.1:8080/api/v1/exports/item-science`

OpenAPI: `docs/openapi.json`.

## Tests

```powershell
python -m unittest discover -s tests -v
python -m py_compile services/catalog-api/turath_catalog/domain.py services/catalog-api/turath_catalog/server.py
node --check apps/workbench/app.js
```

## Data Provenance

Fixture provenance manifests live in `data/provenance/`. Every fixture declares origin, rights basis, sensitivity, allowed use, and removal contact.

## Safeguards

- No real manuscripts, restricted scans, sensitive storage locations, donor records, or real institutional claims.
- OCR and entity outputs are uncertain until reviewed.
- Public exhibits require rights-cleared pages and reviewed provenance.
- Takedown requests hide public demo assets.
- Conservation and scanner content is conceptual only.

## Roadmap

See `docs/roadmap.md` for the first prioritized issues: IIIF adapter, TEI export, Kraken/eScriptorium interface, ground-truth contribution workflow, provenance advisory RFC, rights/takedown tests, multilingual accessibility, and conservator design review.

## Arabic Quick Start

See `docs/ar/QUICKSTART.md`.

## License

Software added by this MVP is Apache-2.0. Existing upstream prototype licensing notes remain visible in history. Fixtures, metadata, model outputs, and documentation carry item-level rights notes in `data/provenance/` and repository docs.
