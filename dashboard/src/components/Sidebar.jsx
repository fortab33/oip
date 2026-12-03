import { NavLink } from "react-router-dom";

export default function Sidebar() {
  return (
    <nav className="top-nav">
      <NavLink to="/">
        Dashboard
      </NavLink>

      <NavLink to="/alerts">
        Alerts
      </NavLink>

      <NavLink to="/observations">
        Observations
      </NavLink>

      <NavLink to="/settings">
        Settings
      </NavLink>
    </nav>
  );
}