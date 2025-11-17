# TODO.md — ESG Scoring & Analytics Platform

A comprehensive, actionable checklist to take the **AI-driven ESG Scoring & Analytics Platform** from zero to production. Items are grouped by phases and include acceptance criteria, owner hints, and dependencies.

---

## 0) Project Bootstrapping & Governance

- [ ] **Project Management**
  - [ ] Create Kanban board (Backlog ▸ In Progress ▸ Review ▸ Done)
  - [ ] Define labels (backend, frontend, infra, docs, good-first-issue, P0-P3)
  - [ ] Define milestones/sprints (e.g., Sprint 1–4)

---

## 1) Architecture & Design

- [ ] **Data Model Design**
  - [ ] ERD for `User`, `Company`, `EsgInput`, `EsgScore`, `ConfigWeight`
  - [ ] Migration plan (Alembic)

- [ ] **Handling EU data, basic GDPR checklist (DPA readiness)

---

## 2) Backend Development

- [ ] **Database Integration**
  - [ ] PostgreSQL setup
  - [ ] Alembic migrations
  - [ ] Persistent storage for scores, alerts

- [ ] **Authentication & Authorization**
  - [ ] OAuth2/JWT
  - [ ] Role-based access control

---

## 3) Frontend Development

- [ ] **Advanced Features**
  - [ ] Portfolio view
  - [ ] Benchmarking tools
  - [ ] Admin configuration UI

---

## 4) Build & Deployment

- [ ] **CI/CD Pipeline**
  - [ ] GitHub Actions
  - [ ] Automated testing
  - [ ] Docker containerization

- [ ] **Infrastructure**
  - [ ] Cloud deployment (AWS/GCP/Azure)
  - [ ] Kubernetes orchestration
  - [ ] Monitoring and logging

---

## 5) Testing & Quality Assurance

- [ ] **Unit Tests**
  - [ ] Backend (pytest)
  - [ ] Frontend (Jest/React Testing Library)

- [ ] **Integration Tests**
  - [ ] API endpoints
  - [ ] End-to-end workflows

- [ ] **Performance Testing**
  - [ ] Load testing
  - [ ] ML model validation

- [ ] **Security Testing**
  - [ ] Penetration testing
  - [ ] Vulnerability scanning

- [ ] **Full Frontend Testing**
  - [ ] Navigation and interaction testing

- [ ] **Database Testing**
  - [ ] Integration and persistence testing (once implemented)

---

## 6) Data & ML Operations

- [ ] **Model Monitoring**
  - [ ] Drift detection
  - [ ] Performance metrics
  - [ ] Retraining pipelines

---

## 7) Compliance & Security

- [ ] **Advanced Security**
  - [ ] Encryption at rest/transit
  - [ ] Audit logging
  - [ ] GDPR compliance

- [ ] **Regulatory Alignment**
  - [ ] EU Taxonomy mapping
  - [ ] CSRD reporting
  - [ ] Industry standards

---

## 8) Documentation

- [ ] **Developer Guide**
  - [ ] Local setup and debugging
  - [ ] Coding standards & folder conventions
  - [ ] How to add a new ESG metric
  - [ ] How to modify weights & thresholds

- [ ] **User Guide**
  - [ ] Onboarding flow
  - [ ] Creating companies & entering ESG data
  - [ ] Running scores & reading dashboards
  - [ ] Downloading reports

- [ ] **Ops Runbook**
  - [ ] Deploy, rollback, backup restore
  - [ ] Rotating secrets
  - [ ] Upgrading DB schema

---

## 9) Release Plan

- [ ] **MVP+ (Sprint 3)**
  - [ ] Portfolio view with filters
  - [ ] PDF report export
  - [ ] Admin weights & thresholds UI
  - [ ] E2E tests and load test (basic)

- [ ] **Beta (Sprint 4)**
  - [ ] Sector-specific weight presets
  - [ ] Improved explanations & driver analytics
  - [ ] Observability + alerts
  - [ ] Security hardening pass

- [ ] **GA**
  - [ ] Staging → Production promotion checklist
  - [ ] Monitoring & incident response on-call
  - [ ] Post-GA backlog grooming

---

## 10) Definition of Done (DoD)

- [ ] All acceptance criteria met for feature
- [ ] Unit & API tests passing with coverage ≥ 80%
- [ ] Lint & type checks passing
- [ ] Docs updated (README/User Guide/Developer Guide)
- [ ] Security checklist items satisfied
- [ ] Demo on staging accepted by product owner

---

## 11) Nice-to-Haves / Future Work

- [ ] Sector-specific data schemas & scoring
- [ ] External data ingestion (news sentiment, filings)
- [ ] ML-based scoring enhancement (regressors/transformers)
- [ ] Multi-tenancy (org boundaries, SSO/SAML)
- [ ] Audit log viewer, webhooks for events
- [ ] Internationalization (i18n) & localization
- [ ] Dark mode UI
- [ ] Mobile-optimized dashboards
- [ ] Benchmarking vs. peer companies & industry

---

### Owners (suggested)
- Tech Lead (backend, scoring)
- Frontend Lead (UX, dashboards)
- DevOps Engineer (CI/CD, infra)
- QA Lead (testing strategy)
- Product Owner (requirements, acceptance)

> Keep this file updated per sprint with links to issues & PRs.
