---
title: Permission-aware RAG and tenant isolation
description: Learn to filter documents by tenant and authorization before retrieval scoring, context construction and citations.
---
# Permission-aware RAG and tenant isolation

**Recipe 04 · intermediate · 2–3 hours**

## Customer scenario

A fictional organization has two tenants (blue and green) and two permission levels (employee and reviewer). An assistant should answer office-policy questions without allowing another tenant's documents or restricted records into model context.

## Architecture and trust boundaries

```text
trusted synthetic identity → independent access policy → eligible documents
                                                           ↓
query (untrusted) ────────────────────────────────→ lexical scoring
                                                           ↓
                                                  mock answer & citations
```

- The synthetic entitlement directory establishes the lab's expected user, role and tenant tuple.
- Every candidate is filtered by tenant and visibility before scoring.
- Restricted documents require reviewer access; unknown labels and unknown principals deny.
- The mock output uses only returned documents and their keys; there is no vector database, LLM or external inference.

## Walkthrough

From the repository root:

```bash
python -m unittest discover -s tests -p test_secure_retrieval.py -v
python -m platform_lab
```

Inspect [secure_rag.py](https://github.com/sreedhar51/fde-security-cookbook/blob/main/platform_lab/secure_rag.py). Compare Alice (blue employee), Ravi (blue reviewer) and Bea (green employee). Query `office`. Alice must see only the blue internal document; Ravi can see both blue documents; Bea cannot see either blue document.

| Threat | Implemented control | Acceptance test |
|---|---|---|
| Cross-tenant disclosure | Exact tenant match before scoring | Green employee sees only green internal information |
| Role escalation | Principal tuple compared with fixture directory | Unknown and altered identities denied |
| Unlabelled document | Explicit allowed visibility values | Unknown classification denied |
| Ranking bypass | Authorization before relevance ranking | High-ranking restricted record not returned |
| Output/citation leak | Mock answers use authorized retrieval only | Employee answer and citations omit restricted records |

## Learning exercise

Add a new fictional tenant in an isolated local branch, write a denied retrieval test first, then add an entitled user and demonstrate both positive and negative tests. Explain how stale ACLs and deletion would be handled in a real retrieval system.

## Limitations and operational considerations

The directory is a synthetic fixture, not an authentication system. The caller selects identities; Python process users can mutate or inspect in-memory data. The mock uses lexical matching and cannot establish model quality, prompt-injection resistance, vector-store isolation, timing-side-channel resistance, actual permission propagation or prod-ready RAG. Authorization and source provenance need independent production implementation; include cache invalidation, source permission synchronization, input validation, logging policies and monitoring.

## Interview questions

1. Why must authorization happen before ranking and context construction?
2. What happens when an employee loses source document access?
3. How would you verify tenant isolation for indexes, caches and logs?
4. Where must the identity context come from in production?

Suggested answer: propagate a verified identity and tenant membership, filter results in a trusted service, fail closed on missing metadata, invalidate authorization-sensitive caches and evaluate negative and positive cases independently of the model.

References: [OWASP GenAI Security](https://genai.owasp.org/), [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework).

Supplemental reading: Omar Santos’s [h4cker RAG resources](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/RAG) and [vector database references](https://github.com/The-Art-of-Hacking/h4cker/tree/master/ai/llm-engineering/vector-databases).

Introductory companion reading: [Microsoft Security-101 — AI security capabilities](https://github.com/microsoft/Security-101/blob/main/8.2%20AI%20security%20capabilities.md), especially pre-retrieval data access checks.


## Continue learning

[All seven lab walkthroughs](index.md) · [M10 lesson](../learning/materials.md#m10-permission-aware-rag) · [Related interview questions](../learning/interviews.md#permission-aware-rag) · [Portfolio projects](../learning/security-project-portfolio.md)
