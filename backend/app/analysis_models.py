
"""Request and response models for path analysis."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from .models import ID_PATTERN
from .path_finder import MAX_DEPTH, MAX_PATHS


class AnalysisRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    source: str = Field(pattern=ID_PATTERN)
    target: str = Field(pattern=ID_PATTERN)

    max_depth: int = Field(
        default=MAX_DEPTH,
        ge=1,
        le=MAX_DEPTH,
    )

    max_paths: int = Field(
        default=MAX_PATHS,
        ge=1,
        le=MAX_PATHS,
    )


class MitigationResponse(BaseModel):

    node_id: str
    node_label: str
    weakness: str
    severity: int
    recommendation: str


class PathResponse(BaseModel):

    path: list[str]
    score: float
    level: Literal["low", "medium", "high"]

    max_severity: int
    target_criticality: int
    hops: int
    weakness_count: int

    severity_contribution: float
    criticality_contribution: float
    length_contribution: float

    mitigations: list[MitigationResponse]


class AnalysisResponse(BaseModel):

    disclaimer: str

    source: str
    target: str

    total_paths: int
    expansions: int
    truncated: bool

    max_depth: int
    max_paths: int

    paths: list[PathResponse]
