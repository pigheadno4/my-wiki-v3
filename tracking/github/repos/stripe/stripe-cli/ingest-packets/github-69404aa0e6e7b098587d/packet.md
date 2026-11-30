# GitHub ingest packet

- Repository: `stripe/stripe-cli`
- Work item: `github-69404aa0e6e7b098587d`
- Snapshot: `raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/manifest.json`
- Recommended mode: `delta`
- Review priority: `normal`

## `stripe-cli`

- Version: `1.55.3` -> `1.55.4`
- Recommendation: `delta` / `normal`
- Unchanged retained files: `122`

### Required reading

- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.4/2026-11-30/manifest.json`
- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.4/2026-11-30/release-notes.md`
- `raw/github/stripe/stripe-cli/snapshots/2026-10-30-b93a4f3/manifest.json`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/files/pkg/cmd/whoami.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/files/pkg/proxy/events_list.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/files/pkg/requests/network_business_profile.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/files/pkg/requests/stripe_version_header.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/manifest.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.3--1.55.4/comparison.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.3--1.55.4/comparison.md`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.3--1.55.4/diff.patch`

### Upstream changes

- `modified` `api/openapi-spec/spec3.cli.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `api/openapi-spec/spec3.cli.preview.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/resources/resources_gen.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/resources/specs_gen.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/whoami.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/cmd/whoami_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/proxy/events_list.go`: `retained-evidence` (snapshot-file)
- `added` `pkg/requests/network_business_profile.go`: `retained-evidence` (snapshot-file)
- `added` `pkg/requests/network_business_profile_test.go`: `intentional-policy-exclusion` (excluded-category:tests)
- `modified` `pkg/requests/stripe_version_header.go`: `retained-evidence` (snapshot-file)
