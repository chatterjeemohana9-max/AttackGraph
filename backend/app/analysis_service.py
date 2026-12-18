
"""Coordinates defensive network path analysis."""

from dataclasses import asdict

from .models import Network

from .analysis_models import (
    AnalysisRequest,
    AnalysisResponse,
    PathResponse,
    MitigationResponse,
)

from .graph_builder import (
    build_graph,
    entry_points,
    critical_assets,
)

from .path_finder import find_paths
from .risk_scorer import rank_paths
from .mitigation import get_mitigations


DISCLAIMER = (
    "AttackGraph is a defensive planning and educational aid. "
    "It models fictional or authorized networks from supplied "
    "data only. Paths are hypothetical and are not proof "
    "of a real vulnerability. Scores are prioritization "
    "heuristics, not probabilities of compromise."
)


def analyse_network(
    network: Network,
    request: AnalysisRequest,
) -> AnalysisResponse:

    graph = build_graph(network)

    if request.source not in graph:
        raise ValueError("Source node does not exist.")

    if request.target not in graph:
        raise ValueError("Target node does not exist.")

    if request.source == request.target:
        raise ValueError(
            "Source and target must be different."
        )

    if request.source not in entry_points(graph):
        raise ValueError(
            "Source must be a modeled entry point."
        )

    if request.target not in critical_assets(graph):
        raise ValueError(
            "Target must be a modeled critical asset."
        )

    search_result = find_paths(
        graph=graph,
        source=request.source,
        target=request.target,
        max_depth=request.max_depth,
        max_paths=request.max_paths,
    )

    ranked_paths = rank_paths(
        graph,
        search_result.paths,
    )

    response_paths = []

    for risk in ranked_paths:

        mitigations = get_mitigations(
            graph,
            risk.path,
        )

        mitigation_responses = [
            MitigationResponse(**asdict(item))
            for item in mitigations
        ]

        path_response = PathResponse(
            **asdict(risk),
            mitigations=mitigation_responses,
        )

        response_paths.append(path_response)

    return AnalysisResponse(
        disclaimer=DISCLAIMER,
        source=request.source,
        target=request.target,
        total_paths=len(response_paths),
        expansions=search_result.expansions,
        truncated=search_result.truncated,
        max_depth=request.max_depth,
        max_paths=request.max_paths,
        paths=response_paths,
    )
