---
title: "Adyen SDK Automation"
type: concept
category: technology
tags: [adyen, sdk-automation, openapi, code-generation, release-engineering]
---

## Adyen SDK Automation

Adyen SDK Automation is the generation and release-support factory behind Adyen's Java, Python, .NET, Go, Node.js, PHP, and Ruby API libraries. It clones Adyen OpenAPI specifications, applies generator-oriented transformations, runs language-specific OpenAPI Generator configurations, and deploys generated services and models into independently versioned SDK repositories.

It is not a merchant checkout SDK. It explains where generated API clients, models, service versions, and some release artifacts come from; runtime behavior and supported public interfaces must still be verified in the exact downstream SDK release.

## August baseline

The retained baseline is `default-branch@2f180b9` at exact SHA `2f180b958babc6bbd6f0b6b73d7e4c6feefe256e`, collected on 2026-08-25. This is commit-qualified repository evidence rather than a package release.

The central service registry includes Checkout v72, classic Payment, Payout, and Recurring v68, Terminal API v1 for Java and Node, Management v3, platform APIs, and multiple webhook specifications. These entries establish generator inputs at this commit; they do not prove merchant eligibility, production availability, or that every generated language library exposes identical behavior.

## Generation lifecycle

The root build clones `Adyen/adyen-openapi`, rewrites specifications to OpenAPI `3.0.0`, and maps `x-methodName` to `operationId`. Shared Gradle conventions register one generation task per applicable service, rename the generic tag used by small services, and inject `x-webhook-root` for webhook model generation.

Each language project supplies its own generator version, templates, output mapping, and compatibility choices. At the August baseline, the retained versions range from OpenAPI Generator `6.0.1` for PHP and `6.5.0` for Go to `7.11.0`-`7.16.0` for Java, Node, Python, Ruby, and .NET. Generator-version differences are therefore part of the evidence when comparing generated SDK shape.

## November generation changes

At `default-branch@ae7e576`, Gradle and the CI matrix read the shared `config/services.json` catalog. It adds SoftPOS Configuration v3 and Foreign Exchange v1, excludes Management and Balance Platform from Go generation, and still limits Terminal API to Java and Node. PHP moves to OpenAPI Generator `7.11.0` and `templates-v7` with webhook-handler generation and nested small-service paths.

The workflow selects a reviewer from a configured pool for changed output and requests review only for a newly created SDK PR. Factory adds PR notes and a separate static generated-SDK PR review workflow. See [[source-github-adyen-sdk-automation]] and [[changelog-github-adyen-sdk-automation]] for evidence and limits. None of these changes identifies a downstream SDK release.

## Continuous generation and provenance

The retained GitHub workflow runs on `main` pushes or manual dispatch. It resolves a language-and-service matrix, skips changes classified as documentation or test-only, clones the selected downstream SDK, generates and formats one service, and opens a service-specific pull request only when files changed.

For each changed service it writes a generation log containing the OpenAPI commit SHA, automation commit SHA, target library SHA, project, service, and generation time. This supports provenance analysis across repositories, but the generated SDK repository remains the owner of its release history.

## Release-note tooling

The repository also contains a Factory skill and droid for evidence-backed release notes across all seven languages. The caller supplies a language and optional version range; the droid clones the canonical downstream repository, inventories changes, writes `RELEASE_NOTES.md` and a validation report, and reports success only after validation passes.

These instructions describe a release-analysis workflow, not retained release notes for every downstream SDK. A version-specific query must search the corresponding SDK source and changelog page, then collect a focused supplement or clone the upstream repository when the required code is outside the retained capsule.

## Generic repository release automation

The independently tracked `adyen/release-automation-action` repository provides a reusable composite GitHub Action for semantic release preparation. At `default-branch@9675ced`, it compares the development branch with the current `v<version>` tag, collects merged pull requests, and recommends a patch by default, a minor increment for a `feature` label, or a major increment for `breaking-change`.

The action updates `VERSION` and configured version files, opens a `promote/<develop-branch>` release pull request, can enable GitHub auto-merge, and creates a GitHub release after a merged pull request carrying the `release` label or an explicit manual request. Prerelease mode starts, increments, or removes the configured suffix independently of the normal semantic increment.

This repository is distinct from `adyen-sdk-automation`: it provides generic repository release orchestration, while `adyen-sdk-automation` owns OpenAPI-to-SDK generation and release-note analysis. Its GraphQL comparison is bounded to 100 commits, five associated pull requests per commit, and five labels per pull request, so large histories can require direct upstream inspection. It does not establish downstream SDK behavior, checkout functionality, or merchant eligibility.

At `default-branch@3a1c5cb`, the generic action updates development dependency and override ranges only. Its retained action definition and version-selection implementation are unchanged from `9675ced`. This is not a downstream SDK update.

## Query boundary

- Use this page for generator ownership, supported generation targets, service-version inputs, language-specific generator configuration, CI orchestration, and release-note workflow.
- Use [[adyen-node-api-library]] or [[adyen-php-api-library]] for retained server-SDK runtime behavior.
- Use [[source-github-release-automation-action]] and [[changelog-github-release-automation-action]] for the generic release-action baseline and future commit comparisons.
- Use the corresponding downstream repository history for a language/version comparison; do not treat an automation commit as a downstream package release.
- Use official product documentation and merchant configuration evidence for eligibility and current API guidance.

## Related

- [[source-adyen-docs-development-resources-documentation-tools]] — 2026-09-15 Adyen documentation-access guide for discovery indexes, OpenAPI specifications, Markdown pages, ZIP mirror and update feeds; it links MCP but does not define MCP or generated-SDK runtime behavior.


- [[source-adyen-docs-development-resources-versioning]] — 2026-09-15 Adyen documentation snapshot of new versus classic API change classification and separate server-side library semantic versioning; consult exact API and SDK releases for version-specific behavior.


- [[source-adyen-docs-development-resources-libraries]] — merchant-facing webpage snapshot (2026-09-15) for optional server API libraries, language installation and TEST request examples, and Terminal API cloud/local library choices; version-specific runtime claims remain with downstream SDK sources.


- [[source-github-adyen-sdk-automation]] - cumulative exact-commit source evidence
- [[changelog-github-adyen-sdk-automation]] - commit-qualified automation history
- [[source-github-release-automation-action]] - reusable GitHub release-orchestration action
- [[changelog-github-release-automation-action]] - commit-qualified release-action history
- [[adyen-node-api-library]] - retained Node.js API Library behavior
- [[adyen-php-api-library]] - retained PHP API Library behavior
- [[adyen]] - company and knowledge-status page
