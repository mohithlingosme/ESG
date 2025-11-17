from enum import Enum
from typing import Dict, List, Optional

from pydantic import BaseModel, Field


class ESGDimension(str, Enum):
    environmental = "environmental"
    social = "social"
    governance = "governance"


class CompanyData(BaseModel):
    company_id: str = Field(..., description="Unique company identifier")
    name: str
    industry: Optional[str] = None
    emissions: float = Field(..., ge=0)
    energy_mix_renewable_pct: float = Field(..., ge=0, le=100)
    board_diversity_pct: float = Field(..., ge=0, le=100)
    labor_incidents: int = Field(..., ge=0)
    compliance_issues: int = Field(0, ge=0)
    supply_chain_incidents: int = Field(0, ge=0)
    sentiment_score: float = Field(0, ge=-1, le=1)
    metadata: Dict[str, str] = Field(default_factory=dict)


class ESGScore(BaseModel):
    company_id: str
    score: float = Field(..., ge=0, le=100)
    risk_level: str
    dimension_scores: Dict[ESGDimension, float]
    insights: List[str]
    explainability: Dict[str, float]
    compliance: Dict[str, Dict[str, float]]


class ScoreRequest(BaseModel):
    data: CompanyData
    include_explainability: bool = True
    include_compliance: bool = True


class ScoreResponse(BaseModel):
    score: ESGScore
    alerts_triggered: List[str]


class AlertSubscription(BaseModel):
    name: str
    threshold: float = Field(..., ge=0, le=100)
    direction: str = Field("below", pattern="^(above|below)$")


class AlertEvent(BaseModel):
    alert_name: str
    company_id: str
    message: str


class ReportRequest(BaseModel):
    company_id: str
    template: str = "executive-summary"
    sections: Optional[List[str]] = None
