import Header from "../components/Header";
import Sidebar from "../components/Sidebar";

import Dashboard from "../pages/Dashboard";
import Alerts from "../pages/Alerts";
import Observations from "../pages/Observations";
import Settings from "../pages/Settings";

import { Routes, Route } from "react-router-dom";

export default function MainLayout() {
  return (
    <div className="layout">
      <Header />

      <div className="content">
        <Sidebar />

        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/alerts" element={<Alerts />} />
          <Route path="/observations" element={<Observations />} />
          <Route path="/settings" element={<Settings />} />
        </Routes>
      </div>
    </div>
  );
}