# Rule: Release-tracked GitHub repositories

> Read `rules/github-repos.md` first. This rule applies when `version_strategy` is `monorepo-packages`, `semver-tags`, or `github-release`.

## Identity and policy

Always use package-qualified release identities such as `@paypal/paypal-js@10.0.3`. Never interpret `v10` without identifying the package. One repository may publish independently versioned packages at the same SHA.

An enabled release repository requires package-qualified version tracks and exactly one supported release capsule. Use `npm-tracked-source-v1` for a release-valid NPM workspace. Use `tagged-tree-v1` when one semantic Git tag maps to one package release but the repository does not expose a release-valid NPM workspace.

The tagged adapter does not run package managers or builds and does not fabricate a package manifest. Missing implementation needed by a later approved query must use a supplement.

For `future = "all-stable"`, select every stable release newer than the highest retained version. Do not silently backfill older gaps; use an exact release request or reviewed backfill policy.

Selectors remain major-scoped: `package:example-sdk@2` does not authorize v3
collection. Before a routine `--mode future` check applies these selectors,
inspect remote stable semantic tags for each configured package. A major above
its highest configured major returns `needs_manual_review`, with package-qualified
versions and `manual-review` in the collection index; never report it as
`unchanged`. This guard applies to dry runs too. Prerelease tags and unrelated
package namespaces do not trigger it. Exact historical-release requests remain
available. Review renamed modules, required roots, API files and budgets before
adding a new track. Preserve older tracks and evidence; new-major detection never
collects snapshots, creates ingest work, or approves ingestion by itself.

For an isolated prerelease, use an exact package selector (for example,
`package:braintree-web@4.0.0-alpha.0`) with both `backfill` and `future` set
to `"none"`. Collect it only by exact `--release`. It starts a separate full
baseline, not a stable upgrade. Scheduled checks skip its tag and notes; the pin
does not replace the accepted stable package, advance the comparison base, or
authorize the next stable major.

## Evidence and commands

Each package release links to one exact-SHA snapshot and has its own immutable record:

```text
raw/github/<company>/<repo>/releases/<package-slug>/<version>/<collection-date>/
+-- manifest.json
+-- release-notes.md
```

Package comparisons live at:

```text
tracking/github/repos/<company>/<repo>/comparisons/<package-slug>/<from>--<to>/
```

Use:

```bash
python3 scripts/collect_github_repos.py collect --repo <owner/repo> --release <package@version>
python3 scripts/collect_github_repos.py compare --repo <owner/repo> --from <package@version> --to <package@version>
python3 scripts/collect_github_repos.py collect-ref --repo <owner/repo> --from <full-sha> --to <full-sha>
```

`compare` writes an ad hoc review packet beside the comparison. It does not create or advance a work item.

`collect-ref` is the exception for a reviewed untagged boundary. It records default-branch evidence independently of package release history. The generated index may show this boundary as current queue activity, but an accepted ref boundary must not replace the repository's last accepted package release identity.

For `npm-tracked-source-v1`, this command supports exactly one focus package.
It keeps the versions declared in the two Git trees unchanged; the ending SHA
is an unreleased ref identity, not a fabricated package release. Multi-package
npm boundaries require separate reviewed support.

## Collection procedure

1. Discover configured releases and recheck retained tag SHAs and release-note hashes.
2. Group releases sharing one SHA into one work item with separate `package_changes`.
3. Fetch notes and resolve the bounded capsule before publishing.
4. Publish or reuse the exact-SHA snapshot and immutable release records.
5. Compare each release with its prior selected package release.
6. Build the review packet and stop at `awaiting_approval`.

Changed release notes create a dated immutable revision. Exact note matches reuse accepted evidence.

## Ingest output

Keep package sections and major-version subsections where evidence exists. The changelog maintains separate package timelines and groups releases sharing a SHA as one repository change set. Every entry uses package-qualified from/to identities and links the release record, comparison, snapshot, and exact raw files.
