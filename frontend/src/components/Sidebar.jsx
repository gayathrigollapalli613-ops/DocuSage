function Sidebar({ activeView, onViewChange }) {
  return (
    <aside className="sidebar">
      <p className="sidebar-label">WORKSPACE</p>

      <button
        className={`sidebar-link ${
          activeView === "overview" ? "active" : ""
        }`}
        onClick={() => onViewChange("overview")}
      >
        <span>⌂</span>
        Overview
      </button>

      <button
        className={`sidebar-link ${
          activeView === "documents" ? "active" : ""
        }`}
        onClick={() => onViewChange("documents")}
      >
        <span>▤</span>
        My Documents
      </button>

      <div className="sidebar-note">
        <span>✦</span>
        <strong>Your research workspace</strong>
        <p>Upload documents and organize your knowledge with DocuSage.</p>
      </div>
    </aside>
  );
}

export default Sidebar;