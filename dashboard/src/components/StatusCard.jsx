export default function StatusCard({ title, value, color, icon }) {
  return (
    <div className="card">
      <div className="card-header">
        <span className="card-icon">
          {icon}
        </span>

        <h3>{title}</h3>
      </div>

      <p style={{ color }}>
        {value}
      </p>
    </div>
  );
}