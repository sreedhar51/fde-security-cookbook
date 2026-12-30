---
title: "AI security engineering curriculum: 70 recipe roadmap"
description: "Browse planned and runnable exercises across AI security, governance, secure RAG, agent and MCP security, private AI and AI-native SDLC."
---
# Curriculum
Use the [22 learning modules](learning/materials.md) or [weekly pathways](pathways.md) to study these topics.

70 roadmap entries; seven local exercises are available (five dependency-free and two optional labs). Some exercises cover multiple topics. All items marked planned are not implemented.

## AI and ML foundations

1. AI terminology — planned
2. Model lifecycle — planned
3. Inference fundamentals — planned
4. Evaluation basics — planned
5. Offline local AI simulation — [offline exercise available](labs/local-ai.md)

## Governance and risk

6. AI inventory — planned
7. Risk register — planned
8. Enterprise threat modeling — [offline exercise available](labs/threat-model.md)
9. Control ownership — planned
10. Responsible AI — planned

## Data and model security

11. Data classification — planned
12. Data lineage — planned
13. Model integrity — planned
14. Privacy design — planned
15. Retention — planned

## Secure LLM and RAG

16. Policy gateway — [offline exercise available](labs/policy-gateway.md)
17. Document permissions — [offline exercise available](labs/secure-rag.md), extended by [verified identity](labs/identity-control-plane.md) and [local MCP](labs/local-mcp-harness.md)
18. Tenant isolation — [offline exercise available](labs/secure-rag.md)
19. Retrieval quality — planned
20. Safe logging — [offline sanitized decision evidence](labs/identity-control-plane.md); [checkpointed in-memory harness evidence](labs/local-mcp-harness.md); durable external anchoring planned

## Agent and MCP security

21. Agent identity — [offline verified synthetic identity and delegation](labs/identity-control-plane.md); real IdP/remote transport planned
22. Tool permissions — [offline exercise available](labs/tool-broker.md), extended by [verified identity](labs/identity-control-plane.md) and [local MCP](labs/local-mcp-harness.md)
23. Approval design — [offline exercise available](labs/tool-broker.md)
24. Integration contracts — [local MCP typed input/output](labs/local-mcp-harness.md); remote integration planned
25. Execution budgets — [offline exercise available](labs/tool-broker.md) and [bounded harness](labs/local-mcp-harness.md)

## Coding agents and supply chain

26. Development policy — planned
27. Dependency review — planned
28. Provenance — planned
29. Review workflow — planned
30. Release evidence — planned

## Private AI

31. Local inference — planned
32. Hybrid routing — planned
33. Resource isolation — planned
34. Model inventory — planned
35. Operational ownership — planned

## Continuous assurance

36. Control inventory — planned
37. Evidence quality — planned
38. Evaluation datasets — planned
39. Decision replay — planned
40. Assurance reports — planned

## Security operations

41. Monitoring — planned
42. Incident tabletop — planned
43. Recovery — planned
44. Change management — planned
45. Resilience — planned

## Enterprise FDE

46. Discovery — planned
47. Scoping — planned
48. Architecture decisions — planned
49. Acceptance — planned
50. Handoff — planned

## AI-native SDLC

51. Security intent — planned
52. Design review — planned
53. Agent guidance — planned
54. Skill governance — planned
55. Isolated development — planned
56. Defensive evaluations — planned
57. PR review — planned
58. CI gates — planned
59. Release provenance — planned
60. Feedback — planned

## Agent harness engineering

61. Use-case suitability — planned
62. Readiness — planned
63. Requirements — planned
64. Harness design — planned
65. Tool contracts — planned
66. Quality metrics — planned
67. Regression testing — planned
68. Simulated shadow mode — planned
69. Rollback readiness — planned
70. Continuous ownership — planned


Cross-reference the [AI Security Fundamentals companion](learning/ai-security-fundamentals.md) for risk, governance, threat modeling, certification and defensive controls; upstream modules are complementary, not additional implemented cookbook labs.

The [h4cker resource-to-competency map](learning/h4cker-resource-map.md#resource-to-competency-map) adds technical readings for the roadmap, including model testing, secure RAG, MCP, harness design, DevSecOps, cloud and defensive operations. It does not change implementation status.

The [nine-module Microsoft Security-101 mapping](learning/microsoft-security-101-resource-map.md#map-of-all-nine-modules) supplements the planned curriculum, especially foundational security, AI safeguards, agent identity, MCP and runtime governance. It does not change recipe implementation status.

See the [15 AI security engineering projects](learning/security-project-portfolio.md) for implementation plans across risk filters, defensive evaluation, MCP, RAG, approval, sandboxing, telemetry, SDLC, supply chain and governance.
