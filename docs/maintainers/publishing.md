---
title: Repository maintenance, releases and discoverability
description: Maintainer checklist for GitHub topics, documentation hosting, security reporting, issue labels and release evidence.
---
# Repository maintenance and discoverability

## Current baseline (December 20, 2026)

PR #3 is merged into main, and [main validation](https://github.com/sreedhar51/fde-security-cookbook/actions/runs/50659563144) passed. The [Pages workflow](https://github.com/sreedhar51/fde-security-cookbook/actions/runs/50659563173) built the static site successfully but the deploy job returned HTTP 404 with instructions to enable GitHub Pages. Repository Pages is currently disabled, topics are empty, and a formal release has not been created. The owner-only [Issue #4](https://github.com/sreedhar51/fde-security-cookbook/issues/4) tracks the remaining tasks.

Treat discoverability as a parallel workstream; it need not block development of the next identity/policy lab. Enable Pages first, rerun the existing workflow on main and verify the live URL before setting About website or submitting the sitemap.

## Repository metadata

In the GitHub repository About panel, set:

- Description: AI security engineering and Security Forward-Deployed Engineer (FDE) learning pathway: hands-on secure RAG, agent security, MCP, AI-native SDLC, architecture and interview preparation.
- Website: https://sreedhar51.github.io/fde-security-cookbook/ (only after Pages serves the site).
- Topics (maximum 20): `ai-security`, `llm-security`, `generative-ai`, `agentic-ai`, `agent-security`, `forward-deployed-engineering`, `security-engineering`, `security-architecture`, `cybersecurity`, `devsecops`, `mcp`, `rag`, `secure-by-design`, `ai-governance`, `threat-modeling`, `python`, `hands-on-labs`, `learning-path`, `interview-preparation`, `cookbook`.

Topics classify repositories. Issue labels organize work; they do not replace repository topics. Use existing `enhancement`, `documentation`, `good first issue`, `bug` labels; optional topic-specific labels include `lab`, `security-review`, `evaluation`, `career-pathway`, `release`.

## GitHub Pages

Under Settings → Pages → Build and deployment, choose GitHub Actions. Then run the **Publish learning academy** workflow manually once from Actions on main. Subsequent pushes to main trigger builds and deployment. The workflow builds with MkDocs and publishes only its static artifact; no credentials or user data are included. Verify the live home page, search, canonical URL and sitemap before adding the website to About. If Pages is not enabled, deployment will fail; local build and test CI remain separately verifiable.

## Google discovery

The Pages site has a canonical base URL, descriptive page titles and meta descriptions, internal links and an automatically built XML sitemap. Once publicly available, verify ownership in Google Search Console using its supported verification flow, then submit `https://sreedhar51.github.io/fde-security-cookbook/sitemap.xml`. Use URL Inspection to check indexing status. Google does not guarantee crawling, indexing, ranking or timing. Do not use keyword stuffing, spam backlinks or fabricated endorsements.

## Profile and releases

Pin this repository and ThreatWeave AI using the GitHub profile's Customize pins control, without removing unrelated pins unless the owner specifically approves. Create a GitHub release for the validated commit using a semantic version tag (e.g. v0.2.0) and the changelog. Do not imply production readiness or official certification.

## Security and licensing

Enable private vulnerability reporting in repository Settings → Code security (or Security advisories settings). Confirm the report button appears. Maintain the security policy, Apache-2.0 code and CC BY 4.0 original documentation licensing.

## Ongoing maintenance

Weekly: choose one scoped lab or improvement from the curriculum, write acceptance checks, test locally, update documentation and open a reviewed PR. Mark planned features as planned. Monthly: re-check primary resource links, dependency advisories, contribution issues and architecture assumptions. Prefer a small verified release over unreviewed volume.

Official guidance: [GitHub topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics), [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site), [Google sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview).
