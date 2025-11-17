from __future__ import annotations

from typing import Dict

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .alerts.alert_manager import AlertManager
from .compliance.regulatory import ComplianceMapper
from .data_ingestion.pipeline import DataIngestionPipeline
from .engine import ScoringEngine
from .explainability.xai import ExplainabilityEngine
from .models.ml_model import ESGModel
from .reports.report_generator import ReportGenerator
from .schemas import (
    AlertEvent,
    AlertSubscription,
    CompanyData,
    ESGScore,
    ReportRequest,
    ScoreRequest,
    ScoreResponse,
)

app = FastAPI(
    title="AI-Driven ESG Risk Scoring API",
    version="0.1.0",
    description="REST API for ESG scoring, alerts, explainability, and reporting.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

pipeline = DataIngestionPipeline()
model = ESGModel.load_pretrained()
xai_engine = ExplainabilityEngine()
alert_manager = AlertManager()
report_generator = ReportGenerator()
compliance_mapper = ComplianceMapper()
scoring_engine = ScoringEngine(model=model, xai_engine=xai_engine, compliance_mapper=compliance_mapper)

SCORE_STORE: Dict[str, ESGScore] = {}

# Default alerts to showcase streaming behavior.
alert_manager.upsert_subscription(
    AlertSubscription(name="High Risk Watchlist", threshold=55, direction="below")
)


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/companies/{company_id}/score", response_model=ScoreResponse)
def score_company(company_id: str, request: ScoreRequest) -> ScoreResponse:
    payload = request.data.dict()
    payload["company_id"] = company_id
    company_data: CompanyData = pipeline.ingest_company_data(payload)

    result = scoring_engine.score(
        company_data,
        include_explainability=request.include_explainability,
        include_compliance=request.include_compliance,
    )

    SCORE_STORE[company_id] = result.score
    alerts = alert_manager.evaluate(company_id, result.score.score)

    return ScoreResponse(score=result.score, alerts_triggered=alerts)


@app.get("/api/v1/companies/{company_id}/score", response_model=ESGScore)
def retrieve_score(company_id: str) -> ESGScore:
    if company_id not in SCORE_STORE:
        raise HTTPException(status_code=404, detail="Score not found")
    return SCORE_STORE[company_id]


@app.post("/api/v1/alerts", response_model=AlertSubscription)
def upsert_alert(alert: AlertSubscription) -> AlertSubscription:
    alert_manager.upsert_subscription(alert)
    return alert


@app.get("/api/v1/alerts", response_model=list[AlertEvent])
def list_alerts() -> list[AlertEvent]:
    return alert_manager.list_events()


@app.post("/api/v1/reports")
def generate_report(request: ReportRequest) -> Dict[str, str]:
    score = SCORE_STORE.get(request.company_id)
    if not score:
        raise HTTPException(status_code=404, detail="Score not found")
    path = report_generator.save_report(score, template=request.template, sections=request.sections)
    return {"report_path": str(path)}
