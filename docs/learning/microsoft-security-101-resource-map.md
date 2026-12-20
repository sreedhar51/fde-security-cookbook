---
title: Microsoft Security-101 cybersecurity and agent security foundations
description: Map Microsoft Cybersecurity for Beginners lessons, quizzes and agent governance content to Security FDE learning, practical evidence and interview readiness.
---
# Microsoft Security-101: cybersecurity foundations for Security FDEs

[Microsoft Cybersecurity for Beginners (Security-101)](https://github.com/microsoft/Security-101) provides an accessible foundation for learners who have not yet studied security, and a structured refresher for experienced practitioners moving into AI security. Start with its [study guide](https://github.com/microsoft/Security-101/blob/main/study_guide.md) and [course overview](https://github.com/microsoft/Security-101#modules-overview).

The English course README and [changelog](https://github.com/microsoft/Security-101/blob/main/changelog.md) reviewed December 20, 2026 describe **nine modules, 27 lessons, nine quizzes and 88 upstream quiz questions with explanations**. Lesson reading is estimated by the author at 30–60 minutes each (13.5–27 hours of reading, plus practice). The course includes checkpoints, a glossary, worked answers and a fictional library assistant capstone. The newer ninth module covers agent identity, MCP security and runtime governance. The repository's short description still refers to eight lessons; use the current English README and changelog for the more recent curriculum. Translation coverage may lag the English course.

This resource is an introductory security course, not an AI security engineering qualification. It does not replace Python, systems engineering, real IAM integration, independent security testing, customer delivery or the cookbook's original [runnable labs](../labs/index.md). Use it together with the [h4cker resource map](h4cker-resource-map.md) for deeper technical reading and the [AI Security Fundamentals companion](ai-security-fundamentals.md) for framework and exam preparation.

## Map of all nine modules

All module labels, lesson and quiz links below refer to the upstream English course. Cookbook IDs refer to [our learning materials](materials.md) and [secure agent build track](agent-build-track.md). Use the lesson and checkpoint when a concept is unfamiliar; do not double-count upstream content as our own coursework or tests.

| Module and direct lesson links | Cookbook mapping | Original Security FDE evidence |
|---|---|---|
| **1. Security fundamentals:** [CIA triad](https://github.com/microsoft/Security-101/blob/main/1.1%20The%20CIA%20triad%20and%20other%20key%20concepts.md), [threats](https://github.com/microsoft/Security-101/blob/main/1.2%20Common%20cybersecurity%20threats.md), [risk](https://github.com/microsoft/Security-101/blob/main/1.3%20Understanding%20risk%20management.md), [documentation](https://github.com/microsoft/Security-101/blob/main/1.4%20Security%20practices%20and%20documentation.md), [Zero Trust](https://github.com/microsoft/Security-101/blob/main/1.5%20Zero%20trust.md), [shared responsibility](https://github.com/microsoft/Security-101/blob/main/1.6%20Shared%20responsibility%20model.md); [quiz](https://github.com/microsoft/Security-101/blob/main/1.7%20End%20of%20module%20quiz.md) | M03, M06–M07, M19–M21 | Fictional asset inventory, three risks, safeguards, customer/provider ownership matrix and evidence. |
| **2. Identity and access:** [IAM fundamentals](https://github.com/microsoft/Security-101/blob/main/2.1%20IAM%20key%20concepts.md), [IAM Zero Trust](https://github.com/microsoft/Security-101/blob/main/2.2%20IAM%20zero%20trust%20architecture.md), [IAM controls](https://github.com/microsoft/Security-101/blob/main/2.3%20IAM%20capabilities.md); [quiz](https://github.com/microsoft/Security-101/blob/main/2.4%20End%20of%20module%20quiz.md) | M02–M03, M09–M12 | Permission matrix for users, services and agents, including denied cases and revocation; distinguish authentication, authorization and delegation. |
| **3. Network security:** [networking fundamentals](https://github.com/microsoft/Security-101/blob/main/3.1%20Networking%20key%20concepts.md), [network Zero Trust](https://github.com/microsoft/Security-101/blob/main/3.2%20Networking%20zero%20trust%20architecture.md), [network controls](https://github.com/microsoft/Security-101/blob/main/3.3%20Network%20security%20capabilities.md); [quiz](https://github.com/microsoft/Security-101/blob/main/3.4%20End%20of%20module%20quiz.md) | M02, M07, M16, A7 | Data-flow diagram with service boundaries, encryption, segmentation, permitted paths and egress restrictions. Explain why TLS alone does not authorize application access. |
| **4. Security operations:** [SecOps fundamentals](https://github.com/microsoft/Security-101/blob/main/4.1%20SecOps%20key%20concepts.md), [monitoring and Zero Trust](https://github.com/microsoft/Security-101/blob/main/4.2%20SecOps%20zero%20trust%20architecture.md), [detection/response controls](https://github.com/microsoft/Security-101/blob/main/4.3%20SecOps%20capabilities.md); [quiz](https://github.com/microsoft/Security-101/blob/main/4.4%20End%20of%20module%20quiz.md) | M17–M18, A6 | Fictional alert triage, sanitized event records, containment authorization, recovery and escalation ownership. |
| **5. Application security:** [secure design](https://github.com/microsoft/Security-101/blob/main/5.1%20AppSec%20key%20concepts.md), [AppSec capabilities](https://github.com/microsoft/Security-101/blob/main/5.2%20AppSec%20key%20capabilities.md); [quiz](https://github.com/microsoft/Security-101/blob/main/5.3%20End%20of%20module%20quiz.md) | M02, M07, M14–M15, A4/A6 | Design review, typed input checks, independent service authorization tests, dependency inventory and release gates. |
| **6. Infrastructure security:** [infrastructure concepts](https://github.com/microsoft/Security-101/blob/main/6.1%20Infrastructure%20security%20key%20concepts.md), [infrastructure controls](https://github.com/microsoft/Security-101/blob/main/6.2%20Infrastructure%20security%20capabilities.md); [quiz](https://github.com/microsoft/Security-101/blob/main/6.3%20End%20of%20module%20quiz.md) | M15–M16, M18, A7 | Fictional local/cloud deployment hardening checklist, patch and rollback plan, recovery criteria and owner. |
| **7. Data security:** [data fundamentals](https://github.com/microsoft/Security-101/blob/main/7.1%20Data%20security%20key%20concepts.md), [data protection](https://github.com/microsoft/Security-101/blob/main/7.2%20Data%20security%20capabilities.md); [quiz](https://github.com/microsoft/Security-101/blob/main/7.3%20End%20of%20module%20quiz.md) | M06, M08–M10, A3 | Fictional document classifications, retention and deletion rules, data minimization, approved destinations and expected retrieval denials. |
| **8. AI security:** [AI security concepts](https://github.com/microsoft/Security-101/blob/main/8.1%20AI%20security%20key%20concepts.md), [AI safeguards](https://github.com/microsoft/Security-101/blob/main/8.2%20AI%20security%20capabilities.md), [Responsible AI](https://github.com/microsoft/Security-101/blob/main/8.3%20Responsible%20AI.md); [quiz](https://github.com/microsoft/Security-101/blob/main/8.4%20End%20of%20module%20quiz.md) | M04–M10, M11, M17, A3/A6 | Distinguish training, inference and retrieval; validate claims against evidence, enforce pre-retrieval permissions and separate draft from execution. Compare fictional service outcomes across equivalent questions and provide a human escalation path. |
| **9. Agent security and governance:** [agent identity and access](https://github.com/microsoft/Security-101/blob/main/9.1%20Agent%20identity%20and%20access.md), [agent tools and MCP](https://github.com/microsoft/Security-101/blob/main/9.2%20Securing%20agent%20tools%20and%20MCP.md), [runtime governance and open standards](https://github.com/microsoft/Security-101/blob/main/9.3%20Runtime%20governance%20and%20open%20standards.md); [quiz](https://github.com/microsoft/Security-101/blob/main/9.4%20End%20of%20module%20quiz.md) | M11–M13, M17–M18, A1/A2/A4–A7 | Draw user and agent identity, delegated authority, service checks, runtime policy evaluation, exact-action approvals, revocation, auditable outcomes and stop conditions. |

## Study pathways and readiness

### Entry-level engineer — six-week foundation companion

Use this plan **within** the existing [24-week learning pathway](entry-level.md), either as an initial foundation block or spaced across the corresponding curriculum. Reading time estimates are based on the upstream lesson length; reserve additional time for quizzes and practice. Extend the plan if needed rather than skipping engineering assignments.

| Foundation block | Security-101 lessons | Evidence before progressing |
|---|---|---|
| 1 | Module 1 (six lessons) | Explain CIA, risk, Zero Trust and customer/provider ownership; create an asset/risk list. |
| 2 | Modules 2–3 (six lessons) | Explain user and workload identity, least privilege and segmentation; produce a trust-boundary diagram. |
| 3 | Modules 4–5 (five lessons) | Interpret a fictional alert, distinguish a policy decision from an actual incident, and propose two service-side checks. |
| 4 | Modules 6–7 (four lessons) | Produce hardening, data classification, retention, deployment and recovery checklists. |
| 5 | Module 8 (three lessons) | Run local AI, threat-model and permission-aware RAG simulations; explain uncertainty and responsible AI beyond access-control success. |
| 6 | Module 9 (three lessons) | Run the mock tool broker; describe identity, delegation, policy checks, approval and evidence. Draft a fictional customer handoff. |

Use the upstream quiz at each module boundary and the study guide checkpoints. Keep a record of quiz results, misconceptions, correction and a linked original exercise. A suggested personal readiness target is 80% on each module quiz after remediation plus the ability to independently explain and demonstrate relevant controls; this is a **cookbook study target**, not Microsoft's pass score or a credential.

### Experienced security professional — focused refresher

Complete the [cookbook diagnostic](assessment.md) and upstream module checkpoints first. If an existing competency is strong, review the relevant quiz rather than rereading all lessons. Prioritize modules 7–9 in the [12-week pathway](experienced-security.md): data lifecycle, AI-specific trust gaps, agent/workload identity, delegated access, service-side policy, MCP boundaries and runtime enforcement. Revisit modules 1–6 if architecture, IAM, network, AppSec, operations or cloud ownership gaps appear. Use the [advanced build track](agent-build-track.md) for deeper implementation evidence.

For the Principal AI Security Architect track, turn these fundamentals into two ADRs, a control-owner matrix, a negative-test plan and a business-risk acceptance discussion. Passing introductory quizzes does not establish senior-level skills.

## Agent security and runtime governance deep dive

Modules 8–9 align particularly closely with the cookbook's secure agent control-plane goals. They provide a useful conceptual bridge from established IAM and application security to AI-specific authorization.

| Security decision | What to design and verify |
|---|---|
| User and agent identity | Distinguish a human principal from an authenticated workload. A delegated request must not acquire broader authority merely by combining identities. Track the relevant actor, owner, scope, expiry and revocation path. |
| MCP and tool boundary | Validate the caller, intended service, permitted operation/resource and argument schema using a trusted service. Deny malformed, unauthorized or ambiguous requests. Tool descriptions and model text grant no privileges. |
| Pre-retrieval and model context | Apply trusted data access policy before retrieval and context assembly, then minimize relevant authorized data. Do not rely on generated output hiding inappropriate inputs. |
| Runtime intervention and decisions | Identify enforcement points before sensitive context or action, separate policy evaluation from execution, deny safely if required evidence or policy is unavailable and record outcome separately. |
| Human approvals | Bind a grant to the exact requested action and scope; detect changes, expiry or repeated use; separate the reviewer from the requestor where required. |
| Responsible AI and operations | Verify evidence grounding, privacy, safety, accessibility, transparency, escalation and error recovery. Track both policy outcomes and observed system behavior. |

The upstream Module 9 links to [Agent Hooks](https://github.com/responsibleai/agent-hooks), [Agent Control Specification](https://github.com/responsibleai/agent-control-spec) and [Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit). These are optional research/design references for the future identity adapter and agent harness labs: interception points, decision contracts and governance integrations. Neither a hook nor a policy schema proves enforcement. Follow the current specifications, test actual integrations and do not install unreviewed code. These projects are **not implemented, tested or integrated** by this cookbook. For protocol specifics see the [MCP specification](https://modelcontextprotocol.io/).

## Original hands-on learning and portfolio evidence

The source includes a [community library assistant capstone](https://github.com/microsoft/Security-101/blob/main/study_guide.md#capstone-a-community-library-ai-assistant) and [optional offline Python sample](https://github.com/microsoft/Security-101/tree/main/samples) illustrating security decisions outside a mock model. It is an optional preparatory exercise as described by Microsoft; this update did not run or audit the sample. Use fictional data and review the code independently before any execution.

Instead of copying the upstream project, create a distinct **fictional small-business internal policy assistant** portfolio. Use known synthetic records and the original cookbook labs, then prepare the following evidence:

1. **Discovery and ownership:** business goal, scope, non-goals, identity/data sources and responsibilities of the customer, supplier and FDE.
2. **Data and identity design:** a small asset register, user/workload permission matrix, data-flow diagram and a documented rule for unavailable identity evidence.
3. **Control validation:** rerun the [offline gateway](../labs/index.md), [permission-aware RAG](../labs/secure-rag.md) and [tool broker](../labs/tool-broker.md) tests. Capture expected versus observed outcomes for denied retrieval, foreign tenant, unapproved or expired actions and budget limits. Explicitly identify the identity and transport assumptions that are not tested.
4. **Governance and responsible AI:** draft lifecycle intervention points; distinguish allow/deny/approval from downstream outcomes. Define grounded answers, correction and human escalation, privacy and accessibility evaluation, and accountable ownership.
5. **Customer acceptance and operation:** report test evidence, untested production controls, rollback triggers and a handoff to support and risk owners. Use the [FDE capstone](capstone.md) and [field manual](../field-manual.md).

These are suggested learner portfolio assignments; none adds another shipped runtime lab. The currently runnable exercises are deterministic mocks, not authenticated production agent systems.

## Interview question extensions

| Original question | Strong answer should explain |
|---|---|
| Why is a valid login not sufficient to grant access to an AI assistant? | Trusted authentication establishes identity; authorization checks the actual user/agent, requested resource, purpose and permitted action. Apply the access decision before exposing model context. |
| How would you govern an agent acting for a customer employee? | Distinguish workload and human identity, enforce scoped delegation, reject unexpected requests, log the decision and effect, and retain revocation and owner accountability. |
| What security boundary exists when an agent calls an MCP server? | Independently validate identity, audience/lifetime and access where relevant; authorize every actual resource/action; validate arguments; enforce approvals and safe denial independently of the model. |
| How do Agent Hooks and a policy decision contract relate to governance? | The interception point determines when the host checks; the decision service evaluates the request; the host/service actually enforces it. Test denial, timeout, escalation and missing-check cases. |
| How would you respond when a correctly authorized AI assistant gives an unreliable answer? | Separate correctness from authorization. Check source evidence, disclose uncertainty, provide a safe fallback and human escalation, record the issue and retest after remediation. |
| What is shared responsibility in an enterprise AI rollout? | Map the customer's data/identity/acceptance responsibilities, the provider's service commitments and the FDE's implementation and verification; validate assumptions and name risk and operational owners. |

## Certification and attribution

Microsoft also links the [Microsoft Learn security, compliance and identity fundamentals learning path](https://learn.microsoft.com/training/paths/describe-concepts-of-security-compliance-identity/) and [SC-900 certification page](https://learn.microsoft.com/credentials/certifications/security-compliance-and-identity-fundamentals/). Consider these only if foundational Microsoft cloud/identity knowledge fits your target role. They are optional; use the provider's current official exam requirements, and do not confuse completing the free open course with earning certification. See the separate [certification roadmap](certification-roadmap.md).

Attribution: Microsoft and Security-101 contributors, [microsoft/Security-101](https://github.com/microsoft/Security-101), [CC0-1.0 repository license](https://github.com/microsoft/Security-101/blob/main/LICENSE). External linked material may have separate terms. Reviewed upstream English README, study guide, changelog, selected AI/agent lessons, sample README and Git tree paths on December 20, 2026. Upstream quiz totals and reading time are reported by the author. No upstream source code, question bank, graphics or prose reproduced; external code and sample not executed or independently security-audited. No affiliation or endorsement is implied.
