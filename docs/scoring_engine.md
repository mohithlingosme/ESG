# Scoring Engine Design

- Pluggable interface: `score(inputs: dict, weights: dict | None) -> ScoreResult`.
- Supports heuristic scoring and model-based scoring (loaded from artifacts).
- Produces:
  - overall score (0–100),
  - dimension scores (E/S/G),
  - feature-level contributions for explainability,
  - optional compliance mapping.

