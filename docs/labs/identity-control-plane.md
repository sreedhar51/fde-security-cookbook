---
title: Verified agent identity and auditable AI security control plane
description: Run a synthetic signed identity, delegated authorization, secure RAG, mock tool approval and sanitized audit evidence lab with reproducible tests.
---
# Lab 06 — Verified identity and auditable policy control plane

**v0.3.0 preview | Intermediate | a local, offline educational simulation**

## Fictional customer and learning goal

A small business wants staff and a workload assistant to read internal policy records and prepare a fictional review draft. Staff roles differ, data belongs to two synthetic tenants, and a request for a draft requires an independent reviewer. A customer security owner wants evidence of both policy decisions and actual mock outcomes. The lab authenticates **test-issued signed identities**, not real business users; it is an opt-in extension of the five dependency-free exercises.

After the lab, demonstrate the difference between authentication, authorization, delegation and approval; explain why an LLM cannot assert identity; enforce a narrower workload/user permission intersection before retrieval or tools; show sanitized correlated outcomes and failure paths. No paid model, actual tool execution, API credentials, HTTP service or real data are used.

## Run and reproduce

From the repository root with Python 3.11+ (validated with 3.12):

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell instead: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-identity-lab.txt
python -m unittest discover -s tests -v
python -m unittest discover -s tests_identity -v
python -m platform_lab.control_plane_demo
```

Installation is the only step requiring package access. The demo/tests perform no network calls. The dependency is pinned to PyJWT 2.15.1, a later release than the affected 2.13.0 version identified during review; consult [release notes](https://github.com/jpadilla/pyjwt/releases) and [security advisories](https://github.com/jpadilla/pyjwt/security/advisories) before upgrading or adapting. A pin is not a vulnerability guarantee. Delete the disposable virtual environment when finished; the demo does not save signing keys or tokens.

Study [lab_identity.py](https://github.com/sreedhar51/fde-security-cookbook/blob/main/platform_lab/lab_identity.py), [control_plane.py](https://github.com/sreedhar51/fde-security-cookbook/blob/main/platform_lab/control_plane.py), and the optional test suite in `tests_identity/`.

## Architecture and trust model

```text
trusted offline fixture issuer ---- ephemeral random key
        | signed token                          |
        v                                       v
untrusted token/request --> fixed verifier (issuer, audience,
                               algorithm, required claims, time)
                                       |
              trusted entitlement directory + delegation binding
                                       |
                   deterministic operation/tenant/scope check
                         /                            \
        pre-filtered authorized context          mock broker
          before lexical retrieval       independent reviewer, one-use
                         \               approval, expiry, call budget
                          \                           /
                  sanitized decision + observed outcome
