-- Draft relational schema for future PostgreSQL adapter.
-- The runnable MVP uses an in-memory seeded catalog.

CREATE TABLE collections (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  title_ar TEXT,
  rights_contact TEXT NOT NULL
);

CREATE TABLE cultural_items (
  id TEXT PRIMARY KEY,
  collection_id TEXT NOT NULL REFERENCES collections(id),
  title TEXT NOT NULL,
  title_ar TEXT,
  sensitivity TEXT NOT NULL,
  review_status TEXT NOT NULL
);

CREATE TABLE pages (
  id TEXT PRIMARY KEY,
  item_id TEXT NOT NULL REFERENCES cultural_items(id),
  image_asset TEXT NOT NULL,
  rights_id TEXT NOT NULL,
  provenance_id TEXT NOT NULL,
  transcript_id TEXT NOT NULL,
  public BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE audit_events (
  id TEXT PRIMARY KEY,
  type TEXT NOT NULL,
  payload_json TEXT NOT NULL,
  created_at TEXT NOT NULL
);
