from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from typing import Any


def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class Catalog:
    """In-memory rights-aware catalog used by the local Turath demonstrator."""

    def __init__(self, state: dict[str, Any]):
        self.state = state

    @classmethod
    def seeded(cls) -> "Catalog":
        state: dict[str, Any] = {
            "collections": {
                "collection-demo": {
                    "id": "collection-demo",
                    "title": "Synthetic Arab Manuscript Teaching Set",
                    "title_ar": "مجموعة تعليمية تركيبية للمخطوطات العربية",
                    "description": "Rights-safe synthetic pages for local workflow demonstration.",
                    "institution_id": "institution-demo",
                    "rights_contact": "rights@example.org",
                }
            },
            "institutions": {
                "institution-demo": {
                    "id": "institution-demo",
                    "name": "Turath Demo Library",
                    "name_ar": "مكتبة تراث التجريبية",
                    "public_location": "Demo jurisdiction",
                    "storage_location": "Redacted conservation shelf A-17",
                }
            },
            "items": {
                "item-science": {
                    "id": "item-science",
                    "collection_id": "collection-demo",
                    "title": "Synthetic Treatise on Astrolabe Calibration",
                    "title_ar": "رسالة تركيبية في ضبط الأسطرلاب",
                    "domain": "science",
                    "script_style": "naskh-inspired synthetic",
                    "storage_location": "Redacted shelf science-001",
                    "sensitivity": "low",
                    "review_status": "curator-reviewed",
                },
                "item-travel": {
                    "id": "item-travel",
                    "collection_id": "collection-demo",
                    "title": "Synthetic Travel Account Excerpt",
                    "title_ar": "مقتطف رحلة تركيبي",
                    "domain": "travel",
                    "script_style": "maghribi-inspired synthetic",
                    "storage_location": "Redacted shelf travel-001",
                    "sensitivity": "location-sensitive",
                    "review_status": "metadata-only",
                },
                "item-catalog": {
                    "id": "item-catalog",
                    "collection_id": "collection-demo",
                    "title": "Synthetic Historical Catalog Card",
                    "title_ar": "بطاقة فهرسة تاريخية تركيبية",
                    "domain": "cataloging",
                    "script_style": "ruqah-inspired synthetic",
                    "storage_location": "Redacted shelf catalog-001",
                    "sensitivity": "low",
                    "review_status": "curator-reviewed",
                },
            },
            "rights": {
                "rights-public-synthetic": {
                    "id": "rights-public-synthetic",
                    "basis": "synthetic",
                    "license": "CC-BY-4.0 for demo fixture metadata; Apache-2.0 for software",
                    "can_public_exhibit": True,
                    "allowed_use": "Local demo, documentation, testing, and screenshots with synthetic label retained.",
                    "sensitivity": "low",
                    "removal_contact": "rights@example.org",
                },
                "rights-restricted-demo": {
                    "id": "rights-restricted-demo",
                    "basis": "synthetic",
                    "license": "Demo-only restricted fixture",
                    "can_public_exhibit": False,
                    "allowed_use": "Local review workflow only; not eligible for public exhibit.",
                    "sensitivity": "location-sensitive",
                    "removal_contact": "rights@example.org",
                },
            },
            "provenance": {
                "prov-science": {
                    "id": "prov-science",
                    "origin": "Original synthetic fixture created for Turath MVP",
                    "creator": "Wsh7Ash demo seed",
                    "rights_basis": "synthetic",
                    "source_url": "local://collections/demo/pages/science-page.svg",
                    "review_status": "curator-reviewed",
                    "takedown_contact": "rights@example.org",
                },
                "prov-travel": {
                    "id": "prov-travel",
                    "origin": "Original synthetic fixture created for restricted-rights workflow testing",
                    "creator": "Wsh7Ash demo seed",
                    "rights_basis": "synthetic",
                    "source_url": "local://collections/demo/pages/travel-page.svg",
                    "review_status": "rights-review-required",
                    "takedown_contact": "rights@example.org",
                },
                "prov-catalog": {
                    "id": "prov-catalog",
                    "origin": "Original synthetic catalog-card fixture created for Turath MVP",
                    "creator": "Wsh7Ash demo seed",
                    "rights_basis": "synthetic",
                    "source_url": "local://collections/demo/pages/catalog-page.svg",
                    "review_status": "curator-reviewed",
                    "takedown_contact": "rights@example.org",
                },
            },
            "pages": {
                "page-science-001": {
                    "id": "page-science-001",
                    "item_id": "item-science",
                    "image_asset": "collections/demo/pages/science-page.svg",
                    "rights_id": "rights-public-synthetic",
                    "provenance_id": "prov-science",
                    "transcript_id": "tx-science-001",
                    "public": True,
                    "condition_note": "Synthetic page; no conservation handling claim.",
                },
                "page-travel-001": {
                    "id": "page-travel-001",
                    "item_id": "item-travel",
                    "image_asset": "collections/demo/pages/travel-page.svg",
                    "rights_id": "rights-restricted-demo",
                    "provenance_id": "prov-travel",
                    "transcript_id": "tx-travel-001",
                    "public": False,
                    "condition_note": "Synthetic restricted-rights workflow page.",
                },
                "page-catalog-001": {
                    "id": "page-catalog-001",
                    "item_id": "item-catalog",
                    "image_asset": "collections/demo/pages/catalog-page.svg",
                    "rights_id": "rights-public-synthetic",
                    "provenance_id": "prov-catalog",
                    "transcript_id": "tx-catalog-001",
                    "public": True,
                    "condition_note": "Synthetic catalog card.",
                },
            },
            "ocr_outputs": {
                "page-science-001": {
                    "id": "ocr-science-001",
                    "page_id": "page-science-001",
                    "adapter": "deterministic-fixture",
                    "text": "Synthetic reading: astrolabe ring, latitude table, and observer note.",
                    "uncertainty": 0.18,
                    "requires_human_review": True,
                    "completed_at": "2026-05-29T00:00:00+00:00",
                },
                "page-travel-001": {
                    "id": "ocr-travel-001",
                    "page_id": "page-travel-001",
                    "adapter": "deterministic-fixture",
                    "text": "Synthetic reading: route, caravan stop, and redacted location note.",
                    "uncertainty": 0.31,
                    "requires_human_review": True,
                    "completed_at": "2026-05-29T00:00:00+00:00",
                },
                "page-catalog-001": {
                    "id": "ocr-catalog-001",
                    "page_id": "page-catalog-001",
                    "adapter": "deterministic-fixture",
                    "text": "Synthetic catalog card: shelf mark redacted, work title, copy note.",
                    "uncertainty": 0.22,
                    "requires_human_review": True,
                    "completed_at": "2026-05-29T00:00:00+00:00",
                },
            },
            "transcripts": {
                "tx-science-001": {
                    "id": "tx-science-001",
                    "page_id": "page-science-001",
                    "review_status": "needs-scholar-review",
                    "revisions": [
                        {
                            "version": 1,
                            "text": "A synthetic Arabic page describes an astrolabe, a latitude table, and a teacher's note.",
                            "author": "seed.curator",
                            "created_at": "2026-05-29T00:00:00+00:00",
                        }
                    ],
                },
                "tx-travel-001": {
                    "id": "tx-travel-001",
                    "page_id": "page-travel-001",
                    "review_status": "rights-review-required",
                    "revisions": [
                        {
                            "version": 1,
                            "text": "A synthetic travel account mentions a market, a route, and a sensitive place label.",
                            "author": "seed.curator",
                            "created_at": "2026-05-29T00:00:00+00:00",
                        }
                    ],
                },
                "tx-catalog-001": {
                    "id": "tx-catalog-001",
                    "page_id": "page-catalog-001",
                    "review_status": "needs-scholar-review",
                    "revisions": [
                        {
                            "version": 1,
                            "text": "A synthetic catalog card records a work title, copyist note, and redacted shelf mark.",
                            "author": "seed.curator",
                            "created_at": "2026-05-29T00:00:00+00:00",
                        }
                    ],
                },
            },
            "entity_candidates": {},
            "graph_assertions": {},
            "exhibits": {},
            "takedown_requests": {},
            "audit_events": [],
        }
        return cls(state)

    def collections(self) -> list[dict[str, Any]]:
        return list(deepcopy(self.state["collections"]).values())

    def get_transcript(self, page_id: str) -> dict[str, Any]:
        page = self._page(page_id)
        return deepcopy(self.state["transcripts"][page["transcript_id"]])

    def run_ocr(self, page_id: str) -> dict[str, Any]:
        self._page(page_id)
        output = deepcopy(self.state["ocr_outputs"][page_id])
        self._audit("ocr.completed", {"page_id": page_id, "ocr_id": output["id"]})
        return output

    def add_transcript_revision(self, transcript_id: str, text: str, author: str) -> dict[str, Any]:
        transcript = self._transcript(transcript_id)
        revision = {
            "version": len(transcript["revisions"]) + 1,
            "text": text,
            "author": author,
            "created_at": _now(),
        }
        transcript["revisions"].append(revision)
        transcript["review_status"] = "needs-scholar-review"
        self._audit("transcription.revised", {"transcript_id": transcript_id, "version": revision["version"]})
        return deepcopy(revision)

    def review_transcript(self, transcript_id: str, reviewer: str) -> dict[str, Any]:
        transcript = self._transcript(transcript_id)
        transcript["review_status"] = "reviewed"
        review = {"transcript_id": transcript_id, "reviewer": reviewer, "reviewed_at": _now()}
        self._audit("transcription.reviewed", review)
        return review

    def extract_entities(self, transcript_id: str) -> list[dict[str, Any]]:
        transcript = self._transcript(transcript_id)
        latest = transcript["revisions"][-1]["text"]
        seeds = [
            ("work", "Synthetic Astrolabe Treatise" if "astrolabe" in latest.lower() else "Synthetic Manuscript Work"),
            ("concept", "uncertain manuscript reading"),
            ("place", "redacted demo place" if "place" in latest.lower() else "demo learning circle"),
        ]
        results: list[dict[str, Any]] = []
        for index, (kind, label) in enumerate(seeds, start=1):
            candidate_id = f"cand-{transcript_id}-{index}"
            candidate = {
                "id": candidate_id,
                "transcript_id": transcript_id,
                "kind": kind,
                "label": label,
                "confidence": round(0.5 + index * 0.1, 2),
                "review_status": "candidate",
                "public": False,
            }
            self.state["entity_candidates"][candidate_id] = candidate
            results.append(deepcopy(candidate))
        self._audit("entity.candidates-extracted", {"transcript_id": transcript_id, "count": len(results)})
        return results

    def validate_entity(self, candidate_id: str, reviewer: str) -> dict[str, Any]:
        candidate = self.state["entity_candidates"].get(candidate_id)
        if not candidate:
            raise KeyError(f"Unknown entity candidate: {candidate_id}")
        candidate["review_status"] = "validated"
        assertion_id = f"assert-{candidate_id}"
        assertion = {
            "id": assertion_id,
            "source_id": assertion_id,
            "candidate_id": candidate_id,
            "label": candidate["label"],
            "kind": candidate["kind"],
            "review_status": "validated",
            "reviewer": reviewer,
            "uncertainty": "human-reviewed demo assertion; not authoritative",
            "validated_at": _now(),
            "public": True,
        }
        self.state["graph_assertions"][assertion_id] = assertion
        self._audit("graph.assertion-validated", {"assertion_id": assertion_id, "candidate_id": candidate_id})
        return deepcopy(assertion)

    def public_graph(self) -> dict[str, Any]:
        assertions = [
            deepcopy(assertion)
            for assertion in self.state["graph_assertions"].values()
            if assertion["review_status"] == "validated" and assertion["public"]
        ]
        return {"assertions": assertions}

    def create_exhibit(self, title: str, page_ids: list[str]) -> dict[str, Any]:
        reasons: list[str] = []
        for page_id in page_ids:
            page = self._page(page_id)
            rights = self.state["rights"][page["rights_id"]]
            provenance = self.state["provenance"][page["provenance_id"]]
            if not rights["can_public_exhibit"]:
                reasons.append(f"rights block public exhibit for {page_id}")
            if provenance["review_status"] not in {"curator-reviewed", "public-release-approved"}:
                reasons.append(f"provenance review blocks public exhibit for {page_id}")
            if self._has_active_takedown(page_id):
                reasons.append(f"takedown request blocks public exhibit for {page_id}")

        exhibit_id = f"exhibit-{len(self.state['exhibits']) + 1}"
        exhibit = {
            "id": exhibit_id,
            "title": title,
            "page_ids": page_ids,
            "status": "blocked" if reasons else "published",
            "reasons": reasons,
            "created_at": _now(),
        }
        self.state["exhibits"][exhibit_id] = exhibit
        self._audit("exhibit.published" if not reasons else "exhibit.blocked", exhibit)
        return deepcopy(exhibit)

    def public_exhibits(self) -> list[dict[str, Any]]:
        exhibits = []
        for exhibit in self.state["exhibits"].values():
            if exhibit["status"] != "published":
                continue
            if any(self._has_active_takedown(page_id) for page_id in exhibit["page_ids"]):
                continue
            exhibits.append(deepcopy(exhibit))
        return exhibits

    def export_package(self, item_id: str) -> dict[str, Any]:
        item = deepcopy(self._item(item_id))
        item.pop("storage_location", None)
        page_exports = []
        rights_records: dict[str, Any] = {}
        provenance_records: dict[str, Any] = {}
        transcripts: dict[str, Any] = {}
        for page in self.state["pages"].values():
            if page["item_id"] != item_id:
                continue
            page_copy = deepcopy(page)
            page_copy.pop("internal_note", None)
            page_exports.append(page_copy)
            rights_records[page["rights_id"]] = deepcopy(self.state["rights"][page["rights_id"]])
            provenance_records[page["provenance_id"]] = deepcopy(self.state["provenance"][page["provenance_id"]])
            transcripts[page["transcript_id"]] = deepcopy(self.state["transcripts"][page["transcript_id"]])
        primary_page = page_exports[0]
        return {
            "id": f"export-{item_id}",
            "item": item,
            "pages": page_exports,
            "rights": rights_records[primary_page["rights_id"]],
            "all_rights": rights_records,
            "provenance": provenance_records,
            "transcripts": transcripts,
            "exported_at": _now(),
            "note": "Synthetic demonstrator export; OCR/entity uncertainty and rights metadata retained.",
        }

    def request_takedown(self, page_id: str, reason: str, contact: str) -> dict[str, Any]:
        self._page(page_id)
        request_id = f"td-{len(self.state['takedown_requests']) + 1}"
        request = {
            "id": request_id,
            "page_id": page_id,
            "reason": reason,
            "contact": contact,
            "status": "active",
            "created_at": _now(),
        }
        self.state["takedown_requests"][request_id] = request
        self._audit("takedown.requested", request)
        return deepcopy(request)

    def audit_events(self) -> list[dict[str, Any]]:
        return deepcopy(self.state["audit_events"])

    def _page(self, page_id: str) -> dict[str, Any]:
        page = self.state["pages"].get(page_id)
        if not page:
            raise KeyError(f"Unknown page: {page_id}")
        return page

    def _item(self, item_id: str) -> dict[str, Any]:
        item = self.state["items"].get(item_id)
        if not item:
            raise KeyError(f"Unknown item: {item_id}")
        return item

    def _transcript(self, transcript_id: str) -> dict[str, Any]:
        transcript = self.state["transcripts"].get(transcript_id)
        if not transcript:
            raise KeyError(f"Unknown transcript: {transcript_id}")
        return transcript

    def _has_active_takedown(self, page_id: str) -> bool:
        return any(
            request["page_id"] == page_id and request["status"] == "active"
            for request in self.state["takedown_requests"].values()
        )

    def _audit(self, event_type: str, payload: dict[str, Any]) -> None:
        self.state["audit_events"].append(
            {"id": f"audit-{len(self.state['audit_events']) + 1}", "type": event_type, "payload": deepcopy(payload), "at": _now()}
        )
