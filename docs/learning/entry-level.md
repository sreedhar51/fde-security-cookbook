---
title: "24-week entry-level AI security engineer pathway"
description: "Week-by-week engineering, security and AI foundations, labs and practice for aspiring Security FDEs."
---
# Entry Level Security FDE pathway

No professional security experience assumed. Install Python 3.11+ and Git; use a local editor. Repeat weeks as needed; the plan is a foundation, not a guarantee of job readiness.

Estimated 8–10 hours/week. Allocate roughly 40% reading, 40% practice and 20% review.

| Week | Modules and assignment | Exit evidence |
|---|---|---|
| 1 | M01 Engineering foundations: Write a pure function classifying fictional records; test valid and invalid inputs. | Explain a failing test and show a clean rerun. |
| 2 | M01 Engineering foundations: Write a pure function classifying fictional records; test valid and invalid inputs. | Explain a failing test and show a clean rerun. |
| 3 | M02 Systems and APIs: Draw a request flow for a fictional document service; label identity and authorization checks. | Distinguish 401 from 403 and identify the trust boundary. |
| 4 | M03 Security foundations: Create an asset inventory and permission matrix for three fictional users. | Every permission has a business reason and owner. |
| 5 | M04 ML fundamentals: Split a synthetic dataset by record group; explain why duplicates across splits are misleading. | Identify leakage and distinguish precision from recall. |
| 6 | M04 ML fundamentals: Split a synthetic dataset by record group; explain why duplicates across splits are misleading. | Identify leakage and distinguish precision from recall. |
| 7 | M05 LLMs and inference: Run the offline local AI exercise; label which behavior is simulated. | Explain why a mock cannot establish real model quality. |
| 8 | M06 AI governance: Write an AI inventory and risk register with owners and review dates. | Each risk has treatment, evidence and residual risk. |
| 9 | M07 Threat modeling: Run the threat-model lab and draw a fictional assistant data flow. | Identify three boundaries and one verification per control. |
| 10 | M08 Data and model security: Create a synthetic data inventory with retention, routing and model provenance rules. | Restricted records have explicit handling and deletion owners. |
| 11 | M09 AI gateway: Run the policy gateway lab; explain each denial in its test matrix. | Show denied requests produce no synthetic model response. |
| 12 | M10 Permission-aware RAG: Run the [permission-aware RAG lab](../labs/secure-rag.md) and design expected results for two fictional tenants. | No unauthorized document enters context; describe deletion behavior. |
| 13 | M11 Agent engineering: Draw a bounded workflow with a human approval step and stop condition. | Explain why a deterministic workflow may be preferable. |
| 14 | M12 MCP and tool governance: Run the [agent broker lab](../labs/tool-broker.md) and create a tool permission matrix for mock read and approval operations. | Every operation has a scope, owner and denial condition. |
| 15 | M13 Agent harness: Specify a bounded agent state machine with approval and cancellation states. | Explain how cancellation and duplicate requests are handled. |
| 16 | M14 AI-native SDLC: Draft security intent and a release checklist for a fictional change. | Every requirement maps to a test or explicit review. |
| 17 | M15 Supply chain: Create a dependency inventory for the existing offline labs and propose review criteria. | Distinguish provenance from vulnerability assessment. |
| 18 | M16 Private AI architecture: Compare local and approved cloud designs using a fictional data policy. | Document cost, privacy, availability and maintenance trade-offs. |
| 19 | M17 Evaluations and assurance: Create ten synthetic acceptance cases with expected outcomes; run existing tests. | Report actual results separately from unexecuted cases. |
| 20 | M18 Operations and incidents: Write a tabletop runbook for a fictional authorization failure. | Identify escalation owner, recovery criteria and evidence retention. |
| 21 | M19 Customer discovery: Write a discovery brief and five stakeholder questions for a fictional customer. | Separate assumptions from confirmed requirements. |
| 22 | M20 Delivery and acceptance: Create a go/no-go checklist and operational handoff for the fictional customer. | Risk owner, release owner and support owner are explicit. |
| 23 | M21 Architecture leadership: Write two ADRs comparing alternative designs. | Explain rejected options and conditions for revisiting decisions. |
| 24 | M22 Portfolio and interview: Prepare a five-minute demo and a fictional engagement case study. | Reproduce tests and answer follow-up questions without claiming production experience. |

Use [learning materials](materials.md), [assessment](assessment.md), [interview preparation](interviews.md) and [capstone](capstone.md). Keep a weekly journal of evidence, gaps and next actions.

Study alongside the [AI Security Fundamentals companion](ai-security-fundamentals.md) for structured review, original exercises and framework-to-evidence mapping. Reuse the existing weekly study budget.

Use the [h4cker technical reference map](h4cker-resource-map.md) for supplemental fundamentals, programming, LLM engineering, cloud and defensive security readings; its suggested sequence aligns with this pathway.

For learners new to security, use the [Microsoft Security-101 six-week foundation companion](microsoft-security-101-resource-map.md#entry-level-engineer-six-week-foundation-companion) and upstream quizzes within the existing weekly study budget. It supports foundational understanding but does not replace Python/Git or hands-on implementation.

When ready after the original five exercises, follow [Lab 06](../labs/identity-control-plane.md) during identity, RAG, agent permissions and assurance weeks. The [15 project specifications](security-project-portfolio.md) are optional portfolio extensions, not required extra weekly study.
