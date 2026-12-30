---
title: "12-week AI security pathway for experienced cybersecurity professionals"
description: "Transition from IT security to AI security architecture, agent security and customer-facing delivery using a weekly plan."
---
# Experienced Security FDE pathway

Assumes familiarity with IAM, network security, risk and incident response. Complete the [diagnostic](assessment.md) first; revisit [M01](materials.md#m01-engineering-foundations)–[M03](materials.md#m03-security-foundations) if needed. Focus on AI engineering and delivery gaps.

Estimated 8–12 hours/week. Allocate roughly 40% reading, 40% practice and 20% review.

Select each module title to jump directly to its lesson, readings, assignment and acceptance check. Use the [module library](materials.md) for a full list; [all seven labs](../labs/index.md) have walkthroughs.

| Week | Modules and assignment | Exit evidence |
|---|---|---|
| 1 | [M04 ML fundamentals](materials.md#m04-ml-fundamentals): Split a synthetic dataset by record group; explain why duplicates across splits are misleading.<br>[M05 LLMs and inference](materials.md#m05-llms-and-inference): Run [Lab 01](../labs/local-ai.md); label which behavior is simulated. | Identify leakage and distinguish precision from recall.<br>Explain why a mock cannot establish real model quality. |
| 2 | [M06 AI governance](materials.md#m06-ai-governance): Write an AI inventory and risk register with owners and review dates.<br>[M07 Threat modeling](materials.md#m07-threat-modeling): Run [Lab 02](../labs/threat-model.md) and draw a fictional assistant data flow. | Each risk has treatment, evidence and residual risk.<br>Identify three boundaries and one verification per control. |
| 3 | [M08 Data and model security](materials.md#m08-data-and-model-security): Create a synthetic data inventory with retention, routing and model provenance rules.<br>[M09 AI gateway](materials.md#m09-ai-gateway): Run [Lab 03](../labs/policy-gateway.md); explain each denial in its test matrix. | Restricted records have explicit handling and deletion owners.<br>Show denied requests produce no synthetic model response. |
| 4 | [M10 Permission-aware RAG](materials.md#m10-permission-aware-rag): Run the [permission-aware RAG lab](../labs/secure-rag.md) and design expected results for two fictional tenants. | No unauthorized document enters context; describe deletion behavior. |
| 5 | [M11 Agent engineering](materials.md#m11-agent-engineering): Draw a bounded workflow with a human approval step and stop condition.<br>[M12 MCP and tool governance](materials.md#m12-mcp-and-tool-governance): Run the [agent broker lab](../labs/tool-broker.md) and create a tool permission matrix for mock read and approval operations. | Explain why a deterministic workflow may be preferable.<br>Every operation has a scope, owner and denial condition. |
| 6 | [M13 Agent harness](materials.md#m13-agent-harness): Specify a bounded agent state machine with approval and cancellation states. | Explain how cancellation and duplicate requests are handled. |
| 7 | [M14 AI-native SDLC](materials.md#m14-ai-native-sdlc): Draft security intent and a release checklist for a fictional change.<br>[M15 Supply chain](materials.md#m15-supply-chain): Create a dependency inventory for the existing offline labs and propose review criteria. | Every requirement maps to a test or explicit review.<br>Distinguish provenance from vulnerability assessment. |
| 8 | [M16 Private AI architecture](materials.md#m16-private-ai-architecture): Compare local and approved cloud designs using a fictional data policy. | Document cost, privacy, availability and maintenance trade-offs. |
| 9 | [M17 Evaluations and assurance](materials.md#m17-evaluations-and-assurance): Create ten synthetic acceptance cases with expected outcomes; run existing tests.<br>[M18 Operations and incidents](materials.md#m18-operations-and-incidents): Write a tabletop runbook for a fictional authorization failure. | Report actual results separately from unexecuted cases.<br>Identify escalation owner, recovery criteria and evidence retention. |
| 10 | [M19 Customer discovery](materials.md#m19-customer-discovery): Write a discovery brief and five stakeholder questions for a fictional customer. | Separate assumptions from confirmed requirements. |
| 11 | [M20 Delivery and acceptance](materials.md#m20-delivery-and-acceptance): Create a go/no-go checklist and operational handoff for the fictional customer.<br>[M21 Architecture leadership](materials.md#m21-architecture-leadership): Write two ADRs comparing alternative designs. | Risk owner, release owner and support owner are explicit.<br>Explain rejected options and conditions for revisiting decisions. |
| 12 | [M22 Portfolio and interview](materials.md#m22-portfolio-and-interview): Prepare a five-minute demo and a fictional engagement case study. | Reproduce tests and answer follow-up questions without claiming production experience. |

Compare the [24-week entry-level pathway](entry-level.md), or return to the [learning academy](index.md).

Use [learning materials](materials.md), [assessment](assessment.md), [interview preparation](interviews.md) and [capstone](capstone.md). Keep a weekly journal of evidence, gaps and next actions.

Study alongside the [AI Security Fundamentals companion](ai-security-fundamentals.md) for structured review, original exercises and framework-to-evidence mapping. Reuse the existing weekly study budget.

Use the [h4cker technical reference map](h4cker-resource-map.md) to close technical gaps in agent harness security, MCP, RAG, secure coding-agent adoption and incident response.

Use the [Microsoft Security-101 experienced refresher](microsoft-security-101-resource-map.md#experienced-security-professional-focused-refresher) selectively, especially modules 7–9 (data protection, AI security, agent identity, MCP and runtime governance).

Prioritize [Lab 06](../labs/identity-control-plane.md) to test verified synthetic users/workloads, pre-retrieval access and separate reviewer approval. Then work through [Lab 07 — secure local MCP and bounded harness](../labs/local-mcp-harness.md) during the MCP/harness weeks. Select the next depth project from the [15-project portfolio](security-project-portfolio.md).
