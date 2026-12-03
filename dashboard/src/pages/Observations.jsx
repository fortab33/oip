import { useQuery } from "@tanstack/react-query";
import { getStatus } from "../services/systemService";

export default function Observations() {
  const {
    data,
    isLoading,
    error,
  } = useQuery({
    queryKey: ["observations"],
    queryFn: getStatus,
    refetchInterval: 5000,
  });

  if (isLoading) {
    return (
      <main>
        <h2>Observations</h2>
        <p>Loading...</p>
      </main>
    );
  }

  if (error) {
    return (
      <main>
        <h2>Observations</h2>
        <p>API connection error</p>
      </main>
    );
  }

  const count = data.observations;

  return (
    <main>
      <h2>Observations</h2>

      <section className="panel">
        <h3>
          Total observations: {count}
        </h3>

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
              <td>
                {new Date().toLocaleTimeString("pl-PL")}
              </td>
              <td>
                System Scan
              </td>
              <td>
                🟢 Recorded
              </td>
            </tr>

            <tr>
              <td>
                10:15
              </td>
              <td>
                Data Check
              </td>
              <td>
                🟢 Completed
              </td>
            </tr>

            <tr>
              <td>
                11:30
              </td>
              <td>
                Monitoring
              </td>
              <td>
                🟢 Active
              </td>
            </tr>
          </tbody>
        </table>
      </section>
    </main>
  );
}