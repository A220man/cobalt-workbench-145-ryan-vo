import { useEffect, useState } from 'react';

export function useLogs() {
  const [logs, setLogs] = useState<string[]>([]);
  const [levelCounts, setLevelCounts] = useState<Record<string, number>>({});
  const [ws, setWs] = useState<WebSocket | null>(null);

  useEffect(() => {
    const ws = new WebSocket(`ws://${window.location.host}/ws/logs`);
    setWs(ws);

    ws.onmessage = (event: MessageEvent) => {
      try {
        const logEntry = JSON.parse(event.data);
        setLogs((prev) => {
          const newLogs = [logEntry, ...prev].slice(0, 200);
          return newLogs;
        });
        setLevelCounts((prev) => {
          const level = logEntry.level || 'info';
          const updated = { ...prev };
          updated[level] = (updated[level] || 0) + 1;
          return updated;
        });
      } catch (e) {
        // ignore malformed messages
      }
    };

    ws.onclose = () => {
      setTimeout(() => {
        ws.reconnect();
      }, 3000);
    };

    return () => {
      ws.close();
    };
  }, []);

  return { logs, levelCounts, ws };
}
