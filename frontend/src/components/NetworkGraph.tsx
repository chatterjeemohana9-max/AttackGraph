import { useMemo } from "react";

import {
  ReactFlow,
  Background,
  Controls,
  MiniMap,
  MarkerType,
  useNodesState,
  type Edge,
} from "@xyflow/react";

import "@xyflow/react/dist/style.css";

import CustomNode, {
  type GraphNode,
} from "./CustomNode";

import { calculateLayout } from "../utils/graphLayout";

import type {
  Network,
  NetworkNode,
} from "../types/network";

interface Props {
  network: Network;
  onSelectNode: (node: NetworkNode) => void;
  highlightedPath?: string[];
}

const nodeTypes = {
  custom: CustomNode,
};

export default function NetworkGraph({
  network,
  onSelectNode,
  highlightedPath,
}: Props) {
  const positions = useMemo(
    () => calculateLayout(network),
    [network]
  );

  const highlightedNodes = useMemo(
    () => new Set(highlightedPath ?? []),
    [highlightedPath]
  );

  const highlightedEdges = useMemo(() => {
    const pairs = new Set<string>();

    if (highlightedPath) {
      for (
        let i = 0;
        i < highlightedPath.length - 1;
        i++
      ) {
        pairs.add(
          JSON.stringify([
            highlightedPath[i],
            highlightedPath[i + 1],
          ])
        );
      }
    }

    return pairs;
  }, [highlightedPath]);

  const initialNodes: GraphNode[] = network.nodes.map(
    (node) => ({
      id: node.id,
      type: "custom",
      position: positions.get(node.id) ?? {
        x: 0,
        y: 0,
      },
      data: {
        networkNode: node,
      },
      ariaLabel: node.label,
    })
  );

  const [nodes, , onNodesChange] =
    useNodesState<GraphNode>(initialNodes);

  const displayedNodes = nodes.map((node) => {
    const isHighlighted =
      highlightedNodes.has(node.id);

    return {
      ...node,
      className: isHighlighted
        ? "highlighted-graph-node"
        : "",
      style: {
        ...node.style,
        opacity:
          highlightedNodes.size > 0 &&
          !isHighlighted
            ? 0.4
            : 1,
      },
    };
  });

  const edges: Edge[] = network.edges.map(
    (edge, index) => {
      const isHighlighted = highlightedEdges.has(
        JSON.stringify([
          edge.source,
          edge.target,
        ])
      );

      const color = isHighlighted
        ? "#ef4444"
        : "#64748b";

      return {
        id: `${edge.source}-${edge.target}-${index}`,

        source: edge.source,
        target: edge.target,

        label: edge.relationship,

        type: "smoothstep",

        animated: isHighlighted,

        markerEnd: {
          type: MarkerType.ArrowClosed,
          color,
        },

        style: {
          stroke: color,
          strokeWidth: isHighlighted ? 3.5 : 1.5,
          opacity:
            highlightedNodes.size > 0 &&
            !isHighlighted
              ? 0.25
              : 1,
        },

        labelStyle: {
          fill: isHighlighted
            ? "#fca5a5"
            : "#cbd5e1",
          fontSize: 10,
          fontWeight: isHighlighted ? 700 : 400,
        },

        labelBgStyle: {
          fill: "#111827",
          fillOpacity: 0.9,
        },

        zIndex: isHighlighted ? 10 : 0,
      };
    }
  );

  return (
    <div className="graph-container">
      <ReactFlow
        nodes={displayedNodes}
        edges={edges}
        nodeTypes={nodeTypes}
        onNodesChange={onNodesChange}
        onNodeClick={(_, node) =>
          onSelectNode(node.data.networkNode)
        }
        nodesConnectable={false}
        edgesReconnectable={false}
        deleteKeyCode={null}
        fitView
fitViewOptions={{
  padding: 0.08,
  maxZoom: 1.2,
}}
minZoom={0.15}
maxZoom={2.5}
      >
        <Background
          color="#334155"
          gap={24}
          size={1}
        />

        <Controls
  showInteractive={false}
  position="bottom-left"
/>

        <MiniMap
          pannable
          zoomable
          nodeColor={(node) =>
            highlightedNodes.has(node.id)
              ? "#ef4444"
              : "#60a5fa"
          }
          maskColor="rgba(15,23,42,0.7)"
        />
      </ReactFlow>
    </div>
  );
}