---
title: Hands-on AI security engineering labs
description: Run tested offline labs for AI security gateways, threat modeling, permission-aware RAG, tenant isolation and governed agent tools.
---
# Hands-on AI security engineering labs

The exercises use standard-library Python 3.11+ and synthetic fixtures. No network, GPU, commercial API or credentials are needed. Clone the [repository](https://github.com/sreedhar51/fde-security-cookbook), then from its root run:

```bash
python -m platform_lab
python -m unittest discover -s tests -v
```

| Lab | Security skill | Evidence |
|---|---|---|
| [Local AI simulation](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/01-local-ai/README.md) | Offline mock response | Known/unknown lookup tests |
| [Threat modeling](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/02-threat-model/README.md) | Risk and control documentation | Completeness tests |
| [AI security gateway](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/03-gateway/README.md) | Fail-closed data routing | 36 policy combinations |
| [Permission-aware RAG](secure-rag.md) | Pre-retrieval authorization and tenant isolation | Positive and negative retrieval tests |
| [Agent tool broker](tool-broker.md) | Least privilege, approvals and bounded execution | Scope, approval and budget tests |

Each lab is an educational simulation, not a production-grade control. The [curriculum](../curriculum.md) distinguishes planned lessons from tested implementations.

For further reading on building isolated learning environments and defensive assurance, use the [h4cker technical reference map](../learning/h4cker-resource-map.md). External exercises are not included in the five runnable labs or their test results.

For introductory IAM and agent governance context, see the [Microsoft Security-101 foundations map](../learning/microsoft-security-101-resource-map.md). The external offline sample described there is optional and is not included in our runtime lab count or test results.
