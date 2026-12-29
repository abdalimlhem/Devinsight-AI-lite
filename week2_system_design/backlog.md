# Prioritized Backlog — DevInsight AI Lite

| Priority | ID | Item | Linked Req | Acceptance Criteria | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P0 | BL-01 | SQLAlchemy `Issue` model & Pydantic schemas | FR-01, FR-03 | CRUD persists across restarts; invalid payload returns `422`. | Done |
| P0 | BL-02 | TF-IDF cosine similarity endpoint | FR-04 | Returns `matches` and `is_potential_duplicate` with `422` on short input. | Done |
| P1 | BL-03 | Env-based `DATABASE_URL` + `/health` | FR-05 | Works on Neon PostgreSQL & local SQLite; `/health` returns `200`. | Pending |
| P1 | BL-04 | Search & status/priority filter in UI/API | FR-02 | Filtering returns matching subset and empty state on no match. | Pending |
| P2 | BL-05 | Isolated `pytest` DB fixture + CI cleanup | FR-01..FR-05 | `pytest -v` passes without mutating production/local `issues.db`. | Pending |