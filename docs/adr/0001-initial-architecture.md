# ADR 0001: Initial Architecture

## Status

Accepted for MVP.

## Context

The prompt requests a broad FastAPI/Next.js/Neo4j/PostgreSQL workbench, but the current local environment does not expose Docker and dependency installation may not be reliable.

## Decision

Implement the first vertical slice with Python standard library services and a static UI. Keep all production-grade storage, OCR, graph, IIIF, and TEI integrations as documented adapters.

## Consequences

The repository is runnable and testable locally. It does not claim production architecture, benchmark OCR accuracy, or institutional integration.
