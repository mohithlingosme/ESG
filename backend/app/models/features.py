from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List

import numpy as np
import pandas as pd

from ..schemas import CompanyData


BASE_COLUMNS: List[str] = [
    "emissions",
    "energy_mix_renewable_pct",
    "board_diversity_pct",
    "labor_incidents",
    "compliance_issues",
    "supply_chain_incidents",
    "sentiment_score",
]


@dataclass
class FeatureEngineer:
    """
    Shared feature engineering utility used by both the trainer and inference layer.

    The goal is to maintain parity between offline training features and the
    online scoring pipeline while still being lightweight enough for local runs.
    """

    feature_order: Iterable[str] = field(
        default_factory=lambda: (
            "emissions_log",
            "renewable_ratio",
            "board_diversity_ratio",
            "labor_incidents_sqrt",
            "compliance_issues_sqrt",
            "supply_chain_sqrt",
            "sentiment_score",
            "compliance_burden",
            "incident_intensity",
            "positive_sentiment_energy",
            "negative_sentiment_flag",
            "governance_signal",
        )
    )

    def transform_record(self, record: Dict[str, float]) -> Dict[str, float]:
        emissions = float(record["emissions"])
        renewable = float(record["energy_mix_renewable_pct"])
        board_div = float(record["board_diversity_pct"])
        labor = float(record["labor_incidents"])
        compliance = float(record["compliance_issues"])
        supply = float(record["supply_chain_incidents"])
        sentiment = float(record["sentiment_score"])

        renewable_ratio = renewable / 100.0
        board_ratio = board_div / 100.0
        compliance_burden = compliance + supply
        incident_intensity = labor / (board_div + 1.0)

        features = {
            "emissions_log": np.log1p(emissions),
            "renewable_ratio": renewable_ratio,
            "board_diversity_ratio": board_ratio,
            "labor_incidents_sqrt": np.sqrt(labor + 1),
            "compliance_issues_sqrt": np.sqrt(compliance + 1),
            "supply_chain_sqrt": np.sqrt(supply + 1),
            "sentiment_score": sentiment,
            "compliance_burden": compliance_burden,
            "incident_intensity": incident_intensity,
            "positive_sentiment_energy": renewable_ratio * (sentiment + 1),
            "negative_sentiment_flag": float(sentiment < 0),
            "governance_signal": board_ratio - (compliance * 0.02),
        }
        return {name: float(features[name]) for name in self.feature_names}

    @property
    def feature_names(self) -> List[str]:
        return list(self.feature_order)

    def transform_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        missing_cols = set(BASE_COLUMNS) - set(df.columns)
        if missing_cols:
            raise ValueError(f"Missing required columns in dataset: {missing_cols}")
        records = df[BASE_COLUMNS].to_dict(orient="records")
        transformed = [self.transform_record(record) for record in records]
        return pd.DataFrame(transformed, columns=self.feature_names)

    def from_company(self, data: CompanyData) -> Dict[str, float]:
        record = {
            "emissions": data.emissions,
            "energy_mix_renewable_pct": data.energy_mix_renewable_pct,
            "board_diversity_pct": data.board_diversity_pct,
            "labor_incidents": data.labor_incidents,
            "compliance_issues": data.compliance_issues,
            "supply_chain_incidents": data.supply_chain_incidents,
            "sentiment_score": data.sentiment_score,
        }
        return self.transform_record(record)
