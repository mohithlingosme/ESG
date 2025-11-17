from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Dict, List

from ..schemas import ESGScore


class ReportGenerator:
    def __init__(self, output_dir: Path | str = "generated_reports"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def build_sections(self, score: ESGScore, sections: List[str] | None) -> List[str]:
        selected = sections or [
            "overview",
            "drivers",
            "recommendations",
            "compliance",
        ]
        content: List[str] = []
        if "overview" in selected:
            content.append(
                f"## Overview\nOverall ESG score for {score.company_id}: {score.score:.1f} ({score.risk_level})"
            )
        if "drivers" in selected:
            drivers = "\n".join(f"- {k.name.title()}: {v:.1f}" for k, v in score.dimension_scores.items())
            content.append("## Key Drivers\n" + drivers)
        if "recommendations" in selected:
            tips = "\n".join(f"- {insight}" for insight in score.insights)
            content.append("## Recommendations\n" + tips)
        if "compliance" in selected:
            comp_lines = []
            for framework, values in score.compliance.items():
                fractions = ", ".join(f"{dim}: {val:.0%}" for dim, val in values.items())
                comp_lines.append(f"- {framework}: {fractions}")
            content.append("## Compliance Posture\n" + "\n".join(comp_lines))
        return content

    def render_markdown(self, score: ESGScore, sections: List[str] | None = None) -> str:
        header = f"# ESG Executive Report\nGenerated: {dt.datetime.utcnow():%Y-%m-%d %H:%M UTC}\n"
        body = "\n\n".join(self.build_sections(score, sections))
        return header + "\n\n" + body

    def save_report(self, score: ESGScore, template: str, sections: List[str] | None = None) -> Path:
        del template  # placeholder for template-specific rendering
        markdown = self.render_markdown(score, sections)
        path = self.output_dir / f"{score.company_id}_esg_report.md"
        path.write_text(markdown, encoding="utf-8")
        return path
