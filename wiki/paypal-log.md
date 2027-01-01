---
title: "PayPal Collection and Ingest Log"
type: log
tags: [paypal, github-repository, operations]
---

> PayPal-specific collection and ingest history. The root [[log]] keeps a concise cross-provider chronology.

## [2027-01-01] ingest | PayPal limited-release payment methods

Reviewed the January 1 Markdown collection and added 15 [[paypal-klarna|Klarna]], 3 [[paypal-afterpay|Afterpay]] and 9 [[paypal-zip|Zip]] sources. The other 17 pages remain in the collection. The PayPal company source count increased from 416 to 443.

- [[source-paypal-portal-klarna-overview]] — Klarna through PayPal covers deferred payment choices, merchant eligibility, capture and the refund window.
- [[source-paypal-portal-klarna-supported-countries-payment-options]] — Klarna merchant locations, buyer options and transaction limits are separate checks.
- [[source-paypal-portal-klarna-legal-privacy-requirements]] — Klarna disclosures cover checkout data and both order and shipping emails.
- [[source-paypal-portal-klarna-set-up]] — Klarna setup covers Expanded Checkout, dashboard activation and Partner Referrals v2.
- [[source-paypal-portal-klarna-create-order]] — Klarna order creation combines the choice of authorization timing with the timing of payment-source submission.
- [[source-paypal-portal-klarna-create-order-auto-authorization]] — Klarna automatic authorization on approval still needs a separate capture by authorization ID.
- [[source-paypal-portal-klarna-create-order-manual-authorization]] — Klarna manual authorization separates buyer approval, the authorize call and capture.
- [[source-paypal-portal-klarna-redirect-buyer]] — Klarna buyer redirects distinguish approval, cancellation and the next authorization step.
- [[source-paypal-portal-klarna-authorize-payment]] — Klarna manual authorization returns an order ID and a distinct authorization for capture.
- [[source-paypal-portal-klarna-capture-payment]] — Klarna capture supports partial shipments within the authorization amount and a 28-day window.
- [[source-paypal-portal-klarna-track-payment-status]] — Klarna payment reconciliation uses verified capture webhooks and a fallback order lookup.
- [[source-paypal-portal-klarna-handle-errors]] — Klarna errors distinguish order declines, capture denials and approval reversals.
- [[source-paypal-portal-klarna-reauthorize-order]] — Klarna renewal resets the default 28-day clock and issues a fresh authorization ID.
- [[source-paypal-portal-klarna-manage-refunds]] — Klarna full and partial refunds use the capture ID and a per-capture ceiling.
- [[source-paypal-portal-klarna-handle-disputes]] — Klarna disputes have five- or ten-calendar-day response periods depending on the claim.
- [[source-paypal-portal-afterpay]] — Afterpay covers UK and US installment payments, automatic capture and a 120-day refund window.
- [[source-paypal-portal-afterpay-orders-api]] — Afterpay Orders v2 requires an invoice ID, automatic capture settings and verified, deduplicated webhooks.
- [[source-paypal-portal-afterpay-js-sdk]] — Afterpay SDK v6 hosts the name field, opens a popup and leaves capture to PayPal.
- [[source-paypal-portal-zip-overview]] — Zip through PayPal covers US and Australian buyers, capture on approval and T+3 settlement.
- [[source-paypal-portal-zip-supported-countries-payment-options]] — Zip product tables distinguish US transaction limits from Australian credit limits and category restrictions.
- [[source-paypal-portal-zip-set-up]] — Zip activation covers merchant eligibility, sandbox and live webhooks and Partner Referrals v2.
- [[source-paypal-portal-zip-create-order]] — Zip order creation requires a phone number, invoice ID and explicit capture-on-approval setting.
- [[source-paypal-portal-zip-redirect-buyer]] — Zip buyer sessions expire after 10 minutes in the US and 168 hours in Australia.
- [[source-paypal-portal-zip-track-payment-status]] — Zip reconciliation distinguishes order completion, capture success and capture denial.
- [[source-paypal-portal-zip-handle-errors]] — Zip errors separate capture denial from order decline and session expiry.
- [[source-paypal-portal-zip-error-codes]] — Zip cancellation codes identify missing fields, seller setup, amount limits and session timeout.
- [[source-paypal-portal-zip-manage-refunds]] — Zip supports full and multiple partial refunds without a stated time limit and confirms each by webhook.

## [2027-01-01] lint | Limited-release payment methods

Verified all 27 source-to-raw links and their evidence, three diagrams, the country and product tables, the Zip category and error lists and 15 catalog searches. Flagged conflicts in the Klarna guides and scoped older refund comparisons in [[paypal-apm]], [[source-paypal-apm-swish]], [[source-paypal-apm-trustly]] and [[source-paypal-apm-overview]]. The full validator returned the same 11 earlier findings. [Quality report](../tracking/ingest/paypal-new/2027-01-01-limited-release-apms/quality.md)

## [2026-12-31] ingest | PayPal Developer CLI `default-branch@2124108`

- Registered `paypal/developer-cli` as a Tier 2 monthly commit-tracked repository. The [main snapshot](../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/manifest.json) is a baseline of public assets, not a CLI release. Classified the two scaffold configuration files for this source only and regenerated the packet without changing the snapshot.
- Full ingest [github-daee4ad4367b57c6ab53](../tracking/github/repos/paypal/developer-cli/ingest-packets/github-daee4ad4367b57c6ab53/packet.md) with focused reading. Read all 51 retained files, including 30 event templates. Verified Git blobs, hashes and generated inventories mechanically and read relevant shared wiki sections. Checked the asset tree at `642756c` and the sample pin `92f7a09` against the wiki sample `54e132e`. No CLI, webhook or payment execution.
- Added [[source-github-developer-cli]], [[changelog-github-developer-cli]] and [[paypal-developer-cli]]. Recorded the local verification discrepancy on [[source-github-ai-toolkit]]. Updated [[paypal-ai-toolkit]], [[ai-developer-tools]], [[paypal-vault]], [[paypal]] and [[paypal-index]].

## [2026-12-31] ingest | PayPal RulesHub `default-branch@f46b10a`

- Registered `paypal/ruleshub` as Tier 2 monthly developer tooling. The [main snapshot](../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/manifest.json) is a commit baseline, not a tagged `1.0.0` release.
- Full ingest [github-0d144f56140f690dbe01](../tracking/github/repos/paypal/ruleshub/ingest-packets/github-0d144f56140f690dbe01/packet.md) with focused reading. Read all 193 retained files: seven pack instructions, 83 mappings, 98 JavaScript-folder examples and references, and five repository files. Checked Git blobs, hashes and generated inventories mechanically and reviewed the relevant shared sections. No installer, SDK or payment execution.
- Added [[source-github-ruleshub]], [[changelog-github-ruleshub]] and [[paypal-ruleshub]]. Flagged conflicting guidance on [[source-github-ai-toolkit]], [[source-github-paypal-js]] and [[source-github-v6-web-sdk-sample-integration]] without changing their ingest dates. Updated [[ai-developer-tools]], [[paypal-ai-toolkit]], [[paypal-web-sdk]], [[paypal-checkout]], [[paypal-vault]], [[paypal-fastlane]], [[paypal]] and [[paypal-index]]. The company lists 415 summaries, excluding changelogs.

## [2026-12-31] ingest | PayPal AI Toolkit `default-branch@89ac03f`

- Added `paypal/AI-Toolkit` as Tier 2 monthly developer tooling. Collected [main at 89ac03f](../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/manifest.json) as an unreleased baseline, not a `1.2.0` release. The collector recognizes the three root plugin descriptors and the hook configuration.
- Full ingest [github-14aa5db61af2c1acbcf5](../tracking/github/repos/paypal/ai-toolkit/ingest-packets/github-14aa5db61af2c1acbcf5/packet.md) with focused reading: read all 38 retained files, checked their Git blobs and hashes, verified the generated inventories and reviewed the relevant company, index and log sections. No plugin or sandbox execution.
- Added [[source-github-ai-toolkit]], [[changelog-github-ai-toolkit]] and [[paypal-ai-toolkit]]. Updated [[ai-developer-tools]], [[paypal-checkout]] and [[paypal-fastlane]]. Flagged the funding-helper discrepancy on [[source-paypal-javascript-sdk-reference]]. Updated [[paypal]] and [[paypal-index]]: 414 summaries, with changelogs counted separately.

## [2026-12-30] ingest | Direct PayPal v6 sample `54e132e`

- Focused delta `github-461d3f52e4a4e97b6c5d` on `main`, [`a8cdccf` to `54e132e`](../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a8cdccf--54e132e/comparison.json). Read all 14 current guides, the 12 prior versions, affected demo code and cumulative history. Verified both snapshot inventories, all 658 file hashes, the packet and patch. Reviewed relevant shared sections. No change to runnable code or dependencies.
- Added setup and go-live guidance. Recorded the difference between capture status and HTTP success, server-side vault storage versus the local ID handoff, and the Credit save-session omission. No new returning-buyer flow or demonstrated SDK removal.
- Updated [[source-github-v6-web-sdk-sample-integration]], [[changelog-github-v6-web-sdk-sample-integration]], [[paypal-checkout]], [[paypal-vault]], [[paypal]] and [[paypal-index]]. Preserved dated evidence and source count. No live payment test.

## [2026-12-30] ingest | paypal/paypal-sdk-logos `@paypal/sdk-logos@2.3.8`

- Delta `github-04782f86d7f7d050ba5a` on `main` from `4c39c1e` to `49d83f9` (December 10). Reviewed the [comparison](../tracking/github/repos/paypal/paypal-sdk-logos/comparisons/default-branch/4c39c1e--49d83f9/comparison.json), all three changed files and cumulative source and changelog. Verified both 105-file snapshots by hash; 102 retained files were unchanged.
- Included the [2.3.7 supplement](../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-4c39c1e-8803ace0/manifest.json) as prior evidence and the [2.3.8 supplement](../raw/github/paypal/paypal-sdk-logos/supplements/2026-12-30-49d83f9-eb37657d/manifest.json) as the [current attachment](../tracking/github/repos/paypal/paypal-sdk-logos/evidence-attachments/github-04782f86d7f7d050ba5a/attachment.json). Focused reading: checked generated inventories and both bundles mechanically, read both entry points and all eight monogram SVGs, and reviewed the affected renderer and relevant shared-page sections.
- Source CDN `2.3.7` to `2.3.8` differs from the compiled default import's `2.3.6` to `2.3.7`. Only the CDN digit changed in the bundle. The four external PP variants have a tighter crop; inline rendering did not change. No live CDN or checkout test.
- Updated [[source-github-paypal-sdk-logos]], [[changelog-github-paypal-sdk-logos]], [[paypal]] and [[paypal-index]]. Preserved prior history and source count. No payment concept, eligibility or cross-provider comparison changed.

## [2026-12-28] ingest | paypal/paypal-rest-api-specifications `default-branch@1d6f9b9`

- Delta `github-0556afcfe650aa6a444a` from `90e8041` to `1d6f9b9` on `main`. Read both READMEs, the comparison and cumulative history. Verified both manifests and all retained files by hash. Only the README changed; all 13 OpenAPI specifications are unchanged.
- PayPal directs readers to the [Developer Portal](https://developer.paypal.com/api/rest/) for current REST contracts. Use [[source-github-paypal-rest-api-specifications]] for historical schemas and [[changelog-github-paypal-rest-api-specifications]] for the exact comparison. No API or SDK release is implied.
- Updated [[paypal-checkout]], [[paypal-vault]] and the company and catalog entries. Qualified the links in [[source-github-postman-collections]] and [[source-paypal-rest-api-get-started]] without changing their ingest dates. PayPal source count unchanged.

## [2026-12-27] ingest | PayPal developer portal P04

Added 63 reviewed sources across 15 topics including [[paypal-commerce-cart]], SDK migration, checkout, vaulting, subscriptions, payouts and platforms. Compared 16 related July routes with the December 26, 2026 guides. See [[paypal-index]].

## [2026-12-27] ingest | PayPal developer portal P03

Added 84 reviewed sources for 28 payment methods under [[paypal-apm]]. The December 26, 2026 guides cover eligibility, client and server integrations and Pay Upon Invoice risk checks. Compared one earlier BLIK version and six related July guides at other URLs. See [[paypal-index]].

## [2026-12-27] ingest | PayPal developer portal P02

Compared the July 15 and December 26 captures of 48 updated portal guides. Added 48 reviewed sources and 0 direct reference routes in [[paypal-index]]. New topics cover [[paypal-order-tracking]], [[paypal-partner-reports]], [[paypal-reports]] and [[paypal-reconciliation]]. Earlier PayPal documentation and repository evidence remain separate.

## [2026-12-27] ingest | PayPal Messaging Components `95a481d` (unreleased)

Focused delta `github-778e7166ff88660a4341`, `develop` from `0fc759a` to `95a481d`. Read both German-market offer templates, `locale.js` and `Calculator.jsx` against the prior files; verified 723 unchanged files. Recorded the net credit amount labels and Backspace handling for currency suffixes in [[paypal-pay-later]], [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]]. Tagged `1.101.0`, prior checkpoints and source count unchanged.

## [2026-12-27] ingest | PayPal developer portal P01

Compared the July 15 and December 26 captures of 53 updated portal guides. Added 52 independently reviewed sources and one direct checkout directory in [[paypal-index]]. New topics cover [[paypal-web-sdk]], [[paypal-platforms]], [[paypal-embedded-integration]] and [[paypal-developer-integration]]. Kept the earlier PayPal documentation and repository evidence separate.

## [2026-12-27] ingest | PayPal SDK Client `@paypal/sdk-client@4.0.206`

