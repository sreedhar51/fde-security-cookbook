---
title: "What is a Security Forward-Deployed Engineer? Role and responsibilities"
description: "Understand FDE roles, skills, lifecycle responsibilities and how Security FDE differs from general AI engineering."
---
# What is Forward-Deployed Engineering (FDE)?

Forward-deployed engineering combines hands-on software engineering with customer-facing delivery. An FDE works close to users and customer engineering teams to translate ambiguous business needs into working systems, integrate them into existing environments, validate outcomes, and help establish operational ownership. Forward-deployed does not necessarily mean on-site.

Security FDE (also called Security Forward-Deployed Engineer or AI Security FDE in this guide) applies that delivery model to security-sensitive AI systems. It is an emerging specialization, not a standardized job title or credential. Actual responsibilities vary by employer, product, seniority and customer contract.

## Role comparison

| Dimension | General AI FDE | AI Security FDE |
|---|---|---|
| Primary objective | Deliver useful, reliable customer solutions | Deliver useful solutions with demonstrable security and acceptable residual risk |
| Discovery | Workflows, users, integrations, business outcomes | Also data sensitivity, threat exposure, identity, compliance and risk owners |
| Design | Application architecture, model selection, integrations | Also trust boundaries, least privilege, isolation, privacy and independent policy enforcement |
| Build | Prototypes, APIs, agents and integrations | Also implement and verify security controls |
| Validation | Quality, latency, cost and business acceptance | Also authorization, isolation, auditability and defensive regression tests |
| Deployment | Rollout, reliability and adoption | Also security acceptance, rollback and risk escalation |
| Operations | Monitoring, support and feedback | Also control monitoring, incident readiness and security change management |

Both roles share responsibility for security and reliability. Security FDE adds deeper security specialization; it does not replace the general FDE's engineering or customer responsibilities.

## Responsibilities across the customer lifecycle

| Phase | FDE responsibility | Security FDE additional responsibility | Evidence |
|---|---|---|---|
| Discover | Understand customer goals and constraints | Identify sensitive data, risk owners and security requirements | Discovery brief, data inventory |
| Scope | Define milestones and measurable outcomes | Agree security acceptance criteria and authorized testing boundaries | Scope, risk register |
| Design | Choose architecture and integration patterns | Threat-model trust boundaries and design enforceable controls | Diagram, threat model, ADRs |
| Build | Implement and integrate a working solution | Implement identity, authorization, data policies and safe defaults | Reviewed code, control mapping |
| Validate | Measure quality, reliability and performance | Verify defensive controls using synthetic fixtures and independent tests | Evaluation and test report |
| Deploy | Coordinate rollout and customer acceptance | Verify release gates, residual risk and rollback readiness | Go/no-go record |
| Operate | Monitor outcomes and transfer ownership | Establish incident response, audit evidence and ongoing assurance | Runbook, ownership matrix |

The FDE recommends and implements controls within agreed scope. Customer risk owners authorize residual risk and production use; the FDE does not unilaterally certify compliance or accept risk on their behalf.

## Skills to succeed

| Competency | Shared FDE skills | Security specialization |
|---|---|---|
| Software engineering | Python, APIs, Git, testing, debugging | Secure design, code review, dependency assurance |
| AI engineering | Models, RAG, agents, evaluation | Data boundaries, model integrity, defensive evaluation |
| Systems architecture | Integration, scalability, reliability | Threat modeling, identity, authorization, isolation |
| Cloud and operations | Containers, CI/CD, telemetry | Secrets management, release controls, incident readiness |
| Customer engineering | Discovery, scoping, demos, communication | Risk translation, control evidence, escalation |
| Technical leadership | Trade-offs, ownership, prioritization | Security architecture decisions and assurance strategy |

Successful FDEs also need curiosity, clear writing, adaptability, empathy for users, and the ability to explain trade-offs without overpromising. Security FDEs must distinguish model guidance from actual enforcement and communicate uncertainty and residual risk.

## How Security FDE relates to adjacent roles

| Role | Typical emphasis |
|---|---|
| AI security engineer | Builds and maintains security controls |
| AI security architect | Defines architecture, trust boundaries and design standards |
| Security FDE | Applies engineering and architecture in customer-specific delivery, from discovery to handoff |
| AI DevSecOps engineer | Secures development, build and release processes |
| Security consultant | Assesses risks and recommends improvements; implementation scope varies |
| AI solutions architect | Designs customer solutions; hands-on implementation scope varies |

These are overlapping role patterns, not rigid organizational boundaries.

## Learning pathway and portfolio evidence

Start with software and AI fundamentals, then develop secure application engineering, agent governance, infrastructure, evaluation and customer delivery skills. Use the [career pathways](pathways.md) and [curriculum](curriculum.md) to select lessons.

| Milestone | Demonstrable evidence | Cookbook connection |
|---|---|---|
| Foundations | Explain AI data flows and trust boundaries | Local AI simulation and threat-model lab |
| Security engineering | Demonstrate deterministic policy decisions | Policy gateway lab |
| Applied AI security | Demonstrate authenticated, permission-aware retrieval | Offline [secure RAG lab](labs/secure-rag.md); verified fixture identity is available; a real IdP remains planned |
| Agent security | Demonstrate scoped permissions and approval controls | Offline [tool broker lab](labs/tool-broker.md); local MCP is available in Lab 07; remote MCP remains planned |
| Delivery | Present a fictional customer engagement with acceptance evidence | Field manual and planned capstones |
| Architecture leadership | Defend trade-offs, limitations and operational ownership | Architecture and planned assurance track |

The v0.3.1 preview provides seven local educational exercises, including optional verified identity and actual local MCP stdio with synthetic tools. Advanced capabilities are planned, not completed. Completing the cookbook is not a professional certification or proof of production experience.

## Example engagement

A fictional organization needs an internal knowledge assistant. A general FDE discovers employee workflows, integrates document retrieval and measures answer quality. A Security FDE additionally defines document permissions, ensures authorization is enforced independently of the model, verifies denial cases with synthetic documents, establishes audit requirements, and prepares a security acceptance and handoff report. Both collaborate on the final delivery.

## Further reading

- [Original FDE Cookbook](https://github.com/priyankavergadia/fde-cookbook) — general FDE learning inspiration.
- [Anthropic: How engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents) — customer delivery methodology.
- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents) — agent engineering patterns.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) — risk management.
- [OWASP GenAI Security Project](https://genai.owasp.org/) — AI security guidance.
- [FDE field manual](field-manual.md) — cookbook delivery practices.

This guide is an original proposed competency framework, not an official employer job description. External references are suggested reading and were not freshly verified for this documentation update.
