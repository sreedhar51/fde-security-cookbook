# FDE Security Cookbook roadmap

**Updated December 29, 2026.** The objective is to turn this independent learning academy into an evidence-driven portfolio of secure AI engineering, architecture and forward-deployed customer delivery. It is not a production security platform, accredited certification program, or an official vendor training product.

## Where we are

- **v0.1.0:** three offline exercises and initial FDE Security role and learning guides.
- **v0.2.0 preview (merged in [PR #3](https://github.com/sreedhar51/fde-security-cookbook/pull/3); formal tag/release pending):** five runnable offline simulations, 20 unit-test methods, 70 curriculum roadmap entries, and 24 searchable documentation pages at the merged baseline. Entry and experienced pathways, interview guides, seven advanced learner assignments, and curated Microsoft Security-101, h4cker and AI Security Fundamentals companions are available. [Main validation passed](https://github.com/sreedhar51/fde-security-cookbook/actions/runs/50659563144). The baseline simulation assumes trusted fixture identity; it does not implement actual identity-provider integration, a running MCP service, or production enforcement.

- **v0.3.0 preview (merged in [PR #6](https://github.com/sreedhar51/fde-security-cookbook/pull/6); formal release pending):** [Lab 06](docs/labs/identity-control-plane.md) adds real verification of ephemeral synthetic signed tokens using an opt-in pinned library, delegated permission intersection, pre-retrieval authorization, verified reviewer grants and sanitized correlated decision/outcome evidence. Five baseline labs stay dependency-free. Actual IdP, remote MCP, durable audit and production enforcement remain planned. The [15-project portfolio](docs/learning/security-project-portfolio.md) defines concrete next designs and test gates.

- **v0.3.1 preview (proposed):** [Lab 07](docs/labs/local-mcp-harness.md) adds actual local MCP stdio, two fixed read-only tools, independent service authorization, client and server budgets, typed result verification and checkpoint-relative audit evidence. Seven local labs and 71 test methods across three suites. No real model or remote authorization; see [validation](VALIDATION.md).

**Strategic shift:** prioritize fewer, thoroughly tested, original implementations and customer-ready evidence over additional resource lists. Continue to maintain the references and beginner pathway. Never represent an external resource, proposed design, or learner assignment as an implemented control.

## Ranked development priorities

Versions describe proposed, reviewable increments rather than calendar promises. Effort ranges are planning estimates for focused implementation, tests, documentation, and review preparation by an experienced developer; they exclude independent review, owner approvals, deployment costs and substantial prerequisite learning. If a scope grows, split it rather than skipping tests.

| Priority | Proposed version | Deliverable | Why it comes here | Estimated focused effort |
|---|---|---|---|---:|
| **P0 — parallel** | v0.3.1 formal release after review | Enable Pages, publish reviewed release, update About/topics, pin repo, enable private vulnerability reporting, verify live sitemap | The merged learning material already has valuable content; make it accessible and discoverable without blocking engineering. Owner settings are required. | 1–2 hours plus indexing/approval time |
| **P1 — implemented preview** | **v0.3.0** | **Trusted identity and auditable policy-control-plane lab** | Introduces a verified local test identity boundary, independent authorization and sanitized decision evidence; foundational for later agent, MCP, coding-agent and private-AI services. | 12–20 hours |
| **P2 — implemented preview** | v0.3.1 | Secure local MCP tool-service integration and governed harness | Apply the v0.3.0 identity/policy foundation to an actual local, read-only protocol exercise with bounded actions, interception points, validated arguments, deny-on-unavailable-policy, and audit correlation. | 16–26 hours |
| **P3 — next** | **v0.4.0** | Secure enterprise coding-agent adoption kit | Align with a practical consulting entry point: scoped access, repository/data policy, human review, dependency/supply-chain checks, change evidence, safe pilot and handoff. Begin with a fictional repository and bounded mock workflow, then a separately reviewed local integration. | 20–34 hours |
| P4 | v0.5.0 | Continuous AI security assurance and evaluation kit | Extend the negative-test matrix into a repeatable risk-based evaluation harness covering retrieval, identity, tool decisions, unreliable outputs, regressions and incident evidence. Baseline security tests are required in every earlier iteration too. | 18–30 hours |
| P5 | v0.6.0 | Private AI / secure enterprise RAG deployment blueprint | Apply previous identity, data, runtime policy and assurance controls to an opt-in local model or synthetic service; compare on-device and approved cloud architectures, resource/cost trade-offs, safe setup, operations and recovery. | 24–40 hours |
| P6 | v0.7.0 | Security FDE customer delivery capstone | Bring the prior components together in one fictional small-business pilot, including discovery, reference architecture, risk register, acceptance, restricted rollout, incident tabletop and operational handoff. | 12–20 hours |
| P7 | v1.0.0 | Independently reviewed learning academy | Consolidate contributor guidance, competency checks, architecture exercises, reliable demos, source review, release evidence and external feedback. Release only when independently reviewed; no guarantee of readiness for any job. | Scope after prior phases |

Dependencies: v0.3.0 → v0.3.1 → v0.4.0 → v0.5.0 → v0.6.0 → v0.7.0. The discoverability work is parallel. Do not delay existing validation for later assurance phases. Use [Issue #4](https://github.com/sreedhar51/fde-security-cookbook/issues/4) and the [publishing checklist](docs/maintainers/publishing.md) for the owner-only tasks.

## v0.3.0 — Trusted identity and auditable policy-control plane

Implemented preview: use [Lab 06](docs/labs/identity-control-plane.md) and validation evidence for actual results. The work packages below remain the review/acceptance checklist.

**Goal:** demonstrate that the authorization decision follows a verified identity and narrowly scoped authority, not a role or tenant asserted by a caller, model, retrieved document, or tool description.

**Scope:** one new isolated educational lab, using fictional user/agent identities and ephemeral test-issued signed identity tokens (or equivalent vetted local identity-verification fixture). Reuse the current offline RAG and tool broker; preserve the dependency-free baseline exercises. Use a maintained identity/token validation library for an explicitly opt-in lab, pin and review dependencies, and avoid implementing custom token cryptography. If suitable dependencies or safe verification cannot be established, stop and document the gap; do not silently treat raw claims as authenticated. No live IdP, cloud account, real customer records, real agent tool execution, exposed service, persisted secrets, or external requests are needed. Test verification is not a production authentication or authorization server.

### Implemented offline architecture

```text
ephemeral test issuer / synthetic signed token
                        |
        token verification (trusted configuration)
                        |
        verified user / workload principal
                        |
        trusted tenant + permission configuration
                        |
     scoped policy decision (deny by default)
              /                  \
 authorized retrieval         mock tool broker
              \                  /
             sanitized decision and outcome evidence
```

The model is neither the identity provider nor the policy enforcement point. For user-delegated tasks, both the agent permission and the relevant user's permission must allow the request; design for the narrower authority, not a union of privileges. Where required, approval is separate from the caller, bound to the authorized exact operation and expiration. Use the existing fixtures for deterministic mock execution only.

### Implementation work packages

1. **Architecture and threat model:** specify trust boundaries, trusted verification settings, user versus workload identity, tenant binding, data flow, non-goals, failure states and control owners. Add an ADR on the verification boundary and an ADR on structured audit evidence. Map the design to [OWASP Agentic ASI03 — identity and privilege abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/) and the current [Microsoft Security-101 agent identity and governance guide](docs/learning/microsoft-security-101-resource-map.md#agent-security-and-runtime-governance-deep-dive).
2. **Trusted identity adapter:** validate signed test tokens with trusted keys/configuration and intended issuer/audience, time validity and required claims; bind the identity to a trusted local entitlement mapping. Establish explicit workload and user contexts. Deny missing, malformed, expired, untrusted, wrongly scoped or ambiguous evidence without invoking retrieval/tool execution. No real secrets in Git or logs.
3. **Independent policy integration:** authorize the specific operation, tenant, resource and any relevant delegated authority before passing data to an existing simulation; protect the downstream mock tool path. Preserve the original mock-only API and document why the new boundary is different. Review failure-safe behavior when policy or identity cannot be established.
4. **Sanitized decision evidence:** capture correlation ID, pseudonymous actor, operation and scope, policy version/rule, allow/deny reason category and observed synthetic outcome. Keep decision and actual outcome distinct; never store raw credentials, prompts, document contents or personal data. Describe retention and audit integrity as design concerns, not implemented production guarantees.
5. **Verification:** add table-driven positive/negative tests and integration assertions. Use hermetic synthetic inputs. Test claims that cannot be accepted, cross-tenant requests, insufficient user or workload permission, malformed request, approval/expiry, failure paths, correlation, and absence of fixture secrets in audit evidence. Report actual measured behavior and untested production assumptions.
6. **FDE tutorial and portfolio artifact:** provide install/run/cleanup instructions, a reproducible demo, expected results, an architecture diagram, threat-to-control-to-test matrix, customer acceptance criteria and future production gaps. Link the lab into M02/M09–M13/M17–M20, the advanced build track and interview exercises. Update the validation and changelog only with actual results.

### Exit criteria before review

| Gate | Required evidence |
|---|---|
| Verified identity | Positive case for correct test-issued identity; negative cases for missing/malformed/invalid signature, unexpected issuer/audience, invalid time/required claims and unrecognized principal. |
| Authorization | Positive cases for permitted synthetic retrieval/tool scope; negative cases for cross-tenant access, restricted data, disallowed operation and overbroad user/agent delegation. Verify the denied path never receives unauthorized context or produces a synthetic tool result. |
| Fail-safe behavior | Required identity/policy/approval missing or unavailable: deny the protected operation; test that the relevant execution path is not invoked. |
| Audit evidence | Correlate each tested allowed/denied decision with an outcome or unexecuted-operation status. Tests verify a sanitized schema and absence of synthetic token/secret markers; no claim of tamper-resistant logging. |
| Compatibility | All existing 20 test methods remain passing; new lab cases are named and reproducible, with actual pass/fail counts. Validate strict MkDocs build and site integrity. Review added dependencies and disclosure risk. |
| Evidence | A reviewer can reproduce a short demo and explain the architecture, assumptions, controls, observed results and residual gaps without a paid model or real credentials. |

Passing the fixture matrix supports only the tested behavior. Production work would still require a reviewed identity provider/token lifecycle, secure transport, key rotation/revocation, durable audit and approvals, distributed concurrency, monitoring and independent security review. No release claim until human review.

### Specifically deferred beyond v0.3.1

- Remote MCP service identity, transport authorization and an upstream proxy. Lab 07 uses the local stdio SDK only. Review the [MCP specification](https://modelcontextprotocol.io/) and [official Python SDK](https://github.com/modelcontextprotocol/python-sdk) before implementing remote authorization; validate credentials intended for that service and independently enforce action/resource policy. No token passthrough to an unrelated service.
- Real model providers, network side effects, external SaaS/tool connections, privileged shell access, autonomous security remediation, distributed authorization, and deployment to customer environments.
- Adopt or integrate external agent governance toolkits only after reviewing their current licenses, trust model, dependencies, interception points, and enforcement coverage. A hook/control specification is not itself enforcement.

## Academy and business outcomes

Build one progressively stronger fictional enterprise assistant across milestones, not multiple disconnected proof-of-concept platforms. Each reviewed milestone should produce a runnable lab with clear prerequisites, an architecture/ADR, defensive tests, a learner exercise and an FDE acceptance/demo packet. Track these as evidence rather than credential or production claims.

| Target capability | Portfolio proof | Potential consulting alignment (requires further commercial validation) |
|---|---|---|
| Senior AI security engineering | Reproducible identity, RAG and tool authorization tests | AI agent security assessment and control design |
| Principal architecture | Trust boundaries, policy/identity architecture, threat mapping, operational trade-offs and ADRs | Architecture and readiness advisory for private/enterprise AI |
| Security FDE | Fictional stakeholder discovery, controls configured to an agreed scope, validation, acceptance and handoff | Secure coding-agent adoption pilot and recurring assurance |
| Enterprise governance | Measured negative-test evidence, audit design, review and incident tabletop | Periodic control review, policy tuning and audit readiness |

Measure GitHub discovery separately from engineering quality: live documentation availability, sitemap submission and truthful repository metadata first; then useful contributor feedback and reproducible labs. Downloads, stars, search ranking and job outcomes are not guaranteed.

For the career learning track, keep entry-level prerequisites accessible, progressively build the seven [advanced assignments](docs/learning/agent-build-track.md), and add new reference materials only when they close a specific competency gap. Maintain the independent [capstone](docs/learning/capstone.md), [interview preparation](docs/learning/advanced-interviews.md) and [certification roadmap](docs/learning/certification-roadmap.md).

## 15-project engineering backlog

The [project specifications](docs/learning/security-project-portfolio.md) organize all fifteen user-suggested project ideas across the ranked versions, with implementation details, evidence targets and actual status. P06/P07 are implemented as simulations, P03/P13 as local protocol exercises; P10/P11/P12 have partial foundations. Eight others are planned. v0.4.0 is next after v0.3.1 review and merge: prioritize P05 PII/secret scanner, P11 CI schema/scope gate and P14 synthetic supply-chain manifest scanner. Maintain bounded read-only fixtures, human review and explicit test evidence; do not run third-party agent code.
