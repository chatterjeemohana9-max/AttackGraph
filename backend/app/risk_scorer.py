
"""Explainable prioritization of hypothetical network paths."""

from dataclasses import dataclass

import networkx as nx


SEVERITY_WEIGHT = 45
CRITICALITY_WEIGHT = 40
PATH_LENGTH_WEIGHT = 15

MAX_SEVERITY = 5
MAX_CRITICALITY = 5


@dataclass
class RiskResult:
    path: list[str]
    score: float
    level: str
    max_severity: int
    target_criticality: int
    hops: int
    weakness_count: int
    severity_contribution: float
    criticality_contribution: float
    length_contribution: float


def validate_path(
    graph: nx.DiGraph,
    path: list[str],
) -> None:
    """Check that a path is valid in the modeled graph."""

    if len(path) < 2:
        raise ValueError(
            "A path must contain at least two nodes."
        )

    if len(path) != len(set(path)):
        raise ValueError(
            "A path cannot contain repeated nodes."
        )

    for node in path:
        if node not in graph:
            raise ValueError(
                f"Unknown node: {node}"
            )

    for source, target in zip(path, path[1:]):
        if not graph.has_edge(source, target):
            raise ValueError(
                "Path contains an invalid relationship."
            )


def get_risk_level(score: float) -> str:
    """Convert a numeric score into a priority label."""

    if score >= 75:
        return "high"

    if score >= 50:
        return "medium"

    return "low"


def score_path(
    graph: nx.DiGraph,
    path: list[str],
) -> RiskResult:
    """Calculate an explainable modeled priority score."""

    validate_path(graph, path)

    weaknesses = []

    for node in path:
        weaknesses.extend(
            graph.nodes[node].get("weaknesses", [])
        )

    max_severity = max(
        (
            weakness["severity"]
            for weakness in weaknesses
        ),
        default=0,
    )

    target = path[-1]

    target_criticality = graph.nodes[target]["criticality"]

    hops = len(path) - 1

    severity_contribution = (
        SEVERITY_WEIGHT
        * max_severity
        / MAX_SEVERITY
    )

    criticality_contribution = (
        CRITICALITY_WEIGHT
        * target_criticality
        / MAX_CRITICALITY
    )

    length_contribution = (
        PATH_LENGTH_WEIGHT / hops
    )

    score = round(
        severity_contribution
        + criticality_contribution
        + length_contribution,
        2,
    )

    return RiskResult(
        path=path.copy(),
        score=score,
        level=get_risk_level(score),
        max_severity=max_severity,
        target_criticality=target_criticality,
        hops=hops,
        weakness_count=len(weaknesses),
        severity_contribution=round(
            severity_contribution, 2
        ),
        criticality_contribution=round(
            criticality_contribution, 2
        ),
        length_contribution=round(
            length_contribution, 2
        ),
    )


def rank_paths(
    graph: nx.DiGraph,
    paths: list[list[str]],
) -> list[RiskResult]:
    """Rank discovered paths by modeled priority."""

    results = [
        score_path(graph, path)
        for path in paths
    ]

    results.sort(
        key=lambda result: (
            -result.score,
            result.hops,
            result.path,
        )
    )

    return results