Full independent baseline `github-d527760f862a53243c37`, tag `v4.0.206` at `b9b0c65`. Read all 42 assigned paths, verified 39 retained files and recorded the absent release notes. Added [[source-github-paypal-sdk-client]] and [[changelog-github-paypal-sdk-client]] (two new source pages, company count 177 to 179). Updated [[paypal-checkout]] and [[paypal-vault]] with conditional v6 aliasing, token precedence and customer-ID limits. Flagged the README/export casing mismatch. No prior SDK Client comparison, assembly history rewrite or deployment claim.

## [2026-12-27] ingest | PayPal SDK Release `default-branch@811d1b3` (unreleased)

Approved focused delta `github-97399660d47e3ebdc664` from `546918e`: SDK Client `4.0.205` -> `4.0.206`. Checkout Components stays at `5.0.442`, Messaging at `1.101.0`. Verified both eleven-file snapshots; the lockfile is outside scope. Preserved the tagged `5.0.588` assembly and earlier history. See [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]] and [[paypal-checkout]].

## [2026-12-21] ingest | Braintree v6 sample `cd61bc4`

Approved full additive ingest with focused reading, `github-a9d9bde9cffe8dc1d5c1`, `06bc2de` to `cd61bc4`. The React wrapper moves to `^11.0.0` and root imports. The Braintree flows still tokenize approval for server sale or save, unlike direct PayPal's order and setup-token callbacks. Recorded stale README versions and the unchecked vault-only confirmation. Preserved the two earlier checkpoints and their supplements. See [[source-github-v6-web-sdk-with-braintree-sdk-sample-integration]], [[changelog-github-v6-web-sdk-with-braintree-sdk-sample-integration]] and [[paypal-braintree-integration]].

## [2026-12-19] ingest | Checkout Components `4d94f89` (unreleased)

Approved focused delta `github-fdcd441407a41906f0c2`: saved-payment-methods iframe height becomes 100%; unchanged release-specific files remain in earlier evidence. Tagged `5.0.442` and prior history preserved. No callback or vault API change. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

## [2026-12-19] ingest | Direct PayPal v6 sample `a8cdccf`

Approved focused full additive ingest `github-9501544462f2ba134f6e`: twelve guides, callback-based order/setup-token creation, root imports, local-method samples and backend validation refactor. Preserved prior promise/eager-token patterns and all historical evidence. See [[source-github-v6-web-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-sample-integration]].

## [2026-12-17] ingest | PayPal JS core `12.0.0` and React `11.0.0`

Approved focused full additive ingest `github-9cdbc1428b0c14c7ba10` at `9ff5746`. Both roots move to v6, v5 uses `/sdk-v5`, React server utilities move to `/server`, and core narrows pending DOM script reuse. Venmo save-payment import migration only; all earlier history preserved. See [[source-github-paypal-js]] and [[changelog-github-paypal-js]].

## [2026-12-13] ingest | PayPal iOS `default-branch@ad5a8a8` (unreleased)

Approved full additive ingest `github-69277523fe15b98c6e97` with focused reading and all seven exact-SHA supplements. Dedicated one-time Venmo guide and embedded demo refactor; no SDK API change or new tagged release. Preserved `3.2.0` and all earlier history. See [[source-github-paypal-ios]] and [[changelog-github-paypal-ios]].

## [2026-12-13] ingest | Messaging `default-branch@0fc759a` (unreleased)

Approved focused delta `github-bb4141d93c0a45a40c0c`: mixed-APR fallback, inline Spending Power card and US content wording. Included both exact-SHA supplements and all 18 changed content files. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

## [2026-12-13] ingest | PayPal SDK Release `default-branch@546918e` (unreleased)

Approved focused delta `github-eab22f8700f44b9ad883`: Checkout Components pin `5.0.440` -> `5.0.442` in the unreleased manifest. The tagged assembly and all earlier history remain unchanged. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

## [2026-12-13] ingest | Direct v6 samples `default-branch@b724ff9`

Dependency-only delta `github-ea8bf46512e444dd845d`: core loader, React wrapper and Zod version ranges. All prior sample history preserved. See [[changelog-github-v6-web-sdk-sample-integration]].

## [2026-12-12] ingest | PayPal Checkout Components `5.0.442`

Focused delta `github-188fa6aca99bd9626cea`: splits stable and alpha npm publishing and adopts trusted publishing. No authored checkout runtime changes. See [[changelog-github-paypal-checkout-components]].

## [2026-12-12] ingest | PayPal Checkout Components `5.0.441`

Focused delta `github-56161f716353751f6a01`: forwards internal Card Fields cookie settings to child frames. Prior history preserved. See [[changelog-github-paypal-checkout-components]].

## [2026-12-12] ingest | PayPal JS core `11.3.1` and React `10.6.2`

Approved focused delta `github-9d06c2ccbc41c20b3e5e` at `7ffa7e5`: strict v6 declaration checks, React 19 JSX compatibility, and the dedicated PayPal Credit save-payment factory. Preserved earlier history and source count. See [[source-github-paypal-js]] and [[changelog-github-paypal-js]].

## [2026-11-30] ingest | Direct v6 samples `default-branch@8c60d0d`

Approved focused delta `github-46ae892976299d9f4d10`: Nequi and PSE reject blank Address Line 2 in their HTML samples before order creation. Both versions of the two changed files were read; 314 unchanged retained files verified. Preserved all prior history and source count. See [[source-github-v6-web-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-sample-integration]].

## [2026-11-29] ingest | Messaging unreleased `default-branch@8ebcac2`

Focused delta `github-108f7a1c9071b4244e74` from `b0a201e`: six modified source files and 720 unchanged retained paths. Recorded message-refresh context, UK layout rules and the v2 logo markup. The six retained changes were reviewed; 26 upstream test-only changes remain excluded. Stable `1.101.0`, earlier history and source count preserved. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

## [2026-11-19] ingest | PayPal SDK Release `5.0.588`

Checkout Components advances from `5.0.439` to exactly `5.0.440`; the other 11 direct pins are unchanged. The independently ingested component tag reverts the temporary buyer-IP masking signal and retains the protected Hosted Buttons fix. Serial focused delta; older assembly history preserved. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No deployment test or publication.

## [2026-11-19] ingest | PayPal SDK Release `5.0.587`

Checkout Components advances from `5.0.438` to `5.0.439`; the other 11 direct pins are unchanged. The independently ingested component tag contains the protected Hosted Buttons helper fix and the temporary buyer-IP masking signal. Serial focused delta; older assembly history preserved. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No deployment test or publication.

## [2026-11-19] ingest | PayPal SDK Release `5.0.586`

Version-only retained change; all 12 direct dependency pins are unchanged, including Checkout Components `5.0.438`. Serial focused delta; older assembly history preserved. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No deployment test or publication.

## [2026-11-19] ingest | Checkout Components `5.0.440`

Reverts the 5.0.439 masking signal and interaction relay while retaining the protected Hosted Buttons export. Delta ingest with focused reading; prior history retained. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. No build, runtime test or publication.

## [2026-11-19] ingest | Checkout Components `5.0.439`

Tagged release carries the protected Hosted Buttons helper and pre-interaction masking metadata across checkout components. Full additive ingest with focused reading; prior history retained. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. No build, runtime test or publication.

## [2026-11-15] ingest | PayPal iOS `3.2.0`

- User-approved full additive item `github-a24ad729631b9a2aa48d`, SHA `7eb8f7b7f9162e8f8114abae7f5dba9b525eae64`, including ten-file exact-SHA supplement. Explicit focused-reading approval covers changed retained implementation, new changelog entries, all ten supplements, affected prior code, release notes/comparison and cumulative source/changelog; 144 unchanged files and generated inventories/history checked mechanically, shared pages by relevant section. Full mode retained.
- Adds native VenmoPayments callback/async APIs, OS HTTPS app/browser handling, return parsing and embedded SwiftUI server-create/approve/server-complete demo. iOS successful launch is not completion; no return gives no automatic callback/timeout. URL/order validation, single-pending-flow, unused-request-contract and separate server-finalization cautions recorded. Shared event-state snapshots, URL telemetry and concurrency annotations are source evidence, not tested runtime outcomes.
- SDK, Checkout and Vault concepts updated first, then source/changelog, company/catalog and logs. All prior v1/v2/3.0/3.1 histories, raw entries and warnings retained. No new source/concept/comparison; company source_count unchanged at 177. Original raw snapshots, packets, registry and later main guides unchanged. Review: `tracking/github/repos/paypal/paypal-ios/ingest-review-a24ad729-2026-11-15.md`.
- No upstream build/test, device/browser/payment execution, commit or push. Validate this item before lifecycle completion; publication requires separate approval.
- Scoped close: seven typed pages, catalog uniqueness, evidence links, five quote locators, all 334 file hashes/sizes/blob IDs, attachment identity and historical section/raw preservation pass. Global validation retains the same 13 unrelated errors, none for PayPal iOS. Item completed ingested in full mode; accepted 3.2.0, zero pending, next action wait. Next: share findings and await scoped commit/push approval.

## [2026-11-15] ingest | PayPal Android `3.2.0`

- Approved full additive item `github-71f2e4bd6e83f068dc81`, SHA `c5a36f034b0429b5c833b9e98ff24ef0ce52bd55`, after `3.1.0`, including ten-file immutable supplement. User approved focused reading: all 28 changed/new retained files, ten supplements, affected prior code, complete release notes/changelog, comparison and cumulative wiki source/changelog read; 254 unchanged files/inventories checked mechanically and shared pages read by relevant section. Full mode is not changed to delta; effective list has 303 paths, not a whole-repository semantic read.
- Adds separate Venmo client, Custom Tab launch, typed return parsing, exact environment mappings and embedded three-step demo. Launch/parsed success is not capture; no local finish-origin/order correlation, NoResult wording mismatch and configuration-exception boundaries preserved. New PayPal launch/return URL telemetry and nullable client-config response also recorded. No merchant enablement, iOS/React parity or live payment claim.
- Existing Android SDK and Checkout concepts updated first, then additive source/changelog, company/catalog and logs. All v1/v2/3.0/3.1 history, raw entries and prior warnings preserved; no new source/concept or cross-company comparison, source_count remains 177. Future registry scope unchanged. Review: `tracking/github/repos/paypal/paypal-android/ingest-review-71f2e4bd-2026-11-15.md`.
- Validate this single item before completion. No upstream build/test, device/browser/payment execution, commit or push; publication requires separate approval.
- Scoped close: five typed pages, whitespace, all 569 file hashes/sizes/blob IDs, packet/release/comparison/attachment integrity, five located quotes, local links, historical body/raw preservation and catalog uniqueness pass. Item completed `ingested` in full mode; accepted release 3.2.0, next action wait, zero pending items. Global validation retains the same 13 unrelated historical errors, none for PayPal Android. Next: report findings and await scoped commit/push approval.

## [2026-11-09] ingest | Checkout Components unreleased `f2c422a`

- Approved focused-reading delta `github-9a387d85474ea0fe16cd`, exact boundary `dcd6abfc340371666a0428d7292a2cab32c2bbca` to `f2c422afd638eb3f7e4c8a46b3a998ddbad0fc75`. Complete changed source, affected prior code/helper, assigned prior Vite configuration, packets/comparison and cumulative source/changelog read; five located grounding excerpts extracted before concept-first edits. Manifests mechanically verified and shared pages read by relevant section under the explicit approval.
- Hosted Buttons adds the existing `allowIframe` protected export; helper remains PayPal-domain-only. Internal missing-export repair, not a new merchant/React/v6 API or arbitrary-origin iframe permission. Accepted release stays `5.0.438`; independent loader/assembly history not advanced. No upstream tests, browser/payment execution or hosted-rollout proof.
- All 427 prior/current file sizes/SHA-256/Git blob IDs and packet/comparison hashes pass; 212 common files unchanged, one implementation changed. Packet's prior-only `vite.config.js` is unchanged upstream with identical blob ID, not deleted. Prior fork-pool evidence and all earlier release/ref sections, warnings and raw references preserved. Two added tests disposed as policy-excluded.
- Existing Checkout concept first, additive source/changelog, company/provider catalog and logs. No new source/concept/comparison; source_count remains 177. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-9a387d85-2026-11-09.md`. Validate this single item before closing; commit/push requires separate approval.
- Scoped close: all four typed pages, whitespace, evidence hashes, five quote locators, local links, historical body/raw preservation and catalog uniqueness pass. Item completed `ingested`; zero pending items. Global collection validation retains only the same 13 unrelated historical errors, none for Checkout Components. Next: share findings and await scoped commit/push approval.

## [2026-11-03] ingest | Direct v6 samples `default-branch@c4333b4`

- Approved full additive item `github-4108c3990b081a22a6e2`, exact SHA `c4333b444368a67ad54fa4786fccb57021c5abdd`, with focused reading: all 59 changed current files, affected prior code and dependencies fully read; 580 prior/current snapshot files and generated/unchanged evidence mechanically verified. Five located grounding excerpts before concept-first edits; no whole-repository/full-591-path semantic-read claim.
- Adds Fastlane 3DS and 24 local-method examples (46 -> 70), method-specific session fields and three demo-cart overrides. Preserves ineligible-card fallback, production 3DS verification boundary, popup/name-only README discrepancies and unchecked payment-success labels. React/server/saved-payment/package manifests unchanged; no upstream execution or hosted/eligibility claim.
- Updates existing Fastlane/APM/Checkout concepts, cumulative source and separate changelog, company/catalog and logs; source_count stays 177. All earlier commit sections/raw refs and contradiction warnings preserved. No commit or push.

## [2026-11-03] ingest | Messaging unreleased `default-branch@b0a201e`

- Approved focused-reading delta `github-35bb69190c7798090909`, from released `1.101.0` (`f1092bb`) to exact `develop` SHA `b0a201e92d95a384c2af1ceb9ab25583a0fc4df9`. All six changed retained files, affected prior code and cumulative source/changelog read; five located grounding excerpts before concept-first edits. Generated/unchanged evidence checked mechanically; no whole-repository read claim.
- Prequalification server context adds `payer_id`; shared ShortTerm schedule guard and both FR schedule-array removals change presentment; US Credit copy changes date/terms host. Package metadata and raw changelog unchanged. No released/hosted feature, new merchant/React API, eligibility or repayment-term assertion.
- Repaired packet explicitly disposes 58 changed tests as policy-excluded; original packet archived. Raw evidence and collection policy unchanged. Additive source/ref ledger, concept, company/catalog updated; source_count remains 177, all older history and contradiction warnings retained. No upstream execution, commit or push.

## [2026-11-03] ingest | SDK release assembly `5.0.585`

- Approved serial delta `github-5c62552d1219036b904a`, SHA `84f436cecece9367c3e87a3c172e4b37c6920ffc`, claimed only after `5.0.584` completed. Complete assigned delta raw and cumulative history read; four exact package excerpts before concept-first edits. Retained package version only; twelve direct pins and ten other retained files unchanged, Messaging stays `1.101.0`, Checkout `5.0.438`. No whole-repository, deployment or untagged Checkout inclusion claim.
- Twenty-two snapshot size/SHA-256/Git blob checks, ten unchanged files byte-equal, all 220 upstream paths disposed (one retained, 219 excluded). Earlier raw/version/activation warning preserved. Source/changelog, concept, company/catalog/logs updated; source_count 177 unchanged. Review: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-11-03.md`. No upstream build/browser/payment execution, commit or push.
- Serial close: both versions validated and completed one by one; four typed pages, whitespace, exact packet rebuilds, historical raw/body preservation, local evidence links and catalog uniqueness pass. Latest accepted assembly `5.0.585`; zero pending items. Next: report per-version findings and await scoped commit/push approval.
- Post-completion global validation: same 13 unrelated historical errors, no SDK release errors, zero pending items. Documentation-only ingest; no new full unit-suite run.

