from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Optional, Tuple

import joblib
import numpy as np
import pandas as pd

from ..schemas import CompanyData, ESGDimension
from .features import FeatureEngineer


@dataclass
class ESGModelConfig:
    feature_weights: Dict[str, Dict[ESGDimension, float]]
    bias: Dict[ESGDimension, float]


ARTIFACT_PATH = Path(__file__).resolve().parents[2] / "model_artifacts" / "esg_model.joblib"


class ESGModel:
    """
    Lightweight scoring model that emulates a pre-trained ensemble.

    In production this class would wrap an actual ML artifact (e.g., XGBoost).
    Here we emulate behavior to keep the repo self-contained while exposing a
    consistent interface for the FastAPI service, explainability layer, and
    alerting logic.
    """

    def __init__(self, config: ESGModelConfig, artifact: Optional[Dict] = None):
        self.config = config
        self.artifact = artifact
        self.feature_engineer = FeatureEngineer()

    @classmethod
    def load_pretrained(cls) -> "ESGModel":
        artifact = cls._load_artifact()
        weights = {
            "emissions": {
                ESGDimension.environmental: -0.35,
                ESGDimension.social: -0.05,
                ESGDimension.governance: -0.05,
            },
            "energy_mix_renewable_pct": {
                ESGDimension.environmental: 0.40,
                ESGDimension.social: 0.05,
            },
            "board_diversity_pct": {
                ESGDimension.social: 0.30,
                ESGDimension.governance: 0.25,
            },
            "labor_incidents": {
                ESGDimension.social: -0.30,
            },
            "compliance_issues": {
                ESGDimension.governance: -0.40,
            },
            "supply_chain_incidents": {
                ESGDimension.environmental: -0.10,
                ESGDimension.social: -0.15,
            },
            "sentiment_score": {
                ESGDimension.social: 0.15,
                ESGDimension.governance: 0.10,
            },
        }
        bias = {
            ESGDimension.environmental: 50.0,
            ESGDimension.social: 55.0,
            ESGDimension.governance: 58.0,
        }
        return cls(ESGModelConfig(feature_weights=weights, bias=bias), artifact=artifact)

    @staticmethod
    def _load_artifact() -> Optional[Dict]:
        if ARTIFACT_PATH.exists():
            return joblib.load(ARTIFACT_PATH)
        return None

    def _feature_vector(self, data: CompanyData) -> Dict[str, float]:
        return self.feature_engineer.from_company(data)

    def _heuristic_dimensions(self, data: CompanyData) -> Dict[ESGDimension, float]:
        features = {
            "emissions": -np.log1p(data.emissions),
            "energy_mix_renewable_pct": data.energy_mix_renewable_pct / 100,
            "board_diversity_pct": data.board_diversity_pct / 100,
            "labor_incidents": -np.sqrt(data.labor_incidents + 1),
            "compliance_issues": -np.sqrt(data.compliance_issues + 1),
            "supply_chain_incidents": -np.sqrt(data.supply_chain_incidents + 1),
            "sentiment_score": data.sentiment_score,
        }
        outputs: Dict[ESGDimension, float] = {
            dimension: self.config.bias.get(dimension, 50.0)
            for dimension in ESGDimension
        }
        for feature, values in self.config.feature_weights.items():
            for dimension, weight in values.items():
                if feature in features:
                    outputs[dimension] += weight * features[feature] * 10

        # Clip to 0-100 bounds
        for dimension in outputs:
            outputs[dimension] = float(np.clip(outputs[dimension], 0, 100))
        return outputs

    def predict(self, data: CompanyData) -> Tuple[float, Dict[ESGDimension, float]]:
        if self.artifact:
            features = self._feature_vector(data)
            ordered = pd.DataFrame([[features[name] for name in self.artifact["feature_names"]]], columns=self.artifact["feature_names"])
            overall_model = self.artifact["overall"]
            overall_score = float(np.clip(overall_model.predict(ordered)[0], 0, 100))
            dimension_scores: Dict[ESGDimension, float] = {}
            for dim_name, model in self.artifact["dimensions"].items():
                dimension_scores[ESGDimension(dim_name)] = float(np.clip(model.predict(ordered)[0], 0, 100))
            return overall_score, dimension_scores

        dimensions = self._heuristic_dimensions(data)
        overall = float(np.mean(list(dimensions.values())))
        return overall, dimensions

    def _heuristic_contributions(self, data: CompanyData) -> Dict[str, float]:
        feature_inputs = {
            "emissions": -np.log1p(data.emissions),
            "energy_mix_renewable_pct": data.energy_mix_renewable_pct / 100,
            "board_diversity_pct": data.board_diversity_pct / 100,
            "labor_incidents": -np.sqrt(data.labor_incidents + 1),
            "compliance_issues": -np.sqrt(data.compliance_issues + 1),
            "supply_chain_incidents": -np.sqrt(data.supply_chain_incidents + 1),
            "sentiment_score": data.sentiment_score,
        }
        contributions: Dict[str, float] = {}
        for feature, values in self.config.feature_weights.items():
            base_value = feature_inputs.get(feature)
            if base_value is None:
                continue
            contributions[feature] = sum(weight * base_value for weight in values.values())
        return contributions

    def explain(self, data: CompanyData) -> Dict[str, float]:
        if self.artifact and self.artifact.get("feature_importances"):
            engineered = self._feature_vector(data)
            importances = self.artifact["feature_importances"]
            contributions: Dict[str, float] = {}
            for feature in self.artifact["feature_names"]:
                contributions[feature] = engineered[feature] * importances.get(feature, 0.0)
            return contributions

        return self._heuristic_contributions(data)
