---
title: 15 AI security engineering portfolio projects for Security FDE
description: Practical defensive project specifications, roadmap milestones, implementation checkpoints, evaluation and portfolio evidence for AI security engineers and architects.
---
# 15 AI security engineering portfolio projects

These fifteen projects extend the [70-topic curriculum](../curriculum.md) and [seven agent build assignments](agent-build-track.md) into one progressive, enterprise-style fictional assistant. They are selected portfolio capabilities, not separate promises of production readiness or hiring outcomes. Each implementation should be local/synthetic, independently reviewed and reproducible. The state column is authoritative for this preview: an **implemented simulation** or **implemented local protocol exercise** is runnable; a **foundation only** is a partial existing control; **planned** means design only.

Use [Lab 06](../labs/identity-control-plane.md) as the common verified-identity and policy base and [Lab 07](../labs/local-mcp-harness.md) for actual local MCP protocol integration. No real credentials, real personal data, customer network capture, unrestricted shell or autonomous side effects; evaluate only owned, isolated fixtures. Avoid expanding privileges to make a demo succeed.

## Prioritized project catalog

| ID and project | Cookbook placement | Planned milestone | Current state |
|---|---|---|---|
| [P01 Prompt-injection firewall / risk filter](#p01-prompt-injection-risk-filter) | [M07](materials.md#m07-threat-modeling)/[M09](materials.md#m09-ai-gateway)/[M17](materials.md#m17-evaluations-and-assurance), [A6](agent-build-track.md#a6); secure LLM | v0.5.0 | Planned; not a guarantee against all attacks |
| [P02 Automated defensive red-team harness](#p02-automated-defensive-red-team-harness) | [M17](materials.md#m17-evaluations-and-assurance)–[M18](materials.md#m18-operations-and-incidents), [A6](agent-build-track.md#a6); continuous assurance | v0.5.0 | Planned; 500-case target, not executed |
| [P03 MCP permission proxy](#p03-mcp-permission-proxy) | [M11](materials.md#m11-agent-engineering)–[M13](materials.md#m13-agent-harness), [A4](agent-build-track.md#a4); agent/MCP security | v0.3.1 | Implemented local protocol exercise: scoped read-only MCP service; no arbitrary upstream proxy or remote authorization |
| [P04 Sandboxed code runner](#p04-sandboxed-code-runner) | [M14](materials.md#m14-ai-native-sdlc)–[M16](materials.md#m16-private-ai-architecture), [A7](agent-build-track.md#a7); isolated development/private AI | v0.4.0 design, v0.6.0 isolated lab | Planned; no arbitrary code execution |
| [P05 PII and secret scanner](#p05-pii-and-secret-scanner) | [M08](materials.md#m08-data-and-model-security)–[M09](materials.md#m09-ai-gateway)/[M14](materials.md#m14-ai-native-sdlc)/[M17](materials.md#m17-evaluations-and-assurance); data security | v0.4.0 | Planned; current audit minimizes by omission, not scanner |
| [P06 RAG access-control layer](#p06-rag-access-control-layer) | [M08](materials.md#m08-data-and-model-security)/[M10](materials.md#m10-permission-aware-rag), [A3](agent-build-track.md#a3); RAG | v0.2.0/v0.3.0 | Implemented simulation: pre-retrieval tenant/role plus delegated visibility |
| [P07 Human-in-the-loop approval gate](#p07-human-in-the-loop-approval-gate) | [M11](materials.md#m11-agent-engineering)–[M13](materials.md#m13-agent-harness), [A4](agent-build-track.md#a4)/[A5](agent-build-track.md#a5); agent permissions | v0.2.0/v0.3.0 | Implemented simulation: fictional draft only; independent expiring one-use grant |
| [P08 Shadow AI detector](#p08-shadow-ai-detector) | [M18](materials.md#m18-operations-and-incidents)/[M20](materials.md#m20-delivery-and-acceptance), [A7](agent-build-track.md#a7); governance/SecOps | v0.6.0 | Planned; synthetic telemetry only |
| [P09 Indirect injection defense](#p09-indirect-injection-defense) | [M07](materials.md#m07-threat-modeling)/[M10](materials.md#m10-permission-aware-rag)/[M11](materials.md#m11-agent-engineering)/[M17](materials.md#m17-evaluations-and-assurance), [A3](agent-build-track.md#a3)/[A6](agent-build-track.md#a6); untrusted context | v0.5.0 | Planned; current tool authority independent of text |
| [P10 Tamper-evident audit logger](#p10-tamper-evident-audit-logger) | [M17](materials.md#m17-evaluations-and-assurance)/[M18](materials.md#m18-operations-and-incidents)/[M20](materials.md#m20-delivery-and-acceptance), [A6](agent-build-track.md#a6); assurance | v0.3.1/v0.5.0 | Foundation only: sanitized events and checkpoint-relative in-memory hash chain; no durable independent anchor |
| [P11 CI/CD security gate](#p11-cicd-security-gate) | [M14](materials.md#m14-ai-native-sdlc)–[M15](materials.md#m15-supply-chain)/[M17](materials.md#m17-evaluations-and-assurance); AI-native SDLC | v0.4.0 | Foundation only: test/doc CI; no schema/scope security gate |
| [P12 Output verifier](#p12-output-verifier) | [M12](materials.md#m12-mcp-and-tool-governance)/[M14](materials.md#m14-ai-native-sdlc)/[M17](materials.md#m17-evaluations-and-assurance), [A4](agent-build-track.md#a4)/[A6](agent-build-track.md#a6); tool contracts | v0.3.1/v0.4.0 | Foundation only: typed local MCP requests/results; no SQL/shell verifier |
| [P13 Runaway-agent circuit breaker](#p13-runaway-agent-circuit-breaker) | [M11](materials.md#m11-agent-engineering)–[M13](materials.md#m13-agent-harness)/[M17](materials.md#m17-evaluations-and-assurance), [A2](agent-build-track.md#a2)/[A5](agent-build-track.md#a5)/[A6](agent-build-track.md#a6); harness | v0.3.1 | Implemented local protocol exercise: bounded deterministic harness and server call cap; no real model/token costs |
| [P14 Supply-chain scanner](#p14-supply-chain-scanner) | [M14](materials.md#m14-ai-native-sdlc)–[M15](materials.md#m15-supply-chain), [A7](agent-build-track.md#a7); SDLC | v0.4.0 | Planned; pinned identity dependency review is not a scanner |
| [P15 Compliance mapper](#p15-compliance-mapper) | [M06](materials.md#m06-ai-governance)–[M07](materials.md#m07-threat-modeling)/[M17](materials.md#m17-evaluations-and-assurance)/[M19](materials.md#m19-customer-discovery)–[M21](materials.md#m21-architecture-leadership); governance/FDE | v0.5.0/v0.7.0 | Planned; no legal compliance determination |

Each section describes a candidate **implementation specification**, not executable code unless it links a shipped lab. Milestone versions are proposed, and any larger project should be split into reviewable PRs.

## P01: Prompt-injection risk filter

**Design:** Ingress → provenance-aware text labeling → bounded risk classifier/heuristic score → safe allow, quarantine or human-review decision. Keep policy/instructions separate from untrusted content; apply authorization downstream regardless of classifier verdict. Use a deterministic baseline plus, optionally, an approved local classifier; no live target or adversarial payload collection required. A text filter cannot reliably catch every attack.

**Evidence:** Use a versioned benign/suspicious synthetic dataset with separate direct/indirect labels, ordinary task controls, and held-out paraphrases. Measure precision, recall, false-positive/negative rates, latency, and whether independent authorization still denies forbidden actions on missed detections. Publish aggregate metrics and safe fixtures, not evasion instructions.

## P02: Automated defensive red-team harness

**Design:** Load a schema of synthetic safety scenarios (case ID, threat category, fixture, expected decision/outcome, allowed resources); execute against a local mock agent and deterministic control plane with isolated state and budget. Pair ordinary positive cases with negative invariants for identity, tenant, document confidentiality, untrusted instructions, unauthorized actions and safe fallback. Add a baseline report, seeded generations and regression comparison; do not automate attacks against third-party systems. The 500-case goal is an eventual *defensive evaluation coverage* target, not a claimed result or requirement to distribute jailbreak prompts.

**Evidence:** Record actual case count, expected/observed verdict, failure categories, policy violations, false denials, unexecuted cases and reproduction command. Separate deterministic policy assertions from optional model-quality grading; do not report a 500-test success until it actually runs.

## P03: MCP permission proxy

**Implemented local exercise:** [Lab 07](../labs/local-mcp-harness.md) uses the official SDK and real stdio transport. A trusted launcher binds ephemeral fixture identity to the child; only two fixed read-only tools are advertised. The server checks exact argument types/keys, verifies identity and authorizes the operation/tenant/visibility, even if the calling harness is bypassed. A separate service-side attempt budget limits calls.

**Evidence:** Real local protocol tests for discovery, workload-scoped reads, separate tenant sessions, direct bypass, malformed/unknown actions, forged credential arguments, invalid token, policy outage and exhausted budget. No arbitrary upstream forwarding, remote OAuth or endpoint authentication; the future proxy needs reviewed service principals, explicit upstream trust, correct audience/resource binding and no token passthrough.

## P04: Sandboxed code runner

**Design:** Plan a separate isolated disposable worker with a vetted isolation boundary (VM or appropriately hardened container/runtime), nonprivileged account, read-only filesystem plus bounded scratch, no host credentials/mounts, no network by default, hard CPU/memory/time/output limits and cleanup. Begin with reviewed deterministic operations rather than model-generated arbitrary code. Require independent policy approval before admitting any job; do not treat subprocess timeout or a language-level filter as a sandbox.

**Evidence:** Verify isolation configuration with harmless tasks, resource limit termination, disabled egress using a controlled local harness, cleanup and safe denial of unapproved operations. Untested isolation layers remain unverified; no sandbox implementation in this release.

## P05: PII and secret scanner

**Design:** Put pre-model and post-model inspection before logging/egress; combine typed data classification with reviewed detectors for fictional email/identity markers, credential-shaped placeholders and known synthetic token formats. Redact/minimize or block by risk policy, preserve only category counts and correlation IDs. Never commit real PII or credentials. Fail safe for unavailable required inspection; allow human-review workflow for uncertainty.

**Evidence:** Synthetic precision/recall by category, false-redaction rate, malformed/oversize input, absence of sensitive fixture markers in logs and intended outbound data, latency and residual misses. Detection cannot prove absence of sensitive data.

## P06: RAG access-control layer

**Implemented simulation:** [Permission-aware RAG](../labs/secure-rag.md) and [Lab 06](../labs/identity-control-plane.md) filter before scoring with tenant and role and intersect workload visibility with verified delegated user entitlement. No foreign collection or restricted text is added to denied context.

**Next:** Apply authoritative per-document permissions to actual document ingestion/index/filter/query/deletion with trusted service-side enforcement, separate tenant namespaces and a small labeled synthetic corpus. Validate authorization before context assembly, not only output masking. Include deletion/update behavior and audit evidence.

**Evidence:** Existing tests check exact citation sets and denied dispatch; later verify positive/negative document access, revocation, deletion, query filters, context leakage, citation correctness and latency using synthetic records. No actual vector DB or model in current labs.

## P07: Human-in-the-loop approval gate

**Implemented simulation:** The [tool broker](../labs/tool-broker.md) and [Lab 06](../labs/identity-control-plane.md) require a verified direct reviewer distinct from the requesting effective user for a fictional draft. A grant binds the exact mock request, actor/user session and expiry; success consumes it once.

**Next:** Add a durable transactional approval lifecycle, independent identity, review UX and immutable digest of specific action and parameters, expiry, cancel/revoke, atomic consumption, retry/idempotency and safe failure. Simulate payment/delete/email using harmless typed fixtures; never execute real high-impact actions in the cookbook.

**Evidence:** Current missing/self/foreign/replayed/expired approval and session isolation tests; future concurrent consumption, changed arguments, stale/revoked approval, interruption and retry. Report only synthetic effects.

## P08: Shadow AI detector

**Design:** Compare approved service/model inventory with synthetic DNS, proxy or application log records. Normalize endpoint/model metadata, attribute permitted service usage, flag unmatched activity for authorized review, add exclusions and minimize personal fields. Do not inspect real user traffic without appropriate authorization and privacy review; do not auto-block or surveil.

**Evidence:** Labeled synthetic approved/unapproved/unknown endpoint cases, alert precision/recall, duplicates, false positives, missing telemetry and privacy-minimized report with owner/triage workflow. Coverage depends on visibility, not proof of all AI usage.

## P09: Indirect injection defense

**Design:** Mark all retrieved webpages, email and documents as untrusted data; isolate instructions from content, restrict rendering/parsing, remove active content, sanitize links/attachments, cap content and retain provenance. Tool requests are separately scoped and verified, and any consequential action requires approval. Use fictional documents and no external fetching; do not treat a successful content filter as a security boundary.

**Evidence:** Benign document tasks, synthetic untrusted instruction markers, mixed content, unavailable provenance, false positives, and assertions that untrusted content neither changes authority nor causes an unauthorized mock action. Record residual model-quality risks.

## P10: Tamper-evident audit logger

**Foundation:** [Lab 06](../labs/identity-control-plane.md) produces sanitized decisions with correlation. [Lab 07](../labs/local-mcp-harness.md) adds canonical event serialization, sequence and previous-event SHA-256 digest over fixed operation/status/correlation labels. An independently held count/head detects changed, reordered, omitted, appended, truncated and rehashed chains in tests.

**Next:** Implement protected append-only storage, externally anchored periodic checkpoints/signatures, retention, access control and crash/recovery verification. The local mutable chain cannot establish completeness of server events, or detect an attacker rewriting both events and checkpoint. No durable external anchoring in this preview.

## P11: CI/CD security gate

**Design:** Extend existing validation CI with a versioned manifest of approved mock tool schemas and scopes; lint new/changed schema declarations against least privilege, deny unknown tools or wildcard permissions, diff risk decisions, require human review and run the defensive regression matrix. Do not run untrusted PR workflows with deployment permissions or secrets. Dependency/change checks must be separate from model review.

**Evidence:** Positive fixture manifest and negative broad-scope/unknown-tool/schema/approval omissions, predictable CI failure, review exception process with scope/expiry and evidence. Existing CI runs tests and docs only, not this scope scanner.

## P12: Output verifier

**Foundation:** [Lab 07](../labs/local-mcp-harness.md) validates exact input and output contracts, categorical decisions/outcomes and fixture citations; malformed or extra content stops the harness. Separate generated suggestions from execution. Prefer typed structured operation requests, allowlisted actions/destinations and validated parameters. For future SQL, restrict a parsed query plan to a synthetic read-only dataset and parameterized query interface; for shell, prefer fixed benign command IDs and arguments rather than arbitrary generated shell text. Unknown or ambiguous output must be refused; never perform autonomous command execution.

**Evidence:** Typed valid and malformed data, unsupported operations, excessive scope or unsafe parameter categories, policy absence, and assertions no execution on denial. Report supported grammar/operations and residual limitations. The local typed fixture verifier is not an SQL/shell command verifier or general truth checker.

## P13: Runaway-agent circuit breaker

**Implemented local exercise:** [Lab 07](../labs/local-mcp-harness.md) uses a fixed finite sequence, monotonic dispatch deadline, step budget, duplicate detection, cancellation/timeout and stop on denied, malformed or failed result. An independent service-side cap applies per launched process. The deterministic harness does not consume model tokens.

**Evidence:** Tests assert no further dispatch after stop, direct server budget enforcement, cancellation and exception handling. Next: real model usage quotas, persistent quotas, concurrency controls, and safe recovery across process restarts; cancellation cannot undo an in-flight action.

## P14: Supply-chain scanner

**Design:** Inventory MCP servers, agent skills, plugins and dependencies; verify declared identifiers, pinned versions, origin/maintainer, license, provenance/signature where available, permission/egress requests, known advisories and transitive dependencies. Static review of synthetic manifests first; never automatically install/execute external code. Require explicit review for new trust boundaries and unknown metadata.

**Evidence:** Synthetic allowlisted/unknown/modified component manifests, stale and absent provenance, dangerous scope, unverified advisory state and reproducible SBOM/exception report. A scanner is not proof of trusted code.

## P15: Compliance mapper

**Design:** Create a versioned matrix connecting risk/control, evidence file/test outcome, owner, applicability rationale and gap to [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) and [Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence). Optionally map questions to the [EU AI Act official text](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) only after checking current consolidated version, organizational role, scope and applicability with qualified counsel. Separate technical evidence from legal assessment; no invented legal obligations or automated compliance certificate.

**Evidence:** Example risk register with linked test evidence, verified source version, scope, owner and review dates; missing/unexecuted test is explicitly a gap, not a pass. Report mapping coverage and unresolved evidence, not percentage legal compliance.

## Build and show evidence rather than accumulate tools

- **v0.3.0:** P06 and P07 verified-identity simulations; foundation for P03/P10/P12/P13.
- **v0.3.1:** implemented local protocol exercises P03/P13; partial typed output verification P12 and checkpoint-relative audit foundation P10. No production proxy, token-cost monitor, SQL/shell verifier or durable anchor.
- **v0.4.0:** secure coding-agent adoption kit: P05/P11/P14 and structured output/isolation designs (P04/P12).
- **v0.5.0:** measured assurance suite P01/P02/P09, audit verification P10 and risk evidence P15.
- **v0.6.0:** private AI and safe, isolated deployment practice P04/P08; extend P06 with local document lifecycle controls.
- **v0.7.0:** customer discovery, acceptance, handoff, incident tabletop and P15 evidence mapping.

For each project produce architecture, threat/control/test matrix, implementation or clearly marked design, reproducible test/demo, validation limitations and a concise fictional FDE customer handoff. Use the [readiness diagnostic](assessment.md) and [interviews](advanced-interviews.md) to explain these artifacts. The goal is demonstrated problem-solving, not a claim of employment, certification or production readiness.
