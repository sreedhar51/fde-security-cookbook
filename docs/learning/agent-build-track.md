---
title: Applied secure agent engineering build track
description: Seven learning assignments for secure agent engineering, RAG, MCP, evaluations and delivery.
---
# Applied secure agent engineering: seven build modules

This companion extends [M10](materials.md#m10-permission-aware-rag)–[M18](materials.md#m18-operations-and-incidents) in the [learning materials](materials.md) and the [capstone](capstone.md). It addresses both building AI systems securely and applying AI to defensive security work. These are **proposed learner assignments**, not additional runnable labs shipped by this repository. The existing offline labs and their limitations remain unchanged.

## Prerequisites and boundaries

Complete the [diagnostic](assessment.md), basic Python, HTTP, testing, identity and authorization, and LLM/retrieval fundamentals. Use fictional findings and synthetic documents, local services or mock model responses, and an isolated development environment. No credentials, customer data, external targets, unrestricted shell or network tools, or autonomous consequential actions. Obtain permission for any real deployment. Review the licenses and dependencies of external libraries before use.

Start with a simple deterministic workflow; add model-selected actions only when the use case requires them. The model proposes; independently enforced policy decides. Agent instructions, retrieved text and tool results are untrusted inputs, not authority. A model, prompt, skill or tool description cannot grant itself permissions.

## Progressive build sequence

Use the same fictional knowledge assistant across modules and extend it incrementally. Each module is roughly 4–6 focused build hours for a learner with prerequisites; extend or repeat as needed. The estimates exclude completing long courses in full.

| Module | Learning + suggested resource | Assignment | Acceptance evidence |
|---|---|---|---|
| <a id="a1" name="a1"></a>A1 — Agent from scratch | [Claude API course](https://academy.claude.com/courses/building-with-the-claude-api), [Python tutorial](https://docs.python.org/3/tutorial/) | Implement a bounded loop against a mock model, with typed read-only tool requests over fictional records. | Tests cover valid requests, malformed arguments, unknown tools, error handling and termination. Report task limits. |
| <a id="a2" name="a2"></a>A2 — Stateful agent | [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) | Model session state, checkpoints, cancellation and a simulated human approval for a fictional workflow. | Resume/cancel and duplicate-request tests; isolate synthetic tenant state; compare approval-bound and denied cases. |
| <a id="a3" name="a3"></a>A3 — Agentic RAG | [LangGraph RAG example](https://docs.langchain.com/oss/python/langgraph/agentic-rag), [Hugging Face LLM course](https://huggingface.co/learn/llm-course/) | Compare baseline retrieval with bounded adaptive retrieval against a small labeled synthetic corpus. Apply access filters before retrieval/context assembly. | Precision@k, citation correctness and denied-document checks; explicitly abstain when evidence is insufficient. |
| <a id="a4" name="a4"></a>A4 — MCP integration | [MCP specification](https://modelcontextprotocol.io/), [Claude Academy](https://academy.claude.com/courses) | Connect a local mock read-only tool service; specify schema, caller identity, scopes, service-side authorization and audit fields. | Allowed and denied calls behave as expected; malformed arguments rejected; no external side effects; traceable policy decisions. |
| <a id="a5" name="a5"></a>A5 — Multi-agent coordination | [CrewAI crews](https://docs.crewai.com/en/concepts/crews), [Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Compare a two-role synthetic workflow with the single-agent baseline. Specify delegation rules, minimum permissions and bounded budgets. | No role obtains authority from another role's output; budget exhaustion stops execution; explain when multi-agent complexity is unjustified. |
| <a id="a6" name="a6"></a>A6 — Evaluation and assurance | [Agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), [pytest](https://docs.pytest.org/) | Create versioned fixtures for quality, authorization, privacy, reliability and failure handling. | Reproducible results; report test counts, task success, citation accuracy, false positives and p50/p95 latency where measured. Keep policy tests independent of the model grader. |
| <a id="a7" name="a7"></a>A7 — Production-style deployment simulation | [FastAPI](https://fastapi.tiangolo.com/), [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html), [Docker Compose](https://docs.docker.com/compose/gettingstarted/) | Design and optionally build a local service with state storage and isolated containers. Prepare a simulated cloud rollout, monitoring, cost and recovery plan. | Health checks, least-privilege configuration, repeatable local start/stop, bounded resources, persistence tests, documented rollback and known gaps. Do not claim production readiness. |

Choose one primary orchestration framework. Use CrewAI only as a comparative study, and retain provider portability through a mockable model interface.

## Secure agent harness reference design

```mermaid
flowchart TD
    U[Authenticated caller] --> G[Request and data policy]
    G --> H[Bounded workflow and session state]
    H --> C[Authorized context retrieval]
    H --> M[Mock or approved model adapter]
    M --> P[Proposed structured action]
    P --> A[Trusted policy decision and required approval]
    A -->|Allow| T[Scoped mock tool service]
    A -->|Deny| D[Safe denial]
    T --> H
    H --> E[Audit evidence and evaluation]
    A --> E
```

This is a conceptual design, not the architecture of the current offline lab. Authenticate callers at trusted service boundaries; do not trust tenant IDs or authority supplied by generated text. Bind approvals to the exact caller, scope and operation, with expiration. Define budgets for steps, time and resources. Fail closed for missing or ambiguous permission evidence. Minimize content in logs; retain only what the business and security policy requires. Model output is always validated before use.

### Evidence packet for each module

- One architecture diagram or ADR explaining the design, alternatives and control ownership.
- A test matrix (fixture, expected behavior, actual behavior, evidence and limitations).
- Reproducible commands and dependency/version notes for implemented work; clearly label design-only work.
- A short demo, a failure/recovery explanation, and next steps.

Map A1/A3 to a defensive evidence assistant; A2/A4/A5 to a reusable agent control plane; A6 to continuous assurance; A7 to an enterprise deployment kit. Reuse the same repo and evidence rather than building seven unrelated apps. A passing synthetic test suite establishes only the tested properties in that environment; it is not a security guarantee.


Use the [AI Security Fundamentals companion](ai-security-fundamentals.md) to trace threats to controls. The [RAG](../labs/secure-rag.md) and [mock broker](../labs/tool-broker.md) are runnable foundations; the seven advanced assignments remain learner work, not completed production systems.

Supplement A1–A7 with the [h4cker technical resource map](h4cker-resource-map.md#resource-to-competency-map), especially the [harness engineering](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/harness-engineering), [MCP security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/MCP-Security), [RAG](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/RAG) and [AI security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security) readings. Treat them as references only; the required assignments remain scoped and synthetic.

Read [Microsoft Security-101 module 9](microsoft-security-101-resource-map.md#agent-security-and-runtime-governance-deep-dive) before A2/A4/A5/A6 to clarify user/workload identity, delegated access, policy evaluation, enforcement, intervention points and approvals. The Agent Hooks, ACS and Microsoft Agent Governance Toolkit references are optional design research only; no integration is shipped.

The optional [verified identity/control-plane lab](../labs/identity-control-plane.md) is an implemented bridge for A1–A4 and A6; [Lab 07](../labs/local-mcp-harness.md) implements actual local stdio MCP and bounded fixture workflow; real model and remote integration are still planned. Use the [15 security project specifications](security-project-portfolio.md) to select follow-on work and distinguish current fixture controls from planned deployments.