## [2026-11-03] ingest | SDK release assembly `5.0.584`

- Approved serial delta `github-edf0e43e5de93cafa1bb`, SHA `3d4fd1acbe48ca5fffb6900d4f02f20aa96fafb0`, after `5.0.583`. Complete assigned changed package, manifests/release/comparison and cumulative wiki source/changelog read; four package excerpts located before concept-first edits. Messaging pin rises `1.99.1` -> `1.101.0`; eleven other direct pins unchanged. Packet dependency-change array is empty despite the direct manifest edit; not treated as exhaustive.
- One modified retained file, ten unchanged, 22 file size/SHA-256/Git blob checks; all 220 upstream paths disposed (one retained, 219 excluded lockfile/CDN paths). Package/workflows/engines otherwise unchanged; no component behavior, hosted rollout or inclusion of unreleased Checkout `dcd6abf` inferred. Existing activation warning and history retained; source_count 177 unchanged. No upstream build/browser/payment test, commit or push. Validate and close before `5.0.585`.
- Serial close: four typed pages, whitespace, history-preservation and exact packet/Markdown rebuild checks pass; item marked `ingested` before claiming `5.0.585`.

## [2026-11-03] ingest | Checkout Components unreleased `dcd6abf`

- Approved full additive ingest with focused reading, `github-7eb03c30a9c79e1870cd`: exact released `5.0.438` SHA `294b50a11d61ccb458877776e5ba8d481781014b` to main `dcd6abfc340371666a0428d7292a2cab32c2bbca`. All 16 changed retained files (5,914 lines), affected prior code, comparison and complete cumulative wiki source/changelog read. Five exact helper excerpts extracted before concept-first edits; unchanged/generated inventories and old generated/changelog content checked mechanically under the explicit approval.
- Adds pre-interaction `maskIP` logging metadata, flush-before-transition interaction state and relay to live instances of 13 component factories. Buttons/Card Fields/Saved Payment Methods supply the callback; child event emitters, external logger and server masking remain out of scope. No compliance, hosted rollout, React/merchant API or saved-method editing claim. Vitest fork pool is CI configuration, not measured performance proof.
- All 428 snapshot file size/SHA-256/Git blob checks pass; 198 paths byte-equal. Current capsule: 214 files / 665,938 bytes; 14 modifications, two newly retained paths and two prior paths no longer selected, not upstream deletions. All 26 upstream file changes accounted for: 16 retained, 10 test exclusions. Full packet rebuilt identically; 439 paths, no evidence gaps/unclassified changes. Snapshot, comparison and package histories unchanged; accepted package release remains `5.0.438`.
- Existing Checkout concept updated first, then additive source/changelog, company/catalog and logs. No new concept, source or cross-company comparison; source_count remains 177. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-7eb03c30-2026-11-03.md`. No upstream build/test, dependency installation, browser, privacy/network, hosted SDK or payment execution. Commit/push requires separate approval.
- Scoped close: four touched typed pages, whitespace, five quotes/locators, source/changelog local evidence links, catalog uniqueness and source_count checks pass. All 459 prior source-body lines, 344 changelog-body lines and both historical raw lists retained. Item completed as `ingested`; zero pending items, accepted release still `5.0.438`, index action `wait`. Next: report findings and await scoped commit/push approval.
- Post-completion GitHub validation retains only the same 13 unrelated historical structural errors and confirms zero pending items; no Checkout Components errors. Documentation-only ingest, no new full unit-suite run.

## [2026-11-02] ingest | React PayPal JS `10.6.1`

- Approved serial focused-reading delta `github-e7a6adbcbec9036c4367`, exact SHA `03cb21a40d22c7685690a1fdc28015c505700a1b`, from React `10.6.0`; core stays independently `11.3.0`. Read complete cumulative wiki source/changelog, changed retained code/metadata, release/comparison patch, prior affected code and assigned prior HTML harness. Inventories and unchanged raw history mechanically verified; four located grounding excerpts extracted before edits.
- Dependency range rises from `^11.2.1` to `^11.3.0`, not an exact pin. All 117 retained React implementation paths and exports remain unchanged; all 38 retained core paths match the already-ingested core checkpoint. No new React refresh/saved-method editing API or payment eligibility claim. Historical warnings, all older release sections and raw evidence retained.
- All 485 files across prior/current/core-checkpoint snapshots pass size, SHA-256 and Git blob checks. Current capsule 161 files / 1,092,806 bytes; eight modified, 153 unchanged and two prior paths no longer selected, not upstream deletions. No packet gaps or unclassified changes. Concept first, source/changelog, company/catalog/logs; source_count remains 177, no new concept or comparison.
- Collection recovered a stalled Git fetch and populated only the temporary clone's cache with 161 hash-verified blobs from accepted raw evidence. No collector code, policy, snapshot content or approval boundary changed. No upstream package build/test, dependency installation, browser, hosted SDK/payment execution, commit or push.
- Close check: four touched typed pages and whitespace pass; 1,180 original source-body lines preserved in order except the separately updated latest-status row, all 608 changelog-body lines retained, all warning callouts unchanged, historical raw references/local evidence links preserved, four quotes/locators verified, package status and unique company/catalog rows checked. Source_count 177 unchanged. Work item is `ingested`; global validation retains only the same 13 unrelated historical errors and zero pending items. No code changes or full unit-suite rerun. Next: report findings and await scoped commit/push approval.

## [2026-10-25] ingest | Messaging Components `1.101.0`

- Approved serial focused-reading delta `github-68fe35a7162ca6bf6502`, SHA `f1092bb9c89377399bed184a786fde81bfa8b901`, after completed `1.100.0`. Fully read changed source/content, comparison and prior affected view; all three supplemented source/style files and linked attachment read in full. Five located excerpts ground conditional InfoSection rendering, H2/raw-HTML semantics, tablet padding and style inclusion. Generated manifests/inventories and unchanged changelog suffix verified mechanically under the explicit exception.
- Four modified retained files, 722 unchanged; 1,452 current/prior hashes/sizes, version-only package and supplement identity verified. Concept first, additive source/changelog/raw history, company/catalog/logs. Source_count 177 unchanged; no new concept/comparison. No build, browser, visual, screen-reader, payment execution, commit or push.
- Serial close: all three releases completed in order after individual scoped checks. Five typed pages, whitespace, history/raw-reference preservation, local evidence links, catalog uniqueness and attachment checks pass. Global validator retains only 12 unrelated existing errors and zero pending items. Review: `tracking/github/repos/paypal/paypal-messaging-components/ingest-review-2026-10-25.md`. Next: report findings and await scoped publication approval.

## [2026-10-25] ingest | Messaging Components `1.100.0`

- Approved serial focused-reading delta `github-07f67ad5af2e72a51938`, SHA `ab6c48b676bfdc439cb128f0a36ba920a6cc10d2`, after completed `1.99.1`. Changed source/content, affected prior code and comparisons read; generated inventories/unchanged changelog suffix mechanically checked. Four exact excerpts ground inline handler capture, logger metadata and conditional campaign rendering. Concept-first source/history updates preserve all prior knowledge; UK threshold and US screen-reader-state contradictions remain explicit on concept/source.
- Thirty-six modified retained files, 690 unchanged; 1,452 snapshot hashes/sizes and version-only package verified. Excluded modal SCSS and untested network/visual/hosted behavior remain limits. Source_count 177 unchanged; company/catalog/logs updated. No upstream execution, commit or push. Validate and complete before `1.101.0`.

## [2026-10-25] ingest | Messaging Components `1.99.1`

- Approved serial delta `github-6aa08be3dc8170c4205f`, SHA `a85a51e837f8e4cccaacb5519a30b255285ea4ec`, after `1.99.0`. Focused reading approved for all three pending releases: changed implementation/content and affected prior code read fully; inventories and unchanged changelog suffix checked mechanically. Four exact excerpts grounded the concept-first additive source/changelog edits. AT/DE warnings/disclosures, Tile accessible-name markup and Apple-wallet content recorded with eligibility/runtime/style limits explicit.
- Fifteen modified retained files, 711 unchanged; all 1,452 prior/current file hashes and sizes verified, package version-only and historical changelog suffix unchanged. Prior wiki history/raw references and source_count 177 preserved. No new concept or comparison. No upstream execution, commit or push. Complete scoped validation before starting `1.100.0`.

## [2026-10-25] ingest | SDK release assembly `5.0.583`

- Approved serial delta `github-23561d27ca73a6844368`, from `5.0.582`, exact SHA `b544787bd6b5df35e64b98bf91744b24d99cf34d`. Read both packet formats, all ten assigned paths (including complete cumulative source/changelog), and prior package. Four grounding excerpts: current `files/package.json` lines 70, 71, 76 and 78, recording Checkout `5.0.438`, Common `1.0.63`, Messaging `1.99.1`, SDK Client `4.0.205`.
- Concept audit/update first, then additive source/changelog history, company and provider catalog. Eight other direct pins and ten other retained files unchanged. Release notes unavailable; excluded lockfile/CDN contents, independent component implementation and hosted rollout remain bounded evidence gaps. No new concept/comparison or source-count increase; PayPal source_count remains 177.
- Preserves all earlier assembly history and raw references. No upstream build, runtime/payment execution, commit or push.
- Close check: five typed pages and whitespace pass; all 22 current/prior file sizes, SHA-256 hashes and Git blob IDs verified; all old source/changelog body paragraphs (except the explicitly updated latest overview), raw references and linked evidence preserved. Company/provider catalog entries remain unique; source_count unchanged. CLI marked the item `ingested`; global GitHub validation retains only the 12 existing unrelated errors, with zero pending items. Next: report findings, then await scoped commit/push approval.

## [2026-10-24] ingest | Checkout Components `5.0.438`

- Approved serial delta `github-11e76802c5be6fb12f4d`, exact SHA `294b50a11d61ccb458877776e5ba8d481781014b`, from `5.0.437`. Item-specific focused-reading approval: complete authored component/types/package, changed raw changelog, authored comparison/test sections, affected prior code and full cumulative wiki source/changelog read. Generated bundle/diff, inventories/manifests and unchanged history checked mechanically. All 428 snapshot file sizes/SHA-256/Git blob IDs pass; five modified retained files, 209 unchanged. Four exact grounding excerpts extracted before edits.
- Concept audit first: [[paypal-checkout]] records the optional experiment-gated `tools *` iframe directive and Webpack development range. Source/changelog explicitly flag changelog omission, caret-range versus pin wording and absent bundle corroboration; no new deployed tooling/merchant eligibility or React/payment API inferred. Older source/changelog sections and raw references preserved; company source_count remains 177. Provider catalog/company/logs updated; no new concept or cross-company comparison required.
- No upstream build/tests, browser, accessibility, payment execution, commit or push. Next: focused validation, history/link checks and lifecycle close before reporting findings.
- Close check: five typed pages, whitespace, seven-page local evidence links, unique provider/company catalog entries and all 13 historical source version sections pass. Complete prior changelog history and raw references preserved. Item is `ingested`; global validator has only the ten pre-existing unrelated errors and zero pending items. Next: report findings, then await scoped commit/push approval.

## [2026-10-24] ingest | PayPal JS core `11.3.0`

- Approved serial delta `github-0e72035e00894050ad04`, exact SHA `21435c291d38bf375abbc60b5207b8fff13fb69d`, from core `11.2.2`. React remains `10.6.0`. Fully read changed source, cumulative raw changelog, release/comparison records, complete wiki source/changelog and affected prior code. User explicitly approved mechanical verification of generated manifests/packet inventories: all 322 snapshot file sizes, SHA-256 hashes and Git blob IDs pass; six modified and 155 unchanged retained files. Four verbatim grounding excerpts extracted before edits.
- Concept audit first: [[paypal-checkout]] records token-replacement typing, 60-second per-attempt loader timeout and shared non-v6 namespace rejection. Added core source/changelog sections and updated company/catalog; source_count remains 177. Older version sections, warnings, supplements and evidence links preserved. Client tokens remain distinct from vault/payment tokens; no new saved-payment editing or React refresh wrapper is inferred. No cross-company comparison warranted.
- No package build, browser, hosted SDK or payment execution, commit or push. Next: focused validation and lifecycle close, then report findings before any publication.
- Close check: five typed pages, whitespace, seven-page local evidence links and provider/company catalog uniqueness pass. All 29 prior release sections, old changelog history and raw references preserved. Work item is `ingested`; final global validation has only the ten pre-existing unrelated errors and zero pending items. Corrected an omitted combined package-qualified release identifier detected on the first lifecycle check. Next: report findings, then await scoped commit/push approval.

## [2026-10-16] ingest | PayPal iOS `3.1.1`

- Approved delta item `github-85652bd08413a3ffc568`, SHA `de98414f5cf74dc3db2239a4828b4760ef391d20`, after closing full `3.1.0`. Fully read all nine changed retained files, release notes and cumulative wiki context; affected prior code read during the preceding full cycle. Generated manifests/inventories/duplicated diffs mechanically verified under approval; 153 unchanged files hash-verified, all 162 snapshot hashes/sizes pass. Four grounding excerpts extracted before edits.
- Concept audit first; added BN context forwarding/encoding, demo persistence and incomplete Clear behavior, whitespace-only CardClient disposition and the later unsupported-3.0.0 notice. Retained original release attribution despite later cumulative-changelog rearrangement. Source/changelog, concepts, company/catalog and logs updated; source count and older knowledge preserved. No cross-company comparison warranted.
- No runtime dependency/build/payment proof, commit or push. Next: final validation and scoped review of the three sequential ingests.
- Close check: six typed pages and whitespace pass; all 486 files across three new snapshots retain their recorded hashes/sizes. New evidence links resolve, catalog entries are unique, company source_count is unchanged and historical source/changelog sections and raw references are preserved. Scoped diff reviewed; no unrelated work reverted. Next: commit/push approval after reporting the version findings.
- Final lifecycle validation caught and repaired three missing machine-readable comparison-manifest references in the new changelog entries. Rerun returns exactly the ten unrelated pre-existing errors, none for PayPal iOS, and zero pending items. All three items are `ingested` in approved full/full/delta order. No commit/push.

## [2026-10-16] ingest | PayPal iOS `3.1.0`

- Approved full override item `github-5cce6532a34ea07a94ef`, SHA `67e4a9635f8e3ff829221c6d64573590937d1a2f`, after closing `3.0.0`. Fully read all 162 current retained files (including 151 unchanged), release notes and cumulative source/changelog. Generated inventories, manifests and duplicated diff mechanically verified; snapshot/notes/packet/comparison hashes pass. Five exact source quotes extracted before edits.
- Concept audit first; added iOS 16 minimum, external exact risk dependency, fixed userAction forwarding and revised installed-app eligibility/analytics behavior. Full baseline reconfirms payment/vault/server boundaries. Absent invalid-action error remains flagged; corrected URL-helper ownership in the earlier source finding. Preserved all prior versions and source_count; no cross-company comparison warranted.
- No upstream build/dependency execution/payment proof, commit or push. Next: validate and close before `3.1.1` delta.
- Close check: six typed pages, whitespace and new root-relative evidence links pass; 162 file hashes/sizes and release/packet/comparison hashes verified. Global unrelated packet errors remain the previously recorded baseline. Next: serial `3.1.1` delta.

## [2026-10-16] ingest | PayPal iOS `3.0.0`

- Approved full item `github-28bbeeaf63ba759b78ef`, SHA `fc69f404fa68b2c7336a684296543a67e0e809d5`, from `2.0.1`. Fully read all 162 retained files, assigned prior source, release evidence and cumulative source/changelog. Generated manifests, inventories and duplicated diff mechanically verified under explicit approval; five grounding excerpts extracted before writes.
- Concept audit first; added session-first APIs, renamed module/configuration, app-switch/browser returns, card/server finalization boundaries and version-qualified userAction/funding/return-routing cautions. Preserved v1/v2 history and source count; no cross-company comparison warranted. Exact-version source contradictions are flagged on both source and SDK concept.
- No upstream build or payment execution, commit or push. Next: validate and close before approved full `3.1.0` ingest.
- Close check: six typed pages and whitespace pass; all 162 snapshot file hashes/sizes and new root-relative evidence links pass. Packet/notes/comparison identities and hashes verified; inventories/diff checked mechanically. Global GitHub validation retains ten pre-existing unrelated errors, none for PayPal iOS. Next: full `3.1.0`.

## [2026-10-16] ingest | PayPal Android `3.1.0`

- Approved delta item `github-fce7ee241c398cc73695`, SHA `d100313f2247b512cedf6080bb7b6ecaada26d42`, after closing `3.0.0`. Read all 17 changed retained files, the removed/prior source already read in the full cycle, release evidence and cumulative wiki context. Generated inventories and duplicated diff checked mechanically under separately approved exception; all 277 snapshot hashes/sizes pass, with 260 hash-unchanged paths. The authored delta diff was also read.
- Concept audit first; added version-qualified enum-accessibility resolution, card-vault demo initialization fix, BN-code session forwarding, demo user-action ownership and Magnes import relocation. JAR contents and custom-environment repository/variant wiring remain outside the capsule; release-note intent is not runtime or settings-persistence proof. Return validation and LSAT-header cautions remain unchanged. No new native Venmo or account availability established.
- Preserved all prior baselines, company source_count and unrelated concurrent edits; updated source/changelog, concepts, company/catalog and logs. No cross-company comparison warranted or new factual contradiction found. No upstream build/payment execution, commit or push. Next: final validation and scoped change review.
- Close check: six typed pages and whitespace pass; snapshot/release-note/packet/comparison hashes, eight new version grounding quotes, root-relative evidence targets, unchanged caution helpers and old historical body preservation verified. Root-log/catalog new links checked separately because these files lack frontmatter by convention. Global GitHub validation retains ten pre-existing errors in five unrelated packets, none for PayPal Android. Both approved items are `ingested`; no commit/push. Next: scoped review and commit/push approval.

## [2026-10-16] ingest | PayPal Android `3.0.0`

- Approved full item `github-fda0a37813212896f0ec`, SHA `3540adff974abdc20371d66fe47748e4c5174592`, from `2.3.0`. Fully read all 278 retained files, assigned prior files, release notes and cumulative wiki context; mechanically checked generated inventories and duplicated diff under the user's one-time exception. Both snapshots' 520 file hashes/sizes and packet/comparison hashes pass.
- Concept audit first: updated Android SDK and Vault concepts, then additive source/changelog history, company/catalog and logs. Captured session prewarm/consumption, renamed artifact/client/config, return/app-switch gating, explicit server finalization and no native Venmo API. Recorded restricted TokenType, return-URL/release-note discrepancies, null-client card-vault demo and LSAT-header discrepancy as version-qualified source findings, not live failures.
- Preserved v1/v2 history and source_count; no new cross-company comparison. Variant environment implementations, session GraphQL resource and Magnes binary remain evidence gaps. No upstream build/payment execution, commit or push. Next: validate and close this item before starting approved `3.1.0` delta.
- Close check: six typed wiki pages and whitespace checks passed; old source/changelog history and root-relative evidence references verified. Catalog/root-log entries have no frontmatter by existing convention, so their new links were checked separately. Global GitHub validation retained the same ten unrelated structural errors, none for this repository; item marked `ingested` before starting `3.1.0`.

## [2026-10-15] ingest | Messaging Components `1.99.0`

- Approved serial delta `github-48dde1a31454955bf4fc`, SHA `6c5b6649b08abbfd47e9e35029823bc278b4bb74`, from `1.98.0`, with focused reading. Fully read cumulative wiki source/changelog, all nine changed implementation files, current package, affected prior code, supporting prequalification/tag-lookup helpers and server export, release evidence, new raw changelog section and authored diff. Manifest/packet inventories and unchanged cumulative raw changelog history checked mechanically; no claim of full upstream-repository reading.
- Both term views forward xprops amount through the existing prequalification hook/encoded redirect. Calculator naming and offer heading semantics change; close shortcut metadata is removed without editing close click handlers. Legacy disclaimer options deduplicate by resolved content-entry index with exact-tag preference, not by equal text. No merchant API/dependency migration, eligibility change, new checkout/React API or runtime VoiceOver proof established. Changed generated distributions, tests and two modal SCSS files remain excluded.
- Concept audit/update first; appended version-qualified source/changelog history, updated company and provider catalog/logs, and added dated resolution notes to the prior assembly-reading gaps. Earlier release knowledge/source_count 177 preserved; no cross-company comparison warranted or factual contradiction found. Historical US input-label/h4 behavior is explicitly superseded at `1.99.0`, not overwritten. No upstream code execution, accepted raw/rule/code changes, commit or push. Next: close validation, then scoped commit/push approval.
- Close validation: eight typed pages and whitespace checks pass; all 1,452 current/prior snapshot file hashes/sizes and packet/comparison/release-note hashes verified, 715 unchanged inventory rows confirmed, cumulative raw changelog suffix identical. Older source/changelog body retained except explicit latest-summary/navigation updates; evidence file/directory references resolve, company/catalog rows are unique and source_count remains 177. Work item `ingested`, zero pending. Global GitHub validation retains the same ten unrelated packet-budget/invalid-packet errors, none for this repository; not globally clean. No commit/push. Next: scoped commit/push approval.

## [2026-10-15] ingest | SDK release assembly `5.0.582`

- Approved serial delta `github-c518557624128daf4867`, SHA `9e81e2b176ff956e378917927459d35069b598a2`, from completed `5.0.581`. Reread complete updated cumulative source/changelog, both packet files and every assigned release record, manifest, raw package, comparison and patch in full; no reading exception. Grounding: package lines 3, 70 and 76. Concept audited/updated first.
- Checkout `5.0.436` -> `5.0.437`, Messaging `1.98.0` -> `1.99.0`; other ten direct pins and ten other retained files unchanged. All 111 upstream changes classified (one retained, 110 intentional exclusions). Notes unavailable. Checkout implementation remains independently sourced; Messaging `1.99.0` behavior is an explicit collection/ingest gap. No hosted-rollout, loader/React-update or artifact-equivalence claim.
- Added source/changelog history and raw/comparison links, concept, company, provider index and logs. Earlier knowledge and source_count 177 preserved; no cross-company comparison needed or contradiction found. No upstream code execution, code/rule changes or commit/push. Next: close validation, then scoped commit/push approval; separately propose Messaging `1.99.0` collection.
- Close validation for both releases: five typed pages pass; all 33 unique files across the three snapshots match manifest hashes/sizes; packet, comparison and release-note hashes match. Historical source/changelog body lines remain in order except the explicit latest-summary update; evidence targets resolve, catalog entries are unique and count remains 177. Both items are `ingested`; zero pending. Global GitHub validation still reports the same ten unrelated packet-budget/invalid-packet errors, none for this repository; no globally clean result claimed. Final diff review qualifies the prior company summary as historical. Next: scoped commit/push approval.

## [2026-10-15] ingest | SDK release assembly `5.0.581`

- Approved serial delta `github-e37cdeeb22c2ea0b434a`, SHA `d37489b5266805670aeecee1cd846ce8242deba2`, from `5.0.580`. Read both packet files, complete cumulative source/changelog and every assigned manifest, raw package, comparison and patch in full; no reading exception. Grounding: package lines 3, 70 and 76. Concept audited/updated before source.
- Only retained package version changes; all twelve direct pins and ten other retained files unchanged. All 112 upstream changes classified (one retained, 111 intentional exclusions). Notes unavailable; excluded lockfile/CDN changes do not prove unchanged artifacts, component behavior or hosted deployment.
- Added version history and evidence links to source/changelog, concept, company, provider index and logs; preserved prior knowledge and source_count 177. No cross-company comparison warranted; no contradiction found. No upstream code execution or commit/push. Next: validate/complete this item before `5.0.582`.
- Serial gate passed before starting `5.0.582`: five typed pages and whitespace validation passed; 22 current/prior file hashes/sizes verified, package difference limited to version, evidence links and count checked; CLI marked `github-e37cdeeb22c2ea0b434a` ingested.

## [2026-10-15] ingest | Checkout Components `5.0.437`

- Approved focused-reading serial delta `github-54919ba63e5200390b6d`, SHA `7e1f97d5f50f6cc81a86932fa00c9258f8f7e3f9`, from `5.0.436`. Fully read both changed authored components (1,920 lines), current package, new raw changelog entry, affected prior code, authored comparison and complete cumulative wiki history. Mechanically checked inventories, generated bundle and unchanged changelog suffix; all 428 hashes/sizes verified, 209 files unchanged and eight upstream paths classified.
- Buttons and Checkout add origin-qualified payment permission; comment-based PaymentRequest/navigation rationale remains distinct from browser proof. Existing popup selection, legacy button attribute, callbacks and dependency ranges remain. Generated bundle differs beyond scoped-style normalization, so no semantic-equivalence/hosted-rollout claim. Separate release notes unavailable; tests excluded/not run.
- Checkout concept first, then additive source/changelog, company, provider index and logs. All prior release knowledge and source_count 177 preserved; no cross-company comparison needed. No upstream build/browser/accessibility/payment execution, raw/rule/code changes, commit or push. Review receipt: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-54919ba6.md`. Next: scoped commit/push approval after close validation.
- Close validation: five typed pages and `git diff --check` pass; prior source/changelog body lines preserved in order, relative evidence links resolve and catalog entries are unique. Zero pending items. Global GitHub validation reports ten errors: the previous eight plus an Adyen SDK Automation packet-budget/invalid-packet pair; no error names this work item. The unrelated Adyen packet/policy was not modified; no globally clean result is claimed.