```

The fixture issuer is a trusted test operator, not a callable agent tool or publicly exposed token endpoint. It generates a new 32-byte random shared secret per run, signs locally via a maintained library, uses fixed HS256 and fixed issuer/audience; token lifetimes are bounded. A shared signing/verifying secret is deliberately limited to the single process. There is no discovery, OAuth exchange, token forwarding or real IdP. In production, prefer a reviewed identity provider, appropriately separated keys and validation configuration.

The adapter validates the signature and mandatory claims, then rejects noncanonical types, unknown claims (including claimed role/scope), out-of-window lifetime, unknown principals and invalid tenant/delegation associations. The entitlement directory holds the actual roles and workload actions; verified token text cannot assign its own permissions.

### Identity and action examples

| Actor | Effective user | Result |
|---|---|---|
| Alice, blue employee | Alice | May retrieve own internal documents; read fictional ticket. |
| Ravi, blue reviewer | Ravi | May retrieve blue internal/restricted records; may request draft, subject to independent approval. |
| blue-reader workload | Ravi | Internal only and read-only, even though Ravi has additional authority. |
| blue-reviewer workload | Alice | Still cannot draft or access restricted records; Alice lacks the authority. |
| blue-reviewer workload | Ravi | Narrow intersection permits draft request; distinct same-tenant human reviewer must authorize it. |
| Unverified, wrong tenant, invalid delegation | None | Denied before protected retrieval or broker dispatch. |

Direct workload-only access is intentionally excluded; the workload must present a verified, explicitly permitted delegated user binding. The signed binding is a synthetic approximation, not a real delegation grant or OAuth on-behalf-of implementation.

### Security decisions and outcomes

A broker is keyed by the verified actor/effective-user pair, separating direct and delegated contexts. Grant creation requires both a verified requester and verified **direct human** reviewer with the existing reviewer role and tenant. The same effective user cannot approve their own request. A one-use grant covers the exact synthetic request and expires at the earlier of requested lifetime or identity expiration. The scoped-attempt budget persists across refreshed tokens for that identity pair during the local process; it is not a distributed request-rate or token/CPU budget. No actual message, payment or deletion exists.

The decision/outcome schema uses a generated correlation ID, known fixture actor, delegated user, tenant, approved reviewer for successful grants and mock approved drafts, the grant correlation ID on successful draft consumption, fixed resource category, policy version, operation, reason, and outcome. A denied request receives no data or tool result. An allowed retrieval that fails downstream has a distinct failed outcome. Raw credentials, request arguments, query, document text and exception details are **not** logged. Records are in memory; not tamper-evident, immutable storage or durable audit. The approval reference is an in-process bookkeeping link, not a durable transaction or idempotency guarantee. Events are not size-limited for a long-running service; the notebook/demo is intentionally finite. The approval test clock can be injected by the trusted test operator to verify expiry without sleeping; token verification uses the system clock. Clock rollback, concurrency and restarts are not covered.

## Threat-to-control-to-test matrix

| Risk | Defensive control | Verification |
|---|---|---|
| Unverified identity or token substitution | Fixed algorithm/issuer/audience, signature and time validation, exact claims, trusted principal mapping | Missing, malformed, incorrect signature, other algorithm, issuer/audience, invalid time/claim, unknown actor and tenant tests |
| Privilege inflation by caller/workload | Allow explicit delegation; intersect user and workload privileges | Employee vs reviewer and narrow-reader visibility; disallowed workload/user draft; cross-tenant denied |
| Disclosure to model context | Authorize and minimize before lexical scoring; no retrieved context on invalid or denied request | Expected citation sets and no foreign/restricted markers; downstream not invoked on denied tenant |
| Unauthorized side effects | Only typed fictional read/draft; independent reviewer, exact request, expiry and one use | Missing/invalid/self/foreign/delegated reviewer; separate actor session; expiration and one-use |
| Unbounded scoped calls | Per-actor/effective-user mock broker budget | Repeat read denied after budget, even with refreshed token; direct user separate |
| Failed enforcement | Deny if verifier or policy fails; reject malformed request | Simulated verifier/policy exception, policy disabled, unexpected verdict and malformed request; downstream not invoked on blocked cases |
| Exposure in telemetry | Only fixed categorical fields and trusted fixture labels; redact by omission | Correlation, policy version, allowed/denied/failed outcome; token/query/raw input markers absent |
| Audit alteration | **Not implemented** | Future anchored hash-chain and durable access controls; see [project portfolio](../learning/security-project-portfolio.md) |

## FDE acceptance and portfolio exercise

1. Reproduce the demo and both suites. Show Alice's allowed retrieval, the narrower delegated reader, cross-tenant denial, no draft before approval, independent grant, approved draft and replay denial. Show correlation IDs without token contents.
2. Explain a risk, corresponding control, test evidence and residual risk for each matrix row. Add one safe synthetic test without changing the original fixtures.
3. Draw an architecture decision record for trusted identity versus caller-asserted role. Explain why a signature alone does not establish application authority, and why a model guardrail is not the authorization boundary.
4. Draft a two-page fictional customer acceptance packet: intended scope, control ownership (identity operator, service owner, human reviewer), exact tested outcomes, monitoring and rollout blockers. Provide a five-minute demonstration.
5. State what would be needed for deployment: independently reviewed identity provider and revocation/rotation, TLS and service boundaries, authoritative entitlements, trusted clocks, persistent transactional approvals, distributed budgets, audit availability/integrity and retention, operational recovery, dependency review, actual model tests and external security assessment.

This lab demonstrates selected security properties under synthetic fixtures. Do not expose it as an authentication server, real MCP proxy, PII scanner, sandbox, prompt-injection firewall or compliance certification.

## Further reading and next milestone

- [OWASP ASI03 identity and privilege abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/)
- [OWASP ASI02 tool misuse](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/)
- [Microsoft Security-101 agent identity and runtime governance](../learning/microsoft-security-101-resource-map.md#agent-security-and-runtime-governance-deep-dive)
- [MCP authorization SDK guidance](https://py.sdk.modelcontextprotocol.io/run/authorization/) (for planned actual local protocol integration; not current runtime)
- [FDE 15-project engineering portfolio](../learning/security-project-portfolio.md)


## Continue learning

[All seven lab walkthroughs](index.md) · [M12 lesson](../learning/materials.md#m12-mcp-and-tool-governance) · [Related interview questions](../learning/interviews.md#mcp-and-tool-governance) · [Portfolio projects](../learning/security-project-portfolio.md)
