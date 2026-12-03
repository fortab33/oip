import { useQuery } from "@tanstack/react-query";
import { getStatus } from "../services/systemService";
import StatusCard from "../components/StatusCard";

export default function Dashboard() {
  const {
    data,
    isLoading,
    error,
  } = useQuery({
    queryKey: ["status"],
    queryFn: getStatus,
    refetchInterval: 5000,
  });

  if (isLoading) {
    return (
      <main>
        <h2>Dashboard</h2>
        <p>Loading...</p>
      </main>
    );
  }

  if (error) {
    return (
      <main>
        <h2>Dashboard</h2>
        <p>Cannot connect to API.</p>
      </main>
    );
  }

  return (
    <main>
      <h2>Dashboard</h2>

      <div className="cards">
        <StatusCard
  title="System Status"
  value={data.status}
  color="#22c55e"
  icon="🟢"
/>

        <StatusCard
  title="Alerts"
  value={data.alerts}
  color={
    data.alerts === 0
      ? "#22c55e"
      : data.alerts < 4
        ? "#f59e0b"
        : "#ef4444"
  }
  icon={
    data.alerts === 0
      ? "✅"
      : "⚠️"
  }
/>

        <StatusCard
  title="Observations"
  value={data.observations}
  color="#3b82f6"
  icon="👁️"
/>

        <StatusCard
  title="Users"
  value={data.users}
  color="#a855f7"
  icon="👤"
/>
      </div>

      <section className="panel">
        <h3>Recent Activity</h3>

        <table>
          <thead>
            <tr>
              <th>Time</th>
              <th>Type</th>
              <th>Status</th>
            </tr>
          </thead>

          <tbody>
            <tr>
              <td>09:15</td>
              <td>System Start</td>
              <td>✅ OK</td>
            </tr>

            <tr>
              <td>09:42</td>
              <td>Health Check</td>
              <td>🟢 Healthy</td>
            </tr>

            <tr>
              <td>10:18</td>
              <td>Observation</td>
              <td>Recorded</td>
            </tr>
          </tbody>
        </table>
      </section>
    </main>
  );
}