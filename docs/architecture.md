# Reference architecture

Current implementation: synthetic inputs → trusted-metadata assumption → deterministic policy decision → mock response or denial. The local document lookup and threat-model completeness check are separate exercises.

Future architecture: authenticated identity → policy gateway → authorized retrieval and model adapters → scoped tool broker → evidence and monitoring. All future components require independent validation.

## ADR-001: Offline first
Use standard-library Python and deterministic fixtures to make tests reproducible without credentials, GPU or network. Trade-off: no real model behavior, identity verification, network isolation, or deployment security is demonstrated.

## ADR-002: Policy outside the model
Unknown roles, labels and destinations are denied. Non-public data cannot route to the simulated cloud; restricted data requires reviewer role. Labels and roles must come from trusted infrastructure in a real deployment. This prototype does not establish that trust.

## Threat model
Assets: synthetic documents and policy decisions. Boundary: caller to policy function. Risks: incorrect metadata, unauthorized routing, misleading assurance claims. Controls: explicit allow rules, denial tests, no real data or network. Residual risks: caller can assert arbitrary role and label; no authentication or actual model integration. Do not deploy as a service.
