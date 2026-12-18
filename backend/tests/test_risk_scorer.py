
import networkx as nx
import pytest

from app.demo_data import get_demo_network
from app.graph_builder import build_graph
from app.path_finder import find_paths
from app.risk_scorer import (
    score_path,
    rank_paths,
    get_risk_level,
)


def demo_graph():
    return build_graph(get_demo_network())


def test_score_calculation():

    graph = demo_graph()

    path = [
        "internet",
        "web-portal",
        "app-server",
        "db-server",
    ]

    result = score_path(graph, path)

    assert result.score == 81.0


def test_score_breakdown():

    graph = demo_graph()

    result = score_path(
        graph,
        [
            "internet",
            "web-portal",
            "app-server",
            "db-server",
        ],
    )

    assert result.severity_contribution == 36
    assert result.criticality_contribution == 40
    assert result.length_contribution == 5
    assert result.hops == 3
    assert result.weakness_count == 3


@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "high"),
        (75, "high"),
        (74.99, "medium"),
        (50, "medium"),
        (49.99, "low"),
        (0, "low"),
    ],
)
def test_risk_levels(score, expected):

    assert get_risk_level(score) == expected


def test_path_ranking():

    graph = demo_graph()

    search = find_paths(
        graph, "internet", "db-server"
    )

    ranked = rank_paths(
        graph, search.paths
    )

    assert len(ranked) == 5

    assert [r.score for r in ranked] == [
        81.0,
        79.75,
        79.75,
        79.0,
        79.0,
    ]


def test_no_weaknesses():

    graph = nx.DiGraph()

    graph.add_node(
        "a", weaknesses=[], criticality=1
    )

    graph.add_node(
        "b", weaknesses=[], criticality=5
    )

    graph.add_edge("a", "b")

    result = score_path(graph, ["a", "b"])

    assert result.max_severity == 0
    assert result.weakness_count == 0
    assert result.score == 55.0


def test_invalid_relationship():

    graph = demo_graph()

    with pytest.raises(ValueError):
        score_path(
            graph,
            ["internet", "db-server"],
        )


def test_unknown_node():

    graph = demo_graph()

    with pytest.raises(ValueError):
        score_path(
            graph,
            ["internet", "unknown"],
        )


def test_single_node_path():

    graph = demo_graph()

    with pytest.raises(ValueError):
        score_path(graph, ["internet"])


def test_repeated_node():

    graph = demo_graph()

    with pytest.raises(ValueError):
        score_path(
            graph,
            ["internet", "web-portal", "internet"],
        )
