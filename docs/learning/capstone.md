---
title: "Secure enterprise knowledge assistant capstone"
description: "Build and present a fictional customer engagement with architecture, threat models, offline labs, acceptance evidence and handoff."
---
# Capstone: fictional enterprise knowledge assistant

A fictional organization wants employees to query internal policy documents. Restricted documents must remain accessible only to authorized reviewers. No real customer data or services are used.

## Deliverables

1. Discovery brief: users, business outcome, assumptions and constraints.
2. Data inventory and trust-boundary diagram.
3. Threat model, risk register and two architecture decision records.
4. Run the five existing offline labs from the repository root: `python -m platform_lab` and `python -m unittest discover -s tests -v`.
5. Demonstrate [permission-aware retrieval](../labs/secure-rag.md) and [mock tool permissions](../labs/tool-broker.md); design (not implemented) production authentication, real model integration and operational monitoring.
6. Acceptance matrix: distinguish executed tests from planned checks; include expected denial, allowed routing, data isolation and recovery cases.
7. Go/no-go recommendation, known limitations, ownership and handoff runbook.
8. Five-minute demonstration and ten-minute architecture discussion.

## Review rubric

Score discovery, architecture, control reasoning, evidence quality and communication 0–3 each. Target at least 2 in each. A reviewer should be able to reproduce the offline demo and distinguish design proposals from actual behavior. This capstone is a portfolio exercise, not a production deployment.

Use the [h4cker-inspired defensive evidence exercises](h4cker-resource-map.md#original-defensive-evidence-exercises) to strengthen architecture, harness, RAG, incident tabletop and customer rollout evidence. External labs are optional reading, not completed portfolio work.

Use the [Microsoft Security-101 portfolio bridge](microsoft-security-101-resource-map.md#original-hands-on-learning-and-portfolio-evidence) to translate beginner course concepts into our distinct fictional small-business policy assistant, control evidence and customer handoff.

Use [Lab 06](../labs/identity-control-plane.md) as the implemented local identity/control plane and use the [15-project portfolio](security-project-portfolio.md) for proposed feature selection, threat mapping and future acceptance evidence. Never claim planned controls are shipped.
