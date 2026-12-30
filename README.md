# FDE Security Cookbook — AI Security Engineering & Forward-Deployed Engineering

[![Validate offline labs](https://github.com/sreedhar51/fde-security-cookbook/actions/workflows/validate.yml/badge.svg)](https://github.com/sreedhar51/fde-security-cookbook/actions/workflows/validate.yml)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue)](LICENSE)
[![Documentation: CC BY 4.0](https://img.shields.io/badge/Docs-CC%20BY%204.0-blue)](LICENSE-DOCS.md)

A free, vendor-neutral learning pathway for **AI Security Engineers, AI Security Architects, and Security Forward-Deployed Engineers (FDEs)**. Learn secure LLM applications, retrieval-augmented generation (RAG), agent and Model Context Protocol (MCP) security, AI-native software development lifecycle (SDLC), threat modeling, governance, private AI and enterprise delivery.

**Start here:** [24-week entry-level pathway](docs/learning/entry-level.md) · [12-week experienced cybersecurity pathway](docs/learning/experienced-security.md) · [Interview preparation](docs/learning/interviews.md) · [Hands-on labs](docs/labs/index.md).

**v0.3.1 learning preview — proposed for review; formal release pending. Educational prototypes, not production software.** Seven runnable local exercises (five dependency-free plus optional verified-identity and actual MCP stdio labs), 71 unit/integration-test methods across three suites and 70 curriculum roadmap entries. Explore [15 AI security portfolio projects](docs/learning/security-project-portfolio.md), with implemented, partial and planned states. New: [secure local MCP service and bounded harness](docs/labs/local-mcp-harness.md).

## What is FDE — and why Security FDE?

A **Forward-Deployed Engineer (FDE)** combines hands-on engineering with customer discovery, integration, deployment and operational handoff. The role translates real customer needs into working solutions.

An **AI Security FDE** adds specialized security engineering and architecture throughout that lifecycle: threat modeling, identity and authorization, data protection, agent governance, defensive evaluations, release assurance and incident readiness.

| General FDE | Security FDE |
|---|---|
| Discover business needs | Also discover security requirements and risk |
| Build and integrate AI systems | Also implement independently enforced controls |
| Validate quality and reliability | Also verify security and audit evidence |
| Deploy and support customers | Also establish security acceptance and operational assurance |

Both roles require software engineering, AI fundamentals, systems design, communication and customer ownership. Security FDE additionally requires deep security architecture and assurance skills.

**[Read the complete FDE and Security FDE role guide](docs/fde-role.md)** — responsibilities, skills, adjacent roles, learning milestones and a fictional customer example.

Security FDE is an emerging specialization; titles and responsibilities vary by employer. This cookbook is an independent learning resource, not a certification.

## Quick start
Python 3.11+; no dependencies or API keys required for the original five offline labs.

```sh
python -m platform_lab
python -m unittest discover -s tests -v
```

For the optional sixth lab, use a disposable virtual environment and install its pinned dependency:

```sh
python -m pip install -r requirements-identity-lab.txt
python -m unittest discover -s tests_identity -v
python -m platform_lab.control_plane_demo
```

See the [verified identity lab](docs/labs/identity-control-plane.md) for isolation, installation and cleanup.

For optional Lab 07 (Python 3.12, disposable virtual environment):

```sh
python -m pip install -r requirements-mcp-lab.txt
python -m unittest discover -s tests_mcp -v
python -m platform_lab.mcp_demo
```

See the [MCP lab](docs/labs/local-mcp-harness.md) for its trust boundaries and evidence.

## Start here
- [Architecture and limitations](docs/architecture.md)
- [AI security curriculum (70 roadmap topics)](docs/curriculum.md)
- [Career pathways](docs/pathways.md)
- [FDE field manual](docs/field-manual.md)
- [Resource registry](docs/references.md)
- [Roadmap and next priority: secure coding-agent adoption kit](ROADMAP.md)
- [15 AI security engineering projects](docs/learning/security-project-portfolio.md)
- [Local AI simulation](recipes/01-local-ai/README.md)
- [Threat modeling](recipes/02-threat-model/README.md)
- [Policy gateway](recipes/03-gateway/README.md)
- [Permission-aware RAG and tenant isolation](recipes/04-permission-aware-rag/README.md)
- [Agent tool broker: scoped permissions, approvals and budgets](recipes/05-agent-tool-broker/README.md)
- [Verified identity and auditable policy control plane](recipes/06-verified-identity-control-plane/README.md)
- [Secure local MCP service and bounded harness](recipes/07-secure-local-mcp-harness/README.md)
- [Changelog](CHANGELOG.md) and [validation report](VALIDATION.md)

The gateway, retrieval, tool broker and verified-identity control plane are offline educational simulations, not authenticated network services. Lab 06 validates ephemeral fixture signatures and permissions only; Lab 07 uses an actual local stdio MCP transport with synthetic, read-only tools, a bounded deterministic harness and checkpointed audit exercise. Neither implements remote authorization, a production proxy or persistent audit. Local AI is a deterministic mock, not actual inference. No customer data, external requests or autonomous tool execution are used. Read the [architecture and limitations](docs/architecture.md) before adapting any example.

Code: [Apache-2.0](LICENSE). Original documentation: [CC BY 4.0](LICENSE-DOCS.md). Third-party resources remain subject to their own terms.

## Structured learning and interview preparation

[Start the Security FDE learning journey](docs/learning/index.md) — entry-level and experienced pathways, weekly assignments, diagnostic, interview practice and capstone.

For experienced practitioners: [seven progressive agent engineering assignments](docs/learning/agent-build-track.md), [certification planning](docs/learning/certification-roadmap.md), and [advanced engineer, architect and FDE interview practice](docs/learning/advanced-interviews.md). These are learning guides, not new runnable labs or accredited credentials.

For structured fundamentals, certification practice, OWASP and MITRE ATLAS, governance and risk exercises: [AI Security Fundamentals companion](docs/learning/ai-security-fundamentals.md), a curated guide to Darryl MacLeod’s independent study resource with original FDE assignments.

Complementary technical reading: [h4cker cybersecurity and AI security reference map](docs/learning/h4cker-resource-map.md), based on Omar Santos’s resource collection, with selected AI security, RAG, MCP, harness engineering, DevSecOps and defensive operations references.

New to cybersecurity? Start with the [Microsoft Security-101 foundations map](docs/learning/microsoft-security-101-resource-map.md), covering all nine upstream modules and their quizzes, with special emphasis on AI security, agent identity, MCP and runtime governance.

## Learn, contribute and follow releases

Use the [role guide](docs/fde-role.md) to understand responsibilities and competencies, then choose a learning pathway. Submit original defensive recipe proposals or corrections through [issues](https://github.com/sreedhar51/fde-security-cookbook/issues); see [contribution guidelines](CONTRIBUTING.md) and [security reporting](SECURITY.md). This independent project is not an official ISC2, Anthropic, OpenAI, NIST or OWASP resource.
