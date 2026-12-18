import { useEffect, useRef, useState } from "react";

import {
  analysePaths,
  analyseCustomPaths,
} from "../api/client";

import type {
  AnalysisResponse,
  PathResponse,
} from "../types/analysis";

import type {
  NetworkResponse,
} from "../types/network";

interface Props {
  data: NetworkResponse;
  isCustom: boolean;
  onSelectPath: (path: PathResponse | null) => void;
}

export default function AnalysisPanel({
  data,
  isCustom,
  onSelectPath,
}: Props) {
  const [source, setSource] = useState(
    data.entry_points[0] ?? ""
  );

  const [target, setTarget] = useState(
    data.critical_assets[0] ?? ""
  );

  const [result, setResult] =
    useState<AnalysisResponse | null>(null);

  const [selectedIndex, setSelectedIndex] =
    useState<number | null>(null);

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState("");

  const controllerRef =
    useRef<AbortController | null>(null);
useEffect(() => {
  return () => {
    const controller = controllerRef.current;
    controllerRef.current = null;
    controller?.abort();
  };
}, []);

  function getLabel(id: string) {
    return (
      data.network.nodes.find(
        (node) => node.id === id
      )?.label ?? id
    );
  }

  function clearResults() {
    setResult(null);
    setSelectedIndex(null);
    setError("");
    onSelectPath(null);
  }

  async function runAnalysis() {
    if (!source || !target) {
      setError("Select an entry point and critical asset.");
      return;
    }

    if (source === target) {
      setError("Source and target must be different.");
      return;
    }

    controllerRef.current?.abort();

    const controller = new AbortController();
    controllerRef.current = controller;

    const timeout = window.setTimeout(() => {
      controller.abort();
    }, 15000);

    clearResults();
    setLoading(true);

    try {
      const response = isCustom
  ? await analyseCustomPaths(
      data.network,
      { source, target },
      controller.signal
    )
  : await analysePaths(
      { source, target },
      controller.signal
    );

      if (controller.signal.aborted) return;

      setResult(response);

      if (response.paths.length > 0) {
        setSelectedIndex(0);
        onSelectPath(response.paths[0]);
      }
    } catch (err) {
      if (controllerRef.current !== controller) return;

      setError(
        controller.signal.aborted
          ? "Analysis timed out. Please try again."
          : err instanceof Error
            ? err.message
            : "Unable to complete analysis."
      );
    } finally {
      window.clearTimeout(timeout);

      if (controllerRef.current === controller) {
        setLoading(false);
      }
    }
  }

  const selectedPath =
    result && selectedIndex !== null
      ? result.paths[selectedIndex]
      : null;

  return (
    <section className="analysis-panel">
      <div className="analysis-heading">
        <p className="eyebrow">
          DEFENSIVE RISK ASSESSMENT
        </p>

        <h2>Attack Path Analysis</h2>

        <p>
          Identify hypothetical paths between modeled
          entry points and critical assets.
        </p>
      </div>

      <div className="analysis-controls">
        <div className="analysis-field">
          <label htmlFor="analysis-source">
            Entry point
          </label>

          <select
            id="analysis-source"
            value={source}
            disabled={loading}
            onChange={(event) => {
              setSource(event.target.value);
              clearResults();
            }}
          >
            {data.entry_points.map((id) => (
              <option key={id} value={id}>
                {getLabel(id)}
              </option>
            ))}
          </select>
        </div>

        <div className="analysis-field">
          <label htmlFor="analysis-target">
            Critical asset
          </label>

          <select
            id="analysis-target"
            value={target}
            disabled={loading}
            onChange={(event) => {
              setTarget(event.target.value);
              clearResults();
            }}
          >
            {data.critical_assets.map((id) => (
              <option key={id} value={id}>
                {getLabel(id)}
              </option>
            ))}
          </select>
        </div>

        <button
          className="analysis-button"
          onClick={runAnalysis}
          disabled={loading || !source || !target}
        >
          {loading
            ? "Analyzing..."
            : "Analyze Attack Paths"}
        </button>
      </div>

      {loading && (
        <p role="status">
          Evaluating modeled network paths...
        </p>
      )}

      {error && (
        <p className="analysis-error" role="alert">
          {error}
        </p>
      )}

      {result && (
        <>
          <div className="analysis-summary">
            <div className="stat-card">
              <span>Paths found</span>
              <strong>{result.total_paths}</strong>
            </div>

            <div className="stat-card">
              <span>Highest risk score</span>
              <strong>
                {result.paths[0]?.score.toFixed(2) ?? "—"}
              </strong>
            </div>

            <div className="stat-card">
              <span>Highest risk level</span>
              <strong
                className={`risk-text-${
                  result.paths[0]?.level ?? "low"
                }`}
              >
                {result.paths[0]?.level.toUpperCase() ??
                  "—"}
              </strong>
            </div>

            <div className="stat-card">
              <span>Search expansions</span>
              <strong>{result.expansions}</strong>
            </div>
          </div>

          {result.truncated && (
            <p className="analysis-warning">
              Search limits were reached. Additional
              paths may exist.
            </p>
          )}

          {result.paths.length === 0 && (
            <p>
              No modeled paths were found within the
              configured search limits.
            </p>
          )}

          {result.paths.length > 0 && (
            <div className="analysis-results">
              <div>
                <h3>Ranked Attack Paths</h3>

                <div className="path-list">
                  {result.paths.map((path, index) => (
                    <button
                      key={index}
                      className={`path-card ${
                        selectedIndex === index
                          ? "path-active"
                          : ""
                      }`}
                      aria-pressed={selectedIndex === index}
                      onClick={() => {
                        setSelectedIndex(index);
                        onSelectPath(path);
                      }}
                    >
                      <div className="path-card-header">
                        <strong>Path {index + 1}</strong>

                        <span
                          className={`risk-badge risk-${path.level}`}
                        >
                          {path.level.toUpperCase()}
                        </span>
                      </div>

                      <p>
                        {path.path
                          .map(getLabel)
                          .join(" → ")}
                      </p>

                      <small>
                        Score: {path.score.toFixed(2)}
                        {" | "}
                        Hops: {path.hops}
                        {" | "}
                        Weaknesses: {path.weakness_count}
                      </small>
                    </button>
                  ))}
                </div>
              </div>

              {selectedPath && (
                <div className="risk-details">
                  <h3>Risk Breakdown</h3>

                  <div className="risk-metric">
                    <span>Severity contribution</span>
                    <strong>
                      {selectedPath.severity_contribution
                        .toFixed(2)}
                    </strong>
                  </div>

                  <div className="risk-metric">
                    <span>Criticality contribution</span>
                    <strong>
                      {selectedPath.criticality_contribution
                        .toFixed(2)}
                    </strong>
                  </div>

                  <div className="risk-metric">
                    <span>Length contribution</span>
                    <strong>
                      {selectedPath.length_contribution
                        .toFixed(2)}
                    </strong>
                  </div>

                  <div className="risk-metric">
                    <span>Target criticality</span>
                    <strong>
                      {selectedPath.target_criticality}/5
                    </strong>
                  </div>

                  <h3>Recommended Mitigations</h3>

                  {selectedPath.mitigations.length === 0 && (
                    <p>No modeled mitigations available.</p>
                  )}

                  {selectedPath.mitigations.map(
                    (item, index) => (
                      <div
                        className="recommendation-card"
                        key={index}
                      >
                        <strong>{item.node_label}</strong>

                        <p>{item.weakness}</p>

                        <small>
                          Severity: {item.severity}
                        </small>

                        <p className="recommendation-text">
                          {item.recommendation}
                        </p>
                      </div>
                    )
                  )}
                </div>
              )}
            </div>
          )}

          <p className="disclaimer">
            {result.disclaimer}
          </p>
        </>
      )}
    </section>
  );
}