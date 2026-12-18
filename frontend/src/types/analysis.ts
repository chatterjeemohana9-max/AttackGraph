export interface AnalysisRequest {
  source: string;
  target: string;
  max_depth?: number;
  max_paths?: number;
}

export interface MitigationResponse {
  node_id: string;
  node_label: string;
  weakness: string;
  severity: number;
  recommendation: string;
}

export interface PathResponse {
  path: string[];
  score: number;
  level: "low" | "medium" | "high";

  max_severity: number;
  target_criticality: number;
  hops: number;
  weakness_count: number;

  severity_contribution: number;
  criticality_contribution: number;
  length_contribution: number;

  mitigations: MitigationResponse[];
}

export interface AnalysisResponse {
  disclaimer: string;

  source: string;
  target: string;

  total_paths: number;
  expansions: number;
  truncated: boolean;

  max_depth: number;
  max_paths: number;

  paths: PathResponse[];
}