## [2026-10-12] maintenance | Same-date monorepo index ordering

- Fixed generated-index ordering to compare shared package versions when one SHA contains several package releases and a later same-date SHA updates only one. Date precedence and deterministic fallback for unrelated/conflicting changes remain. The regression reproduced the stale result in both input orders before the fix.
- Regenerated the index: PayPal JS last accepted work item now identifies core `11.2.2`; independently ingested React remains `10.6.0` in cumulative wiki/package records. No raw, registry, collection or ingest-policy change.

## [2026-10-12] ingest | PayPal JS core `11.2.2`

- Approved serial delta `github-294704633f9b426cbd53`, SHA `f58396a4cc57552e475fb198234d8e822c25e6b4`, after completing shared-SHA core `11.2.1`/React `10.6.0`. Collected October 11; focused changed-code/comparison/prior/dependency reading, inventory and unchanged-history mechanical checks (324 file hashes/sizes).
- Namespace-exists-at-timeout now resolves through the load handler even without a load event. Absent namespace retains prior timeout behavior; no namespace-version/authenticity guarantee or new payment API. React remains independently `10.6.0`; dependency range is not installed-version proof.
- Checkout concept updated first, then additive source/changelog, company/catalog/logs; three retained modifications, 158 unchanged and two selection-only omissions. All historical knowledge/counts preserved. No new contradiction/cross-company comparison needed; existing warnings remain. No browser/build/payment test, commit or push. Next: scoped commit/push review of the two completed items.

