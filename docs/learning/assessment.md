---
title: "Security FDE readiness and competency assessment"
description: "Evaluate security engineering foundations, AI architecture, governance, customer engineering and portfolio readiness."
---
# Diagnostic and readiness assessment

Score each competency 0–3: 0 unfamiliar; 1 explain with notes; 2 independently demonstrate in a synthetic exercise; 3 explain trade-offs and reproduce evidence. Record artifact paths and review dates. Self-assessment is not accreditation.

| Competency | Diagnostic task | Minimum target |
|---|---|---|
| [Python/Git](materials.md#m01-engineering-foundations) | Explain and rerun a unit test | 2 |
| [APIs/IAM](materials.md#m02-systems-and-apis) | Explain identity versus authorization | 2 |
| [AI/ML](materials.md#m04-ml-fundamentals) | Explain leakage and inference | 2 |
| [Threat modeling](materials.md#m07-threat-modeling) | Draw trust boundaries | 2 |
| [Data policy](materials.md#m09-ai-gateway) | Explain gateway denial cases | 2 |
| [RAG](materials.md#m10-permission-aware-rag) | Run and explain permission-aware retrieval | 2 |
| [Agents/MCP](materials.md#m12-mcp-and-tool-governance) | Run and explain scoped mock tool access | 2 |
| [SDLC](materials.md#m14-ai-native-sdlc) | Map requirements to release checks | 2 |
| [Assurance](materials.md#m17-evaluations-and-assurance) | Distinguish executed and planned tests | 2 |
| [Operations](materials.md#m18-operations-and-incidents) | Write a recovery tabletop | 2 |
| [FDE delivery](materials.md#m20-delivery-and-acceptance) | Present discovery and acceptance artifacts | 2 |
| [Architecture](materials.md#m21-architecture-leadership) | Defend two ADRs | 2 |

[Entry learners](entry-level.md) start at week 1. [Experienced learners](experienced-security.md) may skip foundations only if they score 2 or higher in Python/Git and APIs/IAM; revisit weak topics. Review every four weeks. For portfolio readiness, target at least 2 in every area, reproduce all existing lab tests, complete the capstone and mock interview. Design-only evidence does not demonstrate implementation proficiency; advanced implementation gaps must be recorded and addressed before claiming engineering readiness.

Recommended security-foundations diagnostic: use [Microsoft Security-101 module checkpoints and quizzes](microsoft-security-101-resource-map.md#study-pathways-and-readiness). Treat quizzes as knowledge checks only; the practical 0–3 scoring and independent evidence requirements remain unchanged.

For the next practical IAM competency, reproduce [Lab 06](../labs/identity-control-plane.md) and independently explain token verification versus authorization, narrowed delegation, independent grants, failed versus allowed decisions, and residual production gaps. Record actual test evidence; optional project specs in the [15-project portfolio](security-project-portfolio.md) count only when implemented.
