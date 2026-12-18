
import type { NetworkResponse } from "../types/network";
import type {
  AnalysisRequest,
  AnalysisResponse,
} from "../types/analysis";

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL ||
  (import.meta.env.PROD ? "" : "http://127.0.0.1:8000")
).replace(/\/+$/, "");

export interface HealthResponse {
  status: "ok";
  service: string;
  version: string;
  mode: "demo";
}

export async function getHealth(
  signal?: AbortSignal
): Promise<HealthResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/health`,
    { signal }
  );

  if (!response.ok) {
    throw new Error("Backend unavailable.");
  }

  const data = await response.json();

  if (
    data.status !== "ok" ||
    typeof data.service !== "string" ||
    typeof data.version !== "string" ||
    data.mode !== "demo"
  ) {
    throw new Error("Invalid health response.");
  }

  return data;
}

export async function getNetwork(
  signal?: AbortSignal
): Promise<NetworkResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/network`,
    { signal }
  );

  if (!response.ok) {
    throw new Error(
      `Unable to load network (${response.status}).`
    );
  }

  const data = await response.json();

  if (
    !data.network ||
    !Array.isArray(data.network.nodes) ||
    !Array.isArray(data.network.edges) ||
    !Array.isArray(data.entry_points) ||
    !Array.isArray(data.critical_assets)
  ) {
    throw new Error("Invalid network response.");
  }

  return data;
}
export async function analysePaths(
  request: AnalysisRequest,
  signal?: AbortSignal
): Promise<AnalysisResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/analysis/paths`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(request),
      signal,
    }
  );

  const data = await response.json();

  if (!response.ok) {
    throw new Error(
      typeof data.detail === "string"
        ? data.detail
        : `Analysis failed (${response.status}).`
    );
  }

  if (
    !Array.isArray(data.paths) ||
    typeof data.total_paths !== "number" ||
    typeof data.truncated !== "boolean"
  ) {
    throw new Error("Invalid analysis response.");
  }

  return data;
}
export async function importNetwork(
  network: unknown,
  signal?: AbortSignal
): Promise<NetworkResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/network/import`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(network),
      signal,
    }
  );

  const data = await response.json();

  if (!response.ok) {
    throw new Error(
      typeof data.detail === "string"
        ? data.detail
        : "Invalid network JSON. Check the file structure."
    );
  }

  return data;
}

export async function analyseCustomPaths(
  network: NetworkResponse["network"],
  request: AnalysisRequest,
  signal?: AbortSignal
): Promise<AnalysisResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/analysis/custom`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        network,
        request,
      }),
      signal,
    }
  );

  const data = await response.json();

  if (!response.ok) {
    throw new Error(
      typeof data.detail === "string"
        ? data.detail
        : "Custom network analysis failed."
    );
  }

  return data;
}
