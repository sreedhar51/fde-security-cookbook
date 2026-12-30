---
title: Repository maintenance, releases and discoverability
description: Maintainer checklist for GitHub topics, documentation hosting, security reporting, issue labels and release evidence.
---
# Repository maintenance and discoverability

## Current baseline

PR #6 is merged to main; [Lab 06](../labs/identity-control-plane.md) is available. The v0.3.1 preview adds [Lab 07](../labs/local-mcp-harness.md) and an actionable Pages configuration preflight. The [prior Pages workflow](https://github.com/sreedhar51/fde-security-cookbook/actions/runs/50659563173) built successfully but returned HTTP 404 on deployment. At the v0.3.1 review baseline, repository metadata showed Pages disabled, no topics and no About website. A formal release remains pending.

The owner-only [Issue #4](https://github.com/sreedhar51/fde-security-cookbook/issues/4) tracks discovery and publishing. Repository code cannot change owner settings. Enable Pages, verify the site, set About and topics, then release the reviewed commit. Do not mark the issue complete until actual settings and deployment are verified; indexing is optional and not guaranteed.

## Repository metadata

In the GitHub repository About panel, set:

- Description: AI security engineering and Security Forward-Deployed Engineer (FDE) learning pathway: hands-on secure RAG, agent security, MCP, AI-native SDLC, architecture and interview preparation.
- Website: https://sreedhar51.github.io/fde-security-cookbook/ (only after Pages serves the site).
- Topics (maximum 20): `ai-security`, `llm-security`, `generative-ai`, `agentic-ai`, `agent-security`, `forward-deployed-engineering`, `security-engineering`, `security-architecture`, `cybersecurity`, `devsecops`, `mcp`, `rag`, `secure-by-design`, `ai-governance`, `threat-modeling`, `python`, `hands-on-labs`, `learning-path`, `interview-preparation`, `cookbook`.

Topics classify repositories. Issue labels organize work; they do not replace repository topics. Use existing `enhancement`, `documentation`, `good first issue`, `bug` labels; optional topic-specific labels include `lab`, `security-review`, `evaluation`, `career-pathway`, `release`.

## GitHub Pages

Under Settings → Pages → Build and deployment, choose GitHub Actions. Then run the **Publish learning academy** workflow manually once from Actions on main. Subsequent pushes to main trigger builds and deployment. The workflow builds with MkDocs and publishes only its static artifact; no credentials or user data are included. Verify the live home page, search, canonical URL and sitemap before adding the website to About. The preflight queries the repository metadata (read-only) after static validation. On a push with Pages disabled, it warns and skips artifact upload/deploy; a manually requested deployment fails with an actionable message. Unknown configuration or API errors fail instead of assuming success. If Pages is enabled but the publishing source is not GitHub Actions, deployment may still fail. A green static build or skipped deploy is not a live site.

## Google discovery

The Pages site has a canonical base URL, descriptive page titles and meta descriptions, internal links and an automatically built XML sitemap. Once publicly available, verify ownership in Google Search Console using its supported verification flow, then submit `https://sreedhar51.github.io/fde-security-cookbook/sitemap.xml`. Use URL Inspection to check indexing status. Google does not guarantee crawling, indexing, ranking or timing. Do not use keyword stuffing, spam backlinks or fabricated endorsements.

## Profile and releases

Pin this repository and ThreatWeave AI using the GitHub profile's Customize pins control, without removing unrelated pins unless the owner specifically approves. Create a GitHub release for the validated commit using a semantic version tag (v0.3.1 after its PR is reviewed, merged and main CI passes) and the changelog. Do not imply production readiness or official certification.

## Security and licensing

Enable private vulnerability reporting in repository Settings → Code security (or Security advisories settings). Confirm the report button appears. Maintain the security policy, Apache-2.0 code and CC BY 4.0 original documentation licensing.

## Ongoing maintenance

Weekly: choose one scoped lab or improvement from the curriculum, write acceptance checks, test locally, update documentation and open a reviewed PR. Mark planned features as planned. Monthly: re-check primary resource links, dependency advisories, contribution issues and architecture assumptions. Prefer a small verified release over unreviewed volume.

Official guidance: [GitHub topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics), [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site), [Google sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview).


## Academy appearance and maintenance

The academy uses the pinned Material for MkDocs theme with original CSS in `docs/assets/stylesheets/academy.css`, locally hosted theme assets, no external font requests and a compact responsive navigation. The homepage links use the existing page URLs; update its test/lab/topic counts when the underlying evidence changes. Keep palette contrast, keyboard focus and touch layouts intact. Preview changes with `python -m mkdocs serve`, then run the strict build, generated-site verifier and the browser checks in CI. Keep module headings and deep-link anchors stable; weekly schedules link to exact M01–M22 lessons, with interview and lab cross-references. When changing a reviewed weekly module sequence or adding a lab, update `scripts/verify_site.py` with the new route/sequence and check the rendered mobile and desktop paths. The browser check captures desktop/mobile/light/dark previews without contacting third-party sites.

Material for MkDocs is scheduled to reach end of life on May 5, 2027; [upstream notice](https://squidfunk.github.io/mkdocs-material/). This is a time-bounded theme upgrade on the existing MkDocs build, not a long-term platform commitment. Plan a reviewed migration to [Zensical](https://zensical.org/) or another maintained theme before that date, preserving existing URLs, search, accessibility, sitemap and validation evidence. Direct theme dependencies are pinned, not a full transitive dependency lock or security audit.
