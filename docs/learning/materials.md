---
title: "AI security engineering lessons and practical assignments"
description: "Original learning modules, primary resources, assignments and measurable acceptance checks."
---
# Learning materials and assignments

Original concise lessons. External readings supplement these notes; links have not been freshly verified. Assignments are offline defensive exercises or design tasks. Five labs are implemented; production-grade advanced labs remain planned.

## M01 — Engineering foundations

Python functions, types and exceptions; Git records changes; tests compare actual behavior with expected behavior.

**Read:** [Primary learning resource](https://docs.python.org/3/tutorial/).

**Supplemental reading:** [h4cker — Application security and scripting](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/application-security).

**Assignment:** Write a pure function classifying fictional records; test valid and invalid inputs.

**Acceptance check:** Explain a failing test and show a clean rerun.

## M02 — Systems and APIs

HTTP separates requests and responses; authentication establishes identity, authorization determines permitted actions. TLS protects transport, not application permissions.

**Read:** [Primary learning resource](https://developer.mozilla.org/en-US/docs/Web/HTTP).

**Supplemental reading:** [h4cker — Infrastructure and network security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/infrastructure-network-security).

**Assignment:** Draw a request flow for a fictional document service; label identity and authorization checks.

**Acceptance check:** Distinguish 401 from 403 and identify the trust boundary.

## M03 — Security foundations

Least privilege limits authority; defense in depth uses independent controls; confidentiality, integrity and availability are distinct goals.

**Read:** [Primary learning resource](https://www.cisa.gov/securebydesign).

**Supplemental reading:** [h4cker — Cybersecurity fundamentals](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/fundamentals).

**Assignment:** Create an asset inventory and permission matrix for three fictional users.

**Acceptance check:** Every permission has a business reason and owner.

## M04 — ML fundamentals

Training adjusts parameters; validation guides choices; held-out testing estimates generalization. Leakage makes evaluation misleading.

**Read:** [Primary learning resource](https://developers.google.com/machine-learning/crash-course).

**Supplemental reading:** [h4cker — ML fundamentals](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/ML-Fundamentals).

**Assignment:** Split a synthetic dataset by record group; explain why duplicates across splits are misleading.

**Acceptance check:** Identify leakage and distinguish precision from recall.

## M05 — LLMs and inference

Tokens represent text fragments; context is input available at inference; generated text is probabilistic and may be wrong.

**Read:** [Primary learning resource](https://huggingface.co/learn).

**Supplemental reading:** [h4cker — LLM engineering](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering).

**Assignment:** Run the offline local AI exercise; label which behavior is simulated.

**Acceptance check:** Explain why a mock cannot establish real model quality.

## M06 — AI governance

Risk combines likelihood and impact in context; control owners maintain safeguards; risk owners accept residual risk.

**Read:** [Primary learning resource](https://www.nist.gov/itl/ai-risk-management-framework).

**Supplemental reading:** [h4cker — AI risk management](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/ai-risk-management).

**Assignment:** Write an AI inventory and risk register with owners and review dates.

**Acceptance check:** Each risk has treatment, evidence and residual risk.

## M07 — Threat modeling

A trust boundary separates different authority or trust assumptions. Threat models connect assets, risks, controls and verification.

**Read:** [Primary learning resource](https://genai.owasp.org/).

**Supplemental reading:** [h4cker — AI security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security).

**Assignment:** Run the threat-model lab and draw a fictional assistant data flow.

**Acceptance check:** Identify three boundaries and one verification per control.

## M08 — Data and model security

Classification guides handling; provenance records origin; integrity checks detect changes but do not establish trust alone.

**Read:** [Primary learning resource](https://doi.org/10.6028/NIST.AI.600-1).

**Assignment:** Create a synthetic data inventory with retention, routing and model provenance rules.

**Acceptance check:** Restricted records have explicit handling and deletion owners.

## M09 — AI gateway

A gateway mediates requests; policy must rely on trusted metadata rather than generated text. Unknown classifications should deny by default.

**Read:** [Primary learning resource](https://www.openpolicyagent.org/).

**Assignment:** Run the policy gateway lab; explain each denial in its test matrix.

**Acceptance check:** Show denied requests produce no synthetic model response.

## M10 — Permission-aware RAG

Retrieval augments generation with documents. Authorization must constrain retrieval before content enters model context.

**Read:** [Primary learning resource](https://github.com/openai/openai-cookbook).

**Supplemental reading:** [h4cker — RAG resources](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/RAG).

**Assignment:** Run the [permission-aware retrieval lab](../labs/secure-rag.md), then design the expected results for two fictional tenants.

**Acceptance check:** No unauthorized document enters context; describe deletion behavior.

## M11 — Agent engineering

Agents select actions dynamically; workflows use predefined steps. Use the simplest design meeting requirements.

**Read:** [Primary learning resource](https://www.anthropic.com/research/building-effective-agents).

**Supplemental reading:** [h4cker — Agent skills](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/agent-skills).

**Assignment:** Draw a bounded workflow with a human approval step and stop condition.

**Acceptance check:** Explain why a deterministic workflow may be preferable.

## M12 — MCP and tool governance

MCP connects applications with tools and context. Tool descriptions are not authorization; enforce permissions at the service boundary.

**Read:** [Primary learning resource](https://modelcontextprotocol.io/).

**Supplemental reading:** [h4cker — MCP security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/MCP-Security).

**Assignment:** Run the [mock tool broker lab](../labs/tool-broker.md), then extend the permission matrix for mock read and approval operations.

**Acceptance check:** Every operation has a scope, owner and denial condition.

## M13 — Agent harness

A harness manages state, tool access, budgets and termination. External controls must remain authoritative.

**Read:** [Primary learning resource](https://www.anthropic.com/engineering).

**Supplemental reading:** [h4cker — Harness engineering](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/harness-engineering).

**Assignment:** Specify a bounded agent state machine with approval and cancellation states.

**Acceptance check:** Explain how cancellation and duplicate requests are handled.

## M14 — AI-native SDLC

Versioned intent captures requirements; AI-generated code requires review and independent verification.

**Read:** [Primary learning resource](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction).

**Supplemental reading:** [h4cker — DevSecOps](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/application-security/devsecops).

**Assignment:** Draft security intent and a release checklist for a fictional change.

**Acceptance check:** Every requirement maps to a test or explicit review.

## M15 — Supply chain

Provenance records how artifacts were built; dependency inventories support review. Neither alone guarantees safety.

**Read:** [Primary learning resource](https://slsa.dev/).

**Supplemental reading:** [h4cker — Defensive security and SBOM](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/defensive-security).

**Assignment:** Create a dependency inventory for the existing offline labs and propose review criteria.

**Acceptance check:** Distinguish provenance from vulnerability assessment.

## M16 — Private AI architecture

Local inference changes data exposure and operational responsibilities; it does not eliminate access or logging risks.

**Read:** [Primary learning resource](https://ollama.com/).

**Supplemental reading:** [h4cker — Cloud and container security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/cloud-container-security).

**Assignment:** Compare local and approved cloud designs using a fictional data policy.

**Acceptance check:** Document cost, privacy, availability and maintenance trade-offs.

## M17 — Evaluations and assurance

Quality and security metrics measure different outcomes. Deterministic control tests should not depend on model judgment.

**Read:** [Primary learning resource](https://github.com/openai/openai-cookbook).

**Supplemental reading:** [h4cker — AI security and model testing references](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security).

**Assignment:** Create ten synthetic acceptance cases with expected outcomes; run existing tests.

**Acceptance check:** Report actual results separately from unexecuted cases.

## M18 — Operations and incidents

Telemetry supports diagnosis; logs should minimize sensitive data. Incident readiness includes ownership, containment and recovery.

**Read:** [Primary learning resource](https://opentelemetry.io/docs/).

**Supplemental reading:** [h4cker — AI incident response and automation](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/incident-response-and-automation).

**Assignment:** Write a tabletop runbook for a fictional authorization failure.

**Acceptance check:** Identify escalation owner, recovery criteria and evidence retention.

## M19 — Customer discovery

Discovery clarifies users, outcomes, dependencies and constraints before implementation.

**Read:** [Primary learning resource](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents).

**Assignment:** Write a discovery brief and five stakeholder questions for a fictional customer.

**Acceptance check:** Separate assumptions from confirmed requirements.

## M20 — Delivery and acceptance

Acceptance criteria define observable outcomes; rollout and handoff require named owners and rollback criteria.

**Read:** [Primary learning resource](https://github.com/priyankavergadia/fde-cookbook).

**Assignment:** Create a go/no-go checklist and operational handoff for the fictional customer.

**Acceptance check:** Risk owner, release owner and support owner are explicit.

## M21 — Architecture leadership

ADRs record context, alternatives, decisions and consequences. Principal-level judgment includes organizational constraints and trade-offs.

**Read:** [Primary learning resource](https://www.nist.gov/itl/ai-risk-management-framework).

**Assignment:** Write two ADRs comparing alternative designs.

**Acceptance check:** Explain rejected options and conditions for revisiting decisions.

## M22 — Portfolio and interview

Evidence matters more than claims. Explain what you implemented, measured, simulated and have not validated.

**Read:** [Primary learning resource](https://github.com/priyankavergadia/fde-cookbook).

**Assignment:** Prepare a five-minute demo and a fictional engagement case study.

**Acceptance check:** Reproduce tests and answer follow-up questions without claiming production experience.

Study alongside the [AI Security Fundamentals companion](ai-security-fundamentals.md) for structured review, original exercises and framework-to-evidence mapping. Reuse the existing weekly study budget.

Use the [h4cker technical reference map](h4cker-resource-map.md) for selected technical readings and suggested safe exercises.
