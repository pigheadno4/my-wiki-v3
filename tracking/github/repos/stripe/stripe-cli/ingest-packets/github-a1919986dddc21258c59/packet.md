# GitHub ingest packet

- Repository: `stripe/stripe-cli`
- Work item: `github-a1919986dddc21258c59`
- Snapshot: `raw/github/stripe/stripe-cli/snapshots/2026-11-30-78a032f/manifest.json`
- Recommended mode: `delta`
- Review priority: `normal`

## `stripe-cli`

- Version: `1.55.11` -> `1.55.12`
- Recommendation: `delta` / `normal`
- Unchanged retained files: `124`

### Required reading

- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.12/2026-11-30/manifest.json`
- `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.12/2026-11-30/release-notes.md`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-78a032f/files/pkg/cmd/root.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-78a032f/files/pkg/requests/plugin.go`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-78a032f/manifest.json`
- `raw/github/stripe/stripe-cli/snapshots/2026-11-30-f3ea38a/manifest.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.11--1.55.12/comparison.json`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.11--1.55.12/comparison.md`
- `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.11--1.55.12/diff.patch`

### Upstream changes

- `deleted` `pkg/cmd/resource/databases.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/databases_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/testdata/database-api/DELETE_v2_data_databases_db_1XyZ2aBcDeFgHiJkLmN8pQr.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/testdata/database-api/DELETE_v2_data_databases_db_1XyZ2aBcDeFgHiJkLmN8pQr_users_dbuser_1JqM7xBcDeFgHiJkLmN8pQrS.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/testdata/database-api/GET_v2_data_databases.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/testdata/database-api/GET_v2_data_databases_db_1XyZ2aBcDeFgHiJkLmN8pQr.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/testdata/database-api/GET_v2_data_databases_db_1XyZ2aBcDeFgHiJkLmN8pQr_users.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/testdata/database-api/GET_v2_data_databases_db_1XyZ2aBcDeFgHiJkLmN8pQr_users_dbuser_1JqM7xBcDeFgHiJkLmN8pQrS.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/testdata/database-api/POST_v2_data_databases.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `deleted` `pkg/cmd/resource/testdata/database-api/POST_v2_data_databases_db_1XyZ2aBcDeFgHiJkLmN8pQr_users.json`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/resources_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/cmd/root.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/cmd/root_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/plugins/plugin.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/plugins/utilities.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/plugins/utilities_test.go`: `intentional-policy-exclusion` (outside-capsule-policy)
- `modified` `pkg/requests/plugin.go`: `retained-evidence` (snapshot-file)
- `modified` `pkg/requests/plugin_test.go`: `intentional-policy-exclusion` (excluded-category:tests)
