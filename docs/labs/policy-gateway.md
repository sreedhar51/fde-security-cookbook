---
title: Lab 03 — AI policy gateway simulation
description: Run the existing deterministic AI routing policy matrix and inspect fail-closed decisions using synthetic metadata.
---
# Lab 03 — AI policy gateway simulation

**Status:** Existing runnable offline exercise. Begin with [M09: AI gateway](../learning/materials.md#m09-ai-gateway).

A fictional enterprise permits only recognized roles, data classifications and destinations; non-public cloud routing is denied, as is restricted access for a non-reviewer. The lab evaluates trusted synthetic metadata, not model-generated permissions.

## Run and inspect

From the repository root (Python 3.11+):

```bash
python -m unittest discover -s tests -p test_labs.py -v
python -m platform_lab
```

Read the [original recipe](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/03-gateway/README.md), [gateway.py](https://github.com/sreedhar51/fde-security-cookbook/blob/main/platform_lab/gateway.py) and [policy matrix tests](https://github.com/sreedhar51/fde-security-cookbook/blob/main/tests/test_labs.py).

| Case | Expected evidence |
|---|---|
| Recognized employee, public data, cloud | Allowed synthetic response |
| Employee, restricted data, local | Denied; no synthetic response |
| Reviewer, internal data, cloud | Denied |
| Unknown role, classification or destination | Denied |

The existing matrix checks 36 role/classification/destination combinations. It is a pure policy simulation, not authentication, actual routing, model invocation or network enforcement.

## Reflect and continue

Explain how the production service would independently establish trusted user identity and authoritative data classification before routing. Record the observed allow/deny decisions and the limitations of simulated metadata.

[Previous: Lab 02](threat-model.md) · [All labs](index.md) · [Next: Lab 04 — permission-aware RAG](secure-rag.md) · [M09 interview questions](../learning/interviews.md#ai-gateway)
