from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from .domain import Catalog


CATALOG = Catalog.seeded()
ROOT = Path(__file__).resolve().parents[3]


def _json_bytes(payload: object) -> bytes:
    return json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")


class TurathHandler(BaseHTTPRequestHandler):
    server_version = "TurathCatalog/0.1"

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/healthz":
            self._send(200, {"status": "ok", "demo_mode": True})
            return
        if path == "/openapi.json":
            self._send_file(ROOT / "docs" / "openapi.json")
            return
        if path == "/api/v1/collections":
            self._send(200, {"collections": CATALOG.collections()})
            return
        if path.startswith("/api/v1/pages/") and path.endswith("/transcript"):
            page_id = path.split("/")[4]
            self._send(200, CATALOG.get_transcript(page_id))
            return
        if path == "/api/v1/graph/search":
            self._send(200, CATALOG.public_graph())
            return
        if path.startswith("/api/v1/exports/"):
            item_id = path.rsplit("/", 1)[-1]
            self._send(200, CATALOG.export_package(item_id))
            return
        if path == "/api/v1/audit/events":
            self._send(200, {"events": CATALOG.audit_events()})
            return
        self._send(404, {"error": "not_found", "path": path})

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        body = self._read_json()
        if path.startswith("/api/v1/pages/") and path.endswith("/ocr"):
            page_id = path.split("/")[4]
            self._send(200, CATALOG.run_ocr(page_id))
            return
        if path.startswith("/api/v1/transcripts/") and path.endswith("/revisions"):
            transcript_id = path.split("/")[4]
            revision = CATALOG.add_transcript_revision(
                transcript_id,
                str(body.get("text", "")),
                str(body.get("author", "api.demo")),
            )
            self._send(201, revision)
            return
        if path.startswith("/api/v1/transcripts/") and path.endswith("/review"):
            transcript_id = path.split("/")[4]
            self._send(200, CATALOG.review_transcript(transcript_id, str(body.get("reviewer", "api.demo"))))
            return
        if path.startswith("/api/v1/transcripts/") and path.endswith("/entities/extract"):
            transcript_id = path.split("/")[4]
            self._send(200, {"candidates": CATALOG.extract_entities(transcript_id)})
            return
        if path.startswith("/api/v1/entities/") and path.endswith("/validate"):
            entity_id = path.split("/")[4]
            assertion = CATALOG.validate_entity(entity_id, str(body.get("reviewer", "api.demo")))
            self._send(200, assertion)
            return
        if path == "/api/v1/exhibits":
            exhibit = CATALOG.create_exhibit(str(body.get("title", "Untitled exhibit")), list(body.get("page_ids", [])))
            self._send(201 if exhibit["status"] == "published" else 409, exhibit)
            return
        if path == "/api/v1/takedown-requests":
            request = CATALOG.request_takedown(
                str(body.get("page_id", "")),
                str(body.get("reason", "rights review requested")),
                str(body.get("contact", "rights@example.org")),
            )
            self._send(201, request)
            return
        self._send(404, {"error": "not_found", "path": path})

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length == 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw)

    def _send_file(self, path: Path) -> None:
        if not path.exists():
            self._send(404, {"error": "file_not_found", "path": str(path)})
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(path.read_bytes())

    def _send(self, status: int, payload: object) -> None:
        data = _json_bytes(payload)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)


def run(host: str = "127.0.0.1", port: int = 8080) -> None:
    server = ThreadingHTTPServer((host, port), TurathHandler)
    print(f"Turath catalog API listening on http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    run()
