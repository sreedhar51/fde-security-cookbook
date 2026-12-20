---
title: h4cker cybersecurity and AI security learning reference
description: Curated learning map from Omar Santos's h4cker repository to Security FDE foundations, secure RAG, agent and MCP controls, assurance and incident response.
---
# h4cker: cybersecurity and AI security reference map

[The Art of Hacking — h4cker](https://github.com/The-Art-of-Hacking/h4cker), maintained by Omar Santos, is a broad collection of cybersecurity and AI engineering references, training supplements and labs. It complements the [FDE Security Cookbook](../index.md) especially well when a learner needs traditional security fundamentals, hands-on AI engineering context or deeper defensive assurance.

Use h4cker for **supplementary reading and independently scoped practice**. Use this cookbook for original, reproducible exercises, secure architecture decisions and customer-delivery evidence. The collection contains both offensive and defensive content; inclusion as a reference is not endorsement of every tool, dependency, exercise or claim. Do not run downloaded tools or third-party scripts automatically. Review licenses, provenance, dependencies, privileges and network behavior before use. Practice only in isolated, authorized environments with synthetic data; do not connect agent tools to real targets, credentials, customer data or unrestricted execution.

## Resource-to-competency map

The links below are selected upstream sections reviewed or located in the upstream repository on December 20, 2026. They are not an exhaustive inventory. Module IDs refer to our [22 learning modules](materials.md) and build IDs to the [seven secure agent engineering assignments](agent-build-track.md).

| Competency | Selected upstream resources | Cookbook learning and evidence |
|---|---|---|
| Systems, APIs and security foundations | [Fundamentals](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/fundamentals), [network security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/infrastructure-network-security), [cryptography and PKI](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/cryptography-pki) | M01–M03: classify fictional assets, distinguish authentication from authorization, draw trust boundaries and explain transport security. |
| Python and secure application development | [Application security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/application-security), [DevSecOps](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/application-security/devsecops) | M01, M02, M14–M15: review a synthetic change, dependency inventory, release acceptance criteria and negative tests. |
| LLM and local AI engineering | [LLM engineering](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering), [ML fundamentals](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/ML-Fundamentals), [local Ollama resources](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/ollama-labs) | M04–M05, M16, A1/A7: compare deterministic mock and actual inference, document local deployment constraints and data-handling policy. |
| AI threat modeling, evaluation and risk | [AI security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security), [model and GenAI application security testing](https://github.com/The-Art-of-Hacking/h4cker/blob/master/ai/ai-security/model_and_genai_application_security_testing.md), [AI risk management](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/ai-risk-management) | M06–M09, M17, A6: map threat categories to independently enforced controls and measure expected/observed behavior using harmless fixtures. Use official OWASP and NIST references for standards. |
| RAG and data authorization | [RAG](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/RAG), [vector databases](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/vector-databases), [LangChain resources](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/LangChain) | M08, M10, A3: review ingestion, indexes, query and model-context boundaries; run the [permission-aware RAG lab](../labs/secure-rag.md). |
| Agents, MCP and harness engineering | [MCP Security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/MCP-Security), [Agent Skills](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/agent-skills), [Harness Engineering](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/harness-engineering) | M11–M13, A1/A2/A4/A5: specify identity, scope, context trust, typed requests, approvals, budgets, audit and termination outside model control; run the [agent tool broker](../labs/tool-broker.md). |
| Secure coding agents and supply chain | [AI incident response and automation](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/incident-response-and-automation), [AI coding tools](https://github.com/The-Art-of-Hacking/h4cker/blob/master/ai/incident-response-and-automation/ai_coding_tools.md), [defensive security/SBOM](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/defensive-security/sbom) | M14–M15: design an agent permissions policy and review gate for fictional code; track dependency provenance and reproducible checks. Keep autonomous changes off production. |
| Cloud, containers and private AI | [Cloud/container security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/cloud-container-security), [Docker/Kubernetes security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/cloud-container-security/docker-and-k8s-security), [build your lab](https://github.com/The-Art-of-Hacking/h4cker/tree/master/build-your-own-lab) | M16, A7: document isolated local/cloud topology, secrets boundaries, restricted service identities, resource limits and rollback. Start with our dependency-free offline labs. |
| AI-assisted defensive operations | [AI incident response and automation](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/incident-response-and-automation), [defensive security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/defensive-security), [DFIR](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/defensive-security/dfir), [training environment security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/incident-response-and-automation/training-environment-security) | M17–M18: classify fictional alert evidence, identify uncertainty, define redacted audit signals and require human review of consequential response. |
| Governance, privacy and professional learning | [AI ethics/privacy/governance](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ethics-privacy-governance), [governance/risk/compliance](https://github.com/The-Art-of-Hacking/h4cker/tree/master/cybersecurity-domains/governance-risk-compliance), [certifications](https://github.com/The-Art-of-Hacking/h4cker/tree/master/certifications), [Cisco AITECH study supplements](https://github.com/The-Art-of-Hacking/h4cker/tree/master/certifications/cisco/AITECH) | M06, M19–M22: inventory, risk owner, acceptance criteria, audit evidence, handoff and career-gap plan. Check original credential sources for scope and eligibility. |

## Recommended study sequence

- **Entry pathway (24 weeks):** weeks 1–6, bridge systems/coding/security gaps; weeks 7–14, study AI security and RAG/MCP resources alongside the offline labs; weeks 15–20, compare harness, secure SDLC and incident assurance; weeks 21–24, turn findings into a fictional customer case.
- **Experienced-security pathway (12 weeks):** weeks 1–3, AI fundamentals and threat/control mapping; weeks 4–6, emphasize RAG, agent identity and harness design; weeks 7–9, secure AI coding, deployment and evaluations; weeks 10–12, assemble customer-facing assurance evidence.
- **Principal/architect track:** review the harness architecture and operational references against the seven build modules, comparing least privilege, tenant isolation, governance, observability, cost and failure recovery. Write decision records and define no-go criteria rather than collecting tools.

Reuse the study hours already allocated in the [entry-level](entry-level.md), [experienced](experienced-security.md) and [certification](certification-roadmap.md) plans. Follow the [AI Security Fundamentals companion](ai-security-fundamentals.md) for structured certification and framework revision; h4cker is a complementary implementation-oriented library, not a replacement.

## Original defensive evidence exercises

| Exercise | Output and exit criteria |
|---|---|
| FDE architecture review | Diagram one fictional assistant with a user, model, retrieval service and mock tool server. Name trust boundaries, identity provenance, least-privilege scopes and control owners. |
| Harness and skill review | Specify an approved read-only skill and review its manifest, dependencies and proposed authority without executing external code. Validate that an untrusted skill or tool description cannot expand permissions. Explain budget, cancellation and approval design. |
| Secure RAG evaluation | Run the existing deterministic retrieval suite and record expected/observed tenant and restricted-document outcomes. Explain what real vector-store IAM, ingestion, deletion and audit controls are still missing. |
| Defensive incident tabletop | Produce a fictional alert timeline, separate source facts from model hypotheses, redact sensitive fields, and require an authorized reviewer for containment decisions. |
| Customer secure coding-agent rollout | Draft a pilot control matrix, dependency and code-review requirements, scoped tool policy, evidence collection, rollback criteria and handoff. |

These are suggested exercises, not additional shipped labs. Never report an unexecuted exercise or upstream lab as validated.

## Interview prompt extensions

- **What is a secure agent harness?** Explain the external runtime around the model, trusted identity, context selection, deterministic authorization, approval and stop conditions; distinguish model instructions from enforceable policy.
- **What changes when an agent uses skills or MCP?** Discuss supply-chain trust, service identity, scoped tools, least privilege, independent authorization and audit. Avoid treating a tool declaration or skill instructions as trusted authority.
- **How would you use AI in SOC incident response?** Separate supportive summarization from consequential decisions; verify evidence, minimize disclosure and have accountable people authorize actions.
- **How would you evaluate private AI for an SMB?** Compare local and approved cloud deployments based on data sensitivity, access controls, lifecycle management, recovery, reliability and total ownership cost.

## Attribution and limitations

Omar Santos, [The-Art-of-Hacking/h4cker](https://github.com/The-Art-of-Hacking/h4cker), upstream project licensed under [MIT](https://github.com/The-Art-of-Hacking/h4cker/blob/master/LICENSE); third-party resources and embedded materials may carry separate terms. Reviewed selected directory listings and README content, not every referenced file or tool. No upstream code, labs, scripts, images or source text imported or executed. This map is original commentary, with no claim of affiliation or endorsement.

New learners should first use the [Microsoft Security-101 foundations map](microsoft-security-101-resource-map.md), then use h4cker selectively for deeper hands-on technical reading.
