
import networkx as nx
import pytest

from app.demo_data import get_demo_network
from app.graph_builder import build_graph
from app.mitigation import get_mitigations


def test_demo_mitigations():

    graph = build_graph(get_demo_network())

    path = [
        "internet",
        "web-portal",
        "app-server",
        "db-server",
    ]

    results = get_mitigations(graph, path)

    assert len(results) == 3

    assert [r.severity for r in results] == [
        4, 4, 3
    ]


def test_duplicate_removal():

    graph = nx.DiGraph()

    weakness = {
        "name": "Missing updates",
        "severity": 4,
        "mitigation": "Install vendor updates.",
    }

    graph.add_node(
        "a",
        label="Device A",
        weaknesses=[
            weakness,
            weakness.copy(),
        ],
    )

    graph.add_node(
        "b",
        label="Device B",
        weaknesses=[],
    )

    graph.add_edge("a", "b")

    results = get_mitigations(
        graph, ["a", "b"]
    )

    assert len(results) == 1


def test_empty_mitigation():

    graph = nx.DiGraph()

    graph.add_node(
        "a",
        label="Device A",
        weaknesses=[
            {
                "name": "Modeled weakness",
                "severity": 3,
                "mitigation": "",
            }
        ],
    )

    graph.add_node(
        "b",
        label="Device B",
        weaknesses=[],
    )

    graph.add_edge("a", "b")

    assert get_mitigations(
        graph, ["a", "b"]
    ) == []


def test_invalid_path():

    graph = build_graph(get_demo_network())

    with pytest.raises(ValueError):
        get_mitigations(
            graph,
            ["internet", "db-server"],
        )
