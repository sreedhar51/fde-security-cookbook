---
title: Secure agent tool permissions, approvals and budgets
description: Design and test a deterministic tool broker for scoped agent operations, independent approval, replay prevention and execution budgets.
---
# Secure agent tool permissions, approvals and budgets

**Recipe 05 · intermediate–advanced · 2–3 hours**

## Customer scenario

A fictional enterprise agent requests access to one mock ticket. Employees can read their tenant's ticket. Reviewers may request a synthetic draft, but a different reviewer from the same tenant must approve that exact request. No actual ticket is updated, no code is executed, and no external service is contacted.

```text
mock principal + typed tool request → deterministic broker → synthetic result
                                             ↑
                                separate reviewer approval
                                 scope • expiry • single use
```

## Walkthrough

Run:

```bash
python -m unittest discover -s tests -p test_tool_broker.py -v
python -m platform_lab
```

Inspect [tool_broker.py](https://github.com/sreedhar51/fde-security-cookbook/blob/main/platform_lab/tool_broker.py). Ravi's draft is denied until Nora, a different same-tenant reviewer, approves the exact mock request. The grant is consumed once. A scoped attempt counts against the session budget even when approval is missing.

| Threat | Control | Acceptance test |
|---|---|---|
| Unrestricted tool use | Fixed allowlist and resource/tenant match | Unknown tool/resource and foreign tenant denied |
| Self-approval | Separate authorized reviewer | Self, wrong tenant and employee approvals denied |
| Replay | Approved request is consumed on success | Subsequent draft denied |
| Stale approval | Expiry check against fixture clock | Expired grant denied |
| Unbounded scoped requests | Per-session attempt budget | Exhausted session denied |

## Exercise

Write an additional synthetic test for an action that has not been approved. Document what is required to replace the in-memory grant with a real authorization service. Explain how you would verify the tool contract without delegating authorization to the model.

## Limitations

This lab is not MCP wire-protocol implementation or real agent execution. Mock principal selection and clock are trusted inputs; approval state and counters are in memory, for one session, and not thread safe. Clock rollback and distributed replay are not covered. A real system needs authenticated identities, a trusted clock, server-side durable atomic grant consumption, scoped credentials, concurrency controls, distributed limits, idempotency, audit events, approval user experience and operational recovery. No external tool, command or model is callable. Model instructions are not a security boundary.

## Interview questions

- How do you prevent model-proposed arguments from escalating permissions?
- How should an approval be tied to identity, scope and time?
- What state must be persisted to make one-time use meaningful across workers?
- Why are timeouts and budgets not a substitute for authorization?

References: [Anthropic Building Effective Agents](https://www.anthropic.com/research/building-effective-agents), [Model Context Protocol](https://modelcontextprotocol.io/), [OWASP GenAI Security](https://genai.owasp.org/).

Supplemental reading: Omar Santos’s [h4cker MCP security](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/ai-security/MCP-Security) and [harness engineering](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/harness-engineering) resources.

Introductory companion: [Microsoft Security-101 — agent identity](https://github.com/microsoft/Security-101/blob/main/9.1%20Agent%20identity%20and%20access.md), [MCP tools](https://github.com/microsoft/Security-101/blob/main/9.2%20Securing%20agent%20tools%20and%20MCP.md), and [runtime governance](https://github.com/microsoft/Security-101/blob/main/9.3%20Runtime%20governance%20and%20open%20standards.md).


## Continue learning

[All seven lab walkthroughs](index.md) · [M12 lesson](../learning/materials.md#m12-mcp-and-tool-governance) · [Related interview questions](../learning/interviews.md#mcp-and-tool-governance) · [Portfolio projects](../learning/security-project-portfolio.md)
