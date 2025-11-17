interface Props {
  title: string;
  score: number;
  riskLevel: string;
  dimensions: Record<string, number>;
  insights: string[];
}

const colorByRisk: Record<string, string> = {
  low: "#2E8B57",
  moderate: "#DAA520",
  high: "#C53030"
};

export default function ESGScoreCard({ title, score, riskLevel, dimensions, insights }: Props) {
  return (
    <div className="panel">
      <div className="panel-header">
        <h3>{title}</h3>
        <span style={{ color: colorByRisk[riskLevel] ?? "#222" }}>{riskLevel.toUpperCase()}</span>
      </div>
      <p className="score">{score.toFixed(1)}</p>
      <div className="dimensions">
        {Object.entries(dimensions).map(([dim, value]) => (
          <div key={dim}>
            <span>{dim.toUpperCase()}</span>
            <strong>{value.toFixed(1)}</strong>
          </div>
        ))}
      </div>
      <div>
        <h4>Insights</h4>
        <ul>
          {insights.map((insight) => (
            <li key={insight}>{insight}</li>
          ))}
        </ul>
      </div>
    </div>
  );
}
