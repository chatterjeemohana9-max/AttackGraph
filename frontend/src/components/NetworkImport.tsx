import { useRef, useState } from "react";

import { importNetwork } from "../api/client";

import type { NetworkResponse } from "../types/network";

interface Props {
  networkName: string;
  isCustom: boolean;
  onImport: (data: NetworkResponse) => void;
  onReset: () => void;
}

export default function NetworkImport({
  networkName,
  isCustom,
  onImport,
  onReset,
}: Props) {
  const fileInput = useRef<HTMLInputElement>(null);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  async function handleFile(file: File) {
    setError("");
    setSuccess("");

    if (!file.name.toLowerCase().endsWith(".json")) {
      setError("Please select a JSON file.");
      return;
    }

    if (file.size > 5 * 1024 * 1024) {
      setError("File size must not exceed 5 MB.");
      return;
    }

    setLoading(true);

    const controller = new AbortController();

    const timeout = window.setTimeout(() => {
      controller.abort();
    }, 15000);

    try {
      const text = await file.text();
      const parsed = JSON.parse(text);

      const result = await importNetwork(
        parsed,
        controller.signal
      );

      onImport(result);

      setSuccess(
        `Successfully imported ${result.network.name}.`
      );
    } catch (err) {
      setError(
        controller.signal.aborted
          ? "Import timed out. Please try again."
          : err instanceof SyntaxError
            ? "The selected file contains invalid JSON."
            : err instanceof Error
              ? err.message
              : "Unable to import network."
      );
    } finally {
      window.clearTimeout(timeout);
      setLoading(false);

      if (fileInput.current) {
        fileInput.current.value = "";
      }
    }
  }

  return (
    <section className="import-panel">
      <div className="import-header">
        <div>
          <p className="eyebrow">
            NETWORK CONFIGURATION
          </p>

          <h2>Network Model</h2>

          <p>{networkName}</p>
        </div>

        <span className="demo-badge">
          {isCustom ? "Imported network" : "Demo network"}
        </span>
      </div>

      <div className="import-actions">
        <input
          ref={fileInput}
          type="file"
          accept=".json,application/json"
          hidden
          disabled={loading}
          onChange={(event) => {
            const file = event.target.files?.[0];

            if (file) {
              void handleFile(file);
            }
          }}
        />

        <button
          className="analysis-button"
          disabled={loading}
          onClick={() => fileInput.current?.click()}
        >
          {loading
            ? "Validating network..."
            : "Import JSON Network"}
        </button>

        <button
          className="reset-button"
          disabled={loading || !isCustom}
          onClick={() => {
            setError("");
            setSuccess("");
            onReset();
          }}
        >
          Reset to Demo Network
        </button>
      </div>

      <p className="import-note">
        Import fictional or authorized network models
        only. Maximum file size: 5 MB.
      </p>

      {error && (
        <p className="analysis-error" role="alert">
          {error}
        </p>
      )}

      {success && (
        <p className="import-success" role="status">
          {success}
        </p>
      )}
    </section>
  );
}