from __future__ import annotations

from typing import Dict

from ..schemas import ESGDimension, ESGScore


class ComplianceMapper:
    """
    Maps dimension-level scores to common ESG frameworks.
    """

    FRAMEWORK_WEIGHTS = {
        "EU Taxonomy": {
            ESGDimension.environmental: 0.6,
            ESGDimension.social: 0.2,
            ESGDimension.governance: 0.2,
        },
        "GRI": {
            ESGDimension.environmental: 0.4,
            ESGDimension.social: 0.4,
            ESGDimension.governance: 0.2,
        },
        "SASB": {
            ESGDimension.environmental: 0.3,
            ESGDimension.social: 0.3,
            ESGDimension.governance: 0.4,
        },
    }

    def compute_compliance(self, dimension_scores: Dict[ESGDimension, float]) -> Dict[str, Dict[str, float]]:
        compliance: Dict[str, Dict[str, float]] = {}
        for framework, weights in self.FRAMEWORK_WEIGHTS.items():
            compliance[framework] = {
                dim.value: (dimension_scores[dim] / 100) * weight
                for dim, weight in weights.items()
            }
        return compliance

    def annotate_score(self, score: ESGScore) -> ESGScore:
        score.compliance = self.compute_compliance(score.dimension_scores)
        return score
