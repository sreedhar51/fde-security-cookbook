---
title: Lab 02 — Threat model completeness
description: Run the existing synthetic threat model record completeness checks and connect risks to independently tested controls.
---
# Lab 02 — Threat model completeness

**Status:** Existing runnable offline exercise. Begin with [M07: Threat modeling](../learning/materials.md#m07-threat-modeling).

A fictional knowledge assistant needs a record of its asset, trust boundary, risk, control, owner and verification. The existing validator checks that every required field is present and non-blank; it does not prove that the threat model is correct.

## Run and inspect

From the repository root (Python 3.11+):

```bash
python -m unittest discover -s tests -p test_labs.py -v
python -m platform_lab
```

Read the [original recipe](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/02-threat-model/README.md), [threat_model.py](https://github.com/sreedhar51/fde-security-cookbook/blob/main/platform_lab/threat_model.py) and [baseline tests](https://github.com/sreedhar51/fde-security-cookbook/blob/main/tests/test_labs.py).

| Case | Expected evidence |
|---|---|
| Complete synthetic record | Accepted by the completeness validator |
| Any required field missing or blank | Rejected by the validator |

## Reflect and continue

Draw data flow and three trust boundaries for your own fictional assistant. For each risk, identify a control owner and an independent verification method. A complete record is not a guarantee of correctness, risk reduction or production security.

[Previous: Lab 01](local-ai.md) · [All labs](index.md) · [Next: Lab 03 — policy gateway](policy-gateway.md) · [M07 interview questions](../learning/interviews.md#threat-modeling)
