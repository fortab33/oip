export default function Settings() {
  return (
    <main>
      <h2>Settings</h2>

      <section className="panel">

        <h3>System Configuration</h3>

        <div className="setting-item">
          <span>System name</span>
          <strong>OIP Core</strong>
        </div>

        <div className="setting-item">
          <span>Environment</span>
          <strong>Production</strong>
        </div>

        <div className="setting-item">
          <span>API Status</span>
          <strong className="online">
            🟢 Online
          </strong>
        </div>

        <div className="setting-item">
          <span>Refresh interval</span>
          <strong>
            5 seconds
          </strong>
        </div>

      </section>

    </main>
  );
}