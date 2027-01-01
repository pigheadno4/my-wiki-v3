---
title: "GitHub changelog: braintree/braintree-web"
type: source
date_ingested: 2026-07-28
date_updated: 2027-01-01
original_format: github-repo
raw_files:
  - "github/braintree/braintree-web/snapshots/2027-01-01-9672fcf/manifest.json"
  - "github/braintree/braintree-web/supplements/2027-01-01-9672fcf-df525189/manifest.json"
  - "github/braintree/braintree-web/snapshots/2026-11-05-0b98956/manifest.json"
  - "github/braintree/braintree-web/snapshots/2026-10-19-f3357c4/manifest.json"
  - "github/braintree/braintree-web/snapshots/2026-09-27-893d4e7/manifest.json"
  - "github/braintree/braintree-web/supplements/2026-09-27-893d4e7-1540eb0a/manifest.json"
  - "github/braintree/braintree-web/snapshots/2026-09-15-732ed09/manifest.json"
  - "github/braintree/braintree-web/snapshots/2026-07-28-41460fb/manifest.json"
  - "github/braintree/braintree-web/snapshots/2026-07-27-bae582d/manifest.json"
tags: [braintree, javascript-sdk, changelog, github-repository]
---

## Overview

Chronological release synthesis for `braintree/braintree-web`. Cumulative implementation knowledge belongs in [[source-github-braintree-web]] and the linked immutable snapshots.

Stable baseline: `braintree-web@3.148.0`. The September `4.0.0-alpha.0` entry is a separately pinned preview, ordered by publication date rather than major number.

## `braintree-web@3.148.0` (release notes: 2026-11-02)

`braintree-web@3.147.0` -> `braintree-web@3.148.0`; SHA `0b989560481a1274a8fda27e426f6297d3bde552`. GitHub publication `2026-11-04T17:26:41Z`, collected 2026-11-05, approved focused-reading delta ingested 2026-11-06. All prior history remains below.

**Findings:** PayPal v6 teardown now awaits client and the currently assigned frame-service promise and calls frame-service cleanup before analytics. Rejected prerequisites still bypass the callback; early authorization-only teardown can capture an undefined frame-service promise before client resolution assigns it. This is not race-free deferred initialization, comprehensive hosted-resource destruction or repeat-teardown proof. Fourteen Storybook files add cleanup controls, including both initial vaulting and edit wrappers in the saved-payment story.

**Shopper metadata:** optional create `shopperSessionId` can reach newly created delegated SDK instances, but storage is module-wide and guarded by `window.paypal` identity. Recording before SDK loading/replacement can lose the value; another wrapper can overwrite it; existing/pending instance branches do not update it. The release-note wording is qualified in the source and integration concept. A helper-only stub check is not hosted-browser proof. This metadata is not authentication, a preferred vaulted token or payment confirmation, and does not establish an independent PayPal JS/React release change.

**Instant Verification and dependencies:** strip only the exact trailing literal `?customer_id=` from string authorization fingerprints before the redirect's `at` parameter. No general query stripping or JWT validation. Direct `credit-card-type` changes `10.2.0` -> `10.3.1`; dependency internals were not audited.

**Migration:** none mandated by the notes. Handle awaited cleanup failures, track each wrapper, test fresh/preloaded/replaced SDK and concurrent wrappers before relying on shopper metadata, and exercise the exact Instant Verification shim. Earlier app-switch, locale, saved-payment and nonce/server boundaries remain intact.

**Reading and updates:** 20 modified/313 unchanged retained files; all 666 prior/current size/SHA-256/Git blob checks pass. Changed source/content sections, affected prior/dependency code, release evidence, comparison and complete cumulative wiki history read under the approved focus exception; unchanged ranges/files, raw changelog history and inventories checked mechanically. All 23 upstream dispositions reconcile; no gaps/unclassified changes. Two existing concepts updated first, then cumulative source/changelog/company/catalog/logs. Source count unchanged; no new cross-company comparison. No upstream suite/build/browser/payment execution, raw mutation or supplement.

**Evidence:** [snapshot](../../../../raw/github/braintree/braintree-web/snapshots/2026-11-05-0b98956/manifest.json), [release manifest](../../../../raw/github/braintree/braintree-web/releases/braintree-web/3.148.0/2026-11-05/manifest.json), [release notes](../../../../raw/github/braintree/braintree-web/releases/braintree-web/3.148.0/2026-11-05/release-notes.md), [comparison manifest](../../../../tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.147.0--3.148.0/comparison.json), [readable comparison](../../../../tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.147.0--3.148.0/comparison.md) and [patch](../../../../tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.147.0--3.148.0/diff.patch). Exact source links and five quotes: [[source-github-braintree-web]].

