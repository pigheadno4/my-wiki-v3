# GitHub ingest packet

- Repository: `stripe/stripe-cli`
- Work item: `github-5a683102056b1fc02ac3`
- Snapshot: `raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/manifest.json`
- Recommended mode: `delta`
- Review priority: `normal`

## `stripe-cli`

- Version: `1.55.9` -> `1.55.10`
- Recommendation: `delta` / `normal`
- Unchanged retained files: `123`

### Required reading

- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.10/2026-11-30/manifest.json`
- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.10/2026-11-30/release-notes.md`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/manifest.json`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/files/pkg/config/config.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/files/pkg/login/login.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/files/pkg/login/oauth_device.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/manifest.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.9--1.55.10/comparison.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.9--1.55.10/comparison.md`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.9--1.55.10/diff.patch`

### Upstream changes

- `modified` `pkg/agentsetup/claude.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/agentsetup/claude_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/agentsetup/scanner_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/agent_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/claudecodehint.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/docs/root_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/config/config.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/config/config_test.go`: `intentional-policy-exclusion` (excluded-category:tests)
- `modified` `pkg/config/symlink_test.go`: `intentional-policy-exclusion` (excluded-category:tests)
- `modified` `pkg/login/login.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/login/oauth_device.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/login/oauth_device_test.go`: `intentional-policy-exclusion` (excluded-category:tests)
