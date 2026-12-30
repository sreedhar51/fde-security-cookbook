---
title: Lab 07 — Secure local MCP tool service and bounded agent harness
description: Run an actual local MCP stdio client/server with verified fixture identity, scoped read-only tools, deterministic budgets, structured result verification and checkpointed audit evidence.
---
# Lab 07 — Secure local MCP tool service and bounded harness

**Status:** v0.3.1 learning preview; actual local MCP message exchange, synthetic policy and data. No model, remote MCP endpoint, OAuth implementation, network proxy, destructive operation, production isolation or persistent audit.

## Learning objectives and prerequisites

Complete [Lab 06](identity-control-plane.md) first. Then explain how a trusted launcher, protocol service and independent authorization boundary differ from a tool description or system prompt. Demonstrate least privilege, bounded deterministic execution, typed response verification and a reproducible evidence chain. Estimated learner time: 3–5 hours including reflection.

Use Python 3.12, a disposable virtual environment and a trusted clone. Do not attach this exercise to real agents, install unknown servers, pass real credentials or expose it over HTTP. The optional pinned MCP SDK installation may require package-index access; runtime needs no external API keys.

```bash
python -m venv .venv-mcp
# POSIX: source .venv-mcp/bin/activate
# Windows PowerShell: .venv-mcp\Scripts\Activate.ps1
python -m pip install -r requirements-mcp-lab.txt
python -m pip check
python -m unittest discover -s tests_mcp -v
python -m platform_lab.mcp_demo
```

Run the two earlier suites too: `python -m unittest discover -s tests -v` and `python -m unittest discover -s tests_identity -v`. Delete the disposable environment after learning. Installation resolves transitive packages; direct pins are not a complete lock or supply-chain audit.

## Architecture and trust boundaries

```text
Trusted fixture launcher  ->  ephemeral workload identity and local child
                                  |
Typed proposals -> harness -> MCP client / stdio -> read-only MCP service
                [budget]                             [strict contract]
                [stop]                               [six-call budget]
                    ^                                [verified policy]
                    |                                      |
                output verifier <--- structured result <- synthetic RAG/ticket
                    |
                sanitized events -> SHA-256 chain -> held checkpoint
```

The trusted launcher uses the installed Python interpreter and a fixed module path; it does not accept server commands or remote URLs from proposals. It generates a test key/token and passes them in the child environment, not in tool schemas, protocol arguments, process argv, or demo output. The child removes these environment variables after reading them. The SDK also passes a standard set of inherited environment variables. This assumes a trusted host, launcher, interpreter, installed packages and server; local processes with appropriate host access may see secrets. This is not a real credential provisioning or isolation mechanism.

Discovery must match the two fixed input schemas. No server-supplied output schema is evaluated; local output verification is independent. Tool annotations describe rather than enforce behavior. The service validates exact argument keys and types, checks its per-process attempt cap, verifies signed fixture identity and uses Lab 06 to authorize the requested tenant, operation and document visibility. The caller may request a tenant, but cannot assert roles, delegated subjects, keys, tokens or permissions. A fresh trusted launcher/process represents a new fixture session; there is no globally shared or persistent quota.

| Tool | Accepted arguments | Result |
|---|---|---|
| `read_ticket` | tenant blue/green; resource exactly fictional-ticket | fixed mock read result |
| `retrieve_policy` | tenant blue/green; query 1–500 chars; integer limit 1–3 (not bool) | authorized fixture document text and citation IDs |

