---
title: "AI security engineering lessons and practical assignments"
description: "Original learning modules, primary resources, assignments and measurable acceptance checks."
---
# Learning materials and assignments

Original concise lessons. External readings supplement these notes; links have not been freshly verified. Assignments are offline defensive exercises or design tasks. Seven local labs are implemented, including a real stdio protocol exercise with synthetic data; production-grade advanced labs remain planned.

**Study navigation:** [24-week entry-level pathway](entry-level.md) · [12-week experienced pathway](experienced-security.md) · [all seven labs](../labs/index.md). Open a module from either weekly schedule, study the lesson and complete the assignment, then return to your schedule.

## M01: Engineering foundations

Python functions, types and exceptions; Git records changes; tests compare actual behavior with expected behavior.

**Read:** [Primary learning resource](https://docs.python.org/3/tutorial/).

**Supplemental reading:** [h4cker — Application security and scripting](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/application-security).

**Assignment:** Write a pure function classifying fictional records; test valid and invalid inputs.

**Acceptance check:** Explain a failing test and show a clean rerun.

**Review:** [Interview questions for M01](interviews.md#engineering-foundations).

## M02: Systems and APIs

HTTP separates requests and responses; authentication establishes identity, authorization determines permitted actions. TLS protects transport, not application permissions.

**Read:** [Primary learning resource](https://developer.mozilla.org/en-US/docs/Web/HTTP).

**Supplemental reading:** [h4cker — Infrastructure and network security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/infrastructure-network-security).

**Foundations refresher:** [Microsoft Security-101 — IAM key concepts](https://github.com/microsoft/Security-101/blob/main/2.1%20IAM%20key%20concepts.md).

**Assignment:** Draw a request flow for a fictional document service; label identity and authorization checks.

**Acceptance check:** Distinguish 401 from 403 and identify the trust boundary.

**Review:** [Interview questions for M02](interviews.md#systems-and-apis).

**Related practice:** [Lab 06 — verified identity](../labs/identity-control-plane.md) (optional after the foundations).

## M03: Security foundations

Least privilege limits authority; defense in depth uses independent controls; confidentiality, integrity and availability are distinct goals.

**Read:** [Primary learning resource](https://www.cisa.gov/securebydesign).

**Supplemental reading:** [h4cker — Cybersecurity fundamentals](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/fundamentals).

**Foundations refresher:** [Microsoft Security-101 — CIA and key security concepts](https://github.com/microsoft/Security-101/blob/main/1.1%20The%20CIA%20triad%20and%20other%20key%20concepts.md).

**Assignment:** Create an asset inventory and permission matrix for three fictional users.

**Acceptance check:** Every permission has a business reason and owner.

**Review:** [Interview questions for M03](interviews.md#security-foundations).

## M04: ML fundamentals

Training adjusts parameters; validation guides choices; held-out testing estimates generalization. Leakage makes evaluation misleading.

**Read:** [Primary learning resource](https://developers.google.com/machine-learning/crash-course).

**Supplemental reading:** [h4cker — ML fundamentals](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/ML-Fundamentals).

**Foundations refresher:** [Microsoft Security-101 — AI security concepts](https://github.com/microsoft/Security-101/blob/main/8.1%20AI%20security%20key%20concepts.md).

**Assignment:** Split a synthetic dataset by record group; explain why duplicates across splits are misleading.

**Acceptance check:** Identify leakage and distinguish precision from recall.

**Review:** [Interview questions for M04](interviews.md#ml-fundamentals).

## M05: LLMs and inference

Tokens represent text fragments; context is input available at inference; generated text is probabilistic and may be wrong.

**Read:** [Primary learning resource](https://huggingface.co/learn).

**Supplemental reading:** [h4cker — LLM engineering](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering).

**Foundations refresher:** [Microsoft Security-101 — Training, retrieval and inference](https://github.com/microsoft/Security-101/blob/main/8.1%20AI%20security%20key%20concepts.md).

**Assignment:** Run [Lab 01 — offline local AI simulation](../labs/local-ai.md); label which behavior is simulated.

**Acceptance check:** Explain why a mock cannot establish real model quality.

**Review:** [Interview questions for M05](interviews.md#llms-and-inference).

**Related practice:** [Lab 01 — local AI simulation](../labs/local-ai.md).

## M06: AI governance

Risk combines likelihood and impact in context; control owners maintain safeguards; risk owners accept residual risk.

**Read:** [Primary learning resource](https://www.nist.gov/itl/ai-risk-management-framework).

**Supplemental reading:** [h4cker — AI risk management](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/ai-risk-management).

**Foundations refresher:** [Microsoft Security-101 — Responsible AI](https://github.com/microsoft/Security-101/blob/main/8.3%20Responsible%20AI.md).

**Assignment:** Write an AI inventory and risk register with owners and review dates.

**Acceptance check:** Each risk has treatment, evidence and residual risk.

**Review:** [Interview questions for M06](interviews.md#ai-governance).

## M07: Threat modeling

A trust boundary separates different authority or trust assumptions. Threat models connect assets, risks, controls and verification.

**Read:** [Primary learning resource](https://genai.owasp.org/).

**Supplemental reading:** [h4cker — AI security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security).

**Foundations refresher:** [Microsoft Security-101 — Common cybersecurity threats](https://github.com/microsoft/Security-101/blob/main/1.2%20Common%20cybersecurity%20threats.md).

**Assignment:** Run [Lab 02 — threat modeling](../labs/threat-model.md) and draw a fictional assistant data flow.

**Acceptance check:** Identify three boundaries and one verification per control.

**Review:** [Interview questions for M07](interviews.md#threat-modeling).

**Related practice:** [Lab 02 — threat modeling](../labs/threat-model.md).

## M08: Data and model security

Classification guides handling; provenance records origin; integrity checks detect changes but do not establish trust alone.

**Read:** [Primary learning resource](https://doi.org/10.6028/NIST.AI.600-1).

**Foundations refresher:** [Microsoft Security-101 — Data protection controls](https://github.com/microsoft/Security-101/blob/main/7.2%20Data%20security%20capabilities.md).

**Assignment:** Create a synthetic data inventory with retention, routing and model provenance rules.

**Acceptance check:** Restricted records have explicit handling and deletion owners.

**Review:** [Interview questions for M08](interviews.md#data-and-model-security).

## M09: AI gateway

A gateway mediates requests; policy must rely on trusted metadata rather than generated text. Unknown classifications should deny by default.

**Read:** [Primary learning resource](https://www.openpolicyagent.org/).

**Foundations refresher:** [Microsoft Security-101 — Identity controls](https://github.com/microsoft/Security-101/blob/main/2.3%20IAM%20capabilities.md).

**Assignment:** Run [Lab 03 — policy gateway](../labs/policy-gateway.md); explain each denial in its test matrix.

**Acceptance check:** Show denied requests produce no synthetic model response.

**Review:** [Interview questions for M09](interviews.md#ai-gateway).

**Related practice:** [Lab 03 — policy gateway](../labs/policy-gateway.md).

## M10: Permission-aware RAG

Retrieval augments generation with documents. Authorization must constrain retrieval before content enters model context.

**Read:** [Primary learning resource](https://github.com/openai/openai-cookbook).

**Supplemental reading:** [h4cker — RAG resources](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/RAG).

**Foundations refresher:** [Microsoft Security-101 — AI safeguards and access before retrieval](https://github.com/microsoft/Security-101/blob/main/8.2%20AI%20security%20capabilities.md).

**Assignment:** Run the [permission-aware retrieval lab](../labs/secure-rag.md), then design the expected results for two fictional tenants.

**Acceptance check:** No unauthorized document enters context; describe deletion behavior.

**Review:** [Interview questions for M10](interviews.md#permission-aware-rag).

**Related practice:** [Lab 04 — permission-aware RAG](../labs/secure-rag.md); later [Lab 06](../labs/identity-control-plane.md).

## M11: Agent engineering

Agents select actions dynamically; workflows use predefined steps. Use the simplest design meeting requirements.

**Read:** [Primary learning resource](https://www.anthropic.com/research/building-effective-agents).

**Supplemental reading:** [h4cker — Agent skills](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/agent-skills).

**Foundations refresher:** [Microsoft Security-101 — Agent identity and access](https://github.com/microsoft/Security-101/blob/main/9.1%20Agent%20identity%20and%20access.md).

**Assignment:** Draw a bounded workflow with a human approval step and stop condition.

**Acceptance check:** Explain why a deterministic workflow may be preferable.

**Review:** [Interview questions for M11](interviews.md#agent-engineering).

**Related practice:** [Secure agent build track](agent-build-track.md#progressive-build-sequence).

## M12: MCP and tool governance

MCP connects applications with tools and context. Tool descriptions are not authorization; enforce permissions at the service boundary.

**Read:** [Primary learning resource](https://modelcontextprotocol.io/).

**Supplemental reading:** [h4cker — MCP security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/MCP-Security).

**Foundations refresher:** [Microsoft Security-101 — Securing agent tools and MCP](https://github.com/microsoft/Security-101/blob/main/9.2%20Securing%20agent%20tools%20and%20MCP.md).

**Assignment:** Run the [mock tool broker lab](../labs/tool-broker.md), then extend the permission matrix for mock read and approval operations.

**Acceptance check:** Every operation has a scope, owner and denial condition.

**Review:** [Interview questions for M12](interviews.md#mcp-and-tool-governance).

**Related practice:** [Lab 05 — tool broker](../labs/tool-broker.md); then [Lab 06](../labs/identity-control-plane.md) and [Lab 07](../labs/local-mcp-harness.md).

## M13: Agent harness

A harness manages state, tool access, budgets and termination. External controls must remain authoritative.

**Read:** [Primary learning resource](https://www.anthropic.com/engineering).

**Supplemental reading:** [h4cker — Harness engineering](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/harness-engineering).

**Foundations refresher:** [Microsoft Security-101 — Runtime governance and open standards](https://github.com/microsoft/Security-101/blob/main/9.3%20Runtime%20governance%20and%20open%20standards.md).

**Assignment:** Specify a bounded agent state machine with approval and cancellation states.

**Acceptance check:** Explain how cancellation and duplicate requests are handled.

**Review:** [Interview questions for M13](interviews.md#agent-harness).

**Related practice:** [Lab 07 — secure local MCP and bounded harness](../labs/local-mcp-harness.md), after Lab 06.

## M14: AI-native SDLC

Versioned intent captures requirements; AI-generated code requires review and independent verification.

**Read:** [Primary learning resource](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction).

**Supplemental reading:** [h4cker — DevSecOps](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/application-security/devsecops).

**Foundations refresher:** [Microsoft Security-101 — Application security capabilities](https://github.com/microsoft/Security-101/blob/main/5.2%20AppSec%20key%20capabilities.md).

**Assignment:** Draft security intent and a release checklist for a fictional change.

**Acceptance check:** Every requirement maps to a test or explicit review.

**Review:** [Interview questions for M14](interviews.md#ai-native-sdlc).

**Related practice:** [Applied build track — evidence packet](agent-build-track.md#evidence-packet-for-each-module).

## M15: Supply chain

Provenance records how artifacts were built; dependency inventories support review. Neither alone guarantees safety.

**Read:** [Primary learning resource](https://slsa.dev/).

**Supplemental reading:** [h4cker — Defensive security and SBOM](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/defensive-security).

**Foundations refresher:** [Microsoft Security-101 — Infrastructure security capabilities](https://github.com/microsoft/Security-101/blob/main/6.2%20Infrastructure%20security%20capabilities.md).

**Assignment:** Create a dependency inventory for the existing offline labs and propose review criteria.

**Acceptance check:** Distinguish provenance from vulnerability assessment.

**Review:** [Interview questions for M15](interviews.md#supply-chain).

## M16: Private AI architecture

Local inference changes data exposure and operational responsibilities; it does not eliminate access or logging risks.

**Read:** [Primary learning resource](https://ollama.com/).

**Supplemental reading:** [h4cker — Cloud and container security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/cloud-container-security).

**Foundations refresher:** [Microsoft Security-101 — Infrastructure security concepts](https://github.com/microsoft/Security-101/blob/main/6.1%20Infrastructure%20security%20key%20concepts.md).

**Assignment:** Compare local and approved cloud designs using a fictional data policy.

**Acceptance check:** Document cost, privacy, availability and maintenance trade-offs.

**Review:** [Interview questions for M16](interviews.md#private-ai-architecture).

## M17: Evaluations and assurance

Quality and security metrics measure different outcomes. Deterministic control tests should not depend on model judgment.

**Read:** [Primary learning resource](https://github.com/openai/openai-cookbook).

**Supplemental reading:** [h4cker — AI security and model testing references](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security).

**Foundations refresher:** [Microsoft Security-101 — Responsible AI](https://github.com/microsoft/Security-101/blob/main/8.3%20Responsible%20AI.md).

**Assignment:** Create ten synthetic acceptance cases with expected outcomes; run existing tests.

**Acceptance check:** Report actual results separately from unexecuted cases.

**Review:** [Interview questions for M17](interviews.md#evaluations-and-assurance).

**Related practice:** [Lab index and test evidence](../labs/index.md).

## M18: Operations and incidents

Telemetry supports diagnosis; logs should minimize sensitive data. Incident readiness includes ownership, containment and recovery.

**Read:** [Primary learning resource](https://opentelemetry.io/docs/).

**Supplemental reading:** [h4cker — AI incident response and automation](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/incident-response-and-automation).

**Foundations refresher:** [Microsoft Security-101 — Security operations capabilities](https://github.com/microsoft/Security-101/blob/main/4.3%20SecOps%20capabilities.md).

**Assignment:** Write a tabletop runbook for a fictional authorization failure.

**Acceptance check:** Identify escalation owner, recovery criteria and evidence retention.

**Review:** [Interview questions for M18](interviews.md#operations-and-incidents).

## M19: Customer discovery

Discovery clarifies users, outcomes, dependencies and constraints before implementation.

**Read:** [Primary learning resource](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents).

**Foundations refresher:** [Microsoft Security-101 — Shared responsibility](https://github.com/microsoft/Security-101/blob/main/1.6%20Shared%20responsibility%20model.md).

**Assignment:** Write a discovery brief and five stakeholder questions for a fictional customer.

**Acceptance check:** Separate assumptions from confirmed requirements.

**Review:** [Interview questions for M19](interviews.md#customer-discovery).

**Related practice:** [FDE field manual](../field-manual.md).

## M20: Delivery and acceptance

Acceptance criteria define observable outcomes; rollout and handoff require named owners and rollback criteria.

**Read:** [Primary learning resource](https://github.com/priyankavergadia/fde-cookbook).

**Foundations refresher:** [Microsoft Security-101 — Security practices and documentation](https://github.com/microsoft/Security-101/blob/main/1.4%20Security%20practices%20and%20documentation.md).

**Assignment:** Create a go/no-go checklist and operational handoff for the fictional customer.

**Acceptance check:** Risk owner, release owner and support owner are explicit.

**Review:** [Interview questions for M20](interviews.md#delivery-and-acceptance).

**Related practice:** [Fictional customer capstone](capstone.md) and [FDE field manual](../field-manual.md).

## M21: Architecture leadership

ADRs record context, alternatives, decisions and consequences. Principal-level judgment includes organizational constraints and trade-offs.

**Read:** [Primary learning resource](https://www.nist.gov/itl/ai-risk-management-framework).

**Foundations refresher:** [Microsoft Security-101 — Zero Trust fundamentals](https://github.com/microsoft/Security-101/blob/main/1.5%20Zero%20trust.md).

**Assignment:** Write two ADRs comparing alternative designs.

**Acceptance check:** Explain rejected options and conditions for revisiting decisions.

**Review:** [Interview questions for M21](interviews.md#architecture-leadership).

**Related practice:** [Architecture and limitations](../architecture.md) and [advanced interviews](advanced-interviews.md).

## M22: Portfolio and interview

Evidence matters more than claims. Explain what you implemented, measured, simulated and have not validated.

**Read:** [Primary learning resource](https://github.com/priyankavergadia/fde-cookbook).

**Assignment:** Prepare a five-minute demo and a fictional engagement case study.

**Acceptance check:** Reproduce tests and answer follow-up questions without claiming production experience.

**Review:** [Interview questions for M22](interviews.md#portfolio-and-interview).

**Related practice:** [15 portfolio project specifications](security-project-portfolio.md) and [capstone](capstone.md).

Study alongside the [AI Security Fundamentals companion](ai-security-fundamentals.md) for structured review, original exercises and framework-to-evidence mapping. Reuse the existing weekly study budget.

Use the [h4cker technical reference map](h4cker-resource-map.md) for selected technical readings and suggested safe exercises.

For beginners, use the [Microsoft Security-101 nine-module map](microsoft-security-101-resource-map.md) and quiz readiness checks; experienced learners can focus on gaps and modules 7–9.

Implementation supplement: [Lab 06](../labs/identity-control-plane.md) for [M02](#m02-systems-and-apis), [M09](#m09-ai-gateway)–[M13](#m13-agent-harness) and [M17](#m17-evaluations-and-assurance)–[M20](#m20-delivery-and-acceptance); reproduce both test suites and distinguish synthetic verification from real authentication. The [15-project portfolio](security-project-portfolio.md) maps concrete follow-on designs to the modules.
