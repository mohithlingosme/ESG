from __future__ import annotations

from typing import Dict, List

from ..schemas import AlertEvent, AlertSubscription


class AlertManager:
    def __init__(self):
        self.subscriptions: Dict[str, AlertSubscription] = {}
        self.events: List[AlertEvent] = []

    def upsert_subscription(self, alert: AlertSubscription) -> None:
        self.subscriptions[alert.name] = alert

    def remove_subscription(self, name: str) -> None:
        self.subscriptions.pop(name, None)

    def evaluate(self, company_id: str, score: float) -> List[str]:
        triggered: List[str] = []
        for alert in self.subscriptions.values():
            if alert.direction == "below" and score <= alert.threshold:
                triggered.append(alert.name)
                self.events.append(
                    AlertEvent(
                        alert_name=alert.name,
                        company_id=company_id,
                        message=f"{company_id} score {score:.1f} below threshold {alert.threshold}",
                    )
                )
            if alert.direction == "above" and score >= alert.threshold:
                triggered.append(alert.name)
                self.events.append(
                    AlertEvent(
                        alert_name=alert.name,
                        company_id=company_id,
                        message=f"{company_id} score {score:.1f} above threshold {alert.threshold}",
                    )
                )
        return triggered

    def list_events(self) -> List[AlertEvent]:
        return list(self.events)[-100:]
