---
title: Hands-on AI security engineering labs
description: Run tested offline labs for AI security gateways, threat modeling, permission-aware RAG, tenant isolation and governed agent tools.
---
# Hands-on AI security engineering labs

The first five exercises use standard-library Python 3.11+ and synthetic fixtures. Lab 06 requires an optional pinned identity library; Lab 07 adds the optional MCP SDK. Installation may require package-index access; runtime is local. No network, GPU, commercial API or credentials are needed. Clone the [repository](https://github.com/sreedhar51/fde-security-cookbook), then from its root run:

```bash
python -m platform_lab
python -m unittest discover -s tests -v
```

| Lab walkthrough | Security skill | Evidence | Repository recipe |
|---|---|---|---|
| [Lab 01 — Local AI simulation](local-ai.md) | Offline mock response | Known/unknown lookup tests | [Recipe source](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/01-local-ai/README.md) |
| [Lab 02 — Threat modeling](threat-model.md) | Risk and control documentation | Completeness tests | [Recipe source](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/02-threat-model/README.md) |
| [Lab 03 — AI security gateway](policy-gateway.md) | Fail-closed data routing | 36 policy combinations | [Recipe source](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/03-gateway/README.md) |
| [Lab 04 — Permission-aware RAG](secure-rag.md) | Pre-retrieval authorization and tenant isolation | Positive and negative retrieval tests | [Recipe source](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/04-permission-aware-rag/README.md) |
| [Lab 05 — Agent tool broker](tool-broker.md) | Least privilege, approvals and bounded execution | Scope, approval and budget tests | [Recipe source](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/05-agent-tool-broker/README.md) |
| [Lab 06 — Verified identity and auditable policy control plane](identity-control-plane.md) | Signed fixture identity, delegated least privilege, authorization and sanitized audit | 24 dedicated unit/integration test methods; optional dependency | [Recipe source](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/06-verified-identity-control-plane/README.md) |
| [Lab 07 — Secure local MCP and bounded harness](local-mcp-harness.md) | Real local stdio with synthetic tool service, typed gates and checkpointed audit | 27 tests; optional SDK | [Recipe source](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/07-secure-local-mcp-harness/README.md) |

Choose any lab walkthrough above to stay in the academy; use its Recipe source link to inspect the GitHub implementation instructions.

Each lab is an educational exercise, not a production-grade control. The [curriculum](../curriculum.md) distinguishes planned lessons from tested implementations.

For further reading on building isolated learning environments and defensive assurance, use the [h4cker technical reference map](../learning/h4cker-resource-map.md). External exercises are not included in the seven runnable labs or their test results.

For introductory IAM and agent governance context, see the [Microsoft Security-101 foundations map](../learning/microsoft-security-101-resource-map.md). The external offline sample described there is optional and is not included in our runtime lab count or test results.

Continue with the [15 AI security projects](../learning/security-project-portfolio.md) for secure MCP, policy, assurance, protection and deployment exercises.