No draft, payment, delete, email, arbitrary shell or SQL operation is exposed. The service itself is the policy enforcement gateway, not a proxy forwarding requests to arbitrary MCP servers. It implements local stdio message exchange using the MCP Python SDK, not remote service authentication. See [official MCP specification](https://modelcontextprotocol.io/) and [Python SDK](https://github.com/modelcontextprotocol/python-sdk).

## Security invariants and evidence

| Threat or failure | Enforcement / evidence |
|---|---|
| Client bypass/forged parameters | Direct SDK tests bypass harness; server denies unknown tool, extra credential, malformed argument, cross-tenant read |
| Confused deputy / overbroad retrieval | Verified workload and user authority intersection from Lab 06; reader sees only its tenant's internal document |
| Identity or policy unavailable | Invalid synthetic token and disabled trusted policy fail closed |
| Runaway execution | Client finite sequence, one-to-six steps, monotonic elapsed budget, repeated request stops before dispatch; server independent six-call cap, including known denied/invalid calls that reach handler |
| Malformed output | Exact result schema, allowed decision/outcome/reason, correlation format, strict synthetic result/citation verification, rejects extra content; no execution from output |
| Cancellation/transport error | Cancellation between steps or task cancellation, timeout, no retry, no further dispatch; an in-flight read may already have completed |
| Evidence editing | Sequence, previous digest, canonical SHA-256 event digest; verify exact chain against separately held count/head checkpoint |

The client records only fixed operation/status/correlation identifiers. No raw prompt, token, signing key, argument body, result text or exception is written to the hash chain. An event with no response ID is a client-side observation; a server policy outcome may be correlated using its ID. Early server validation/budget denials return categorical outcomes and correlation IDs, but are not inserted into the earlier ControlPlane event list. This is **harness evidence**, not comprehensive server monitoring. The demo contains fictional results as separate evidence.

## FDE acceptance exercise

Fictional customer: a small policy-support team wants a read-only assistant with two approved tools, no cross-tenant data and bounded automation. Agree scope and stop limits in advance.

1. Reproduce the demo and test suites. Confirm the allowed workload returns its internal document only, cross-tenant access is denied, unsupported proposal is blocked before calling, and a repeated request stops.
2. Run the direct SDK integration tests. Explain why the server must enforce controls even when the client is bypassed.
3. Hold a checkpoint separately, then modify, reorder, omit, truncate or append an event in a copy of the chain. Verify the copy fails against the held checkpoint. Re-hash an altered chain and explain why it passes only against its own untrusted head.
4. Prepare a one-page acceptance record: assets, trust boundaries, intended identity/tenant, tool scope, test outcomes, residual risks, rollback (stop child), and explicit non-production limitations. Demonstrate the evidence to a fictional stakeholder in five minutes.
5. Interview prompts: Why isn't a tool annotation authorization? What changes for remote MCP with correctly scoped credentials? Why is a client timeout not a transaction rollback? Why is an externally protected checkpoint required?

## Limitations and production extension

The elapsed budget covers harness dispatch, not process setup/cleanup; SDK session message timeouts are separate. The circuit breaker is a bounded deterministic fixture, not a token-cost/LLM agent monitor; cancellation cannot undo side effects. No arbitrary model-generated code, external tool, network ingress/egress or OS sandbox. The service assumes trusted local environment and synchronous fixture operations; no distributed, concurrent or persistent policy/quotas, message-size/DoS hardening, token rotation/revocation, third-party server integrity, real IdP, OAuth or TLS validation. Tool results are verified against a tiny known fixture, not general semantic truth or a SQL/shell grammar.

Hash chains are mutable in memory; a checkpoint must be preserved outside the writer's control for tamper detection. No durable store, external signature, independent service anchor, retention or recovery test. A malicious host that rewrites both log and checkpoint defeats it. For remote/production designs read the [SDK security advisories](https://github.com/modelcontextprotocol/python-sdk/security/advisories) and current protocol authorization and transport requirements; perform independent threat modeling and review.

Continue with [portfolio projects P03, P10, P12 and P13](../learning/security-project-portfolio.md), then the secure coding-agent adoption kit. See the [repository validation report](https://github.com/sreedhar51/fde-security-cookbook/blob/main/VALIDATION.md) for actual test evidence.


## Continue learning

[All seven lab walkthroughs](index.md) · [M13 lesson](../learning/materials.md#m13-agent-harness) · [Related interview questions](../learning/interviews.md#agent-harness) · [Portfolio projects](../learning/security-project-portfolio.md)
