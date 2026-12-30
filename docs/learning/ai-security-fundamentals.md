---
title: AI Security Fundamentals — companion learning and certification practice
description: Map Darryl MacLeod's AI Security Fundamentals study tool to AI security, certification, threat modeling, governance and Security FDE practical evidence.
---
# AI Security Fundamentals: companion study track

[Darryl MacLeod's AI Security Fundamentals](https://github.com/darrylmacleod/ai-security-fundamentals) is a community-maintained, standalone study companion spanning technical AI security, risk, governance and audit. Use it for terminology, structured review, independent practice and discussion; use **this cookbook** for engineering implementation, control tests and customer delivery evidence. It is not official exam training or an accreditation.

## What the upstream project offers

Snapshot of the upstream README reviewed December 20, 2026; quantities, coverage and versions are **author-reported**, not independently validated. Open the source repository for current details. Its content and totals are not part of this cookbook's implemented labs or question bank.

| Upstream component | How to use it here |
|---|---|
| Six credential dashboards, exam details and domain weights | Compare against current official exam blueprints; prioritize the credential matching your role. |
| 16 learning modules | Read alongside [M04](materials.md#m04-ml-fundamentals)–[M08](materials.md#m08-data-and-model-security) and [M14](materials.md#m14-ai-native-sdlc)–[M18](materials.md#m18-operations-and-incidents); explain concepts in your own words. |
| 133 glossary flashcards and spaced repetition | Recall definitions before practice; upstream describes 1, 3, 7, 14 and 30-day reviews. |
| 254 original scenario-based questions, practice mode and timed domain-weighted mocks | Diagnose weak areas and log errors by concept; simulated mock length and scoring are not equivalent to the real exam. Never use recalled confidential questions. |
| Six-week study plans and cheat sheets | Adapt to your weekly time budget and current official outline. |
| OWASP LLM and Agentic Applications Top 10 coverage, MITRE ATLAS exploration | Create threat-to-control-to-test mapping. The upstream describes an ATLAS 2026.11 snapshot (16 tactics, 137 techniques, 98 subtechniques, 44 mitigations, 85 cases); check the live primary source. |
| 28 framework reference pages and 10 case studies described by the author | Compare framework purpose, applicability and evidence; verify case details with original reporting. |
| RAG/tool and multi-agent architecture diagrams | Redraw the boundaries, identities, data flows and policy enforcement for your fictional customer. |
| AI governance data-flow builder | Construct a synthetic flow, examine trust zones and risk annotations, and review the author's export options (risk register CSV, governance report SVG/PNG/JSON). Validate artifacts independently. |
| EU AI Act classification and regulatory references | Learn how to ask scoping questions and document uncertainty. This is educational, not legal advice or a compliance determination. |

### Use the standalone study tool cautiously

1. Review the upstream [README](https://github.com/darrylmacleod/ai-security-fundamentals) and [standalone HTML](https://github.com/darrylmacleod/ai-security-fundamentals/blob/main/ai-security-fundamentals.html). Check its license, revision and code before use.
2. If approved on your device, download the HTML from GitHub, inspect it, and open it locally in an isolated browser profile with networking disabled. The author describes browser-local progress and export/import/reset. We have **not** executed, audited or verified its offline/privacy claims.
3. Only use fictional data. Do not upload customer architecture, employee details, internal risks, exam questions or secrets. Review exports before publishing; do not commit the upstream question bank or content.
4. Track progress in your own study journal: date, topic, source version, score, misconception, remediation, next review, and evidence link.

## Certification mapping

Use official sites for exam scope, eligibility, fees, timing and credential terms. The upstream app is useful for comparison; its estimates and practice weights must not override a provider's current information.

| Credential | Official source | Recommended use in this pathway |
|---|---|---|
| ISC2 AI Security | [ISC2 AI certification](https://www.isc2.org/new-ai-certification) | Broad AI security foundation. As of the review, ISC2 described an exam pilot for selected volunteers; the final operational exam details may change. Follow the current official outline rather than memorizing unofficial pilot assumptions. |
| ISACA AAISM | [Advanced in AI Security Management](https://www.isaca.org/credentialing/aaism) | Experienced security management/architecture: governance, risk, controls and assurance. Requires a qualifying active CISM or CISSP; check the provider's rules and exam-outline transition effective May 18, 2027. |
| ISACA AAIR | [Advanced in AI Risk outline](https://www.isaca.org/credentialing/aair/aair-exam-content-outline) | Risk identification, analysis, treatment and monitoring; published domains currently weighted 37%, 21%, 42%. Verify requirements before registering. |
| ISACA AAIA | [Advanced in AI Audit](https://www.isaca.org/credentialing/aaia), [exam outline](https://www.isaca.org/credentialing/aaia/aaia-exam-content-outline) | AI assurance evidence, audit planning and reporting; published domains currently 33%, 46%, 21%. Check CISA or accepted alternative credential prerequisites. |
| ISACA AAIG | [Advanced in AI Governance](https://www.isaca.org/credentialing/aaig) | Governance specialization; announced registration/learning availability Feb 2, 2027, active CGEIT requirement and recommended AI governance experience. Do not treat provisional domain weights, exam timing or mock results as official; finalized blueprint was not confirmed. |
| IAPP AIGP | [AI Governance Professional](https://iapp.org/certify/aigp) | Privacy, responsible AI and lifecycle governance; derive your plan from the current official body of knowledge, not approximate third-party weights. |

Do not pursue all six indiscriminately. Entry level: consolidate foundations and practical evidence first. Experienced Security FDE: prioritize technical AI security, then select AAISM, AAIR, AAIA or AIGP only if relevant to the target job and eligible. For Principal Architect roles, show technical design, governance decisions and defensible delivery outcomes rather than badge accumulation. See the [certification roadmap](certification-roadmap.md) for provider-specific engineering options and readiness gates.

## Framework and regulatory reference map

The upstream covers or discusses the groups below. They serve different purposes; do not assume any single framework is comprehensive, mandatory or interchangeable. Follow official versions and authorized copies of standards.

| Focus area | Primary references to pair with the companion | Cookbook placement and evidence |
|---|---|---|
| Governance and lifecycle | [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework), [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), [OECD AI Principles](https://oecd.ai/en/ai-principles), [ISO standards catalogue](https://www.iso.org/standards.html) (42001, 22989, 23894, 42005, 42006, 27090) | [M06](materials.md#m06-ai-governance)/[M21](materials.md#m21-architecture-leadership): inventory, risk owner, control evidence, residual risk and ADR |
| Threats and application security | [NIST adversarial ML taxonomy](https://doi.org/10.6028/NIST.AI.100-2e2025), [MITRE ATLAS](https://atlas.mitre.org/), [OWASP GenAI](https://genai.owasp.org/), [OWASP Agentic Top 10 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | [M07](materials.md#m07-threat-modeling)/[M10](materials.md#m10-permission-aware-rag)–[M13](materials.md#m13-agent-harness): threats, authorization boundaries, test matrix, guardrails |
| Secure development and deployment | [NIST SP 800-218A](https://doi.org/10.6028/NIST.SP.800-218A), [NIST CSF](https://www.nist.gov/cyberframework), [NIST SP 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final), [CSA AI security](https://cloudsecurityalliance.org/research/working-groups/artificial-intelligence), [Google SAIF](https://saif.google/), [CISA AI](https://www.cisa.gov/ai), [NCSC secure AI development](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development) | [M08](materials.md#m08-data-and-model-security)/[M14](materials.md#m14-ai-native-sdlc)–[M18](materials.md#m18-operations-and-incidents): model/data lifecycle, supplier controls, test evidence, deployment and incident readiness |
| Audit and sector guidance | [IIA](https://www.theiia.org/), [OSFI](https://www.osfi-bsif.gc.ca/), [IMDA](https://www.imda.gov.sg/), [ETSI](https://www.etsi.org/) | [M06](materials.md#m06-ai-governance)/[M18](materials.md#m18-operations-and-incidents)/[M20](materials.md#m20-delivery-and-acceptance): audit scope, oversight, control owners and monitoring; do not infer legal applicability from a study tool |
| Regulation and privacy | [EU AI Act official text](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), [GDPR official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj), [Council of Europe AI convention](https://www.coe.int/en/web/artificial-intelligence/the-framework-convention-on-artificial-intelligence), national and regional government sources | [M06](materials.md#m06-ai-governance)/[M19](materials.md#m19-customer-discovery)–[M21](materials.md#m21-architecture-leadership): applicability questions, data handling, governance and escalation. Upstream also discusses EU product liability, Canadian/Quebec, US federal/state (including Colorado), and Korean, Chinese and Japanese developments. Dates, scope and status are not independently verified here. Consult qualified counsel. |

For the current OWASP LLM list and agentic risks ASI01–ASI10, use the official pages rather than assuming the companion's edition comparisons apply. Compare the specific framework/version, not just the number of risks. Risk taxonomies guide threat coverage; they are not control certifications.

## Six-week integrated study plan

Use 2–3 hours/week from (not in addition to) your existing [entry pathway](entry-level.md) or [experienced pathway](experienced-security.md) study budget. Beginners should complete engineering and ML basics before the advanced exercises.

| Week | Companion study | Original cookbook assignment and completion evidence |
|---|---|---|
| 1 | Foundation modules, glossary, baseline questions | [M04](materials.md#m04-ml-fundamentals)–[M05](materials.md#m05-llms-and-inference): synthetic train/test split; run local AI mock; explain limits. |
| 2 | Risk, governance, framework comparison and data-flow builder | [M06](materials.md#m06-ai-governance)–[M07](materials.md#m07-threat-modeling): fictional SMB knowledge assistant inventory, diagram with identities and trust zones, risk register with owner/action/evidence. |
| 3 | LLM and agentic risks; threat/control references | [M08](materials.md#m08-data-and-model-security)–[M12](materials.md#m12-mcp-and-tool-governance): run [permission-aware RAG](../labs/secure-rag.md) and [agent broker](../labs/tool-broker.md); document negative cases and expected versus observed outcome. |
| 4 | Security-by-design, supply chain and model lifecycle | [M13](materials.md#m13-agent-harness)–[M17](materials.md#m17-evaluations-and-assurance): write security intent, scope/budget/approval policy and release test plan with traceability. |
| 5 | Governance, audit and scenario review | [M18](materials.md#m18-operations-and-incidents)–[M21](materials.md#m21-architecture-leadership): write incident tabletop, evidence request list, ADR and customer acceptance checklist; record risks requiring specialist/legal review. |
| 6 | Fresh mock, glossary revisit and weak-domain remediation | [M22](materials.md#m22-portfolio-and-interview): deliver a five-minute fictional customer presentation; show runnable controls, not merely diagrams. Document uncertainty, residual risk and next steps. |

### Independent portfolio exercises

- **Control traceability:** map three risks (unauthorized retrieval, overprivileged tool requests, unsafe data retention) to control, owner, test, expected/observed outcome and residual risk. Distinguish tested simulations from proposed production controls.
- **Architecture review:** for a fictional multi-tenant RAG assistant, diagram identity, ingestion, retrieval, model and tool boundaries. Assign trust to authenticated services, not generated text. Provide rollback and deletion criteria.
- **Governance assurance:** produce a one-page inventory, risk register and evidence request. Explain why a framework mapping alone is not a compliance determination. Record who is authorized to approve risk.
- **FDE delivery:** write a 30-day fictional pilot plan with stakeholder discovery, security acceptance, limited rollout, training, support and handover; define business outcome and no-go conditions.

### Original interview prompts

| Prompt | Strong answer outline |
|---|---|
| How would you map NIST AI RMF and OWASP into an enterprise RAG rollout? | Govern/Map/Measure/Manage risk; use OWASP for threat coverage, design pre-retrieval authorization, verify negative cases, track ownership and residual risk. |
| What is the difference between LLM application risks and agentic risks? | The latter add delegated authority, tool actions, state and coordination; enforce identity, least privilege, approvals, budgets and termination outside the model. |
| How would you verify a governance data-flow diagram? | Reconcile with actual identity, data classification, interfaces, retention, telemetry and service ownership; sample evidence and test controls; document gaps. |
| Your customer requests immediate rollout after a successful demo. What do you do? | Agree acceptance criteria, test denied operations, limit pilot scope, verify operational readiness and escalation, obtain explicit risk acceptance or delay release. |
| How do you choose among AI security certifications? | Start with role requirements, official outline and eligibility; prioritize practical delivery evidence, evaluate overlap and cost, and choose a relevant specialization. |

## Attribution and review

Upstream: Darryl MacLeod, [AI Security Fundamentals](https://github.com/darrylmacleod/ai-security-fundamentals), README reviewed December 20, 2026. Consult the upstream [LICENSE](https://github.com/darrylmacleod/ai-security-fundamentals/blob/main/LICENSE) and [NOTICE](https://github.com/darrylmacleod/ai-security-fundamentals/blob/main/NOTICE) (Apache-2.0 project with separate notices for incorporated sources). This page is original commentary and learning guidance; no upstream code, question bank, diagrams, framework text or third-party datasets are reproduced. Primary sources should be rechecked before study or professional use. No claim of affiliation or endorsement.

For hands-on engineering and broader security fundamentals, pair this structured study guide with the [h4cker technical resource map](h4cker-resource-map.md).

For structured general cybersecurity foundations and introductory AI/agent security, pair this governance/exam companion with [Microsoft Security-101](microsoft-security-101-resource-map.md).
