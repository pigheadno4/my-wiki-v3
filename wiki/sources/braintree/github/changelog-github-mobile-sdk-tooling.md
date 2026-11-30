---
title: "GitHub changelog: braintree/mobile-sdk-tooling"
type: source
date_ingested: 2026-08-27
date_updated: 2026-11-30
original_format: github-repo
raw_files:
  - "github/braintree/mobile-sdk-tooling/snapshots/2026-11-30-42661bf/manifest.json"
  - "github/braintree/mobile-sdk-tooling/snapshots/2026-08-27-a3b0ffe/manifest.json"
tags: [braintree, mobile-sdk, developer-tooling, github-actions, changelog, github-repository]
---

## Overview

Commit-qualified history for `braintree/mobile-sdk-tooling`. Cumulative operational knowledge belongs in [[source-github-mobile-sdk-tooling]] and the linked immutable snapshot.

## `default-branch@42661bf` (delta ingested 2026-11-30)

`main`: `a3b0ffe7931cde179f8b0dfdd5162979adf81683` to `42661bf6d757f224d32abab288f4c1fdddda2cdb`. Only the PR review digest workflow changed; README and schedule are unchanged.

**Changes:** Slack entries move from repository and inner-source groups to Assigned Reviewer, Ready for Second Review, and Ready to Merge, sorted within each section by creation time. Routing uses zero, one, or at least two counted approvals, with `CLEAN` additionally required for the last bucket. The stale-activity threshold and inner-source weekday gate are removed. The inner-source tech-lead gate remains.

**Impact:** Fully approved but non-`CLEAN` PRs no longer qualify for the digest, so an all-clear message is not a merge or release readiness signal. This is review tooling, not mobile SDK behavior. Approved focused reading covered both workflows and the comparison; snapshot hashes were verified. The workflow was not run.

- [Snapshot](../../../../raw/github/braintree/mobile-sdk-tooling/snapshots/2026-11-30-42661bf/manifest.json), [workflow](../../../../raw/github/braintree/mobile-sdk-tooling/snapshots/2026-11-30-42661bf/files/.github/workflows/pr-review-digest.yml), [comparison](../../../../tracking/github/repos/braintree/mobile-sdk-tooling/comparisons/default-branch/a3b0ffe--42661bf/comparison.json), and [patch](../../../../tracking/github/repos/braintree/mobile-sdk-tooling/comparisons/default-branch/a3b0ffe--42661bf/diff.patch)

## `default-branch@a3b0ffe` (2026-07-22)

| Ref | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `main` | Initial baseline | `default-branch@a3b0ffe` | `a3b0ffe7931cde179f8b0dfdd5162979adf81683` | Full |

**Retained baseline:** A weekday, manually dispatchable GitHub Actions workflow authenticates as an organization-scoped GitHub App, scans configured repositories, reduces full pull-request review history to each reviewer's latest decisive state, and posts actionable review digests to Slack.

**Routing behavior:** Draft pull requests are excluded. Inner-source pull requests are restricted to Tuesday and Thursday, and those still carrying `tech lead review required` are hidden. Relevant unresolved change requests suppress an entry unless a newer commit exists.

**Attention criteria:** The digest surfaces fewer than two counted approvals, a `CLEAN` merge state, or two or more approvals with inactivity beyond the configured threshold. Individual CODEOWNER approvals count when individual owners are discovered; otherwise all approvals count.

**Operational impact:** Mobile SDK teams can share one review-reminder workflow across a configured repository list. Adoption requires GitHub App credentials and installation, Actions variables, a Slack webhook, and a compatible Slack Workflow payload.

**Limitations:** The initial baseline has a 100-open-pull-request cap per repository, manually maintained Central-time cron offsets, team-CODEOWNER resolution gaps, and Ubuntu/GNU shell dependencies. It does not prove SDK behavior, release status, or payment capabilities.

**Evidence boundary:** This is the first retained exact-SHA baseline, so no prior snapshot comparison exists. Future entries must describe only exact commit-to-commit differences and preserve cumulative findings in the source page.

**Evidence:**

- Snapshot manifest: `raw/github/braintree/mobile-sdk-tooling/snapshots/2026-08-27-a3b0ffe/manifest.json`
- Workflow: `raw/github/braintree/mobile-sdk-tooling/snapshots/2026-08-27-a3b0ffe/files/.github/workflows/pr-review-digest.yml`
- README: `raw/github/braintree/mobile-sdk-tooling/snapshots/2026-08-27-a3b0ffe/files/README.md`
