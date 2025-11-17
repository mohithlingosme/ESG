from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

from ..compliance.regulatory import ComplianceMapper
from ..explainability.xai import ExplainabilityEngine
from ..models.ml_model import ESGModel
from ..schemas import CompanyData, ESGDimension, ESGScore


@dataclass
class ScoreResult:
    """
    Normalized result object produced by the scoring engine.

    This keeps the orchestration logic (ingestion → model → XAI → compliance)
    in one place so it can be reused by API endpoints, batch jobs, and
    report generators.
    """

    score: ESGScore


class ScoringEngine:
    def __init__(
        self,
        model: ESGModel,
        xai_engine: ExplainabilityEngine,
        compliance_mapper: ComplianceMapper,
    ) -> None:
        self.model = model
        self.xai_engine = xai_engine
        self.compliance_mapper = compliance_mapper

    @staticmethod
    def _risk_level(overall: float) -> str:
        if overall >= 75:
            return "low"
        if overall >= 55:
            return "moderate"
        return "high"

    def score(
        self,
        company_data: CompanyData,
        include_explainability: bool = True,
        include_compliance: bool = True,
    ) -> ScoreResult:
        overall, dimensions = self.model.predict(company_data)
        raw_contribs = self.model.explain(company_data)
        explainability = (
            self.xai_engine.explain(company_data, raw_contribs) if include_explainability else {}
        )

        risk_level = self._risk_level(overall)
        score = ESGScore(
            company_id=company_data.company_id,
            score=overall,
            risk_level=risk_level,
            dimension_scores=dimensions,
            insights=self._build_insights(dimensions),
            explainability=explainability,
            compliance={},
        )

        if include_compliance:
            self.compliance_mapper.annotate_score(score)

        return ScoreResult(score=score)

    @staticmethod
    def _build_insights(dimensions: Dict[ESGDimension, float]) -> List[str]:
        insights: List[str] = []
        env = dimensions.get(ESGDimension.environmental, 50)
        soc = dimensions.get(ESGDimension.social, 50)
        gov = dimensions.get(ESGDimension.governance, 50)

        if env < 60:
            insights.append("Increase renewable energy usage to improve environmental performance.")
        if soc < 60:
            insights.append("Address labor practices and diversity to strengthen social metrics.")
        if gov < 60:
            insights.append("Resolve outstanding compliance issues to enhance governance.")
        if not insights:
            insights.append("Maintain current ESG practices while seeking continuous improvement.")
        return insights

