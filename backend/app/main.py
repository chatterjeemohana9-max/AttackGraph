"""AttackGraph defensive network analysis API."""

from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict

from .models import Network
from .demo_data import get_demo_network

from .graph_builder import (
    build_graph,
    critical_assets,
    entry_points,
)

from .analysis_models import (
    AnalysisRequest,
    AnalysisResponse,
)

from .analysis_service import (
    analyse_network,
    DISCLAIMER,
)


app = FastAPI(
    title="AttackGraph API",
    description=DISCLAIMER,
    version="0.4.0",
    debug=False,
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class HealthResponse(BaseModel):

    status: Literal["ok"]
    service: str
    version: str
    mode: Literal["demo"]


class CustomAnalysisRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    network: Network
    request: AnalysisRequest


def network_response(network: Network) -> dict:

    graph = build_graph(network)

    return {
        "disclaimer": DISCLAIMER,
        "network": network.model_dump(mode="json"),
        "entry_points": entry_points(graph),
        "critical_assets": critical_assets(graph),
    }


@app.get(
    "/api/health",
    response_model=HealthResponse,
    tags=["System"],
)
def health() -> HealthResponse:

    return HealthResponse(
        status="ok",
        service="AttackGraph API",
        version="0.4.0",
        mode="demo",
    )


@app.get(
    "/api/network",
    tags=["Network"],
)
def get_network() -> dict:

    return network_response(get_demo_network())


@app.post(
    "/api/network/import",
    tags=["Network"],
)
def import_network(network: Network) -> dict:

    return network_response(network)


@app.post(
    "/api/analysis/paths",
    response_model=AnalysisResponse,
    tags=["Analysis"],
)
def analyse_paths(
    request: AnalysisRequest,
) -> AnalysisResponse:

    network = get_demo_network()

    try:
        return analyse_network(network, request)

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error


@app.post(
    "/api/analysis/custom",
    response_model=AnalysisResponse,
    tags=["Analysis"],
)
def analyse_custom_network(
    payload: CustomAnalysisRequest,
) -> AnalysisResponse:

    try:
        return analyse_network(
            payload.network,
            payload.request,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error