## `braintree-web@3.147.0` (2026-10-12)

`braintree-web@3.146.0` -> `braintree-web@3.147.0`; SHA `f3357c49c7b71f079d031c3ddf89cdfe444f6511`. Approved full additive ingest on 2026-10-19 with focused reading, overriding the generated delta/high recommendation for initialization and redirect-recovery changes.

**Findings:** PayPal v6 payment and billing-agreement wrappers add Promise-returning `hasReturned()` and `resume()` through a lazy memoized delegated session. The common payment wrapper also covers Pay Later and checkout-with-vault. Await the return check; a prior start on the return page is unnecessary. Setup failure can remain cached in that wrapper, and initial start remains a separate session-creation/user-activation path. Return success analytics is not transaction settlement. Saved-payment editing and vault-initiated checkout remain separate preserved capabilities.

**Locale:** underscore-to-hyphen normalization reaches new instances and supported existing/pending instance updates; eligibility reuses the checkout initialization path. Locale is page-wide, shared with the current `window.paypal` identity, not per-button isolation. Comments say last successfully applied locale, but code records requested/pending locale before success and retains it on creation failure; this discrepancy is qualified in [[source-github-braintree-web]] and [[paypal-braintree-integration]].

**Hosted Fields:** validate the copied BIN length once, freeze the forwarded property, allow numeric 6/8 or omission, reject other public inputs. The internal card model separately defaults invalid/missing input to 6. This is bounded getter/value-divergence hardening, not comprehensive security proof. `inject-stylesheet` changes 7.0.0 -> 7.1.0; its internals were not audited.

**Migration:** no mandatory migration is stated. Adopt awaited return detection after SDK loading, recreate the correct wrapper/configuration on return, handle cached initialization errors, preserve server-owned buyer/order/nonce processing, coordinate locale across components, and test BIN-length boundaries. No automatic update to the independent PayPal sample or React wrapper is inferred.

**Reading and updates:** snapshot 333 files: eight modified and 325 unchanged; all 666 prior/current hashes and sizes verified. Changed implementation/content, affected prior code and retained dependencies read; unchanged source ranges, changelog history, manifests and duplicated comparisons checked mechanically under the approved focus exception. Effective full list 342 paths; not a complete semantic read of every unchanged file or upstream tree. Thirteen upstream changes reconcile without packet gaps/unclassified changes. Concepts updated first, then source/changelog, company, index and logs; old history and source count preserved. No supplement, upstream tests, build, browser or payment execution.

**Evidence:** [snapshot](../../../../raw/github/braintree/braintree-web/snapshots/2026-10-19-f3357c4/manifest.json), [release identity](../../../../raw/github/braintree/braintree-web/releases/braintree-web/3.147.0/2026-10-19/manifest.json), [release notes](../../../../raw/github/braintree/braintree-web/releases/braintree-web/3.147.0/2026-10-19/release-notes.md), [comparison](../../../../tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.146.0--3.147.0/comparison.json). Exact code links and five quotes: [[source-github-braintree-web]].

## `braintree-web@3.146.0` (2026-09-15)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `braintree-web` | `3.145.0` | `3.146.0` | `893d4e786f4161c3b96c5d34425752c5b63ff84d` | Full additive; approved focused reading |

**Important findings:** v6 adds `createEditSavedPaymentSession()` and the saved-payment web component flow for an existing vaulted PayPal agreement. Earlier returning-buyer vault-initiated checkout and non-v6 Edit FI remain separate historical capabilities. `autoRedirect` and `fullPageOverlay` reach delegated session starts. Hosted Fields guards dangerous model-path keys; Payment Request, 3DS completion, and UnionPay gain explicit frame targets. Payment Request also verifies domains. `framebus` updates from `6.1.0` to `6.2.0`.

**Integration impact:** generate a client token with the persistent preferred vaulted token, not a nonce; create a fresh Braintree client/adapter; insert `<paypal-saved-payment-methods>` before SDK loading; create/start the edit session; tokenize approval and process the nonce server-side. The demo helper maps `preferredPaymentMethodToken` to GraphQL `input.clientToken.paymentMethodId`. Defaults are authorize intent and Continue (`commit: false`). JWT exchange failure does not abort setup, so verify the saved-method display and handle start/tokenization errors separately.

