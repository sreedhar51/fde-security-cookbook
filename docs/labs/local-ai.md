---
title: Lab 01 — Offline local AI simulation
description: Run the existing deterministic mock lookup and understand the limitations of local AI simulations.
---
# Lab 01 — Offline local AI simulation

**Status:** Existing runnable offline exercise. No model, GPU, network or API key required.

Start with [M05: LLMs and inference](../learning/materials.md#m05-llms-and-inference). A fictional office FAQ uses a fixed lookup for approved topics, with a fallback for unknown topics.

## Run and inspect

From the repository root (Python 3.11+):

```bash
python -m unittest discover -s tests -p test_labs.py -v
python -m platform_lab
```

Read the [original recipe](https://github.com/sreedhar51/fde-security-cookbook/blob/main/recipes/01-local-ai/README.md), [local_ai.py](https://github.com/sreedhar51/fde-security-cookbook/blob/main/platform_lab/local_ai.py) and [baseline tests](https://github.com/sreedhar51/fde-security-cookbook/blob/main/tests/test_labs.py). The shared baseline test file also covers Labs 02 and 03.

| Case | Expected evidence |
|---|---|
| Known fixture topic (`hours`) | Fixed fictional office-hours response |
| Unknown topic | No approved synthetic document found |

## Reflect and continue

Explain why the fixed lookup is not real model inference, why it does not provide authorization or isolation, and how approved context and output evaluation would change with a real model. Record expected and observed results in your journal.

[All labs](index.md) · [Next: Lab 02 — threat modeling](threat-model.md) · [M05 interview questions](../learning/interviews.md#llms-and-inference)
