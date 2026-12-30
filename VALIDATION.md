# Validation report

Python 3.13.5; local execution. Six unittest methods passed, including 36 policy combinations. Compile check passed. Demo ran successfully. GitHub Actions and MkDocs build not run; no dependency or external security audit. No real inference, authentication, network enforcement or production readiness.

```
test_denied_has_no_response (test_labs.Labs.test_denied_has_no_response) ... ok
test_local_known (test_labs.Labs.test_local_known) ... ok
test_local_unknown (test_labs.Labs.test_local_unknown) ... ok
test_mock_response (test_labs.Labs.test_mock_response) ... ok
test_policy_matrix (test_labs.Labs.test_policy_matrix) ... ok
test_threat_model (test_labs.Labs.test_threat_model) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.001s

OK
```

## Role-guide documentation update

- Existing unit tests rerun: passed.
- Relative links in updated README, home and role guide: passed.
- MkDocs build: not verified.
- External references and remote CI not revalidated.

## Learning academy update

Six existing unit tests passed; relative documentation links checked. 24-week and 12-week plans, 22 modules, 44 questions and six scenarios added. External links, rendered MkDocs and remote CI not verified. No advanced runtime labs added.

## Advanced learning companions (2026-12-17)

- Fetched the unchanged Python module and test files from the repository; ran `python -m unittest discover -s tests -v`: 6 passed (including the policy matrix). Ran `python -m platform_lab`: exit 0.
- Checked 44 internal relative links in the new/updated Markdown files and all 17 MkDocs navigation targets against known repository paths: no missing paths.
- Checked the official Claude Academy catalog, AWS AIP-C01 guide, GIAC GAIPS page and Pearson VUE Claude certification page. Other external links were not individually reverified; no third-party content or source code imported.
- Added three documentation-only companions, plus navigation, cross-links and resource references. The number of implemented labs is unchanged; no claims of advanced runtime implementation. MkDocs rendering, remote CI and an independent content/security review remain pending.

## Proposed 0.2.0 learning and discoverability update — 2026-12-20

- Reconciled the pending changes against the latest main after PR #2, retaining the advanced learner companions.
- Python 3.12.16: 20 unittest methods passed (including existing 36-combination gateway matrix and negative fixture cases for invalid identities, malformed documents/requests, tenant and resource boundaries, approval expiry and one-use, and budgets). Compile check and integrated demo succeeded. See [tests](evidence/tests.txt) and [demo](evidence/demo.json).
- MkDocs 1.6.1 strict build passed; [site checks](evidence/site-validation.txt) verified 22 indexable pages, canonical URLs, meta descriptions, sitemap inclusion, internal generated links and 159 search records. Native syntax highlighting CDN disabled so the site does not need that external script. This is a local static build, not confirmation of live deployment or Google indexing.
- Reviewed the AI Security Fundamentals upstream README and checked official ISC2, ISACA and IAPP certification pages and selected NIST/OWASP primary references. No third-party code or question content imported. External standalone tool not run or audited; some linked references and older curriculum resources remain unverified.
- Remote CI, Pages deployment, metadata configuration, tagged release and independent human review are separate gates. Runtime exercises are deterministic and use synthetic records only. No live inference, real authentication, distributed enforcement, production security audit or MCP transport verification.

### h4cker reference update (same v0.2.0 pull request)

- Reviewed the upstream h4cker repository README, AI and cybersecurity domain indexes, certification and lab section indexes, and selected MCP, agent skills, harness, RAG, incident response, application security and cloud security README content. Verified all 31 distinct referenced upstream directory/file paths against the current upstream Git tree. No external scripts or labs executed; linked third-party resources have not been audited.
- Re-ran 20 unittest methods, compile check and integrated demo successfully. No runtime code changed.
- MkDocs strict build passed; site validation now covers 23 indexable HTML pages, 167 search records, generated sitemap, canonical URLs, metadata and internal links.

### Microsoft Security-101 foundations reference update (same v0.2.0 pull request)

