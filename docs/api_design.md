# API Design

- RESTful JSON APIs, documented via FastAPI's OpenAPI docs at `/docs`.
- Key resource groups: auth, companies, ESG inputs/scores, alerts, reports.
- Error responses follow a problem+json-style contract where possible.

Example error:
```json
{
  "type": "https://clear-esg/errors/validation",
  "title": "Invalid ESG input payload",
  "status": 422,
  "detail": "emissions must be non-negative"
}
```

