import { useEffect, useState } from 'react';

export function LogViewer() {
  const [logs, setLogs] = useState<string[]>([]);
  const [levelCounts, setLevelCounts] = useState<Record<string, number>>({});
  const [ws, setWs] = useState<WebSocket | null>(null);

  useEffect(() => {
    // Connect to backend WebSocket for structured logs
    const ws = new WebSocket(`ws://${window.location.host}/ws/logs`);
    setWs(ws);

    ws.onmessage = (event) => {
      try {
        const logEntry = JSON.parse(event.data);
        setLogs((prev) => {
          const newLogs = [logEntry, ...prev].slice(0, 100);
          const levelCounts = { ...prev.reduce<Record<string, number>>(
            (acc, log) => {
              const level = log.level || 'info';
              acc[level] = (acc[level] || 0) + 1;
              return acc;
            },
            {}
          ), ...levelCounts };
          setLevelCounts(levelCounts);
          return newLogs;
        });
      } catch (e) {
        // ignore malformed messages
      }
    };

    ws.onclose = () => {
      // attempt reconnect after a delay
      setTimeout(() => {
        ws.reconnect();
      }, 3000);
    };

    return () => {
      ws.close();
    };
  }, []);

  const renderLogs = logs.slice(0, 50).map((log, i) => {
    const parsed = JSON.parse(log);
    const level = parsed.level || 'info';
    const timestamp = new Date(parsed.timestamp || Date.now()).toLocaleTimeString();
    const message = parsed.message || '';
    const className = `log-entry log-level-${level}`;
    return (
      <div key={i} className="log-entry px-3 py-1 text-xs font-mono whitespace-pre-wrap">
        <span className="text-gray-400">{timestamp} </span>
        <span className={`text-${level === 'error' ? 'red' : level === 'warn' ? 'amber' : 'blue'}-500} ml-2">{level.toUpperCase()}</span>
        <span className="ml-2 text-gray-300">•</span>
        <span>{message}</span>
      </div>
    );
  });

  return (
    <div className="bg-gray-900 rounded-lg p-4 max-h-80 overflow-y-auto">
      <div className="flex items-center justify-between mb-2">
        <h2 className="text-sm font-medium text-gray-300">Structured Logs</h2>
        <div className="flex gap-2">
          {Object.entries(levelCounts).map(([level, count]) => (
            <span
              key={level}
              className={`text-xs px-2 py-0.5 rounded text-[${level === 'error' ? 'red' : level === 'warn' ? 'amber' : 'blue'}-500} border border-[${level === 'error' ? 'red' : level === 'warn' ? 'amber' : 'blue'}-500]/2`
            >{level}: {count}</span>
          ))}
        </div>
      </div>
      <div className="space-y-1">{renderLogs}</div>
    </div>
  );
}
