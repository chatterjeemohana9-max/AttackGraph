"""Data models for AttackGraph. All input is validated here."""
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, model_validator

# Safety limits: keep analysis bounded and reject oversized input.
MAX_NODES = 200
MAX_EDGES = 1000
MAX_WEAKNESSES_PER_NODE = 20

# Ids: lowercase letters, digits, "-" and "_" only. No spaces or symbols.
ID_PATTERN = r"^[a-z0-9][a-z0-9_-]{0,63}$"


class NodeType(str, Enum):
    EXTERNAL = "external"   # modeled outside starting point, e.g. "Internet"
    DEVICE = "device"
    SERVICE = "service"
    USER = "user"
    ASSET = "asset"         # data or systems worth protecting


class Weakness(BaseModel):
    """A MODELED weakness. It is a statement in the data, not a finding."""
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    severity: int = Field(ge=1, le=5)  # 1 = low ... 5 = critical
    description: str = Field(default="", max_length=500)
    mitigation: str = Field(default="", max_length=500)


class Node(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(pattern=ID_PATTERN)
    label: str = Field(min_length=1, max_length=80)
    type: NodeType
    criticality: int = Field(default=1, ge=1, le=5)  # 5 = most important
    is_entry_point: bool = False
    description: str = Field(default="", max_length=500)
    weaknesses: list[Weakness] = Field(
        default_factory=list, max_length=MAX_WEAKNESSES_PER_NODE
    )


class Edge(BaseModel):
    """Directed relationship: 'source could hypothetically reach target'."""
    model_config = ConfigDict(extra="forbid")

    source: str = Field(pattern=ID_PATTERN)
    target: str = Field(pattern=ID_PATTERN)
    relationship: str = Field(min_length=1, max_length=80)


class Network(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)
    nodes: list[Node] = Field(min_length=1, max_length=MAX_NODES)
    edges: list[Edge] = Field(default_factory=list, max_length=MAX_EDGES)

    @model_validator(mode="after")
    def check_references(self) -> "Network":
        ids = [n.id for n in self.nodes]
        if len(ids) != len(set(ids)):
            raise ValueError("Node ids must be unique.")
        known = set(ids)
        for edge in self.edges:
            if edge.source not in known or edge.target not in known:
                raise ValueError("Every edge must connect two existing nodes.")
            if edge.source == edge.target:
                raise ValueError("An edge cannot connect a node to itself.")
        return self