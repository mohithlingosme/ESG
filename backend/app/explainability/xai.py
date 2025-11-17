from __future__ import annotations

from typing import Dict

from ..schemas import CompanyData


class ExplainabilityEngine:
    """
    Thin abstraction that would normally wrap SHAP/LIME.

    We keep a deterministic explanation strategy that maps model contributions
    to friendly feature descriptions so that the API consumer still receives
    actionable insights.
    """

    FEATURE_LABELS = {
        "emissions": "Scope 1/2 emissions intensity",
        "energy_mix_renewable_pct": "Renewable energy mix",
        "board_diversity_pct": "Board diversity",
        "labor_incidents": "Labor-related incidents",
        "compliance_issues": "Regulatory and compliance findings",
        "supply_chain_incidents": "Supply chain controversies",
        "sentiment_score": "News & social sentiment",
    }

    def format_explanations(self, contributions: Dict[str, float]) -> Dict[str, float]:
        formatted: Dict[str, float] = {}
        for feature, contribution in contributions.items():
            label = self.FEATURE_LABELS.get(feature, feature)
            formatted[label] = round(contribution, 3)
        return formatted

    def explain(self, data: CompanyData, contributions: Dict[str, float]) -> Dict[str, float]:
        del data  # placeholder to signal we would use the raw features for SHAP
        return self.format_explanations(contributions)
