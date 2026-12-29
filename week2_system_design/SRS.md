# Software Requirements Specification (SRS) — DevInsight AI Lite

## 1. Scope & Users
- **Users:** Developer, QA/Triage Engineer, Project Maintainer.
- **Core Goal:** Track software issues persistently, filter/search them, detect near-duplicate reports via TF-IDF + cosine similarity, and verify changes via automated CI.

## 2. Functional Requirements
| ID | Requirement | Measurable Acceptance Condition |
| :--- | :--- | :--- |
| FR-01 | Create Issue | `POST /issues` validates payload and returns `201 Created` with persisted `id`. |
| FR-02 | List & Query Issues | `GET /issues` returns JSON list; supports filtering by `status` and `priority` (when implemented). |
| FR-03 | Read / Update / Delete | `GET/PUT/DELETE /issues/{id}` return `200`/`204` for valid IDs and `404` for unknown IDs. |
| FR-04 | Duplicate Check | `POST /api/issues/check-duplicate` returns ranked matches (`similarity_score`) and `is_potential_duplicate`. |
| FR-05 | Health Check | `GET /health` returns `200 OK` with database connectivity status. |

## 3. Non-Functional Requirements
- **Reliability:** Failed DB writes trigger `rollback()` and return safe HTTP error responses without leaking stack traces.
- **Testability:** Core routes and validation pass `pytest -v` in an isolated test environment.
- **Portability:** Database connection reads `DATABASE_URL` from environment (PostgreSQL in deployment, SQLite locally).
- **Security & Hygiene:** Secrets stay in environment variables; `.venv/`, `__pycache__/`, and local DB files remain excluded from Git.