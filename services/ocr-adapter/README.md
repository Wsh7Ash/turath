# OCR Adapter

The MVP uses deterministic transcript fixtures in `services/catalog-api/turath_catalog/domain.py`.

Future adapters may wrap Kraken or eScriptorium-compatible local models, but must preserve:

- rights and provenance checks before processing;
- uncertainty fields in every OCR result;
- human review requirements before publication;
- no upload of restricted assets to third-party services without collection permission.