## [2026-10-12] ingest | PayPal JS core `11.2.1` and React `10.6.0`

- Approved serial delta `github-9a59802f1b9e9778125b`, SHA `cbec2ba41ce51129c28608e772f8112de0772f86`, released October 5 and collected October 11. Focused reading fully covered changed implementation, comparisons, affected prior code/dependencies and complete wiki history; inventory/unchanged changelog verified mechanically (328 file hashes/sizes).
- Core waits 30 seconds without timeout retry; explicit errors still retry. React adds Venmo save-with-purchase forwarding and save-only button/hook with lazy/eager setup tokens; transaction-lock, rejection, permanent-token and merchant-eligibility boundaries retained. Automated export-scan omissions corrected by exact code evidence; snapshot-selection removals are not upstream deletions.
- Concept audit/updates first; cumulative source/changelog, company, provider index and root log updated without new sources or count changes. Older history and availability/retry contradictions preserved; no cross-company comparison needed. No browser/payment/build execution, commit or push. Next: core `11.2.2` serial delta.

## [2026-10-07] ingest | Android Messages untagged `0424354` to `aede075`

- Approved serial delta `github-8d08ec8d57312948fb18` with focused reading: changed/prior Kotlin and XML read fully, affected wrapper/host code read, shared-page relevant sections checked, 248 file hashes/sizes verified across two capsules and two XML supplements.
- Three demo paths enlarge containers for CCD2 disclaimers; 121 retained files unchanged. Generated comparison omits the XML path, explicitly covered by supplements; the new-SHA XML attachment is lifecycle-validated, prior XML retained separately.
- Updated two concepts first, cumulative source/changelog, company/catalog and historical analysis addendum. Released `1.3.0` and untagged policy history preserved; no new API, release, readiness fix or universal 100dp requirement claimed. Source count unchanged; no device QA, commit or push.

## [2026-10-04] ingest | Direct v6 saved-method sample `a318bcf`

- Full additive `github-9765a512b0b7925416d4`, approved focused reading: fourteen changed files, twelve prior versions and affected dependencies; all 526 retained hashes checked. Saved-method editing, token/order branches and demo limitations recorded, older history retained. Receipt: `tracking/github/repos/paypal/v6-web-sdk-sample-integration/ingest-review-9765a512.md`. No runtime test, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.580`

- Serial delta/focused `github-e9f3203a4f2bd9735db9`, SHA `27aa46b6623c9b20a74d5c58ce060be25be68dc4`: Checkout Components `5.0.435` -> `5.0.436`; the other eleven direct pins remain unchanged. Common remains `1.0.62`, Messaging remains `1.98.0`.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.579`

- Serial delta/focused `github-b699a689cc2d6c140468`, SHA `da10cb8de5930be798cf44881a175c3c521326c2`: Common Components `1.0.61` -> `1.0.62`; Messaging Components `1.97.0` -> `1.98.0`; other ten direct pins unchanged. Common Components behavior requires independent exact-version evidence; Messaging behavior remains owned by [[source-github-paypal-messaging-components]].
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.578`

- Serial delta/focused `github-09185ca415a365fb4a0b`, SHA `2e5394ce06e946b5e51b2aa34f201ecc9b5c5e48`: Common Components `1.0.60` -> `1.0.61`; the other eleven direct pins remain unchanged. Common Components implementation is absent from this capsule; its behavioral delta requires independent exact-version evidence.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.577`

- Serial delta/focused `github-1a44f9fa6759ea7fdefe`, SHA `627d37cee3a23ba7b256eeff8f3e9ca425208465`: Checkout Components `5.0.434` -> `5.0.435`; Messaging Components `1.96.0` -> `1.97.0`; other ten direct pins unchanged.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.576`

- Serial delta/focused `github-cc917488260ace966c80`, SHA `7f58511a2151384f823163b30699ec20adad1c61`: All twelve direct pins remain unchanged; the retained package edit is version-only.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.575`

- Serial delta/focused `github-5bd7f13efccaa259fdaa`, SHA `8924d8f8be85332d841d8a4dd527a0b1871996bd`: All twelve direct pins remain unchanged; the retained package edit is version-only.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.574`

- Serial delta/focused `github-6a609899adaa579e3c22`, SHA `5f04b0c4743893851fa6465a4ed14179d5024fbc`: Checkout Components `5.0.433` -> `5.0.434`; the other eleven direct pins remain unchanged.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.573`

- Serial delta/focused `github-08106ca1ff7a592595f2`, SHA `7597acd9ddb49fa50c9948252768401a987c4fb8`: Checkout Components `5.0.432` -> `5.0.433`; Messaging Components `1.95.1` -> `1.96.0`; other ten direct pins unchanged.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.572`

- Serial delta/focused `github-c0cd3d8649c017f9eb13`, SHA `f0dd88b1e8e7d9b86fbe406501c7fc04b1903761`: Checkout Components advances `5.0.431` -> `5.0.432`; the other eleven direct pins remain unchanged.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.571`

- Serial delta/focused `github-7371cebfb43ca8ad12ec`, SHA `3a1548a1efda9e86a49c9bfe459e07917c14ece4`: All twelve direct component pins remain unchanged; the retained package edit is version-only.
- Full changed/prior packages, release records/comparison and cumulative wiki history; manifest hashes and excluded inventories verified mechanically under the approved exception. Concept first, additive history and company/catalog/logs; source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. No SDK execution, commit or push.

## [2026-10-04] ingest | SDK release assembly `5.0.570`

- Serial delta ingest of `github-86090f84b479de0419dc`, `@paypal/sdk-release@5.0.569` -> `5.0.570`, SHA `0fcbea21c0ee4fb63c0c5ed6441eb51ff33832f8`. Both packet formats and all ten assigned paths read in full, including cumulative history, manifests, comparison and changed package.
- Checkout `5.0.428` -> `5.0.431`; Messaging `1.94.0` -> `1.95.1`; other ten direct pins and retained tooling unchanged. No release notes, runtime API claim or deployed-traffic proof. Excluded CDN/lockfile changes are not characterized as unchanged behavior.
- Concept-first additive updates; earlier baseline preserved and stale local-version wording qualified as historical. Source count unchanged. Receipt: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-10-04.md`. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]]. No build, payment test, commit or push.

## [2026-10-04] ingest | Messaging Components `1.98.0`

- Additive full ingest of `github-93c29d339b648ea8820e`, `@paypal/messaging-components@1.97.0` to `1.98.0`, SHA `a639ec71494d3278684f5896017a426ed1fbfcd1`, with approved item-specific focused reading. Full mode follows the reviewed capsule count budget increase to 760, not a detected breaking API.
- Fully read all 148 changed current files besides the cumulative changelog, its new release section, 132 modified prior files besides unchanged changelog history, release records and entire comparison. Verified 710 prior/726 current retained files and complete disposition coverage: 149 retained changes, 2,808 policy exclusions, 577 unchanged retained files, no gaps/unclassified changes.
- Recorded Canadian bilingual long-term dispatch/content, currency formatting, FR/AT/DE warning layouts, conditional FR modal warnings and the forward-Tab guard. Account-copy removal is not eligibility proof; modal country class is not color proof. No new PayPal JS/React payment contract inferred.
- Updated [[paypal-pay-later]] first, then [[source-github-paypal-messaging-components]], [[changelog-github-paypal-messaging-components]], company/catalog/logs. Earlier history preserved; no source added, source_count unchanged. Review: `tracking/github/repos/paypal/paypal-messaging-components/ingest-review-93c29d33.md`. No build, runtime/payment test, commit or push.

## [2026-10-04] ingest | Checkout Components `5.0.436`

- Delta-ingested `github-05de85883ddb6e597928`, `@paypal/checkout-components@5.0.435` to `5.0.436`, SHA `5b2afe08b007bd026083492b8242d65047b7d3b8`, with approved item-specific focused reading.
- Read the complete changed/prior authored Pay Later configuration and package, authored patch sections, new raw changelog entry and cumulative wiki history. Verified both 214-file capsules, 210 unchanged files, packet/comparison hashes and identical prior raw changelog suffix; generated evidence checked mechanically, not a full semantic read.
- Recorded conditional Canadian French `Payer en 4` to `Payer plus tard`, existing later Pay in 4/France override precedence, unchanged API/dependency contracts and unavailable separate release notes. Updated Pay Later/Checkout concepts before cumulative source/changelog, company, index and logs; earlier history retained, source_count unchanged.
- Sources: [[source-github-paypal-checkout-components]], [[changelog-github-paypal-checkout-components]]. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-05de8588.md`. No build, browser/payment test, commit or push.

## [2026-10-02] ingest | PayPal JS core `11.2.0` and React `10.5.2`

- Delta-ingested work item `github-5b2a7f87f06b9859f5c8`, shared SHA `d9966e6dd9a5bb880341a7df1809329e82906a41`, from core `11.1.1` and React `10.5.1`. User requested full reading of every assigned file; no focused-reading exception.
- Read all 37 assigned paths completely: two full snapshot manifests, release records, cumulative raw and wiki changelogs, changed retained files and both full comparisons. Verified all 165 current retained file hashes and sizes (1,119,051 bytes). The 23 changed/new paths and 142 unchanged paths are repeated package views, not duplicate distinct changes.
- Updated [[paypal-checkout]] first, then additive [[source-github-paypal-js]] and [[changelog-github-paypal-js]], company, catalog and logs. Recorded bounded loader retries, selected React own-property guards, release-note/code retry mismatch, namespace configuration constraints and absence of a new saved-payment editing wrapper. All historical sections retained; no source page added, company count unchanged.
- Receipt: `tracking/github/repos/paypal/paypal-js/ingest-review-5b2a7f87.md`. No build, browser/payment test, commit or push.

## [2026-10-02] ingest | Braintree v6 sample `06bc2de`

- Additive full-ingested `github-2b0edf0d1bdbb692d15d`, `f1c712374f674ce6f0b2683f105871dcb969d2d7` to `06bc2de96264a29f33ff7b6eb0d566c1cd162b0a`, with the approved focused-reading exception and two exact-SHA frontend supplements.
- Read changed retained files, supplemental frontend and affected prior/dependency code completely; verified all 64 prior and 68 current snapshot file hashes, three prior linked supplement files and two current supplement files. Sixty retained paths unchanged; three newly retained paths match prior supplemental evidence rather than new upstream features.
- Recorded static Braintree `3.146.0` edit flow, server-side GraphQL token context, nonce/token sale contract, unchanged React `3.142.0` entry, ownership/amount gaps and unchecked captured-label contradiction. Updated concept first, then cumulative source/changelog, company, provider index and logs. All old history preserved; source_count remains 177; no new comparison page.
- Sources: [[source-github-v6-web-sdk-with-braintree-sdk-sample-integration]], [[changelog-github-v6-web-sdk-with-braintree-sdk-sample-integration]]. Receipt: `tracking/github/repos/paypal/v6-web-sdk-with-braintree-sdk-sample-integration/reviews/github-2b0edf0d1bdbb692d15d.md`. No build, runtime/payment test, commit or push.

## [2026-09-27] ingest | Checkout Components `5.0.435`

