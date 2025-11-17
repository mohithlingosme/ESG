import { useEffect, useState } from "react";
import axios from "axios";

interface Props {
  alerts: string[];
  eventsEndpoint: string;
}

interface AlertEvent {
  alert_name: string;
  company_id: string;
  message: string;
}

export default function AlertFeed({ alerts, eventsEndpoint }: Props) {
  const [events, setEvents] = useState<AlertEvent[]>([]);

  useEffect(() => {
    const fetchEvents = async () => {
      try {
        const { data } = await axios.get<AlertEvent[]>(eventsEndpoint);
        setEvents(data);
      } catch (error) {
        console.error("Unable to load alert events", error);
      }
    };
    fetchEvents();
    const interval = setInterval(fetchEvents, 10000);
    return () => clearInterval(interval);
  }, [eventsEndpoint]);

  return (
    <div className="panel">
      <div className="panel-header">
        <h3>Real-Time Alerts</h3>
        <span>{alerts.length} triggered</span>
      </div>
      <ul>
        {events.map((event) => (
          <li key={`${event.alert_name}-${event.company_id}`}>
            <strong>{event.alert_name}:</strong> {event.message}
          </li>
        ))}
        {events.length === 0 && <li>No active alerts.</li>}
      </ul>
    </div>
  );
}
