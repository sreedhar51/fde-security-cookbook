---
title: "Secure enterprise AI reference architecture"
description: "Study AI security gateways, trust boundaries, independent policy decisions, permission-aware retrieval and agent tool controls."
---
# Reference architecture

Current implementation: synthetic inputs → trusted-metadata assumption → deterministic policy decision → mock response or denial. The local document lookup and threat-model completeness check are separate exercises. Two additional modules filter synthetic documents by mock principal and tenant before retrieval and govern mock tool requests with a scoped allowlist, independent reviewer approval, expiry and per-session budget.

Future architecture: authenticated identity → policy gateway → authorized retrieval and model adapters → scoped tool broker → evidence and monitoring. The retrieval and tool broker labs show policy logic only; identity, model, MCP, storage, concurrency and operational integrations remain future work.

## ADR-001: Offline first
Use standard-library Python and deterministic fixtures to make tests reproducible without credentials, GPU or network. Trade-off: no real model behavior, identity verification, network isolation, or deployment security is demonstrated.

## ADR-002: Policy outside the model
Unknown roles, labels and destinations are denied. Non-public data cannot route to the simulated cloud; restricted data requires reviewer role. Labels and roles must come from trusted infrastructure in a real deployment. This prototype does not establish that trust.

## Threat model
Assets: synthetic documents and policy decisions. Boundary: caller to policy function. Risks: incorrect metadata, unauthorized routing, misleading assurance claims. Controls: explicit allow rules, denial tests, no real data or network. Residual risks: caller can assert arbitrary role and label; no authentication or actual model integration. Do not deploy as a service.

## ADR-003: Authorization before retrieval scoring
Filter synthetic documents using a trusted mock principal, explicit tenant and allowed visibility before relevance scoring or constructing model context. This demonstrates control logic, not actual document service IAM. See [permission-aware RAG](labs/secure-rag.md).

## ADR-004: Separate approval and execution authority
The in-memory mock broker independently checks scope, approval binding, expiry and per-session budget. A distinct reviewer must approve the sensitive synthetic draft. Durable atomic consumption, actual identity validation, concurrency and clocks remain unimplemented. See [tool broker](labs/tool-broker.md).

Supplemental architecture reading: [h4cker harness and MCP references](learning/h4cker-resource-map.md#resource-to-competency-map) for independent runtime control, architecture reviews and secure integration. These do not represent features implemented here.

Use the [Microsoft Security-101 runtime governance deep dive](learning/microsoft-security-101-resource-map.md#agent-security-and-runtime-governance-deep-dive) to plan future user/agent identity, service-side MCP controls and hooks/policy decisions/enforcement. These references are design inputs, not implemented safeguards.
