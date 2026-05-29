# Deployment

This repository is not production-ready. Local run:

```powershell
$env:PYTHONPATH="services/catalog-api"; python -m turath_catalog.server
```

Docker Compose metadata is in `infra/docker-compose.yml`. It was not locally validated in this workspace because `docker` is not available on PATH.

Future deployment requires authentication, authorization, durable storage, collection-specific rights review, backup/restore, rate limits, audit retention, incident response, and institutional approval.
