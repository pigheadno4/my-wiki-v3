# GitHub ingest packet

- Repository: `stripe/stripe-cli`
- Work item: `github-6b2a64c2083e170edb39`
- Snapshot: `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2a0f453/manifest.json`
- Recommended mode: `delta`
- Review priority: `normal`

## `stripe-cli`

- Version: `1.55.6` -> `1.55.7`
- Recommendation: `delta` / `normal`
- Unchanged retained files: `125`

### Required reading

- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.7/2026-11-30/manifest.json`
- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.7/2026-11-30/release-notes.md`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2a0f453/files/pkg/stripe/analytics_telemetry.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-2a0f453/manifest.json`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-3292c33/manifest.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.6--1.55.7/comparison.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.6--1.55.7/comparison.md`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.6--1.55.7/diff.patch`

### Upstream changes

- `modified` `.github/workflows/release.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.github/workflows/test-snapshot.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.goreleaser/linux.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.goreleaser/mac.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `.goreleaser/windows.yml`: `intentional-policy-exclusion` (outside-capsule-policy)
- `added` `docs/release-signing.md`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/autoupdate/checker.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/autoupdate/checker_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `added` `pkg/autoupdate/release-key.pub`: `intentional-policy-exclusion` (outside-capsule-policy)
- `added` `pkg/autoupdate/signature.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `added` `pkg/autoupdate/signature_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/autoupdate/telemetry.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/autoupdate/updater.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/autoupdate/updater_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `added` `pkg/autoupdate/version_policy_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `added` `pkg/cmd/internal/pluginlogin/pluginlogin.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/plugin/install.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/plugin/install_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/pluginhints/pluginhints.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/pluginhints/pluginhints_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/plugins/utilities.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/plugins/utilities_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/stripe/analytics_telemetry.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/stripe/analytics_telemetry_test.go`: `intentional-policy-exclusion` (excluded-category:tests)
- `modified` `scripts/install-test.sh`: `intentional-policy-exclusion` (outside-capsule-policy)
- `added` `scripts/sign-release-checksums/main.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `added` `scripts/sign-release-checksums/main_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