- Reviewed Microsoft Security-101's current English README, study guide, changelog, selected AI/agent lessons (Modules 8–9), sample README and upstream Git tree. All 40 distinct linked Security-101 Git paths exist, including all 27 lesson pages and nine quiz pages; the Agent Hooks, Agent Control Specification and Microsoft Agent Governance Toolkit landing repositories were also located. Reading-time and question totals are author-reported. No external code, samples, quiz content or scripts imported, executed or security-audited.
- Re-ran 20 unittest methods, compile check and integrated demo successfully. This is a documentation-only change; no runtime code changed.
- MkDocs strict build passed. Site validation now covers 24 indexable HTML pages, 178 search records, generated sitemap, canonical URLs, metadata and internal links.

### Post-merge development roadmap update — 2026-12-20

- Confirmed PR #3 merged to main at `ac892a0980b9da367ab97ace440ae076515d059d`; main validation passed. Pages build completed successfully, but deployment failed because Pages was disabled (HTTP 404 in deploy job). Owner configuration remains pending.
- This change is documentation-only. Re-ran 20 unittest methods, integrated demo, MkDocs strict build and site verification successfully: 24 indexable pages and 179 search records.
- v0.3.0 trusted identity and auditable control-plane project, later MCP integration, coding-agent adoption and private AI milestones remain **planned**, not implemented or validated. The updated roadmap defines release gates for that future work.

## Proposed v0.3.0 identity/control-plane and portfolio update — 2026-12-29

