# ERD & System Architecture — DevInsight AI Lite

## 1. Entity-Relationship Diagram (Mermaid)
```mermaid
erDiagram
    ISSUES {
        int id PK
        varchar title
        text description
        varchar status
        varchar priority
        datetime created_at
    }