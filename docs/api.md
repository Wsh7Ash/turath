# API

OpenAPI 3.1 is stored at `docs/openapi.json`.

Core routes:

- `GET /healthz`
- `GET /api/v1/collections`
- `POST /api/v1/pages/{id}/ocr`
- `GET /api/v1/pages/{id}/transcript`
- `POST /api/v1/transcripts/{id}/revisions`
- `POST /api/v1/transcripts/{id}/review`
- `POST /api/v1/transcripts/{id}/entities/extract`
- `POST /api/v1/entities/{id}/validate`
- `GET /api/v1/graph/search`
- `POST /api/v1/exhibits`
- `GET /api/v1/exports/{id}`
- `POST /api/v1/takedown-requests`
- `GET /api/v1/audit/events`

Run with:

```powershell
$env:PYTHONPATH="services/catalog-api"; python -m turath_catalog.server
```