- Base verified against main after PR #5 (commit `2fb552e1e36af5387cd10a5c8f9c879919e9d1ff`, tree `f26f0b7608b0cbfcaa49866f6c6e16bf93e987ba`). Existing code/labs retained.
- Python 3.12.16: **20 baseline unittest methods passed** with `python -S` (site packages disabled) and the original demo succeeded. See [baseline tests](evidence/tests.txt).
- Isolated virtual environment using **PyJWT 2.15.1**: **24 new unit/integration test methods passed** (including subtest matrices), compile check passed, and `pip check` found no broken requirements. Reviewed official PyJWT release information and advisories affecting the preinstalled 2.13.0, including [GHSA-8wjv-2p76-3863](https://github.com/advisories/GHSA-8wjv-2p76-3863) and [GHSA-r6x4-923q-g947](https://github.com/advisories/GHSA-r6x4-923q-g947); chose newer available pinned 2.15.1 and reran all new tests in a separate venv. This is a limited dependency review, not a comprehensive vulnerability audit. See [identity tests](evidence/identity-tests.txt).
- Local [identity demo](evidence/identity-demo.json) executed eight scenarios: four allowed (two retrievals, one synthetic grant creation, one mock draft) and four denied (cross-tenant, invalid identity, missing approval, replay). Correlation IDs align with audit events; executed mock draft references the matching grant; replay has no approval reference; denied events have no result. Generated keys, bearer tokens and query contents are not in audit evidence. All data is fictional; the demo makes no network or model requests.
- MkDocs strict build and generated-site verification passed: 26 indexable pages, 212 search records, canonical URLs, sitemap, metadata and internal links. Updated CI to install the optional pinned dependency and execute new tests/demo after baseline validation.
- Added detailed [15-project portfolio map](docs/learning/security-project-portfolio.md) with versioned implementation plans, test targets and explicit state. Two capabilities (RAG access-control and human approval) are implemented only as simulations, five have partial foundations, eight are planned; no actual 500-case evaluation run, MCP transport, real model, tamper-evident storage, sandbox, PII scanner, network monitoring or legal compliance determination. CI results and independent human review remain separate gates.
- Known limitations: test-only single-process shared HMAC key, no actual IdP or delegation exchange, fixed synthetic directory, in-memory grant/budget/audit state, trusted clock assumptions, no revocation, concurrency, durable audit, service authentication or production security review.

## Proposed v0.3.1 secure local MCP and governed harness update

- Base: merged PR #6, main commit `e7ff26fe42c7beee36a7a940645241a090c20298`, tree `8046764564b617560a563dc3babe7bc567c49b56`. Existing dependency-free and identity labs preserved.
- Python 3.12.16: 20 baseline test methods passed with site packages disabled; original demo succeeded. In a disposable virtual environment, PyJWT 2.15.1 and MCP 2.4.1 installed; 24 identity tests and identity demo passed, **27 new MCP/contract/harness/audit test methods passed**, including seven actual local SDK stdio integration methods. Compile check and `pip check` passed. Consult [MCP tests](evidence/mcp-tests.txt) and [demo](evidence/mcp-demo.json). Review the [SDK supported versions/security advisories](https://github.com/modelcontextprotocol/python-sdk/security/advisories) before use. Direct dependencies pinned; transitive packages are not locked, and this is not a comprehensive dependency vulnerability audit.
- Actual protocol tests exercise discovery, verified delegated tenant read/retrieval, cross-tenant denial via raw SDK, unsupported/forged/malformed requests, server-side attempt budget, separate tenant sessions, invalid identity and policy-disabled failure. Fake-session harness tests cover bounded steps, repetition, deadline, task cancellation, deny/error/output stops, drift, and untrusted content; no real model or network endpoint.
- The four-scenario demo exercises successful read and retrieval, cross-tenant denial, unsupported proposal and repeat stop. All four sanitized chains verify against held checkpoints; tests detect event editing, reordering, omission, truncation, append and rehash relative to a held checkpoint. This is neither durable nor externally anchored audit storage, nor complete server history.
- MkDocs strict build and generated-site verification passed: 27 indexable HTML pages, 221 search records, canonical URLs, sitemap, descriptions and internal links. The Pages preflight has a separate five-case fake-CLI test (enabled, disabled push, disabled manual dispatch, unexpected metadata, API error); validation CI runs it after MkDocs. The Pages workflow itself is not locally deployed. Owner settings (Pages source, About/topics, release/tag, private vulnerability reporting, profile pin and optional Search Console) remain separate from PR changes.
- Overall: **71 runtime unit/integration-test methods** plus one five-case Pages workflow test; seven runnable local exercises; no production certification, credential provisioning, remote MCP authorization, arbitrary proxy, actual model/token spending, SQL/shell verifier, secure sandbox, full security audit or live Pages confirmation. Independent human review and main CI remain release prerequisites.


## Academy website design refresh (documentation only)

- Based on merged v0.3.1 main commit `dcdf614b09239311d9b2e3e29592fbe79b52bc4b`. Runtime code unchanged.
- Material for MkDocs 9.8.3 and MkDocs 1.6.1 installed in the docs virtual environment. Strict build and static site verification passed: all 27 canonical pages, sitemap, descriptions, generated internal links and 201 regenerated search records. No third-party fonts or repository-count API widget.
- The 20 baseline, 24 identity and 27 MCP runtime tests are separate from the theme. The optional browser CI job exercises the built website at its Pages project subpath with local requests only. Browser snapshots are uploaded as CI artifacts. Local Chromium was unavailable in the editing environment; browser verification must pass in CI before merge.
- Preserve the original synthetic educational scope; no production control or runtime test count is added. Material for MkDocs has an upstream end-of-life date of May 5, 2027; plan migration before then (see maintainer guide).

## Academy navigation audit (documentation only)

- Verified the local base tree against merged PR #8 on main: commit `d216dcf0c362fa0a2c477c2c7adf40a592fb1a2b`, tree `552df871c75cecfd66513866460e29ac62a0505e`. The missing module links were plain text in the two weekly schedules, not missing lesson content.
- All 24 entry-level and 19 experienced weekly module references now link to the correct existing M01–M22 lesson headings. The existing deployed lesson fragments remain unchanged. Interview sections link back to lessons; related competency/resource maps, 15 portfolio catalog entries and seven applied build anchors are navigable.
- All seven lab walkthroughs are on the academy; new documentation pages for Labs 01–03 describe existing code and tests, not new implementations. Repository recipe and code links remain available. All 27 previously published routes are preserved; three new lab routes added.
- Local Python 3.12.16: 20 baseline, 24 identity and 27 MCP runtime test methods passed (71 total). Pages preflight five-case test passed. No runtime source code changed.
- Strict MkDocs build and generated-site verification passed: 30 indexable HTML pages, 216 search records, 933 fragment references and 46 distinct checked repository paths. The verifier checks expected module destinations per week, all 22 lesson headings, seven applied build anchors, 15 portfolio links and seven lab walkthroughs rather than merely checking existing link targets.
- Negative regression validation on temporary generated HTML correctly rejected a missing weekly module link, a link to the wrong existing module, and a nonexistent fragment; restored the generated HTML and reran the verifier successfully.
- Expanded browser checks click lesson, interview, portfolio and lab destinations on the Pages project subpath; desktop/mobile browser verification and screenshots run in GitHub Actions. External third-party URLs were not fetched or checked for current availability; internal and own-repository file paths are checked against the build/checkout.
