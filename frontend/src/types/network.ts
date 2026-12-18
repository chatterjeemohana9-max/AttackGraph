
export type NodeType =
  | "external"
  | "device"
  | "service"
  | "user"
  | "asset";

export interface Weakness {
  name: string;
  severity: number;
  description: string;
  mitigation: string;
}

export interface NetworkNode {
  id: string;
  label: string;
  type: NodeType;
  criticality: number;
  is_entry_point: boolean;
  description: string;
  weaknesses: Weakness[];
}

export interface NetworkEdge {
  source: string;
  target: string;
  relationship: string;
}

export interface Network {
  name: string;
  description: string;
  nodes: NetworkNode[];
  edges: NetworkEdge[];
}

export interface NetworkResponse {
  disclaimer: string;
  network: Network;
  entry_points: string[];
  critical_assets: string[];
}
