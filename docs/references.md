---
title: "AI security learning resources and standards"
description: "Curated primary references, frameworks, FDE learning materials, Anthropic SDLC, ISC2 and agent security resources."
---
# Resource registry

Links carried forward from planning; availability, versions and licenses not reverified for this release. No source text or code imported.

| Source | URL | Mapping |
|---|---|---|
| FDE Cookbook | https://github.com/priyankavergadia/fde-cookbook | FDE |
| The Art of Hacking — h4cker (Omar Santos) | https://github.com/The-Art-of-Hacking/h4cker | Cybersecurity fundamentals, AI security, RAG, MCP, harness, DevSecOps, incident response; [curated map](learning/h4cker-resource-map.md) |
| Microsoft Security-101 (Cybersecurity for Beginners) | https://github.com/microsoft/Security-101 | Recommended beginner foundation; [nine-module learning map](learning/microsoft-security-101-resource-map.md) |
| Dark-Moon | https://github.com/ASCIT31/Dark-Moon | Defensive assurance concepts |
| Unofficial ISC2 guide | https://github.com/port502/isc2-AI-Cert-Book | Curriculum comparison |
| ISC2 | https://www.isc2.org/new-ai-certification | Certification |
| O'Reilly FDE book | https://learning.oreilly.com/library/view/-/0642572416485/ | FDE |
| Anthropic SDLC | https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction | SDLC |
| Anthropic secure SDLC | https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle | SDLC |
| Anthropic agent delivery | https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents | FDE |
| NIST AI RMF | https://www.nist.gov/itl/ai-risk-management-framework | Governance |
| OWASP GenAI | https://genai.owasp.org/ | Application security |
| MCP | https://modelcontextprotocol.io/ | Tool governance |
| SLSA | https://slsa.dev/ | Supply chain |
| OpenAI Cookbook | https://github.com/openai/openai-cookbook | AI engineering |

## Companion learning resources

The [applied agent track](learning/agent-build-track.md), [certification roadmap](learning/certification-roadmap.md) and [advanced interview guide](learning/advanced-interviews.md) contain direct learning links and suggested exercises. Review provider terms, access and current versions before using external materials.

| Resource | URL | Mapping |
|---|---|---|
| Claude Academy | https://academy.claude.com/courses | Claude API, Code, MCP, skills, evals |
| Claude Cookbooks | https://github.com/anthropics/claude-cookbooks | Applied engineering |
| LangGraph | https://docs.langchain.com/oss/python/langgraph/overview | State, workflow, harness |
| CrewAI | https://docs.crewai.com/en/concepts/crews | Multi-agent comparison |
| PostgreSQL | https://www.postgresql.org/docs/current/tutorial.html | Persistence |
| Docker Compose | https://docs.docker.com/compose/gettingstarted/ | Local deployment |
| AWS AIP-C01 guide | https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01.html | Certification |
| GIAC GAIPS | https://www.giac.org/certifications/ai-security-platform-security-gaips | Certification |
| Claude certification | https://www.pearsonvue.com/us/en/anthropic.html | Certification and eligibility |
| OpenAI interview guidance | https://openai.com/interview-guide/ | Role preparation |
| Anthropic candidate AI guidance | https://www.anthropic.com/candidate-ai-guidance | Role preparation |


## AI Security Fundamentals companion

- [Darryl MacLeod — AI Security Fundamentals](https://github.com/darrylmacleod/ai-security-fundamentals): reviewed upstream README December 20, 2026; independent study tool. See the [detailed mapping, official framework/credential sources and original exercises](learning/ai-security-fundamentals.md). The app was not executed or security-audited; no upstream content or code imported.
- [NIST adversarial ML taxonomy](https://doi.org/10.6028/NIST.AI.100-2e2025), [MITRE ATLAS](https://atlas.mitre.org/) and [OWASP Agentic Top 10](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/): primary references for defensive threat-to-control mapping.

## h4cker technical references

See the [curated h4cker resource map](learning/h4cker-resource-map.md) for selected upstream directory links across ten competency areas and defensive exercises. Reviewed selected directory listings and README content December 20, 2026; external tools and linked resources were not executed or audited. No upstream content imported. Use primary standards and official certification guides for authoritative requirements.

## Microsoft Security-101 and runtime governance

- [Microsoft Security-101](https://github.com/microsoft/Security-101), [study guide](https://github.com/microsoft/Security-101/blob/main/study_guide.md) and [course changelog](https://github.com/microsoft/Security-101/blob/main/changelog.md): [curriculum mapping, quizzes, original FDE exercises and readiness guidance](learning/microsoft-security-101-resource-map.md). Reviewed current English course entry points on December 20, 2026.
- [Agent Hooks](https://github.com/responsibleai/agent-hooks), [Agent Control Specification](https://github.com/responsibleai/agent-control-spec) and [Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit): optional references identified by the upstream Module 9. Landing repositories verified; implementation and conformance not tested here.

## v0.3.0 engineering references

- [PyJWT release notes](https://github.com/jpadilla/pyjwt/releases) and [advisories](https://github.com/jpadilla/pyjwt/security/advisories) — pinned opt-in fixture verification dependency; re-review before updates.
- [OWASP ASI03](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/) and [ASI02](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/) — defensive risk mapping.
- [MCP specification](https://modelcontextprotocol.io/) and [official Python SDK](https://github.com/modelcontextprotocol/python-sdk) — Lab 07 local stdio protocol; remote authorization remains planned. [SDK advisories](https://github.com/modelcontextprotocol/python-sdk/security/advisories) for dependency review.
- [15 engineering project resource and implementation map](learning/security-project-portfolio.md) — user-suggested project topics, original scope and acceptance designs. No third-party question banks, tools, source code or labs copied.
