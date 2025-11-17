# Architecture Overview

```mermaid
graph TD
  Browser[React SPA] -->|HTTPS/JSON| API[FastAPI Backend]
  API --> DB[(PostgreSQL / TimescaleDB)]
  API --> Cache[(Redis - optional)]
  API --> Storage[(Object Storage - S3/GCS/Azure Blob)]
  API --> ML[ESG Scoring & XAI Service]

  subgraph ESG Platform
    API
    ML
  end
```

- Frontend: React + TypeScript SPA (dashboard, reports, admin).
- Backend: FastAPI application exposing REST APIs and orchestrating ESG scoring, explainability, alerts, and reporting.
- Data: PostgreSQL/TimescaleDB for transactional and time-series ESG data, plus object storage for reports and model artifacts.

