import { useQuery } from "@tanstack/react-query";
import { getStatus } from "../services/systemService";

export default function Alerts() {
  const {
    data,
    isLoading,
    error,
  } = useQuery({
    queryKey: ["alerts"],
    queryFn: getStatus,
    refetchInterval: 5000,
  });

  if (isLoading) {
    return (
      <main>
        <h2>Alerts</h2>
        <p>Loading...</p>
      </main>
    );
  }

  if (error) {
    return (
      <main>
        <h2>Alerts</h2>
        <p>API connection error</p>
      </main>
    );
  }

  const alertCount = data.alerts;

  return (
    <main>
      <h2>Alerts</h2>

      <section className="panel">
        <h3>
          Current alerts: {alertCount}
        </h3>

        {alertCount === 0 ? (
          <p>
            ✅ System is operating normally.
          </p>
        ) : (
          <div>
            <p>
              ⚠️ Detected alerts requiring attention.
            </p>

            <ul>
              {Array.from(
                { length: alertCount },
                (_, index) => (
                  <li key={index}>
                    Alert #{index + 1}
                  </li>
                )
              )}
            </ul>
          </div>
        )}
      </section>
    </main>
  );
}