- Delta-ingested `github-b87716491900a0da3802`, `@paypal/checkout-components@5.0.434` to `5.0.435`, SHA `1f668d5ebfba91a6e636f2453aeaba36d65cb5c7`, with approved focused reading.
- Added iframe-title regression coverage; no authored runtime change. Verified both complete generated bundle diffs differ only by seven scoped-style IDs; 213 prior and 214 current snapshot hashes pass, with 211 unchanged files. Prior changelog history and version-only package change verified mechanically.
- Concept updated first, then source/changelog, company, provider index and logs. All earlier knowledge preserved; source count remains 177. No new comparison or runtime/payment tests. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-b8771649.md`.
- Sources: [[source-github-paypal-checkout-components]], [[changelog-github-paypal-checkout-components]]. No commit/push.

## [2026-09-26] ingest | PayPal JS `11.1.1` and React `10.5.1`

- Delta-ingested the single approved SHA work item `github-16ddfb4cd25d5895e633`, `dfd184b6abc9384d07a95f92db4be517d8c22c86`, from core `11.1.0` / React `10.5.0`. Releases are dated September 23; evidence collected September 26.
- Read the assigned delta evidence, cumulative wiki history, and all 54 approved Storybook supplemental files. Standard snapshot: 155 files, eight modified and 147 unchanged versus the prior capsule; README/rollup omissions are selection differences, not upstream deletions. No focused-reading exception was needed.
- Recorded selected own-property loader guards, all 11 LPM session-field changes, the merge/undefined-value boundary, a Klarna React fragment, and example-only eligibility-gated popup stories. Mirrored the Pix README mismatch in source, changelog, and APM concept.
- Updated concepts first, then cumulative source/changelog, company, provider index and logs. Preserved all earlier versions; source_count remains 177; no new comparison page. No upstream runtime/payment tests, commit, or push.
- Sources: [[source-github-paypal-js]] and [[changelog-github-paypal-js]].

## [2026-09-21] ingest | TypeScript Server SDK `2.5.0`

- Delta-ingested `github-2d232d73cb3e8d105629`, `@paypal/paypal-server-sdk@2.4.0` to `2.5.0`, SHA `790be9be9b694be08157e1cd5d50321c72727a76`.
- User approved focused reading: changed retained files and affected code read, inventories hash-verified, repetitive generated examples checked mechanically. Current capsule has 400 files, 927259 bytes; three added, seven modified, 390 unchanged.
- Added subscription status fields, the merchant-managed versus subscription-plan frequency distinction, dependency/build updates, source-qualified validation limits, and illustrative TypeScript examples. Preserved both earlier versions; source count unchanged.
- No upstream 2.5.0 notes or runtime/payment tests. Review: `tracking/github/repos/paypal/paypal-typescript-server-sdk/ingest-review-2d232d73.md`. Sources: [[source-github-paypal-typescript-server-sdk]], [[changelog-github-paypal-typescript-server-sdk]].

## [2026-09-20] ingest | Messaging Components `1.97.0`

- Full-additive ingest of `github-d20af06106d6d3e9a2b7`, `@paypal/messaging-components@1.96.0` to `1.97.0` at `39769bc09150879c1e85d3f5ae27a516279f652a`; user approved full mode because the page-type enum rename is incompatible despite the generated delta recommendation.
- Applied the item-specific focused-reading exception: complete changed implementation/content and affected prior versions; 708 prior and 710 current file hashes verified, with 653 unchanged files and unchanged historical changelog. Added only the two approved immutable disclosure supplemental files and linked their canonical attachment. Review: `tracking/github/repos/paypal/paypal-messaging-components/ingest-review-d20af061.md`.
- Recorded page-type migration, inline disclosure iframe/Back flow and URL-formatting boundary, native callback URL, ES/IT warning layouts and v2 12px default. Kept accessibility wording, narrow-font readability and excluded stylesheet aggregation as untested limitations.
- Updated concept first, cumulative source/changelog, company, provider index and logs. Preserved `1.95.1`/`1.96.0`; source_count remains 177; no new cross-company comparison or collection-policy change. No commit/push.

## [2026-09-20] ingest | Messaging Components `1.96.0`

- Delta-ingested `github-c9338f57d905235adf30`, `@paypal/messaging-components@1.95.1` to `1.96.0` at `a682a8d6689f308155da4cca9521265d9e156b03`.
- User-approved focused reading for this item only: complete changed implementation/content and prior affected versions; unchanged changelog history and manifest inventories checked mechanically. Both snapshots verified, 642 unchanged files; 41 added and 25 modified. Review: `tracking/github/repos/paypal/paypal-messaging-components/ingest-review-c9338f57.md`.
- Recorded calculator errors/loading, semantic headings, logo text alternative, Apple Wallet-named modal content and v2 fixtures/layout. Explicitly excluded merchant Apple Pay API/eligibility conclusions and untested screen-reader/visual outcomes.
- Updated Pay Later concept before cumulative source/changelog, then company, index and logs. Preserved `1.95.1`; source_count remains 177; no cross-company comparison. `1.97.0` remains awaiting approval. No commit/push.

## [2026-09-20] ingest | Checkout Components `5.0.434`

- Delta-ingested `github-c58f0a0c5af4f1348981`, `5.0.433` to `5.0.434` at `79fa938be54dd364bb251e5b5caa49c7c809030a` with user-approved item-specific focused reading.
- Fully reviewed the changed checkout component and package; verified snapshot hashes and 210 unchanged retained files. Changelog history and prior generated evidence checked mechanically. Capsule bundle omission is not an upstream deletion. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-c58f0a0c.md`.
- Recorded checkout-child window-name monitoring, 50-character truncation (not redaction), and setup-versus-setter error boundaries. No merchant API migration or browser/deployment proof. Preserved all previous releases and the `5.0.433` aria-label revert.
- Updated concept first, then source/changelog, company, index and logs. Source count remains 177; no cross-company comparison. No commit/push.

## [2026-09-20] ingest | Checkout Components `5.0.433`

- Delta-ingested `github-645ba7c91bcd94bdb64e`, `5.0.432` to `5.0.433` at `e5f517b7311d4e358b546bf796b67560195e4995`.
- User separately approved focused reading for this item: complete authored component/package, revert entry, mechanical bundle/history checks. Both 214-file snapshots verified; 210 files unchanged. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-645ba7c9.md`.
- Removed the iframe aria-label; the entire Buttons component equals `5.0.431`. Rollback reason/replacement mitigation undocumented. Preserved `5.0.432` history, updated Checkout concept before source/changelog, then company/index/logs. Source count remains 177; no cross-company comparison or runtime testing.
- `5.0.434` remains queued. No commit/push.

## [2026-09-20] ingest | Checkout Components `5.0.432`

- Delta-ingested `github-ac14a515ca3bffb44e18`, `5.0.431` to `5.0.432` at `e4c6f20d6bd1f6b1c7cc812a6b89e9a180146478`.
- Explicit one-time focused-reading exception: full authored component/package, new changelog entry, mechanical bundle/history checks. Both 214-file snapshots hash-verified; 210 retained files byte-identical. Raw and packet unchanged. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-ac14a515.md`.
- Added iframe `aria-label="Payment Button"`, preserving funding-qualified title and presentation role. No merchant API or dependency change; no independent screen-reader/deployment proof. Retained bundle does not contain the label.
- Updated Checkout concept before source/changelog; company, index and logs updated. Prior versions preserved; source_count remains 177; no cross-company comparison. `5.0.433` and `5.0.434` remain queued. No commit/push.

## [2026-09-19] ingest | v6 Web SDK sample `bb23e7c`

- Full additive ingest of `github-9b81f89deff88d93db88`, `de90a89c90b06421ca34241e7162236e2b04fd79` to `bb23e7c63305a872326f43c3d52c5edd53e20b43` (commit September 17).
- Explicit one-time focused-reading approval: all 65 changed files and their prior versions read fully with affected dependencies; 197 unchanged files verified by hash. No claim to have reread all 532 assigned paths; immutable packet and registry remain unchanged. Review: `tracking/github/repos/paypal/v6-web-sdk-sample-integration/ingest-review-9b81f89d.md`.
- Added ACH Wallet and optional HTML/React card-name evidence; recorded all 46 LPM examples' popup-to-auto change. Flagged logging-only consent, missing local order-status enforcement, USD 100/205 mismatch, incomplete React vaulting, and stale presentation guidance.
- Concept audit preceded source edits: created [[paypal-ach]], updated checkout/APM/expanded-checkout/vault. Preserved historical source/changelog; updated company and index. Source count remains 177; no cross-company comparison warranted.
- No live payment or production eligibility proof. No commit or push in this operation.

## [2026-09-19] ingest | paypal/paypal-js core 11.1.0 and React 10.5.0

- Full additive ingest of `github-961c3611b36c6341ad56`, shared SHA `abc4c8331a64e91d90a6eec911b635f36c0f273f`, released September 15: core 11.0.1 to 11.1.0 and React 10.4.1 to 10.5.0.
- User-approved item-specific scope: full reads of all 24 changed retained files, relevant dependencies and history, release/comparison records, and six attached same-SHA Storybook files. The full capsule is preserved; unrelated unchanged files and generated schemas were not all reread. Registry and immutable packet remain unchanged.
- Added required funding-source approval data, LPM wrapper/session/field boundaries and React examples, optional v6 card name field, temporary Venmo sandbox flag, and eligibility-example contradictions. Earlier versions remain in [[source-github-paypal-js]] and [[changelog-github-paypal-js]].
- Updated checkout, APM, and expanded-checkout concepts before source edits; updated company and provider index. Source count remains 177 because no source page was added. No cross-company comparison warranted.
- No runtime payment, npm build/compiler, merchant eligibility, or bundle-size proof. No commit or push in this ingest operation.

## [2026-09-13] ingest | paypal/paypal-js core 11.0.1 and React 10.4.1

- Serial delta ingest of `github-d21f4ea0c14aed999bce`, shared SHA `b304434a881b58d057558043c8d4d2914d1b1a8f`: core 11.0.0 to 11.0.1 and React 10.4.0 to 10.4.1.
- Preserved prior history and recorded environment validation, optional approval callback typing, async-finalization documentation, and v6 ESM build markers.
- Flagged the React release-note/type mismatch in source, changelog, and checkout concept. No runtime/build/compiler test or new payment-method availability claim; source count unchanged.

## [2026-09-01] ingest | paypal/paypal-checkout-components `@paypal/checkout-components@5.0.431`

- Delta-ingested work item `github-7b5d690482390010d09c` from `5.0.430` to exact SHA `9bb1162373b4dd96d5a3196dbfab41990f606bb7` after serial review of all 12 required paths.
- Recorded a second release-only boundary: package version, cumulative changelog, and generated bundles changed; no retained authored source changed.
- Carried forward the `5.0.429` iframe-title behavior through `5.0.431`. No public API export, dependency, concept, contradiction, merchant behavior, or PayPal source-count change was established.

## [2026-09-01] ingest | paypal/paypal-checkout-components `@paypal/checkout-components@5.0.430`

- Delta-ingested work item `github-06ee06345a65e7231cb5` from `5.0.429` to exact SHA `1e6da3424d7bb5654bf4a2479702b521dc69aa01` after serial review of all 12 required paths.
- Recorded a release-only boundary: package version, cumulative changelog, and generated bundles changed; no retained authored source changed.
- Carried forward the `5.0.429` iframe-title behavior. No public API export, dependency, concept, contradiction, merchant behavior, or PayPal source-count change was established.

## [2026-09-01] ingest | paypal/paypal-checkout-components `@paypal/checkout-components@5.0.429`

- Delta-ingested work item `github-0b8ca83daa9799dbe228` from `5.0.428` to exact SHA `a7b2d958ce0510951a811e5c152181fd16d1512a` after serial review of all 13 required paths.
- Recorded the complete revert of the `5.0.428` screen-reader title fix: a no-funding-source Buttons iframe returns from `PayPal Payment Buttons` to plain `PayPal`.
- Preserved `5.0.428` as short-lived version-specific accessibility history. No rollback rationale, replacement mitigation, public API export, dependency, merchant callback, eligibility, payment-flow, contradiction, or PayPal source-count change was established.

## [2026-09-01] ingest | paypal/paypal-checkout-components `@paypal/checkout-components@5.0.428`

- Delta-ingested work item `github-787247be57e3d755f4ef` from `5.0.427` to exact SHA `861ab38f819840054eaed903bfc1ce32eb9b535f` after serial review of all 15 required paths.
- Recorded the no-funding-source iframe title change from `PayPal` to `PayPal Payment Buttons`, which the changelog identifies as fixing a duplicate PayPal screen-reader announcement.
- No public API export, dependency, merchant callback, eligibility, payment-flow, contradiction, or PayPal source-count change was established.

## [2026-09-01] ingest | paypal/paypal-checkout-components `@paypal/checkout-components@5.0.427`

- Delta-ingested work item `github-dac96e3489eeeca5d8e0` from `5.0.426` to exact SHA `6afd3b4e8a9c176ef3d59217cab257af286d1c03` after serial review of all 33 required paths.
- Recorded Austria's eligible Pay Later `Später Bezahlen` label and compact responsive sizing branches, plus the rebranded CSS move from `PayPal Plain` to `PayPalOpen-Regular`.
- Preserved the eligibility boundary: an `AT` runtime variant does not establish Austrian product availability, buyer eligibility, or merchant enablement. No public API export, contradiction, or PayPal source-count change was established.

## [2026-09-01] ingest | paypal/paypal-checkout-components `@paypal/checkout-components@5.0.426`

- Delta-ingested work item `github-09305ae410e9c491d343` from `5.0.425` to exact SHA `48d428cb79a6d13162cc223cac044043afacdfe5` after serial review of all 163 required paths.
- Recorded the Node `^22`/npm `10` development baseline, `.nvmrc` `22.22.3` pin, Prettier 3 migration, and `@krakenjs/zoid ^10.6.0` dependency change.
- Preserved all earlier checkout and Venmo runtime history. No public API export, new payment capability, merchant eligibility, concept, contradiction, or PayPal source-count change was established.

## [2026-08-30] ingest | paypal-examples/v6-web-sdk-sample-integration `default-branch@de90a89`

