
import type { Network } from "../types/network";

export function calculateLayout(network: Network) {
  const adjacency = new Map<string, string[]>();

  for (const node of network.nodes) {
    adjacency.set(node.id, []);
  }

  for (const edge of network.edges) {
    adjacency.get(edge.source)?.push(edge.target);
  }

  const levels = new Map<string, number>();
  const queue: string[] = [];

  for (const node of network.nodes) {
    if (node.is_entry_point) {
      levels.set(node.id, 0);
      queue.push(node.id);
    }
  }

  let front = 0;

  // Breadth-first search
  while (front < queue.length) {
    const current = queue[front++];
    const currentLevel = levels.get(current) ?? 0;

    for (const neighbor of adjacency.get(current) ?? []) {
      if (!levels.has(neighbor)) {
        levels.set(neighbor, currentLevel + 1);
        queue.push(neighbor);
      }
    }
  }

  const lastLevel = Math.max(0, ...levels.values());

  const groups = new Map<number, string[]>();

  for (const node of network.nodes) {
    const level = levels.get(node.id) ?? lastLevel + 1;

    if (!groups.has(level)) {
      groups.set(level, []);
    }

    groups.get(level)!.push(node.id);
  }

  const positions = new Map<
    string,
    { x: number; y: number }
  >();

 const horizontalSpacing = 260;
const verticalSpacing = 210;

  for (const [level, nodes] of groups) {
    nodes.forEach((id, index) => {
      positions.set(id, {
        x:
          (index - (nodes.length - 1) / 2) *
          horizontalSpacing,
        y: level * verticalSpacing,
      });
    });
  }

  return positions;
}
