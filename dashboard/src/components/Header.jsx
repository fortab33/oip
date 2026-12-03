export default function Header() {
  const now = new Date();

  return (
    <header className="header">
      <div>
        <h1>OIP</h1>
        <small>{now.toLocaleTimeString("pl-PL")}</small>
      </div>

      <div className="status-dot"></div>
    </header>
  );
}