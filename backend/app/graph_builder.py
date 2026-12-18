"""Turns a validated Network into a NetworkX directed graph."""
import networkx as nx

from .models import Network

# A node is treated as a "critical asset" at or above this criticality.
CRITICAL_THRESHOLD = 5


def build_graph(network: Network) -> nx.DiGraph:
    """Build a directed graph. Edge A -> B means 'A could hypothetically reach B'."""
    graph = nx.DiGraph(name=network.name)
    for node in network.nodes:
        # model_dump(mode="json") converts the node to plain dict data.
        graph.add_node(node.id, **node.model_dump(mode="json", exclude={"id"}))
    for edge in network.edges:
        graph.add_edge(edge.source, edge.target, relationship=edge.relationship)
    return graph


def entry_points(graph: nx.DiGraph) -> list[str]:
    """Ids of nodes marked as modeled entry points."""
    return [n for n, data in graph.nodes(data=True) if data["is_entry_point"]]


def critical_assets(graph: nx.DiGraph, threshold: int = CRITICAL_THRESHOLD) -> list[str]:
    """Ids of nodes whose criticality is at or above the threshold."""
    return [n for n, data in graph.nodes(data=True) if data["criticality"] >= threshold]