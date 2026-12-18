import { useEffect, useState } from "react";

import { getNetwork } from "./api/client";

import NetworkGraph from "./components/NetworkGraph";
import DetailsPanel from "./components/DetailsPanel";
import AnalysisPanel from "./components/AnalysisPanel";
import NetworkImport from "./components/NetworkImport";

import type {
  NetworkNode,
  NetworkResponse,
} from "./types/network";

import type { PathResponse } from "./types/analysis";

import "./styles.css";

function App() {
  const [data, setData] =
    useState<NetworkResponse | null>(null);

  const [selectedNode, setSelectedNode] =
    useState<NetworkNode | null>(null);

  const [selectedPath, setSelectedPath] =
    useState<PathResponse | null>(null);

  const [isCustom, setIsCustom] = useState(false);

  const [networkVersion, setNetworkVersion] =
    useState(0);

  const [loading, setLoading] = useState(true);

  const [error, setError] = useState("");

  const [attempt, setAttempt] = useState(0);

  // Load the default demo network
  useEffect(() => {
    const controller = new AbortController();

    let active = true;

    const timeout = window.setTimeout(() => {
      controller.abort();
    }, 10000);

    getNetwork(controller.signal)
      .then((result) => {
        if (!active) return;

        setData(result);
        setIsCustom(false);
        setLoading(false);
      })
      .catch(() => {
        if (!active) return;

        setError(
          "Unable to connect to the backend. " +
          "Make sure Uvicorn is running on port 8000."
        );

        setLoading(false);
      })
      .finally(() => {
        window.clearTimeout(timeout);
      });

    return () => {
      active = false;
      controller.abort();
      window.clearTimeout(timeout);
    };
  }, [attempt]);

  // Retry connection or restore demo network
  function retry() {
    setLoading(true);
    setError("");
    setData(null);
    setSelectedNode(null);
    setSelectedPath(null);
    setIsCustom(false);

    setNetworkVersion((previous) => previous + 1);
    setAttempt((previous) => previous + 1);
  }

  // Replace the active network after successful import
  function handleImport(importedData: NetworkResponse) {
    setData(importedData);
    setSelectedNode(null);
    setSelectedPath(null);
    setIsCustom(true);
    setError("");
    setLoading(false);

    setNetworkVersion((previous) => previous + 1);
  }

  return (
    <div className="app">
      <header className="app-header">
        <div className="brand">
          <div className="brand-icon">AG</div>

          <div>
            <h1>AttackGraph</h1>

            <p>
              Cybersecurity Attack Path Visualizer
            </p>
          </div>
        </div>

        <span className="demo-badge">
          {isCustom
            ? "Imported network"
            : "Fictional demo"}
        </span>
      </header>

      <main className="main-content">
        <section className="intro">
          <p className="eyebrow">
            DEFENSIVE SECURITY INTELLIGENCE
          </p>

          <h2>Network Overview</h2>

          <p>
            Explore modeled network relationships,
            critical assets and defensive priorities.
          </p>
        </section>

        {loading && (
          <div className="status-panel" role="status">
            Loading network data...
          </div>
        )}

        {error && (
          <div className="status-panel" role="alert">
            <h2>Connection failed</h2>

            <p>{error}</p>

            <button onClick={retry}>
              Retry connection
            </button>
          </div>
        )}

        {data && !loading && !error && (
          <>
            {/* Network import and configuration */}

            <NetworkImport
              networkName={data.network.name}
              isCustom={isCustom}
              onImport={handleImport}
              onReset={retry}
            />

            {/* Network statistics */}

            <section className="stats-grid">
              <div className="stat-card">
                <span>Network nodes</span>

                <strong>
                  {data.network.nodes.length}
                </strong>
              </div>

              <div className="stat-card">
                <span>Relationships</span>

                <strong>
                  {data.network.edges.length}
                </strong>
              </div>

              <div className="stat-card">
                <span>Entry points</span>

                <strong>
                  {data.entry_points.length}
                </strong>
              </div>

              <div className="stat-card">
                <span>Critical assets</span>

                <strong className="critical-number">
                  {data.critical_assets.length}
                </strong>
              </div>
            </section>

            {/* Attack path analysis */}

            <AnalysisPanel
              key={networkVersion}
              data={data}
              isCustom={isCustom}
              onSelectPath={setSelectedPath}
            />

            {/* Interactive network graph */}

            <section className="workspace">
              <div className="graph-panel">
                <div className="panel-header">
                  <div>
                    <h2>{data.network.name}</h2>

                    <p>
                      Interactive network topology
                    </p>
                  </div>
                </div>

                <div className="legend">
                  <span>🌐 External</span>
                  <span>💻 Device</span>
                  <span>⚙️ Service</span>
                  <span>👤 User</span>
                  <span>🗄️ Asset</span>

                  {selectedPath && (
                    <span
                      style={{
                        color: "#f87171",
                        fontWeight: 700,
                      }}
                    >
                      ● Selected attack path
                    </span>
                  )}
                </div>

                <NetworkGraph
                  key={networkVersion}
                  network={data.network}
                  onSelectNode={setSelectedNode}
                  highlightedPath={selectedPath?.path}
                />

                <div className="graph-footer">
                  Drag nodes to rearrange. Scroll to zoom.
                  Select a node to inspect its details.
                  Select an analyzed path to highlight
                  its nodes and connections.
                </div>
              </div>

              <DetailsPanel node={selectedNode} />
            </section>

            {/* Accessible node selector */}

            <section className="node-selector">
              <label htmlFor="node-select">
                Inspect a network node
              </label>

              <select
                id="node-select"
                value={selectedNode?.id ?? ""}
                onChange={(event) => {
                  const node = data.network.nodes.find(
                    (item) =>
                      item.id === event.target.value
                  );

                  setSelectedNode(node ?? null);
                }}
              >
                <option value="">
                  Select a node
                </option>

                {data.network.nodes.map((node) => (
                  <option
                    key={node.id}
                    value={node.id}
                  >
                    {node.label}
                  </option>
                ))}
              </select>
            </section>

            <p className="disclaimer">
              {data.disclaimer}
            </p>
          </>
        )}
      </main>

      <footer className="app-footer">
        AttackGraph · Defensive planning and education
      </footer>
    </div>
  );
}

export default App;