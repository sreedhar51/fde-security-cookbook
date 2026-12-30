---
title: "12-week AI security pathway for experienced cybersecurity professionals"
description: "Transition from IT security to AI security architecture, agent security and customer-facing delivery using a weekly plan."
---
# Experienced Security FDE pathway

Assumes familiarity with IAM, network security, risk and incident response. Complete the diagnostic first; revisit M01–M03 if needed. Focus on AI engineering and delivery gaps.

Estimated 8–12 hours/week. Allocate roughly 40% reading, 40% practice and 20% review.

| Week | Modules and assignment | Exit evidence |
|---|---|---|
| 1 | M04 ML fundamentals: Split a synthetic dataset by record group; explain why duplicates across splits are misleading.; M05 LLMs and inference: Run the offline local AI exercise; label which behavior is simulated. | Identify leakage and distinguish precision from recall.; Explain why a mock cannot establish real model quality. |
| 2 | M06 AI governance: Write an AI inventory and risk register with owners and review dates.; M07 Threat modeling: Run the threat-model lab and draw a fictional assistant data flow. | Each risk has treatment, evidence and residual risk.; Identify three boundaries and one verification per control. |
| 3 | M08 Data and model security: Create a synthetic data inventory with retention, routing and model provenance rules.; M09 AI gateway: Run the policy gateway lab; explain each denial in its test matrix. | Restricted records have explicit handling and deletion owners.; Show denied requests produce no synthetic model response. |
| 4 | M10 Permission-aware RAG: Run the [permission-aware RAG lab](../labs/secure-rag.md) and design expected results for two fictional tenants. | No unauthorized document enters context; describe deletion behavior. |
| 5 | M11 Agent engineering: Draw a bounded workflow with a human approval step and stop condition.; M12 MCP and tool governance: Run the [agent broker lab](../labs/tool-broker.md) and create a tool permission matrix for mock read and approval operations. | Explain why a deterministic workflow may be preferable.; Every operation has a scope, owner and denial condition. |
| 6 | M13 Agent harness: Specify a bounded agent state machine with approval and cancellation states. | Explain how cancellation and duplicate requests are handled. |
| 7 | M14 AI-native SDLC: Draft security intent and a release checklist for a fictional change.; M15 Supply chain: Create a dependency inventory for the existing offline labs and propose review criteria. | Every requirement maps to a test or explicit review.; Distinguish provenance from vulnerability assessment. |
| 8 | M16 Private AI architecture: Compare local and approved cloud designs using a fictional data policy. | Document cost, privacy, availability and maintenance trade-offs. |
| 9 | M17 Evaluations and assurance: Create ten synthetic acceptance cases with expected outcomes; run existing tests.; M18 Operations and incidents: Write a tabletop runbook for a fictional authorization failure. | Report actual results separately from unexecuted cases.; Identify escalation owner, recovery criteria and evidence retention. |
| 10 | M19 Customer discovery: Write a discovery brief and five stakeholder questions for a fictional customer. | Separate assumptions from confirmed requirements. |
| 11 | M20 Delivery and acceptance: Create a go/no-go checklist and operational handoff for the fictional customer.; M21 Architecture leadership: Write two ADRs comparing alternative designs. | Risk owner, release owner and support owner are explicit.; Explain rejected options and conditions for revisiting decisions. |
| 12 | M22 Portfolio and interview: Prepare a five-minute demo and a fictional engagement case study. | Reproduce tests and answer follow-up questions without claiming production experience. |

Use [learning materials](materials.md), [assessment](assessment.md), [interview preparation](interviews.md) and [capstone](capstone.md). Keep a weekly journal of evidence, gaps and next actions.

Study alongside the [AI Security Fundamentals companion](ai-security-fundamentals.md) for structured review, original exercises and framework-to-evidence mapping. Reuse the existing weekly study budget.

Use the [h4cker technical reference map](h4cker-resource-map.md) to close technical gaps in agent harness security, MCP, RAG, secure coding-agent adoption and incident response.

Use the [Microsoft Security-101 experienced refresher](microsoft-security-101-resource-map.md#experienced-security-professional-focused-refresher) selectively, especially modules 7–9 (data protection, AI security, agent identity, MCP and runtime governance).

Prioritize [Lab 06](../labs/identity-control-plane.md) to test verified synthetic users/workloads, pre-retrieval access and separate reviewer approval. Select the next depth project from the [15-project portfolio](security-project-portfolio.md).
