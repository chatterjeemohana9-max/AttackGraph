
"""Collect defensive recommendations from modeled weaknesses."""

from dataclasses import dataclass

import networkx as nx

from .risk_scorer import validate_path


@dataclass
class Mitigation:
    node_id: str
    node_label: str
    weakness: str
    severity: int
    recommendation: str


def get_mitigations(
    graph: nx.DiGraph,
    path: list[str],
) -> list[Mitigation]:
    """Collect unique defensive recommendations."""

    validate_path(graph, path)

    recommendations: list[Mitigation] = []

    seen = set()

    for node_id in path:

        node_data = graph.nodes[node_id]

        for weakness in node_data.get(
            "weaknesses", []
        ):

            recommendation = weakness.get(
                "mitigation", ""
            ).strip()

            if not recommendation:
                continue

            key = (
                node_id,
                weakness["name"].strip().casefold(),
                recommendation.casefold(),
            )

            if key in seen:
                continue

            seen.add(key)

            recommendations.append(
                Mitigation(
                    node_id=node_id,
                    node_label=node_data["label"],
                    weakness=weakness["name"],
                    severity=weakness["severity"],
                    recommendation=recommendation,
                )
            )

    recommendations.sort(
        key=lambda item: (
            -item.severity,
            item.node_id,
            item.weakness,
        )
    )

    return recommendations