- Delta-ingested work item `github-a7964cb187666bb0930f` from `b5f2df2` to exact SHA `de90a89c90b06421ca34241e7162236e2b04fd79`; eight retained paths changed and no evidence gap or unclassified change remained.
- Added the Basic Apple Pay client-token flow, `basic_apple_pay` eligibility, SDK-managed Apple sheet lifecycle, and its distinction from the existing merchant-driven recommended flow.
- Recorded the React sample upgrade from `@paypal/react-paypal-js ^10.1.0` to `^10.4.0`, native Apple Pay typings/capability guard, unchanged `@paypal/paypal-server-sdk ^2.4.0`, and tooling-only server dependency updates. PayPal source count is unchanged.

## [2026-08-30] analysis | React Apple Pay `10.3.0` to `10.4.0`

- Filed [[analysis-paypal-react-apple-pay-10-3-to-10-4-migration]] from the approved core `11.0.0`, React `10.4.0`, and v6 sample evidence.
- Documented the native `ApplePaySession` and `@types/applepayjs` migration, corrected the retained sample's older `window.ApplePaySession` capability check, and preserved the unchanged merchant-validation, order, confirmation, and capture lifecycle.
- Added root and PayPal index links; no source count changed.

## [2026-08-30] ingest | paypal/paypal-js React `10.4.0`

- Delta-ingested work item `github-8de40f116989bb397efc` at shared exact SHA `1246244faf376b5abe3ab35335d95b82426d74f5`; the core `11.0.0` package remains a separate full-ingested release identity.
- Recorded Google Pay post-sheet 3DS orchestration, approval-after-authentication timing, liability-shift payload, error and unmount guards, the core `^11.0.0` dependency, and the native Apple Pay global migration.
- Updated [[source-github-paypal-js]], [[changelog-github-paypal-js]], [[paypal-apple-pay]], and [[paypal-google-pay]]. PayPal source count is unchanged.

## [2026-08-30] ingest | paypal/paypal-js core `11.0.0`

- Full-ingested work item `github-fc71679cce8b99ae9a10` at exact SHA `1246244faf376b5abe3ab35335d95b82426d74f5` from its 30-path packet and reused 148-file, 1,113,460-byte snapshot; 98 test/fixture files remain excluded by policy.
- Added the breaking Apple Pay global-type removal, Google Pay 3DS payer-action promise and liability-shift types, and component-narrowed contracts for 50 v6 local methods while preserving every older package section.
- Updated [[source-github-paypal-js]], [[changelog-github-paypal-js]], [[paypal-apple-pay]], [[paypal-google-pay]], and [[paypal-apm]]. At this point the independently versioned React `10.4.0` item was still un-ingested; it was delta-ingested later the same day. PayPal source count is unchanged.

## [2026-08-24] ingest | paypal/paypal-php-server-sdk `paypal/paypal-server-sdk@2.4.0`

- Full-ingested work item `github-26220457423a12b6b561` after serial review of all 64 required evidence paths and the complete 689-entry snapshot manifest.
- Migrated the stale unpinned `2.2.0` stub into cumulative and package-qualified sources for the 2,641,320-byte exact-SHA baseline at `b6be767b759ac3e3ad1d32dde7143a0927f5892b`.
- Recorded the five controllers, OAuth client, PHP runtime, retry/logging/proxy configuration, checkout, vault, reporting, and subscription lifecycles.
- Preserved the US-only Vault label, generated-model-versus-eligibility boundary, absent `2.4.0` release notes, Composer/license-file mismatch, and PHP-versus-TypeScript OAuth difference. PayPal source count increased by one for the new changelog.

## [2026-08-17] ingest | paypal-examples/v6-web-sdk-with-braintree-sdk-sample-integration `main@f1c7123`

- Full-ingested work item `github-ff388d21d0a8282ef393` after serial review of all 74 packet, snapshot, attachment, supplement, and shared-context paths.
- Added cumulative and commit-qualified sources for the 64-file, 130,398-byte exact-SHA baseline plus its three-file linked supplement; one 1,151-byte test was excluded.
- Recorded Braintree Web `3.142.0`, React `@paypal/react-paypal-js@^10.1.0`, and Node/Braintree flows for one-time capture, shipping updates, checkout plus vault, billing agreements, Pay Later/Credit, and Messages.
- Preserved the production boundaries around browser-provided amounts, customer identity, sandbox-only configuration, CORS/errors, settlement state, and the absent implemented Venmo session.
- Updated [[paypal-braintree-integration]]. PayPal source count increased by two for the new cumulative source and changelog.

## [2026-08-16] ingest | paypal-examples/paypal-ios-sdk-demo-app `main@047a50e`

- Full-ingested work item `github-523453a8a9fad6afdf6f` after serial review of all 30 required evidence paths and the 25-file, 84,280-byte exact-SHA capsule.
- Added cumulative and commit-qualified sources for SwiftUI direct PayPal/card checkout and the separate hosted Payment Link path, with PayPal iOS SDK compatibility `>=2.0.0,<3.0.0` and no exact resolved patch.
- Preserved the native-Venmo absence, merchant-server boundary, unverified Universal Link return, CVV form defect, and README/code gaps for subscriptions, webhooks, and deployment target.
- Updated [[paypal-ios-sdk]], [[paypal-checkout]], and [[paypal-payment-links]]. PayPal source count increased by two.

## [2026-08-16] ingest | paypal-examples/paypal-android-sdk-demo-app `main@d1137d5`

- Full-ingested work item `github-71f4eb08ef220f23aba9` after serial review of all 44 required evidence paths and the 39-file, 80,026-byte exact-SHA capsule.
- Added cumulative and commit-qualified sources for Jetpack Compose direct PayPal/card checkout and the separate hosted Payment Link path using PayPal Android SDK `2.3.0`.
- Preserved the native-Venmo absence, incomplete card 3DS handling, example merchant-server boundary, and unverified Payment Link return-state limitation.
- Updated [[paypal-android-sdk]], [[paypal-checkout]], and [[paypal-payment-links]]. PayPal source count increased by two for the new cumulative source and changelog; the separate iOS demo remains awaiting approval.

## [2026-08-13] ingest | paypal/paypal-messages-android `develop@0424354`

- Delta-ingested work item `github-fed285eccd42cc9507d5` from historical SHA `1d2238c` to untagged `develop` SHA `0424354`.
- Verified that `README.md` is the only changed path and that this ref line is separate from released `paypal-messages-android@1.3.0` SHA `f1aa138`.
- Recorded the Braintree-account and Braintree-SDK requirements and the exclusion of PPCP SDK integrations without claiming a package release or code-level enforcement.
- Updated [[source-github-paypal-messages-android]], [[changelog-github-paypal-messages-android]], [[paypal-pay-later]], [[paypal-android-sdk]], and [[analysis-paypal-messages-ios-vs-android]]. No source count changed.

## [2026-08-13] ingest | paypal/paypal-messages-ios `develop@fdd1868`

- Delta-ingested work item `github-63997abe9a7d60c5179b` from released `1.2.0` SHA `432d6b8` to untagged `develop` SHA `fdd1868`.
- Verified that `README.md` is the only changed path; no implementation, build, or package file changed.
- Recorded the new documentation policy requiring a Braintree account and Braintree SDK integration and excluding PPCP SDK integrations.
- Preserved `paypal-messages-ios@1.2.0` as the latest ingested release and treated `fdd1868` as untagged policy evidence, not a release or demonstrated code-compatibility change.
- Updated [[source-github-paypal-messages-ios]], [[changelog-github-paypal-messages-ios]], [[paypal-pay-later]], and [[paypal-ios-sdk]]. Android remains a separate unapproved work item.

## [2026-08-12] analysis | PayPal Messages iOS `1.2.0` vs Android `1.3.0`

- Compared the approved iOS and Android exact-SHA baselines while preserving separate package-qualified source and changelog histories.
- Added a reusable mobile integration analysis covering the shared promotional-only contract, platform UI paths, configuration replacement gaps, modal callbacks, caching, analytics state, and rollout readiness.
- Recommended iOS as the stronger candidate after application QA; retained Android as sandbox/controlled-pilot scope at `1.3.0` because the repository warns it is still in development and the source exposes callback and shared-state risks.
- Corrected the iOS `setConfig` guidance: the exact implementation omits environment, merchant ID, and partner attribution ID.

## [2026-08-12] ingest | paypal/paypal-messages-android `paypal-messages-android@1.3.0`

- Approved and processed work item `github-39a4005f41fbb0234224` in full mode after serial review of all 126 required paths.
- Hash-bounded the 123-file exact-SHA capsule at `f1aa138cc6822cc11d68ac4bfdee3cf183aedbc2`; this managed SHA differs from the April manual collection, whose raw stub remains preserved.
- Migrated the cumulative source into the canonical PayPal/GitHub hierarchy and added a package-qualified changelog; PayPal source count increased by one for that new changelog.
- Added view/configuration, XML, modal, callback, cache, analytics, localization, and branding evidence while retaining the sandbox-only recommendation and the development guide's non-working Jetpack warning.
- Recorded exact-source callback/environment/shared-state risks and conflicting GitHub/Gradle/POM/license metadata. Updated [[paypal-pay-later]] and [[paypal-android-sdk]].

## [2026-08-12] ingest | paypal/paypal-messages-ios `paypal-messages-ios@1.2.0`

- Approved and processed work item `github-b94b44c30164dfad8034` in full mode after serial review of all 69 required paths.
- Hash-bounded the 66-file exact-SHA capsule at `432d6b832714b2615106c3f2a748ac61654d8bbd`; it matches the April 2026 manual collection rather than representing a newer upstream release.
- Migrated the cumulative source into the canonical PayPal/GitHub hierarchy, preserved the legacy raw stub, and added a package-qualified changelog; PayPal source count increased by one for that new changelog.
- Added configuration, UIKit/SwiftUI rendering, merchant-profile caching, modal, delegate, analytics, localization, and accessibility evidence while preserving the boundary that Messages promotes financing but does not execute checkout.
- Updated [[paypal-pay-later]] and [[paypal-ios-sdk]]. The independently versioned Android counterpart remains outside this serial ingest item.

## [2026-08-12] ingest | paypal/postman-collections `default-branch@7f7240a`

- Approved and processed work item `github-28afa4b70001aa3c42da` in full mode after serial review of all 17 required paths and all 204 requests.
- Hash-verified the 12-file, 6,678,470-byte exact-SHA capsule at `raw/github/paypal/postman-collections/snapshots/2026-08-12-7f7240a/manifest.json`.
- Migrated the April stub into the canonical PayPal/GitHub hierarchy and added a separate commit-qualified changelog without treating the legacy clone as a comparable managed snapshot.
- Added runnable Checkout, saved-payment, subscription, Payment Resources, partner, and helper-library evidence while keeping REST specifications, current product documentation, and live responses authoritative.
- Updated [[paypal-checkout]], [[paypal-vault]], [[paypal-subscriptions]], and [[paypal-payment-links]]; PayPal source count increased by one for the new changelog.

## [2026-08-11] ingest | paypal/paypal-rest-api-specifications `default-branch@90e8041`

- Approved and processed work item `github-b3918bc2b2c3efa5f7d5` in full mode after serial review of all 21 required paths and all 13 OpenAPI contracts.
- Hash-verified the 16-file, 3,415,255-byte exact-SHA capsule at `raw/github/paypal/paypal-rest-api-specifications/snapshots/2026-08-11-90e8041/manifest.json`; the SHA and all 13 specifications match the April legacy collection.
- Migrated the cumulative source into the canonical PayPal/GitHub hierarchy and added a separate commit-qualified changelog without discarding the older raw stub.
- Added detailed Orders, Payments, Vault, Subscriptions, Webhooks, Tracking, and Partner Referrals contract coverage plus rough navigation for the remaining API families.
- Corrected OpenAPI format metadata, separated Catalog Products from Subscriptions, and fixed the Orders `stored_credential.payment_type` versus Vault `usage_pattern` boundary.
- Updated [[paypal-checkout]], [[paypal-vault]], [[paypal-subscriptions]], [[paypal-payouts]], and [[disputes]]; PayPal source count increased by one for the new changelog.

## [2026-08-10] ingest | paypal/paypal-typescript-server-sdk `@paypal/paypal-server-sdk@2.4.0`

- Approved and processed work item `github-8cb8ce44195e817fa27b` in delta mode after serial review of the 65-path ingest packet.
- Compared the 397-file, 924,075-byte exact-SHA capsule at `dbdbdd06f18a06d633c66bbc27d7d7a54283e1a3` directly with the preserved `2.3.0` baseline.
- Added typed `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` order processing and explicit default-base selection for OAuth token acquisition.
- Classified controller authentication/response sections, read-only metadata, and normalized documentation links as generated contract clarification rather than new payment availability.
- Preserved the `2.3.0` baseline and updated its attribution from unresolved to the upstream ESM/CommonJS build-difference fix; `2.4.0` release notes remain unavailable.

## [2026-08-10] ingest | paypal/paypal-typescript-server-sdk `@paypal/paypal-server-sdk@2.3.0`

- Approved and processed work item `github-ef410a66e2c35433250d` in full mode after serial review of all 399 required paths.
- Hash-verified the 396-file, 911,587-byte exact-SHA capsule at `raw/github/paypal/paypal-typescript-server-sdk/snapshots/2026-08-10-b37cec5/manifest.json`.
- Migrated the April README-level stub into the canonical PayPal/GitHub hierarchy and added a separate package-qualified changelog without discarding the older summary.
- Added exact client defaults, five-controller coverage, endpoint-header boundaries, payment-source models, and full subscription lifecycle coverage; corrected the Vault controller method names.
- Recorded that `2.3.0` had no release notes in its collected release record, so baseline behavior was not attributed as a `2.3.0` addition at this stage.
- Updated [[paypal-checkout]], [[paypal-vault]], and [[paypal-subscriptions]].

## [2026-08-09] ingest | paypal/paypal-sdk-logos `default-branch@4c39c1e`