**Safety and compatibility:** the sandbox helper embeds credential-bearing GraphQL requests in browser code and can fall back to a static client token. Production implementations must relocate privileged calls and ownership/amount checks to the server; fallback tokens do not guarantee saved-method context. No end-to-end payment or security acceptance is claimed. Independently retained PayPal JS core `11.1.1` / React `10.5.1` do not supply a dedicated typed wrapper for the new Braintree method.

**Migration action:** no mandatory migration is stated. For adopters, test an existing vaulted buyer, missing/wrong token context, JWT/display failure, cancellation, successful tokenization and server processing, plus affected iframe and presentation paths. The sample itself stops at displaying a nonce, not a completed server transaction.

**Updated source sections:** v6 View/Edit Saved Payment; presentation forwarding; hardening; grounding excerpts; release findings and evidence links. All `3.143.0` through `3.145.0` knowledge remains.

**Reading and evidence boundary:** one added and twelve modified retained files; 320 unchanged files. User-approved full-mode override with a one-time focused-reading exception, unchanged-file and historical-changelog checks, and one immutable helper supplement. Both snapshot inventories (665 files total) passed SHA-256 checks. Tests/lockfile/tooling exclusions do not establish runtime behavior. No upstream test suite or hosted checkout was run.

**Evidence:**

- [Snapshot manifest](../../../../raw/github/braintree/braintree-web/snapshots/2026-09-27-893d4e7/manifest.json)
- [Release manifest](../../../../raw/github/braintree/braintree-web/releases/braintree-web/3.146.0/2026-09-27/manifest.json) and [release notes](../../../../raw/github/braintree/braintree-web/releases/braintree-web/3.146.0/2026-09-27/release-notes.md)
- [Comparison](../../../../tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.145.0--3.146.0/comparison.md) and [comparison manifest](../../../../tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.145.0--3.146.0/comparison.json)
- [Edit demo](../../../../raw/github/braintree/braintree-web/snapshots/2026-09-27-893d4e7/files/.storybook/stories/PayPalCheckoutV6/EditSavedPayment.stories.ts)
- [Helper supplement](../../../../raw/github/braintree/braintree-web/supplements/2026-09-27-893d4e7-1540eb0a/manifest.json) and [helper source](../../../../raw/github/braintree/braintree-web/supplements/2026-09-27-893d4e7-1540eb0a/files/.storybook/utils/sdk-config.ts)
- [Evidence attachment](../../../../tracking/github/repos/braintree/braintree-web/evidence-attachments/github-9eb53b57a85a75efdb3e/attachment.json)

## `braintree-web@4.0.0-alpha.0` (2026-09-14, pinned prerelease)

