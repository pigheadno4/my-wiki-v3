# GitHub ingest packet

- Repository: `stripe/stripe-cli`
- Work item: `github-d5fd3cab85cd7cd72e5e`
- Snapshot: `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/manifest.json`
- Recommended mode: `delta`
- Review priority: `normal`

## `stripe-cli`

- Version: `1.55.8` -> `1.55.9`
- Recommendation: `delta` / `normal`
- Unchanged retained files: `120`

### Required reading

- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.9/2026-11-30/manifest.json`
- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.9/2026-11-30/release-notes.md`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/README.md`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/go.mod`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/pkg/fixtures/fixtures.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/pkg/login/oauth_accounts.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/pkg/stripe/client.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/pkg/stripe/url.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/manifest.json`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-fe27604/manifest.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.8--1.55.9/comparison.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.8--1.55.9/comparison.md`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.8--1.55.9/diff.patch`

### Upstream changes

- `modified` `.github/workflows/autoupgrade-test.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.github/workflows/canary-test.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.github/workflows/data-analytics-canary.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.github/workflows/release.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.github/workflows/sync-openapi-artifacts.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.github/workflows/test-snapshot.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.github/workflows/test.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `Makefile`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `README.md`: `retained-evidence` (snapshot-file)
- `added` `canary/daemon_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `canary/testutil/runner.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `go.mod`: `retained-evidence` (snapshot-file)
- `modified` `pkg/cmd/daemon.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/fixtures/fixtures.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/fixtures/fixtures_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/login/oauth_accounts.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/login/switch_context_test.go`: `intentional-policy-exclusion` (excluded-category:tests)
- `modified` `pkg/rpcservice/middleware.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/rpcservice/middleware_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/rpcservice/rpc_service.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/rpcservice/rpc_service_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/rpcservice/trigger_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/sandbox/management_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/stripe/client.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/stripe/url.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/stripe/url_test.go`: `intentional-policy-exclusion` (excluded-category:tests)
