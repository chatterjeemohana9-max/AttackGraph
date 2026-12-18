
"""Bounded path enumeration for hypothetical network relationships."""

from dataclasses import dataclass

import networkx as nx


MAX_DEPTH = 8
MAX_PATHS = 50
MAX_EXPANSIONS = 50_000


@dataclass
class PathSearchResult:
    paths: list[list[str]]
    expansions: int
    truncated: bool


def find_paths(
    graph: nx.DiGraph,
    source: str,
    target: str,
    max_depth: int = MAX_DEPTH,
    max_paths: int = MAX_PATHS,
    max_expansions: int = MAX_EXPANSIONS,
) -> PathSearchResult:
    """Find bounded simple paths between two modeled nodes."""

    if source not in graph:
        raise ValueError("Source node does not exist.")

    if target not in graph:
        raise ValueError("Target node does not exist.")

    if source == target:
        raise ValueError("Source and target must be different.")

    if not 1 <= max_depth <= MAX_DEPTH:
        raise ValueError("Invalid maximum path depth.")

    if not 1 <= max_paths <= MAX_PATHS:
        raise ValueError("Invalid maximum path count.")

    if not 1 <= max_expansions <= MAX_EXPANSIONS:
        raise ValueError("Invalid search expansion limit.")

    paths: list[list[str]] = []
    visited = {source}
    current_path = [source]

    expansions = 0
    truncated = False

    def dfs(current: str) -> None:
        nonlocal expansions, truncated

        if current == target:
            paths.append(current_path.copy())
            return

        if len(current_path) - 1 >= max_depth:
            return

        for neighbor in graph.successors(current):

            if neighbor in visited:
                continue

            if (
                expansions >= max_expansions
                or len(paths) >= max_paths
            ):
                truncated = True
                return

            expansions += 1

            visited.add(neighbor)
            current_path.append(neighbor)

            dfs(neighbor)

            # Backtracking
            current_path.pop()
            visited.remove(neighbor)

            if truncated:
                return

    dfs(source)

    paths.sort(key=lambda path: (len(path), path))

    return PathSearchResult(
        paths=paths,
        expansions=expansions,
        truncated=truncated,
    )
