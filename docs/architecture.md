---
title: "Secure enterprise AI reference architecture"
description: "Study AI security gateways, trust boundaries, independent policy decisions, permission-aware retrieval and agent tool controls."
---
# Reference architecture

The baseline five exercises use synthetic inputs → trusted-metadata assumption → deterministic policy decision → mock response or denial. Lab 06 adds verified test-issued identity, workload/user delegation intersection and sanitized audit records before/after the existing mock boundaries. The local document lookup and threat-model completeness check are separate exercises. Two additional modules filter synthetic documents by mock principal and tenant before retrieval and govern mock tool requests with a scoped allowlist, independent reviewer approval, expiry and per-session budget.

Future architecture: authenticated identity → policy gateway → authorized retrieval and model adapters → scoped tool broker → evidence and monitoring. The baseline retrieval and tool broker labs show policy logic only; Lab 06 adds local signed fixture verification. Lab 07 adds actual local stdio MCP, fixed read-only tools, a bounded harness and checkpointed hash-chain exercise. Actual identity-provider integration, model, remote MCP, storage, concurrency and operational integrations remain future work.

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

## ADR-005: Verified fixture identity before application authorization

Lab 06 uses signed short-lived test tokens via the pinned PyJWT library, a trusted single-process issuer and fixed verification configuration. The entity mapping provides roles, workload permissions and explicit delegates rather than trusting roles from token or request text. Verify the token on each operation; intersect user and workload authority and authorize scope before filter/dispatch. No actual IdP or token endpoint, network service or real credential lifecycle exists. An ephemeral HS256 shared key is a constrained fixture, not production key separation. See [Lab 06](labs/identity-control-plane.md).

## ADR-006: Correlated evidence without collecting sensitive content

Lab 06 records trusted fictional actor, delegate, tenant, review identity for successful grants and consumed drafts, grant correlation reference, fixed operation/resource, correlation identifier, categorical versioned policy decision and observed outcome. Raw queries, arguments, tokens, exception text and document content are omitted. The in-memory list is not durable, externally anchored or tamper-evident; production logging and the planned tamper-evident project need a separate isolated design and review.

See the [portfolio project specs](learning/security-project-portfolio.md) for the dependency sequence and remaining gaps.


## ADR-007: Enforce at the MCP service, not only at the caller

Use the pinned official SDK with a fixed local stdio child process, explicit read-only contract, independently validated signed fixture identity, per-session service budget and bounded client dispatch. Do not trust a tool annotation, untrusted server descriptor, model response or caller-provided identity. Verify structured responses against a fixed fixture contract before consuming them. Local launcher and host are trusted; there is no network authentication or sandbox. See [Lab 07](labs/local-mcp-harness.md).

## ADR-008: Checkpointed, minimized harness evidence

Serialize only categorical operation/status and correlation identifiers in an ordered SHA-256 chain, then compare against a separately held count/head. The fixture demonstrates changes detectable relative to that checkpoint, not tamper-proof or durable storage. Protecting external anchors, recovery and verifying complete server history require separate design.
