from __future__ import annotations

import datetime as dt
import random
from typing import Dict, List, Tuple

from ..schemas import CompanyData


class SentimentAnalyzer:
    """
    Placeholder sentiment analyzer.

    In production this would wrap a HuggingFace or Vertex AI model. We provide a
    deterministic-yet-randomized sentiment score for demo purposes so that the
    API can be exercised without provisioning ML resources.
    """

    def __init__(self, seed: int = 42):
        self.random = random.Random(seed)

    def analyze(self, company_id: str, documents: List[str]) -> float:
        if not documents:
            return 0.0
        hash_val = hash(company_id) % 997
        noise = self.random.uniform(-0.1, 0.1)
        polarity = sum(1 if "good" in doc.lower() else -0.5 for doc in documents)
        score = (hash_val % 20) / 20 - 0.5 + noise + 0.05 * polarity
        return max(-1.0, min(1.0, score))


class DataIngestionPipeline:
    def __init__(self):
        self.sentiment = SentimentAnalyzer()

    def collect_financials(self, company_id: str) -> Dict[str, float]:
        # placeholder data
        base = abs(hash(company_id)) % 1000
        return {
            "emissions": float(base + 1000),
            "energy_mix_renewable_pct": float((base % 70) + 10),
        }

    def collect_hr_data(self, company_id: str) -> Dict[str, float]:
        incidents = abs(hash(company_id + "hr")) % 10
        diversity = 20 + (incidents * 5)
        return {
            "board_diversity_pct": float(min(diversity, 60)),
            "labor_incidents": incidents,
        }

    def collect_compliance_data(self, company_id: str) -> Dict[str, float]:
        open_cases = abs(hash(company_id + "compliance")) % 3
        supply_incidents = abs(hash(company_id + "supply")) % 5
        return {
            "compliance_issues": open_cases,
            "supply_chain_incidents": supply_incidents,
        }

    def collect_unstructured_data(self, company_id: str) -> Tuple[List[str], List[str]]:
        # In real life we would pull RSS/news/social data here.
        news = [
            f"{company_id} reports progress on renewable initiatives",
            f"{company_id} faces investigation on labor standards",
        ]
        social = [
            "Investors happy about sustainability roadmap",
            "Criticism regarding supply chain transparency",
        ]
        return news, social

    def process_documents(self, company_id: str) -> float:
        news, social = self.collect_unstructured_data(company_id)
        docs = news + social
        return self.sentiment.analyze(company_id, docs)

    def build_record(self, company_id: str, overrides: Dict[str, float]) -> CompanyData:
        financials = self.collect_financials(company_id)
        hr = self.collect_hr_data(company_id)
        compliance = self.collect_compliance_data(company_id)
        sentiment = self.process_documents(company_id)

        merged: Dict[str, float] = {
            **financials,
            **hr,
            **compliance,
            "sentiment_score": sentiment,
        }
        merged.update(overrides)

        return CompanyData(
            company_id=company_id,
            name=overrides.get("name", company_id.title()),
            industry=overrides.get("industry"),
            emissions=merged["emissions"],
            energy_mix_renewable_pct=merged["energy_mix_renewable_pct"],
            board_diversity_pct=merged["board_diversity_pct"],
            labor_incidents=int(merged["labor_incidents"]),
            compliance_issues=int(merged["compliance_issues"]),
            supply_chain_incidents=int(merged["supply_chain_incidents"]),
            sentiment_score=merged["sentiment_score"],
            metadata={
                "ingested_at": dt.datetime.utcnow().isoformat(),
                "sources": "financials, hr, compliance, sentiment",
            },
        )

    def ingest_company_data(self, payload: Dict) -> CompanyData:
        company_id = payload.get("company_id") or payload.get("name", "unknown").lower()
        return self.build_record(company_id, payload)
