# Data Model (Conceptual)

Core entities:

- `User`: identity, role, organization affiliation.
- `Company`: company under ESG evaluation (name, identifiers, sector).
- `EsgInput`: normalized ESG indicators and raw metrics for a company snapshot.
- `EsgScore`: computed scores (overall + E/S/G breakdown, risk level, metadata).
- `ConfigWeight`: configurable scoring weights by sector/region/use case.

Migrations will be managed with Alembic once the relational layer is wired to PostgreSQL.

