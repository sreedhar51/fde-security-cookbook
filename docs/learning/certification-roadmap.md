---
title: AI security certification roadmap
description: Credential priorities, official references and readiness gates for AI security engineers and architects.
---
# AI security certification roadmap

Certifications are one part of the [learning journey](index.md), distinct from practical engineering and [interview readiness](advanced-interviews.md). This example sequence is for experienced security practitioners aiming at AI security engineer, architect or Security FDE roles; beginners should complete the [foundation pathway](entry-level.md) first. No credential guarantees a role, seniority or compensation. Prior experience and demonstrated impact matter.

## Prioritize by fit, not badge count

| Stage | Credential / official entry point | Suggested preparation window* | Complementary evidence |
|---|---|---|---|
| 1 | [ISC2 AI Security](https://www.isc2.org/new-ai-certification) | Check current pilot/operational status | Vendor-neutral AI security reference design, governance and risk map |
| 2 | [NVIDIA AI Model and Application Development Associate (NCA-AMAD)](https://www.nvidia.com/en-us/learn/certification/ai-model-application-development-associate/) | 3–4 weeks, if foundational gaps warrant it | Local toy inference and evaluation notebook |
| 3 | [AWS Certified Generative AI Developer – Professional (AIP-C01)](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01.html) | 8–12 weeks after AI/ML foundations | Secure RAG/cloud architecture, cost and operational plan |
| 4 | [GIAC AI Platform Security (GAIPS)](https://www.giac.org/certifications/ai-security-platform-security-gaips) | 10–12+ weeks, depending on experience | Agent security control plane and defensive assurance report |
| 5 | [Claude Certified Architect – Professional (CCAR-P)](https://www.pearsonvue.com/us/en/anthropic.html) | 10–12+ weeks after Claude architecture practice | Secure harness design, scoped MCP, evals and simulated customer delivery |
| 6 | [CISSP](https://www.isc2.org/certifications/cissp) | 12+ weeks if not already held; experience/endorsement gate | Cross-team security architecture and control strategy |
| Later | [Google Professional ML Engineer](https://cloud.google.com/learn/certification/machine-learning-engineer) | Optional second cloud/ML specialization | Secure model lifecycle and deployment architecture |
| Later | [ISSAP](https://www.isc2.org/certifications/issap), [CCSP](https://www.isc2.org/certifications/ccsp), [AAISM](https://www.isaca.org/credentialing/aaism) | Select based on architecture, cloud or governance gaps | Architecture decisions, cloud assurance or governance program |

\* Planning estimates, not official training durations, prerequisites or exam schedules. Additional learning and substantial hands-on practice may be needed. Verify the credential name, current exam guide, eligibility, experience, endorsement, fees and renewal policies directly with the provider. Avoid paying for overlapping credentials when a tested project would add more value.

For Claude, [Architect Foundations and Developer Foundations](https://anthropic-partners.skilljar.com/page/partner-certifications) are optional intermediate/elective exams based on readiness. Do not assume a public course badge is a professional certification. Pearson VUE's Claude program currently lists partner-network access; confirm organization eligibility and any professional prerequisites before booking. Public Academy training can be useful even without exam access. Consider [CAISP](https://www.practical-devsecops.com/certified-ai-security-professional/) only after comparing its scope and overlap with GAIPS.

## Claude engineering curriculum

Use the [official catalog](https://academy.claude.com/courses) (course names and availability may change). Work through the following sequence, selecting modules that map to the current official guide:

1. Claude Code 101, Claude Platform 101, Claude Code in action.
2. Building with the Claude API; tool use with the Messages API.
3. Introduction to MCP; MCP advanced topics.
4. Introduction to subagents; introduction to agent skills.
5. Introduction to evals; the AI-native SDLC playbook.
6. Deploying Claude Enterprise with confidence.
7. Electives: AI Fluency, Claude with Amazon Bedrock, Claude on Google Cloud. Select one cloud platform for depth first.

Read the [Claude API docs](https://platform.claude.com/docs), [Claude Code docs](https://code.claude.com/docs), [Claude Cookbooks](https://github.com/anthropics/claude-cookbooks), [Agent Skills standard](https://agentskills.io/) and [Anthropic engineering articles](https://www.anthropic.com/engineering). Practice using the [seven build modules](agent-build-track.md); do not reproduce external course content or import unreviewed code.

## Seven-step exam preparation gate

1. Check the current official certification page, registration eligibility and versioned exam blueprint.
2. Build a domain-to-resource map; complete required learning and fill gaps.
3. Study official examples and complete independent practical assignments with acceptance evidence.
4. Reconcile every current exam task statement against evidence and notes.
5. Take a timed diagnostic and two independent, fresh practice assessments using official samples or original questions; avoid exam dumps or recalled confidential questions.
6. Review errors and re-test weak areas. A suggested personal gate is at least 85% overall and 80% per assessed domain on two mocks. These are not official passing scores.
7. Register only when ready, eligible and comfortable with current costs; otherwise defer.

Use the [Claude certification FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications) for current practice materials and policies. If professional guides require restricted access, use the public material for learning and leave official task weights blank until verified. Never invent exam domains or passing scores.

### Reusable tracker

| Credential | Guide version/date | Domain/task | Official weight if published | Learning resource | Evidence | Planned/actual hours | Practice score | Gap/next action |
|---|---|---|---|---|---|---|---|---|
| Fill in | | | | | | | | |

### Example annual time budget

For a 48-active-week plan at 10 hours/week, allocate roughly 210 hours to exam-specific work, 72 hours to interviews, and 198 hours to AI/ML learning and portfolio work. Reallocate rather than double-counting shared exercises; retain buffer weeks. These are planning assumptions, not a promise that the listed certifications can all be earned within one year. Defer later credentials rather than compressing skill development. Use [career pathways](../pathways.md) to adjust for the intended role.

Provider catalog references for AWS, GIAC and Claude were checked 2026-12-17; recheck before enrolling, and verify all other links and terms independently.


## Independent fundamentals and governance practice

The [AI Security Fundamentals companion](ai-security-fundamentals.md) covers ISC2 AI Security, ISACA AAISM/AAIR/AAIA/AAIG and IAPP AIGP, including current status/eligibility caveats, practice plans and official resources. Choose the governance, assurance or risk specialization that fits your role; do not assume third-party mocks mirror real exams.

For optional general IT/security and AI practitioner preparation, review Omar Santos’s [h4cker certification directory](https://github.com/The-Art-of-Hacking/h4cker/tree/master/certifications) and [Cisco AITECH course supplements](https://github.com/The-Art-of-Hacking/h4cker/tree/master/certifications/cisco/AITECH). They are supplementary, not an independent recommendation to pursue extra certifications; verify current official exam guides and eligibility. See the [technical resource map](h4cker-resource-map.md).

For beginners considering Microsoft security and identity foundations, see the [Microsoft Security-101 course and optional SC-900 resources](microsoft-security-101-resource-map.md#certification-and-attribution). This is not a required credential for AI Security FDE; verify current official exam information.
