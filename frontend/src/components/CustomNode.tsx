import {
  Handle,
  Position,
  type Node,
  type NodeProps,
} from "@xyflow/react";

import type { NetworkNode } from "../types/network";

export type GraphNode = Node<
  { networkNode: NetworkNode },
  "custom"
>;

const nodeIcons = {
  external: "\u{1F310}",
  device: "\u{1F4BB}",
  service: "\u2699",
  user: "\u{1F464}",
  asset: "\u{1F5C4}",
};

export default function CustomNode({
  data,
  selected,
}: NodeProps<GraphNode>) {
  const node = data.networkNode;

  return (
    <div
      className={[
        "custom-node",
        `node-${node.type}`,
        selected ? "node-selected" : "",
      ].join(" ")}
    >
      <Handle
        type="target"
        position={Position.Top}
        isConnectable={false}
      />

      <div className="node-heading">
        <span className="node-icon" aria-hidden="true">
          {nodeIcons[node.type]}
        </span>

        <strong className="node-label">
          {node.label}
        </strong>
      </div>

      <div className="node-type">
        {node.type.toUpperCase()}
      </div>

      <div className="node-meta">
        Criticality: {node.criticality}/5
      </div>

      <div className="node-criticality-track">
        <div
          className="node-criticality-fill"
          style={{
            width: `${node.criticality * 20}%`,
            background:
              node.criticality >= 4
                ? "#ef4444"
                : node.criticality >= 3
                  ? "#f59e0b"
                  : "#22c55e",
          }}
        />
      </div>

      <div className="node-meta">
        {node.weaknesses.length} modeled weaknesses
      </div>

      <div className="node-badges">
        {node.is_entry_point && (
          <span className="entry-label">
            Entry point
          </span>
        )}

        {node.criticality === 5 && (
          <span className="critical-label">
            Critical asset
          </span>
        )}
      </div>

      <Handle
        type="source"
        position={Position.Bottom}
        isConnectable={false}
      />
    </div>
  );
}