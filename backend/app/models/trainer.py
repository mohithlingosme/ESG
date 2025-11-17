from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import joblib
import pandas as pd
from sklearn.ensemble import ExtraTreesRegressor, GradientBoostingRegressor, RandomForestRegressor, StackingRegressor
from sklearn.linear_model import RidgeCV
from sklearn.metrics import r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from ..schemas import ESGDimension
from .features import FeatureEngineer

ROOT_DIR = Path(__file__).resolve().parents[2]
DEFAULT_DATASET = ROOT_DIR / "data" / "sample_esg_dataset.csv"
DEFAULT_ARTIFACT = ROOT_DIR / "model_artifacts" / "esg_model.joblib"

DIMENSION_TARGETS: Dict[ESGDimension, str] = {
    ESGDimension.environmental: "environmental_score",
    ESGDimension.social: "social_score",
    ESGDimension.governance: "governance_score",
}


def load_dataset(dataset_path: Path = DEFAULT_DATASET) -> pd.DataFrame:
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset not found at {dataset_path}")
    return pd.read_csv(dataset_path)


def build_pipeline() -> Pipeline:
    base_estimators = [
        ("rf", RandomForestRegressor(n_estimators=350, max_depth=None, random_state=42)),
        ("gb", GradientBoostingRegressor(random_state=42)),
        ("et", ExtraTreesRegressor(n_estimators=400, random_state=42)),
    ]
    stacker = StackingRegressor(
        estimators=base_estimators,
        final_estimator=RidgeCV(),
        passthrough=True,
        n_jobs=None,
    )
    pipeline = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("model", stacker),
        ]
    )
    return pipeline


def compute_feature_importance(X: pd.DataFrame, y: pd.Series, feature_names: List[str]) -> Dict[str, float]:
    explainer_model = ExtraTreesRegressor(n_estimators=500, random_state=42)
    explainer_model.fit(X, y)
    importances = explainer_model.feature_importances_
    norm = importances.sum() or 1.0
    return {feature: float(score / norm) for feature, score in zip(feature_names, importances)}


def train_models(dataset_path: Path = DEFAULT_DATASET, artifact_path: Path = DEFAULT_ARTIFACT) -> Path:
    df = load_dataset(dataset_path)
    engineer = FeatureEngineer()
    feature_df = engineer.transform_dataframe(df)
    feature_names = engineer.feature_names

    overall_pipeline = build_pipeline()
    overall_pipeline.fit(feature_df, df["overall_score"])

    dimension_models: Dict[str, Pipeline] = {}
    metrics: Dict[str, float] = {}
    for dimension, target_col in DIMENSION_TARGETS.items():
        pipeline = build_pipeline()
        pipeline.fit(feature_df, df[target_col])
        dimension_models[dimension.value] = pipeline
        metrics[target_col] = float(
            r2_score(df[target_col], pipeline.predict(feature_df)) if len(df) > 1 else 1.0
        )

    importance = compute_feature_importance(feature_df, df["overall_score"], feature_names)

    artifact = {
        "overall": overall_pipeline,
        "dimensions": dimension_models,
        "feature_names": feature_names,
        "feature_importances": importance,
        "metrics": metrics,
        "training_rows": len(df),
        "dataset_path": str(dataset_path),
    }
    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(artifact, artifact_path)
    return artifact_path


def load_artifact(artifact_path: Path = DEFAULT_ARTIFACT):
    if not artifact_path.exists():
        return None
    return joblib.load(artifact_path)


if __name__ == "__main__":
    saved_path = train_models()
    print(f"Trained ESG RandomForest models saved to {saved_path}")
