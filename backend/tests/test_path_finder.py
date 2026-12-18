
import networkx as nx
import pytest

from app.path_finder import find_paths


def test_multiple_paths():
    graph = nx.DiGraph()

    graph.add_edges_from([
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("C", "D"),
    ])

    result = find_paths(graph, "A", "D")

    assert result.paths == [
        ["A", "B", "D"],
        ["A", "C", "D"],
    ]

    assert result.truncated is False


def test_cycle_prevention():
    graph = nx.DiGraph()

    graph.add_edges_from([
        ("A", "B"),
        ("B", "A"),
        ("B", "C"),
    ])

    result = find_paths(graph, "A", "C")

    assert result.paths == [["A", "B", "C"]]


def test_depth_limit():
    graph = nx.DiGraph()

    graph.add_edges_from([
        ("A", "B"),
        ("B", "C"),
        ("C", "D"),
    ])

    result = find_paths(
        graph, "A", "D", max_depth=2
    )

    assert result.paths == []


def test_path_limit():
    graph = nx.DiGraph()

    graph.add_edges_from([
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("C", "D"),
    ])

    result = find_paths(
        graph, "A", "D", max_paths=1
    )

    assert len(result.paths) == 1
    assert result.truncated is True


def test_expansion_limit():
    graph = nx.DiGraph()

    graph.add_edges_from([
        ("A", "B"),
        ("B", "C"),
        ("C", "D"),
    ])

    result = find_paths(
        graph, "A", "D", max_expansions=1
    )

    assert result.expansions == 1
    assert result.truncated is True


def test_no_path():
    graph = nx.DiGraph()
    graph.add_nodes_from(["A", "B"])

    result = find_paths(graph, "A", "B")

    assert result.paths == []
    assert result.truncated is False


def test_invalid_source():
    graph = nx.DiGraph()
    graph.add_node("B")

    with pytest.raises(ValueError):
        find_paths(graph, "A", "B")


def test_same_source_and_target():
    graph = nx.DiGraph()
    graph.add_node("A")

    with pytest.raises(ValueError):
        find_paths(graph, "A", "A")


@pytest.mark.parametrize("depth", [0, -1, 9])
def test_invalid_depth(depth):
    graph = nx.DiGraph()
    graph.add_edge("A", "B")

    with pytest.raises(ValueError):
        find_paths(graph, "A", "B", max_depth=depth)


def test_directed_relationship():
    graph = nx.DiGraph()
    graph.add_edge("A", "B")

    result = find_paths(graph, "B", "A")

    assert result.paths == []