Initial independent prerelease -> `braintree-web@4.0.0-alpha.0` at SHA `9672fcf9dcd6100b74ca863e8691bb7bfc019dc6`. GitHub publication `2026-09-14T20:12:55Z`. Full additive ingest on 2027-01-01 with focused reading, 251 retained files and one same-SHA migration guide. No prior alpha or sequential comparison. The release notes call this v4.0.0, but the tag, manifest and [README](../../../../raw/github/braintree/braintree-web/snapshots/2027-01-01-9672fcf/files/README.md#L5) identify a preview, not stable v4. The later `3.148.0` remains the stable baseline.

- **Migration:** replace trailing error-first callbacks with Promises, check ES2017 support and GraphQL configuration paths, and distinguish new HTTP/GraphQL errors. Check for 17 exported components vs 23 on stable v3. Review discrepancies about environment casing, the Data Collector failure and `@braintree/wrap-promise` against the retained source.
- **PayPal:** provide v5 `pageType` and explicitly request `authorize` in both loader and payment creation for delayed capture. Keep v6 lifecycle callbacks. Tokenize the complete approval object including `billingToken` for pay-and-save. The examples do not complete a server charge or create a subscription. Do not assume the later v3 `hasReturned`/`resume`, shopper-session or teardown features.
- **Venmo:** specify `paymentMethodUsage` and a nonempty string `totalAmount` for single use. Handle payment context, different QR/mobile payloads, specific cancellation codes and unprefixed usernames. Multi-use is not a completed vault operation.
- **Wallets and cards:** test Apple Pay JS loading and capabilities, Google Pay v2, Hosted Fields options and 3DS2 event continuations/nested liability flags. The US bank login flow is gone.
- **Updated:** the separate preview section of [[source-github-braintree-web]], [[braintree-web-sdk]], [[paypal-braintree-integration]], [[braintree-payment-methods]], [[braintree-apple-pay]], [[braintree-3d-secure]] and [[braintree]]. Stable v3 sections and periodic selection remain independent.

- [4.0.0-alpha.0 snapshot](../../../../raw/github/braintree/braintree-web/snapshots/2027-01-01-9672fcf/manifest.json), [release identity](../../../../raw/github/braintree/braintree-web/releases/braintree-web/4.0.0-alpha.0/2027-01-01/manifest.json) and [release notes](../../../../raw/github/braintree/braintree-web/releases/braintree-web/4.0.0-alpha.0/2027-01-01/release-notes.md)
- [4.0.0-alpha.0 migration guide](../../../../raw/github/braintree/braintree-web/supplements/2027-01-01-9672fcf-df525189/files/MIGRATION.md), [supplement manifest](../../../../raw/github/braintree/braintree-web/supplements/2027-01-01-9672fcf-df525189/manifest.json) and [evidence attachment](../../../../tracking/github/repos/braintree/braintree-web/evidence-attachments/github-99e800280a0c7b5ed538/attachment.json)
- [4.0.0-alpha.0 full packet](../../../../tracking/github/repos/braintree/braintree-web/ingest-packets/github-99e800280a0c7b5ed538/packet.json) and [reading list](../../../../tracking/github/repos/braintree/braintree-web/ingest-packets/github-99e800280a0c7b5ed538/packet.md)

## `braintree-web@3.145.0` (2026-08-24)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `braintree-web` | `3.144.0` | `3.145.0` | `732ed094354d650605e678d98246ce6332952ad3` | Delta (high priority) |

**Important findings:** PayPal Checkout v6 sends billing-token and checkout identifiers together for checkout-with-vault and conditionally exposes the gateway's `implicitlyVaultedPaymentMethodToken`. Venmo desktop QR gains ECD-gated billing/shipping-address passthrough, a refreshed modal, custom fonts, and rescan handling. Deferred client loading retries once; popup flows observe suspend/resume and recheck closure. FraudNet reports load failures and Fastlane preserves underlying errors. `@braintree/asset-loader` changes from `2.0.3` to `2.1.0`; `qrcode@1.5.4` is added.

**Developer or merchant impact:** Pass the full approval data, including `billingToken`, for checkout-with-vault; verify any independently versioned wrapper forwards it. Desktop address collection requires ECD enablement and the modern `paymentMethodUsage` mutation. Returned addresses and vaulted tokens remain backend-dependent. Popup recovery analytics is emitted before tokenization and must not be treated as payment success.

**Migration action:** No mandatory migration is stated in the release notes. Exercise checkout-with-vault, ECD-disabled and enabled Venmo QR paths, rescan/cancel, background-return handling, and script-load failure in the merchant integration. The repository adds npm `>11.7.0`; do not interpret this as a browser requirement. The v6 script loader changes independently of the non-v6 loader; Fastlane's external loader remains `1.2.1`.

**Updated source sections:** PayPal Checkout v6; Venmo; loading and popup recovery; grounding excerpts; exact release findings. Existing `3.143.0` and `3.144.0` knowledge is preserved.

**Evidence boundary:** All 29 added/modified retained files and their diffs were read fully; 303 retained files are unchanged. All 47 upstream changes reconcile to 29 retained and 18 excluded dispositions. For this work item only, the user approved mechanical disposition validation instead of full reading of excluded test/lockfile/tooling diffs. Exact file hashes were checked; upstream tests and hosted payment flows were not run.

**Evidence:**

- Release manifest: `raw/github/braintree/braintree-web/releases/braintree-web/3.145.0/2026-09-15/manifest.json`
- Release notes: `raw/github/braintree/braintree-web/releases/braintree-web/3.145.0/2026-09-15/release-notes.md`
- Snapshot manifest: `raw/github/braintree/braintree-web/snapshots/2026-09-15-732ed09/manifest.json`
- Comparison manifest: `tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.144.0--3.145.0/comparison.json`
- [Readable comparison](../../../../tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.144.0--3.145.0/comparison.md)
- [PayPal v6 tokenization](../../../../raw/github/braintree/braintree-web/snapshots/2026-09-15-732ed09/files/src/paypal-checkout-v6/paypal-checkout-v6.js)
- [Venmo desktop implementation](../../../../raw/github/braintree/braintree-web/snapshots/2026-09-15-732ed09/files/src/venmo/external/venmo-desktop.js)
- [Shared deferred loader](../../../../raw/github/braintree/braintree-web/snapshots/2026-09-15-732ed09/files/src/lib/create-deferred-client.js)
- [FrameService](../../../../raw/github/braintree/braintree-web/snapshots/2026-09-15-732ed09/files/src/lib/frame-service/external/frame-service.js)

## `braintree-web@3.144.0` (2026-07-27)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `braintree-web` | `3.143.0` | `3.144.0` | `41460fba05c1ea1222e795b36a10765a6699b8e7` | Full |

**Important findings:** PayPal Checkout adds View/Edit Funding Instrument for returning buyers with a vaulted Billing Agreement and a client token generated with `preferredPaymentMethodToken`. PayPal Checkout v6 forwards new plan, locale, presentation, risk, and shipping options. Venmo creation now survives failure of the incognito-detection promise. `framebus` moves from `6.0.3` to `6.1.0`.

**Developer or merchant impact:** Eligible Braintree merchants can expose PayPal saved-payment-method editing in checkout and configure more of the v6 experience/session payload. A browser-detection failure no longer aborts Venmo component creation.

**Migration action:** No mandatory migration is documented. Edit FI requires server-side client-token generation with a preferred payment-method token plus `editBillingAgreement: true` in the checkout payment resource. Treat the new v6 fields as optional and validate product eligibility and supported combinations against current guidance.

**Updated source sections:** Evidence boundary; PayPal Checkout v6; PayPal View/Edit Funding Instrument; Venmo; exact release findings; Braintree company and integration concepts.

**Evidence boundary:** The comparison shows 319 retained files are byte-identical, 10 files changed, and one story was added. Edit FI availability depends on client-token context and delegated PayPal SDK `SavedPaymentMethods`; incognito-detection fallback does not prove private-browser support.

**Evidence:**

- Release manifest: `raw/github/braintree/braintree-web/releases/braintree-web/3.144.0/2026-07-28/manifest.json`
- Release notes: `raw/github/braintree/braintree-web/releases/braintree-web/3.144.0/2026-07-28/release-notes.md`
- Snapshot manifest: `raw/github/braintree/braintree-web/snapshots/2026-07-28-41460fb/manifest.json`
- Comparison manifest: `tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.143.0--3.144.0/comparison.json`
- Readable comparison: `tracking/github/repos/braintree/braintree-web/comparisons/braintree-web/3.143.0--3.144.0/comparison.md`
- Edit FI story: `raw/github/braintree/braintree-web/snapshots/2026-07-28-41460fb/files/.storybook/stories/PayPalCheckout/PayPalCheckoutEditFI.stories.ts`
- PayPal Checkout implementation: `raw/github/braintree/braintree-web/snapshots/2026-07-28-41460fb/files/src/paypal-checkout/paypal-checkout.js`
- PayPal Checkout v6 implementation: `raw/github/braintree/braintree-web/snapshots/2026-07-28-41460fb/files/src/paypal-checkout-v6/paypal-checkout-v6.js`
- Venmo entry point: `raw/github/braintree/braintree-web/snapshots/2026-07-28-41460fb/files/src/venmo/index.js`

## `braintree-web@3.143.0` (2026-06-11)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `braintree-web` | Initial baseline | `3.143.0` | `bae582d791026c143abb91c3bdcada92b8c060f6` | Full |

**Important findings:** The release updates `credit-card-type` to `10.2.0` and replaces `@paypal/accelerated-checkout-loader` with `@paypal/fastlane-sdk-loader`.

**Developer or merchant impact:** The package now loads Fastlane through the renamed loader dependency. The release notes do not identify a checkout-flow or public-API behavior change.

**Migration action:** No application migration is documented for this release. Integrations that directly inspect or constrain dependency package names should account for the loader rename.

**Updated source sections:** Package and client architecture; Fastlane dependency; exact release findings; Braintree company baseline.

**Evidence boundary:** This is the first retained Braintree Web baseline, so no prior exact-SHA comparison exists. Patch findings come from the release notes and package manifest; broader source-page findings describe accumulated `3.143.0` behavior.

**Evidence:**

- Release manifest: `raw/github/braintree/braintree-web/releases/braintree-web/3.143.0/2026-07-27/manifest.json`
- Release notes: `raw/github/braintree/braintree-web/releases/braintree-web/3.143.0/2026-07-27/release-notes.md`
- Snapshot manifest: `raw/github/braintree/braintree-web/snapshots/2026-07-27-bae582d/manifest.json`
- Package manifest: `raw/github/braintree/braintree-web/snapshots/2026-07-27-bae582d/files/package.json`
- Repository changelog: `raw/github/braintree/braintree-web/snapshots/2026-07-27-bae582d/files/CHANGELOG.md`