- Approved and processed work item `github-459cb24ea09ef7b97664` in full mode after serial review of all 110 required paths.
- Hash-verified the 105-file, 403,783-byte public-source capsule at `raw/github/paypal/paypal-sdk-logos/snapshots/2026-08-09-4c39c1e/manifest.json`.
- Preserved the exact `2.3.3` generated-SVG baseline, migrated the cumulative source into the canonical PayPal/GitHub hierarchy, and added a separate commit-qualified changelog through package `2.3.7`.
- Added inline/external rendering, CDN/color fallback, current logo/rebrand surfaces, release/deployment process, and trademark-license boundaries.
- Recorded that logo presence does not establish merchant eligibility, regional availability, payment enablement, or protected-mark usage permission; no payment concept changed.

## [2026-08-08] ingest | paypal/paypal-js React `10.3.0`

- Approved and processed work item `github-9ce02cb999656064a1a6` in delta mode after serial full-read review of all 13 required paths.
- Ingested `@paypal/react-paypal-js@10.3.0` at exact SHA `1ce6b30db4b7bcec8177a0c25aaf6408c6d523f2`; no `@paypal/paypal-js` release or dependency update is attached.
- Added typed `merchant_info.merchant_origin` support for server eligibility requests, the release-noted Google Pay payments-flow impact, and response-body eligibility diagnostics.
- Updated [[source-github-paypal-js]], [[changelog-github-paypal-js]], and [[paypal-google-pay]] without adding a concept, contradiction, or PayPal source count.

## [2026-08-05] ingest | paypal-examples/paypal-sdk-server-side-integration `default-branch@5409a3b`

- Approved and processed work item `github-849ba0a66c8ae04ad9da` in full mode after serial review of all 41 required paths.
- Hash-verified the 36-file, 101,281-byte immutable snapshot at `raw/github/paypal/paypal-sdk-server-side-integration/snapshots/2026-08-04-5409a3b/manifest.json`; two tests totaling 4,537 bytes were excluded by policy.
- Established a cumulative historical source and separate commit-qualified changelog for the September 2023 JS SDK 5.1.x server-side sample.
- Added server-owned amount construction, partner headers, Hosted Fields, one-key capture retry, shipping patches, and subscription create, activate, and revise orchestration.
- Preserved API-base precedence, order-retrieval, duplicate response parsing, shipping validation/arithmetic, subscription validation, revise-response, idempotency, and TypeScript defects as explicit warnings.
- Updated [[paypal-checkout]], [[paypal-expanded-checkout]], and [[paypal-subscriptions]] while keeping current documentation and the newer v6 sample authoritative.

## [2026-08-04] ingest | paypal-examples/v6-web-sdk-sample-integration `default-branch@b5f2df2`

- Approved and processed work item `github-6403ae7181617adc4020` in full mode after serial review of all 262 required paths totaling 1,585,894 bytes.
- Hash-verified the 257-file, 854,493-byte immutable snapshot at `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/manifest.json`; three tests, seven images, and one lockfile were excluded by policy.
- Preserved the April 2026 `dd9ef8a` review, moved the cumulative source into the canonical PayPal/GitHub hierarchy, and added a separate `dd9ef8a` to `b5f2df2` changelog.
- Added React v10.1.0 multi-flow, Fastlane, Google Pay 3DS, Apple Pay vaulting, expanded server routes, and 46 local-method implementations.
- Recorded that six local-method implementations explicitly capture despite the shared README's universal auto-completion claim, and kept merchant eligibility outside the sample's evidence boundary.
- Updated [[paypal-checkout]], [[paypal-apm]], [[paypal-fastlane]], [[paypal-google-pay]], [[paypal-apple-pay]], [[paypal-vault]], and [[paypal-subscriptions]].

## [2026-07-31] ingest | paypal/paypal-android `2.3.0`

- Approved and processed work item `github-c2ebe224d536e16acded` in full mode.
- Read the complete 245-path assignment, including the 242-file, 567,836-byte exact-SHA capsule at `raw/github/paypal/paypal-android/snapshots/2026-07-31-d69a2fa/manifest.json`; tests, fixtures, CI, binaries, and tooling were excluded by policy.
- Preserved the listener-era review and added the v2 callback/result model, explicit browser challenge completion, process-restorable state, card and PayPal vault flows, PaymentButtons, fraud data, and demo server contract.
- Isolated the exact `2.3.0` asynchronous `PayPalWebCheckoutClient.start(activity, request, callback)` addition from the broader `2.0.0` migration and intermediate finish/cancellation changes.
- Confirmed that the PayPal web funding enum, buttons, demo, and retained `Venmo` public surface expose no native Venmo integration.
- Updated [[paypal-android-sdk]] and [[paypal-vault]], migrated the cumulative source into the canonical PayPal/GitHub hierarchy, and added a separate changelog without changing PayPal's source count.

## [2026-07-31] ingest | paypal/paypal-ios `2.0.1`

- Approved and processed work item `github-5c8c7287ce91fe6f34c2` in full mode.
- Read the complete 148-path ingest assignment, including the 145-file, 281,036-byte exact-SHA capsule at `raw/github/paypal/paypal-ios/snapshots/2026-07-31-2008a6d/manifest.json`; tests and fixtures were excluded by policy.
- Preserved the older delegate-era review and added the v2 `Result`/async migration, public domain errors, error-based cancellation handling, card and PayPal vault flows, PaymentButtons, fraud data, and privacy evidence.
- Isolated the exact `2.0.1` deep-link cancellation fixes from the broader `2.0.0` migration.
- Confirmed the native PayPal checkout and button funding-source enums do not expose Venmo; a stale comment is not capability evidence.
- Recorded the PayPal vault `usage_type` discrepancy and repository license metadata mismatch without changing PayPal's source count.

## [2026-07-30] ingest | paypal/paypal-js React `10.2.1`

- Approved and processed work item `github-ca78b4ec339be0d6bdb8` in delta mode.
- Read the 20-path ingest packet and the 147-file, 1,098,433-byte exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/manifest.json`; 97 test/fixture files were excluded by policy.
- Ingested `@paypal/react-paypal-js@10.2.1` at SHA `7ff3eeec13e734f24f6e8fbf9aded68437c1398e`; no core package release is attached to this change set.
- Added the server-hydration/client-fetch race fix and resolved-response SSR guidance to [[source-github-paypal-js]], [[changelog-github-paypal-js]], and [[paypal-checkout]].
- No new concept, contradiction, payment behavior, Braintree behavior, or PayPal source count was introduced.

## [2026-07-30] ingest | paypal/paypal-js core `10.1.0` and React `10.2.0`

- Approved and processed work item `github-c2f5968bcd8357fc29d5` in delta mode.
- Read the 38-path ingest packet and the 150-file, 1,138,032-byte exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/manifest.json`; 97 test/fixture files were excluded by policy.
- Ingested `@paypal/paypal-js@10.1.0` and `@paypal/react-paypal-js@10.2.0` as separate package releases sharing SHA `b496f3a7ea2a547b99ea5fb9895dfaf8cd01f6a3`.
- Added loader prototype-pollution protection, non-null Messages failure content, Braintree PayPal Messages, the `fetchEligibleMethods()` migration, and corrected server-hydration reuse.
- Updated [[paypal-checkout]], [[paypal-pay-later]], and [[paypal-braintree-integration]] without adding a new concept, contradiction, or PayPal source count.

## [2026-07-23] ingest | paypal/paypal-checkout-components `5.0.425`

- Approved and processed work item `github-f8c98215ba0bd54e6149` in full mode.
- Read the 325-file, 1,985,255-byte exact-SHA capsule at `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/manifest.json`; tests and fixtures were excluded by policy.
- Preserved the `4.1.47` baseline and added the accumulated v5 component architecture, exact bfcache patch, Venmo desktop/QR history, and experiment-gated vault-without-purchase behavior.
- Updated [[paypal-checkout]], [[paypal-vault]], and [[paypal-expanded-checkout]] without changing PayPal's source count.

## [2026-07-23] ingest | paypal/paypal-js core `10.0.3` and React `10.1.2`

- Approved and processed work item `github-92e87b7fea5fb1703585` in full mode.
- Read and hash-verified the 146-file, 997,074-byte exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-22-3caece5/manifest.json`; 95 test/fixture files were excluded by policy.
- Ingested `@paypal/paypal-js@10.0.3` and `@paypal/react-paypal-js@10.1.2` as separate package releases sharing SHA `3caece5256428b6b5c713decbaec10ff7d785e9f`.
- Added v6 Venmo save-payment types, React Apple Pay disabled-prop removal, and PayPal Messages `TEXT` logo typing.
- Updated [[paypal-vault]], [[paypal-apple-pay]], and [[paypal-pay-later]].
- Preserved and flagged the conflict between older no-Venmo-purchase-later product guidance and the new package type; runtime availability remains unconfirmed.

## [2026-07-23] ingest | paypal/paypal-js core `10.0.2` and React `10.1.1`

- Approved and processed work item `github-986685252a62505561c4` in full mode.
- Read and hash-verified the 146-file, 994,570-byte exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/manifest.json`; 95 test/fixture files were excluded and historical stories remained available in prior capsules.
- Ingested `@paypal/paypal-js@10.0.2` and `@paypal/react-paypal-js@10.1.1` as separate package releases sharing SHA `3d72ac928b059cffab3c004d83656bd964ff4a1b`.
- Recorded the core `/sdk-v6` default export condition that prevents condition-sensitive tooling from falling back to v5.
- Recorded the React v5 Storybook 6-to-10 migration and separate-workspace extraction without treating removed in-package stories as removed payment support.
- No concept or contradiction update was required because the release changes package resolution and development tooling, not payment behavior.

## [2026-07-23] ingest | paypal/paypal-js core `10.0.1` and React `10.1.0`

- Approved and processed work item `github-ee6197518787f8152774` in full mode.
- Read and hash-verified the 176-file, 1,246,268-byte exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/manifest.json`; 95 test/fixture files were excluded by policy.
- Ingested `@paypal/paypal-js@10.0.1` and `@paypal/react-paypal-js@10.1.0` as separate package releases sharing SHA `59cb2ce64d158ac4f4cabecdd82f7b4191a8dff3`.
- Added typed v6 DOM elements, legacy Buttons Venmo setup-token approval data, Braintree Pay Later and eligibility, server environment validation, Google Pay setup errors, and eligibility lifecycle fixes.
- Recorded the release-note contradiction for checkout-with-vault shipping options in [[paypal-braintree-integration]], [[source-github-paypal-js]], and [[changelog-github-paypal-js]].
- Updated [[paypal-checkout]], [[paypal-vault]], and [[paypal-google-pay]] while preserving all earlier package sections.

## [2026-07-23] ingest | paypal/paypal-js coordinated `10.0.0` transition

- Approved and processed work item `github-bd7fe849961b5c6b9964` in full mode.
- Read and hash-verified the 171-file, 1,206,475-byte exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/manifest.json`; 89 tests were excluded and stories remained eligible.
- Ingested `@paypal/paypal-js@10.0.0` and `@paypal/react-paypal-js@10.0.0` as separate package releases sharing SHA `4bd05aba2f3263f0ea4694140dc71dfe1dd5b429`.
- Added the required v6 `environment` migration to [[paypal-checkout]], [[source-github-paypal-js]], and [[changelog-github-paypal-js]] while preserving all v8 and v9 knowledge.
- Kept the evidence boundary explicit: the release changes environment selection, not payment functionality, and does not establish a change to the separate Braintree provider.

## [2026-07-23] ingest | paypal/paypal-js v9 major transition

- Approved and processed work item `github-aa80084a50abf57e06d7` in full mode.
- Read and hash-verified the 198-file, 1,250,862-byte exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/manifest.json`; 96 tests were excluded and stories remained eligible.
- Ingested `@paypal/paypal-js@9.8.0` and `@paypal/react-paypal-js@9.3.0` as separate package releases sharing SHA `31eb658ac885a490d38ef34e471c069b0c6e49cb`.
- Added v9 component, provider, eligibility, Card Fields, Google Pay, and Braintree knowledge to [[source-github-paypal-js]] and [[changelog-github-paypal-js]] without removing either v8 baseline.
- Created [[paypal-braintree-integration]] and updated [[paypal-checkout]], [[paypal-expanded-checkout]], [[paypal-google-pay]], and [[paypal-vault]].
- Corrected [[source-github-paypal-js-v6]]: v9 `PayPalProvider` does not automatically call `findEligibleMethods()`.

## [2026-07-23] ingest | paypal/paypal-js `@paypal/react-paypal-js@8.9.2`

- Approved and processed work item `github-b11f1f62c66a78b84806` in full mode.
- Read and hash-verified the 101-file exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/manifest.json`; 36 tests were excluded and integration stories were retained.
- Updated [[paypal-expanded-checkout]] with React Card Fields callback-freshness behavior.
- Added the React v8 baseline to [[source-github-paypal-js]] and [[changelog-github-paypal-js]].
- Recorded the dependency move to `@paypal/paypal-js ^9.0.0` without marking that core package release as ingested.

## [2026-07-23] ingest | paypal/paypal-js `@paypal/paypal-js@8.4.2`

- Approved and processed work item `github-8416828e1141b2d896ea` in full mode.
- Read the exact-SHA capsule at `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/manifest.json`, its 100 assigned files, and the package release notes.
- Updated [[paypal-checkout]] with package-qualified historical v6 evidence.
- Moved the cumulative source authority to `wiki/sources/paypal/github/source-github-paypal-js.md`.
- Created [[changelog-github-paypal-js]] as the separate release ledger.
- Recorded `@paypal/react-paypal-js@8.9.1` only as collateral repository context; no React release was ingested.
- Preserved the legacy v8 and later v6/v9 source pages as historical supporting evidence.
