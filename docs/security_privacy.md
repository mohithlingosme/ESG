# Security & Privacy Design

- JWT-based auth with short-lived access tokens and optional refresh tokens.
- RBAC roles: `admin`, `analyst`, `viewer` with least-privilege defaults.
- Sensitive attributes (user PII, access tokens) stored encrypted at rest where supported.
- Secrets provided via environment variables locally and secret managers in cloud deployments.

