import { useEffect, useMemo, useState } from "react";
import axios from "axios";
import ESGScoreCard from "./components/ESGScoreCard";
import ScoreTrendChart from "./components/ScoreTrendChart";
import AlertFeed from "./components/AlertFeed";

type DimensionScores = Record<string, number>;

interface ScoreResponse {
  score: {
    company_id: string;
    score: number;
    risk_level: string;
    dimension_scores: DimensionScores;
    insights: string[];
    explainability: Record<string, number>;
    compliance: Record<string, Record<string, number>>;
  };
  alerts_triggered: string[];
}

const DEFAULT_COMPANY = "demo-company";

function App() {
  const [esgScore, setEsgScore] = useState<ScoreResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchScore = async () => {
    try {
      setLoading(true);
      const payload = {
        data: {
          company_id: DEFAULT_COMPANY,
          name: "Demo Company",
          emissions: 1200,
          energy_mix_renewable_pct: 32,
          board_diversity_pct: 45,
          labor_incidents: 2,
          compliance_issues: 1,
          supply_chain_incidents: 3,
          sentiment_score: 0.1
        }
      };
      const { data } = await axios.post<ScoreResponse>(
        `/api/v1/companies/${DEFAULT_COMPANY}/score`,
        payload
      );
      setEsgScore(data);
      setError(null);
    } catch (err) {
      setError("Unable to load ESG score. Is the API running on :8000?");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchScore();
  }, []);

  const trendData = useMemo(() => {
    if (!esgScore) return [];
    const base = esgScore.score.score;
    return Array.from({ length: 6 }).map((_, idx) => ({
      month: `M-${6 - idx}`,
      score: base - idx * 2 + Math.random() * 3
    }));
  }, [esgScore]);

  return (
    <div className="app-container">
      <header>
        <h1>ESG Intelligence</h1>
        <p>Real-time ESG risk scoring, alerts, and benchmarking.</p>
        <button onClick={fetchScore}>Refresh Data</button>
      </header>

      {loading && <p>Loading ESG metrics...</p>}
      {error && <p className="error">{error}</p>}

      {esgScore && (
        <>
          <section className="grid">
            <ESGScoreCard
              title="Overall ESG Score"
              score={esgScore.score.score}
              riskLevel={esgScore.score.risk_level}
              dimensions={esgScore.score.dimension_scores}
              insights={esgScore.score.insights}
            />
            <ScoreTrendChart data={trendData} />
          </section>
          <section className="grid">
            <AlertFeed alerts={esgScore.alerts_triggered} eventsEndpoint="/api/v1/alerts" />
            <div className="panel">
              <h3>Explainability</h3>
              <ul>
                {Object.entries(esgScore.score.explainability).map(([feature, contribution]) => (
                  <li key={feature}>
                    <strong>{feature}:</strong> {contribution.toFixed(2)}
                  </li>
                ))}
              </ul>
            </div>
          </section>
        </>
      )}
    </div>
  );
}

export default App;
