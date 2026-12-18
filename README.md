# AttackGraph

### Defensive Network Attack Path Analysis and Risk Visualization

![Version](https://img.shields.io/badge/version-0.4.0-blue)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![React](https://img.shields.io/badge/React-18-61DAFB)
![Tests](https://img.shields.io/badge/tests-72%20passed-brightgreen)
![Purpose](https://img.shields.io/badge/purpose-defensive%20security-green)

## Overview

AttackGraph is a full-stack cybersecurity application designed to model,
visualize and analyse hypothetical attack paths within a network.

It represents network components as nodes and their relationships as
directed edges. Using graph traversal and a heuristic risk-scoring
engine, AttackGraph identifies potential paths between modeled entry
points and critical assets.

The application helps users understand network exposure, prioritize
security weaknesses and explore defensive mitigation strategies.

## Problem Statement

Modern networks contain interconnected devices, services, users and
critical assets. Evaluating individual security weaknesses in isolation
may fail to reveal the cumulative risk created by interconnected systems.

AttackGraph addresses this problem by providing a graph-based approach
to defensive network security analysis.

## Key Features

- Interactive directed network visualization
- Hypothetical attack path discovery
- Bounded graph traversal with cycle prevention
- Risk-based path ranking
- Explainable risk-score breakdown
- Low, medium and high risk classification
- Defensive mitigation recommendations
- Interactive node inspection
- Selected-path highlighting
- Custom JSON network import
- Input validation and resource limits
- Built-in fictional demonstration network
- Automated backend and frontend testing

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, TypeScript, Vite |
| Graph Visualization | React Flow |
| Backend | Python, FastAPI |
| Graph Processing | NetworkX |
| Data Validation | Pydantic |
| API Communication | REST, JSON |
| Backend Testing | pytest |
| Frontend Testing | Vitest, React Testing Library |
| Dependency Auditing | pip-audit, npm audit |
| Version Control | Git |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[React Dashboard]
    B --> C[REST API]
    C --> D[FastAPI Backend]
    D --> E[Pydantic Validation]
    E --> F[NetworkX Graph Builder]
    F --> G[Path Discovery Engine]
    G --> H[Risk Scoring Engine]
    H --> I[Mitigation Engine]
    I --> J[Analysis Response]
    J --> B
```

## Analysis Workflow

1. Load the demonstration network or import a custom JSON network.
2. Validate network nodes, edges and modeled weaknesses.
3. Construct a directed graph.
4. Select an entry point and a critical asset.
5. Discover hypothetical paths within configured resource limits.
6. Calculate and rank path risk scores.
7. Generate defensive mitigation recommendations.
8. Visualize selected paths and their risk breakdown.

## Graph-Based Analysis

AttackGraph uses bounded graph traversal to discover simple directed
paths between selected network components.

The analysis includes:

- Cycle prevention
- Maximum path depth
- Maximum number of returned paths
- Expansion limits
- Directed relationship validation

Risk scores consider modeled weakness severity, target criticality
and path length.

The resulting score is a heuristic prioritization metric, not a
statistical probability of compromise.

## Project Structure

```text
attackgraph/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── demo_data.py
│   │   ├── graph_builder.py
│   │   ├── analysis_models.py
│   │   ├── analysis_service.py
│   │   ├── path_finder.py
│   │   ├── risk_scorer.py
│   │   └── mitigation.py
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
├── docs/
├── examples/
│   └── sample_network.json
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.11
- Node.js (tested with version 26.15.0)
- npm
- Git

### Backend Setup

Open a terminal in the project root:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip setuptools
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the backend server:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

Backend URL:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### Frontend Setup

Open a separate terminal in the project root:

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Open the application:

http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/health | Service health and version |
| GET | /api/network | Load demonstration network |
| POST | /api/network/import | Validate custom network |
| POST | /api/analysis/paths | Analyse demonstration network |
| POST | /api/analysis/custom | Analyse custom network |

## Custom Network Import

AttackGraph supports importing synthetic networks using JSON files.

An example network is available at:

`examples/sample_network.json`

The example represents a fictional college network containing an
external entry point, a college portal and a student records database.

Custom networks are held in the frontend session and are not
persistently stored.

## Testing

The project has passed 72 automated tests.

| Test Category | Tests Passed |
|---|---:|
| Core API | 17 |
| Custom Network Import | 12 |
| Custom Network Analysis | 8 |
| Path Finding | 12 |
| Risk Scoring | 14 |
| Mitigation Engine | 4 |
| Frontend | 5 |
| Total | 72 |

### Run Backend Tests

From the backend directory:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

### Run Frontend Tests

From the frontend directory:

```powershell
npx.cmd vitest run
```

### TypeScript Verification

```powershell
npx.cmd tsc --noEmit
```

### Production Build

```powershell
npm.cmd run build
```

## Security and Validation

AttackGraph implements:

- Strict input validation
- Unique node identifier validation
- Edge reference validation
- Self-loop rejection
- Restricted CORS configuration
- Network size limits
- Bounded path exploration
- Controlled error responses

The network model supports up to 200 nodes, 1000 edges and
20 modeled weaknesses per node.

### Dependency Security Audit

At the time of project verification:

- npm audit reported zero known vulnerabilities.
- pip-audit reported zero known vulnerabilities.
- pip check reported no broken requirements.
- All 72 automated tests passed.

These results reflect the tested environment and do not constitute
a guarantee of complete application security.

## Limitations

- AttackGraph does not perform live network scanning.
- It does not exploit systems or execute attacks.
- Analysis depends on the accuracy of the supplied network model.
- Risk scores are heuristic rather than probabilistic.
- Resource limits may prevent exhaustive path discovery.
- Custom networks are not persistently stored.
- The current version is intended for local demonstration.

## Future Scope

- Persistent network storage
- Network segmentation analysis
- Comparative risk analysis before and after mitigation
- Exportable security assessment reports
- Integration with authorized vulnerability assessment data
- Larger-scale graph analysis

## Ethical Use

AttackGraph is intended exclusively for defensive cybersecurity,
educational purposes and authorized network risk modeling.

All built-in network data is fictional. Discovered paths represent
hypothetical relationships rather than verified vulnerabilities
or successful attacks.

## Author

**Mohana Chatterjee**

B.Tech in Computer Science and Engineering  
Netaji Subhash Engineering College

## Project Status

Version 0.4.0 — Functional prototype with automated testing,
custom network analysis and interactive risk visualization.