# AttackGraph — System Architecture

Version 0.4.0 | Defensive network risk modeling

## 1. Architecture overview

AttackGraph is a local full-stack application with a React/TypeScript presentation layer, a FastAPI REST interface and a Python graph-analysis engine. Network data is supplied by a fictional demonstration model or a user-imported JSON file. No live scanning or exploitation is performed.

```mermaid
flowchart TD
    U[User] --> UI[React dashboard]
    UI --> API[FastAPI REST API]
    API --> V[Pydantic validation]
    V --> G[NetworkX directed graph]
    G --> D[Bounded DFS and backtracking]
    D --> R[Risk scoring and ranking]
    R --> M[Mitigation collection]
    M --> J[Structured analysis response]
    J --> UI
```

## 2. Component responsibilities

| Component | Responsibility |
|---|---|
| App.tsx | Dashboard state and network selection |
| NetworkGraph.tsx | Interactive graph rendering and path highlighting |
| NetworkImport.tsx | JSON file selection and import |
| AnalysisPanel.tsx | Analysis controls and results |
| DetailsPanel.tsx | Node details |
| main.py | API routes and CORS configuration |
| models.py | Network schema and reference validation |
| graph_builder.py | Directed graph construction and node classification |
| analysis_service.py | Analysis orchestration |
| path_finder.py | Bounded simple-path enumeration |
| risk_scorer.py | Explainable scoring and ranking |
| mitigation.py | Collection and deduplication of supplied recommendations |

## 3. API contract

| Method | Route | Purpose |
|---|---|---|
| GET | /api/health | Service status |
| GET | /api/network | Demonstration network |
| POST | /api/network/import | Validate and return a custom network |
| POST | /api/analysis/paths | Analyse the demonstration network |
| POST | /api/analysis/custom | Analyse a supplied network and request |

Custom analysis accepts an object containing `network` and `request`. The request specifies source, target, maximum depth and maximum path count. The response includes ranked paths, score contributions, recommendations, expansion count and truncation status.

## 4. Data flow and validation

1. Load a demonstration network or import JSON.
2. Validate the schema, node identifiers and edge references.
3. Construct a NetworkX DiGraph.
4. Verify that the selected source is an entry point and the target is a critical asset.
5. Enumerate bounded simple directed paths.
6. Score and rank discovered paths.
7. Collect mitigation recommendations for each path.
8. Return structured JSON and render the results.

The schema rejects duplicate node IDs, self-loops, unknown edge endpoints and unexpected fields. Limits include 200 nodes, 1000 edges and 20 weaknesses per node. Severity and criticality range from 1 to 5. Invalid schemas produce HTTP 422; analysis ValueErrors produce HTTP 400.

## 5. Deployment and security boundaries

The frontend development server runs on port 5173 and proxies API requests to the backend on port 8000. CORS allows the configured localhost frontend origins. Custom networks are held in frontend memory and are not persistently stored. This is a local prototype, not a hardened multi-user service. CORS is not authentication; resource limits are not a complete denial-of-service defense.

## 6. Verification

The tested environment passed 67 backend and 5 frontend tests, TypeScript checking and a frontend production build. Dependency audits reported no known vulnerabilities after upgrades. A Starlette test-client deprecation warning and a dependency bundler warning remain non-fatal. These checks do not establish complete security or exhaustive code coverage.

See [ALGORITHMS.md](ALGORITHMS.md) for the mathematical model and complexity analysis.
