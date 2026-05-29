# Turath MVP Design

## Scope

Build the first repository from the moonshot bundle: `turath`, a rights-aware Arabic manuscript digitization, transcription, and knowledge-graph workbench. The repository is a local demonstrator, not a production digitization system.

## Architecture

The MVP uses a dependency-light vertical slice so it can run in the current workspace without Docker. A Python service under `services/catalog-api` owns the domain rules, seeded demo data, HTTP API, OpenAPI document, and persistence in JSON files. A static bilingual workbench under `apps/workbench` consumes the same API concepts and can also be opened directly for inspection. Future integrations with FastAPI, Neo4j, PostgreSQL, MinIO, IIIF, TEI, Kraken, and eScriptorium remain documented adapters.

## Domain Capabilities

- Create and inspect collections, cultural items, pages, rights records, provenance records, and condition notes.
- Run deterministic OCR/HTR fixtures with uncertainty values.
- Edit transcript revisions while preserving a review trail.
- Extract candidate entities from Arabic and English text.
- Require human validation before graph assertions become public.
- Publish exhibits only when rights and provenance metadata allow public display.
- Export metadata, transcript, review, rights, and provenance packages.
- Hide public assets after a takedown request.

## Safety And Rights Boundaries

All shipped fixtures are synthetic and visibly labelled. Public exhibit behavior must enforce rights/provenance checks. Sensitive collection-location details are not exposed by default. OCR and entity outputs are uncertain aids requiring review, not authoritative scholarship. Conservation instructions remain high-level and refer real digitization to trained conservators and collection permission.

## User Interface

The workbench provides English and Arabic UI strings, RTL layout support, and a visible `RIGHTS-SAFE SYNTHETIC DEMO` banner. Screens cover catalog overview, page/transcript viewing, rights and provenance, review queue, entity validation, graph assertions, exhibit publishing, exports, and ethics/conservation notes.

## Verification

Tests cover rights-blocked exhibit publication, transcript revision history, OCR uncertainty, graph review gates, takedown hiding, export provenance preservation, Arabic RTL assets, and sensitive-location redaction. Docker Compose files are included but local compose validation is documented as unavailable unless Docker is present on PATH.
