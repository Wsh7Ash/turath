# Architecture

Turath is structured as a dependency-light reference implementation:

- `services/catalog-api`: Python domain and HTTP API.
- `apps/workbench`: static bilingual UI.
- `collections/demo`: synthetic image fixtures.
- `data/provenance`: rights and provenance manifests.
- `docs/schemas`: versioned JSON Schema contracts.

The MVP keeps data in seeded memory. Future adapters can replace storage with PostgreSQL, graph persistence with Neo4j, object storage with MinIO, and image presentation with IIIF without weakening the rights and review rules.
