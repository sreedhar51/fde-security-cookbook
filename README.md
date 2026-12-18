# FDE Security Cookbook

An independent, vendor-neutral learning path for **AI security engineering**, **LLM security**, **AI-native DevSecOps**, and **Security Forward-Deployed Engineering (FDE)**.

**v0.1.0 review candidate — educational prototype, not production software.**

Explore practical security architecture and engineering for generative AI, retrieval-augmented generation (RAG), AI agents and MCP integrations, alongside threat modeling, governance, and enterprise delivery. The roadmap contains 70 learning topics; three offline simulation labs are currently runnable.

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
Python 3.11+; no dependencies or API keys required for the offline labs.

```sh
python -m platform_lab
python -m unittest discover -s tests -v
```

## Start here
- [Architecture and limitations](docs/architecture.md)
- [AI security curriculum (70 roadmap topics)](docs/curriculum.md)
- [Career pathways](docs/pathways.md)
- [FDE field manual](docs/field-manual.md)
- [Resource registry](docs/references.md)
- [Roadmap](ROADMAP.md)
- [Local AI simulation](recipes/01-local-ai/README.md)
- [Threat modeling](recipes/02-threat-model/README.md)
- [Policy gateway](recipes/03-gateway/README.md)

Topics include AI and LLM security, RAG and agent security, MCP security, threat modeling, AI governance, model and data protection, secure AI development, DevSecOps, and customer-facing security engineering. See the [curriculum](docs/curriculum.md) for what is planned versus implemented.

The gateway is a pure policy simulator, not an authenticated network service. Local AI is a deterministic mock, not actual inference. No customer data, external requests or autonomous tool execution are used.

Code: Apache-2.0. Documentation: proposed CC BY 4.0, subject to owner approval before publication. No third-party source code incorporated.

## Structured learning and interview preparation

[Start the Security FDE learning journey](docs/learning/index.md) — entry-level and experienced pathways, weekly assignments, diagnostic, interview practice and capstone.

For experienced practitioners: [seven progressive agent engineering assignments](docs/learning/agent-build-track.md), [certification planning](docs/learning/certification-roadmap.md), and [advanced engineer, architect and FDE interview practice](docs/learning/advanced-interviews.md). These are learning guides, not new runnable labs or accredited credentials.
