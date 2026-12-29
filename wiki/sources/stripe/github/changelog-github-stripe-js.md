---
title: "GitHub changelog: stripe/stripe-js"
type: source
date_ingested: 2026-07-30
date_updated: 2026-12-29
original_format: github-repo
raw_files:
  - "github/stripe/stripe-js/snapshots/2026-12-29-d733afe/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-12-29-9a18803/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-11-29-62262ed/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-11-29-6287f71/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-09-27-ad7bd52/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-09-01-9c83132/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/manifest.json"
  - "github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/manifest.json"
tags: [stripe, stripe-js, javascript, typescript, changelog, github-repository]
---

## Overview

Chronological release synthesis for `stripe/stripe-js`. Cumulative implementation knowledge belongs in [[source-github-stripe-js]] and the linked immutable snapshots.

## Unreleased `default-branch@d733afe` (2026-12-22 UTC)

Full additive ingest with focused reading on 2026-12-29, item `github-3649e1a54695454cf64c`. From `@stripe/stripe-js@10.5.1` (`9a18803c967cecd4ad260733aeb33cedba21220c`) to `master` (`d733afeec4590c8cb82f63e09b208b561a1ac42e`). This records two commits, not a new release. The latest stable entry remains `10.5.1`.

- **2026-12-16, [e1d9b28](https://github.com/stripe/stripe-js/commit/e1d9b2806e3c413447b7f9dd670980498aaadeef):** [PaymentRequestUpdateDetails.status](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/payment-request.d.ts#L500) is required. Supply `'success'` or `'fail'` in both shipping callbacks; `'invalid_shipping_address'` is address-only. Omitting status now fails strict TypeScript checks (TS2345). See [[source-github-stripe-js#Payment Request shipping at d733afe|the migration example]].
- **2026-12-22, [d733afe](https://github.com/stripe/stripe-js/commit/d733afeec4590c8cb82f63e09b208b561a1ac42e):** [initCheckoutFormSdk](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/stripe.d.ts#L1324) drops its beta notice. [Compact layout](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/files/types/stripe-js/checkout.d.ts#L493) explicitly requires beta access. Other Form SDK beta notices remain. No signature changed. See [[source-github-stripe-js#Checkout Form access at d733afe|the conflicting access guidance]] before choosing a layout.
- **Evidence:** Three changed declarations, 77 unchanged retained files. [10.5.1 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/manifest.json), [d733afe snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-d733afe/manifest.json), [comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/default-branch/9a18803--d733afe/comparison.json), [summary](../../../../tracking/github/repos/stripe/stripe-js/comparisons/default-branch/9a18803--d733afe/comparison.md) and [exact patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/default-branch/9a18803--d733afe/diff.patch). No new release record or hosted runtime verification.

## `@stripe/stripe-js@10.5.1` - Change Set `9a18803` (2026-12-15 UTC)

Full additive ingest with focused reading on 2026-12-29, from `@stripe/stripe-js@10.5.0` (`22f93ecbb0b7eeb5dbed20d9436b89bc7f259f22`) to `@stripe/stripe-js@10.5.1` (`9a18803c967cecd4ad260733aeb33cedba21220c`), item `github-662521b26bc5923f0f51`.

- **Change:** The [old group update contract](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/files/types/stripe-js/elements-group.d.ts#L60) returned `Promise<void>`. The [new declaration](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/files/types/stripe-js/elements-group.d.ts#L51) returns `Promise<StripeElementsUpdateResult>` and adds `StripeElementsUpdateEndEvent` to the `update-end` callback. Both expose an optional `StripeError`.
- **Migration:** Directly returning the SDK promise from a `Promise<void>` wrapper now fails a strict TypeScript check (TS2322). Forward the result or await it and handle `error`. Do not read `error.status` as on `fetchUpdates()`. See [[source-github-stripe-js#Elements update migration in 10.5.1|the tested wrapper pattern]] and [[stripe-elements]].
- **Scope:** Two retained changes (declaration and version), 78 unchanged files. The two type tests and publishing-script hints are comparison-only. No loader, Checkout Sessions, Link, wallet or saved-method contract changed. The full override records the source incompatibility; no hosted runtime or payment was exercised.
- **Evidence:** [10.5.1 snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-29-9a18803/manifest.json), [release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.5.1/2026-12-29/manifest.json), [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.5.1/2026-12-29/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.5.0--10.5.1/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.5.0--10.5.1/diff.patch).

## `@stripe/stripe-js@10.5.0` - Change Set `22f93ec` (2026-12-01 UTC)

Full additive ingest with focused reading on 2026-12-13, from `10.4.0` (`62262ed3bfac32c81e44539d2c3046393dec7072`) to `10.5.0` (`22f93ecbb0b7eeb5dbed20d9436b89bc7f259f22`), item `github-01c837ea38b1eea70ea4`.

- **Changes:** Narrows the nullable card wallet response to `Card.Wallet`, adds typed wallet subtype objects, and adds `features.amountSummary.expanded` to Checkout Form creation.
- **Migration:** Replace unsupported wallet-key access with named fields and handle optional subtypes. Typed fixtures may need the new required fields; the optional form option needs no migration. Endive loader behavior is unchanged. No hosted runtime or payment testing was performed.
- **Evidence:** Three retained paths changed and 77 are unchanged; two upstream type-test changes are intentionally outside the capsule. See [snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-12-13-22f93ec/manifest.json), [release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.5.0/2026-12-13/manifest.json), [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.5.0/2026-12-13/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.4.0--10.5.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.4.0--10.5.0/diff.patch), and [[source-github-stripe-js]].

## `@stripe/stripe-js@10.4.0` - Change Set `62262ed` (2026-11-24 UTC)

Delta ingested 2026-11-29 from `@stripe/stripe-js@10.3.0` (`b4d68b60a9a7b62e7d0c283dbe07a62f2ee0da37`) to `@stripe/stripe-js@10.4.0` (`62262ed3bfac32c81e44539d2c3046393dec7072`).

**Changes:** Adds optional billing name to Payment Element change events and Checkout Form values, plus Checkout Sessions Express Checkout payment-method availability overloads.

**Impact and evidence:** Four retained files modified and 76 unchanged. Focused reading covered changed contracts, comparison and affected prior declarations; unchanged files and generated inventories were verified mechanically. No SDK, hosted browser, or payment test was run. The Endive loader and all older history are unchanged.

- [Snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.4.0/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.4.0/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.3.0--10.4.0/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.3.0--10.4.0/diff.patch)
- [Checkout SDK](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/checkout.d.ts), [Payment Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/payment.d.ts), [Checkout Form](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/payment-form.d.ts), [Express Checkout event payload](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-62262ed/files/types/stripe-js/elements/express-checkout.d.ts)
- [[source-github-stripe-js]] - exact-source grounding and cumulative history

## `@stripe/stripe-js@10.3.0` - Change Set `b4d68b6` (2026-11-12 UTC)

Delta ingested 2026-11-29 from `@stripe/stripe-js@10.2.1` (`6287f71df6b1c27e1921c6e39b32ce7a21a89641`) to `@stripe/stripe-js@10.3.0` (`b4d68b60a9a7b62e7d0c283dbe07a62f2ee0da37`).

**Changes:** Adds beta `fieldchange` overloads and a typed Payment Element state payload, including validation at `state.error`.

**Impact and evidence:** Two retained files changed and 78 were unchanged. The comparison classifies upstream type tests and publishing tooling outside the retained scope. Focused reading verified the changed contract and affected prior declarations; unchanged evidence and generated inventories were checked mechanically. No hosted event, beta eligibility, or React callback was tested. Earlier history is retained.

- [Snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.3.0/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.3.0/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.2.1--10.3.0/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.2.1--10.3.0/diff.patch)
- [Payment Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-b4d68b6/files/types/stripe-js/elements/payment.d.ts)
- [[source-github-stripe-js]] - exact-source grounding and cumulative history

## `@stripe/stripe-js@10.2.1` - Change Set `6287f71` (2026-11-02 UTC)

Delta ingested 2026-11-29 from `@stripe/stripe-js@10.2.0` (`fc91efffad469b8d669b2561458251148e8c8668`) to `@stripe/stripe-js@10.2.1` (`6287f71df6b1c27e1921c6e39b32ce7a21a89641`).

**Changes:** Adds beta Pricing SDK initialization, currency selection, price resolution and token types, plus Canary Islands NIF across Checkout and Tax ID Element declarations.

**Impact and evidence:** Additive TypeScript changes: one retained file added, five modified and 74 unchanged. Focused reading used the changed contracts, comparison and affected prior declarations; unchanged evidence and generated inventories were verified mechanically. No hosted rollout, pricing-token use, or server-side tax validation was verified. Prior history and source count are retained.

- [Snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.2.1/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.2.1/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.2.0--10.2.1/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.2.0--10.2.1/diff.patch)
- [Pricing SDK](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/pricing.d.ts), [Stripe client](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/stripe.d.ts), [Tax ID Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/elements/tax-id.d.ts), [Checkout SDK](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-6287f71/files/types/stripe-js/checkout.d.ts)
- [[source-github-stripe-js]] - exact-source grounding and cumulative history

## `@stripe/stripe-js@10.2.0` - Change Set `fc91eff` (2026-10-26 UTC)

Full additive ingested 2026-11-29 from `@stripe/stripe-js@10.1.0` (`3de39c594529799c58d589e9260559db1249a173`) to `@stripe/stripe-js@10.2.0` (`fc91efffad469b8d669b2561458251148e8c8668`).

**Changes:** Narrows typed Payment Element layout updates, adds Checkout Elements name actions, nullable name state and Contact Details lookup, types the promotion minimum error, and adds Messaging currency RON.

**Impact and evidence:** Full-mode override for a potentially breaking TypeScript correction. Four retained files changed and 75 were unchanged. Focused reading used changed declarations, the prior affected code and exact comparison; unchanged files and generated inventories were verified mechanically. No loader, hosted runtime, account eligibility, or React-wrapper change was established. Earlier history and source count remain intact.

- [Snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.2.0/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.2.0/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.1.0--10.2.0/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.1.0--10.2.0/diff.patch)
- [Payment Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/elements/payment.d.ts), [Checkout SDK](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/checkout.d.ts), [Messaging Element](../../../../raw/github/stripe/stripe-js/snapshots/2026-11-29-fc91eff/files/types/stripe-js/elements/payment-method-messaging.d.ts)
- [[source-github-stripe-js]] - exact-source grounding and cumulative history

## `@stripe/stripe-js@10.1.0` - Change Set `3de39c5` (2026-10-13)

Delta-ingested 2026-10-18 from `@stripe/stripe-js@10.0.0` (`857e6cd8e0f308e0f685fa1d3eb9c7e5fcb5b784`) to `@stripe/stripe-js@10.1.0` (`3de39c594529799c58d589e9260559db1249a173`).

**Changes:** restores the shared in-flight constructor-load promise, including one script-load retry; concurrent calls share loading, with cache cleared only on final failure. Public calls still construct separate Stripe instances. Adds optional string accordion trigger normal/selected/hover colors and WeChat Pay confirmation `client: 'mobile_web'` alongside `'web'`. Endive, entrypoints, engines and dependency ranges remain unchanged.

**Impact:** fixes 10.0.0 shared-loader concurrency risk, not payment retry. WeChat `handleActions` remains a required boolean documented as false, requiring merchant next-action handling. New typing does not establish native SDK/Checkout support, account eligibility or hosted rollout. README train table now says Endive but its manual Dahlia URL remains stale; older web-only WeChat guidance is qualified in the source and Wallets concept. Lockfile bumps are development/example changes, not demonstrated merchant security fixes.

**Evidence:** five changed retained files fully read with affected prior code and cumulative wiki context; 74 unchanged files and generated evidence mechanically verified under approval. All 11 upstream paths classified, no gaps. No SDK build/type tests, browser or payment execution. Updated Elements/Wallets concepts first, cumulative source, company, index and logs. Preserved the 10.0 full baseline and older history/source count.

- [Snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-3de39c5/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.1.0/2026-10-18/manifest.json) and [notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.1.0/2026-10-18/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.0.0--10.1.0/comparison.json) and [patch](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/10.0.0--10.1.0/diff.patch)
- [[source-github-stripe-js]] - exact-source grounding and historical evidence

## `@stripe/stripe-js@10.0.0` - Change Set `857e6cd` (2026-10-01)

Full additive ingest on 2026-10-18 from `@stripe/stripe-js@9.17.0` (`ad7bd52fd1d38edd60968874b1c9546c0134c798`) to `@stripe/stripe-js@10.0.0` (`857e6cd8e0f308e0f685fa1d3eb9c7e5fcb5b784`). All v8/v9 knowledge preserved.

**Changes:** Endive train, Payment Request Button type/factory/lookup/union removal, and removed mode-based Elements creation/update `paymentMethodTypes` / `payment_method_types`. Lower-level PaymentRequest and separate server/Messaging/Express Checkout contracts remain. Adds one loader retry, Pay by Bank confirmation declarations and BLIK setup confirmation with a required code. Standalone Pay by Bank creation is not added to the `CreatePaymentMethodData` union.

**Limits and contradictions:** the new loader fails to cache its shared in-flight promise; the standard entrypoint's own cache is separate, while pure/shared callers can overlap. Static risk only, not a reproduced failure. README still shows Dahlia despite Endive implementation; recognized scripts are reused and test-key mismatch only warns. Typed setup/confirmation does not establish method availability, recurring eligibility, payment completion or hosted implementation.

**Migration:** audit removed imports/options, use the appropriate Express Checkout flow, align independently owned React 7/Stripe JS v10 packages and handle outcome/error contracts. All 79 retained current files, assigned prior removed type and cumulative wiki context fully read; generated evidence mechanically checked under approval. Ten modified/one removed/69 unchanged; all 20 upstream paths classified, no gaps. No SDK tests/build/browser/payment execution.

**Updated:** Elements, Payment Intents, BLIK and Express Checkout concepts first; cumulative source architecture/status/full baseline, company, index and logs. No new source count or cross-company comparison.

- [Snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-10-18-857e6cd/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.0.0/2026-10-18/manifest.json)
- [Notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/10.0.0/2026-10-18/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.17.0--10.0.0/comparison.json)
- [[source-github-stripe-js]] - exact-source grounding and historical evidence

## `@stripe/stripe-js@9.17.0` - Change Set `ad7bd52` (2026-09-21)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-js` | `9.16.0` | `9.17.0` | 2026-09-21 | `ad7bd52fd1d38edd60968874b1c9546c0134c798` | Delta |

**Change:** optional beta `preCollectedConsent` on four Financial Connections/bank-account collection methods. Required consent ID comes from the merchant's server; required acceptance timestamp is Unix seconds. Server eligibility and validation remain mandatory, and omission of the consent pane is not guaranteed.

**Impact:** additive declaration support, not hosted-runtime implementation. No loader, dependency, engine or train change; no mandatory migration for existing calls. Do not pass this as a general `confirmPayment` option or equate it with an ACH mandate.

**Evidence:** all assigned files read in full, four modified retained files and 76 unchanged; all eight upstream changes classified. Test/CI changes are comparison-only policy exclusions and were not executed. Release notes retain empty template headings. Updated cumulative source, ACH concept, company, provider index and logs; older knowledge and source count preserved.

- [Snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-27-ad7bd52/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/9.17.0/2026-09-27/manifest.json)
- [Release notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/9.17.0/2026-09-27/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.16.0--9.17.0/comparison.json)
- [[source-github-stripe-js]] - exact declarations, grounding and limits

## `@stripe/stripe-js@9.16.0` - Change Set `e03ec56` (2026-09-09)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-js` | `9.15.0` | `9.16.0` | 2026-09-09 | `e03ec565455178cd2b236f6b495ddc952397c3f0` | Delta |

**Important changes:** beta Link Signup Element creation/lookup in Elements and Checkout Elements SDK, optional email/name/phone defaults, lifecycle/loading event declarations and validation-error discriminant. Checkout line items add graduated/volume pricing breakdowns and quantity-transformation information.

**Developer impact:** Link Signup is distinct from Link Authentication and has no declared change/update/getValue surface. Beta access is explicit; no React export or enrollment behavior is established. Pricing objects support custom summary display but do not implement pricing calculations or configure prices.

**Migration:** typed mocks now need required-but-nullable `pricing` and `transformQuantity`. Handle nullable tier amounts and expanded Element/error unions. No loader, dependency, engine or release-train change; this is a user-approved bounded declaration delta, not broad runtime replacement.

**Updated sections:** cumulative overview/status, additive 9.16.0 detail and grounding; Link, Elements and Checkout concepts; company, provider index and logs. Earlier releases and source count remain unchanged. No cross-company comparison or new contradiction warranted.

**Evidence boundary:** full assigned-file reading; 80 retained files (four modified, one added, 75 unchanged). Two upstream type-test changes are comparison-only policy exclusions, not executed tests. No browser, payment or hosted-runtime verification. Upstream release notes retain empty template headings.

- [Snapshot](../../../../raw/github/stripe/stripe-js/snapshots/2026-09-15-e03ec56/manifest.json)
- [Release identity](../../../../raw/github/stripe/stripe-js/releases/stripe-js/9.16.0/2026-09-15/manifest.json)
- [Release notes](../../../../raw/github/stripe/stripe-js/releases/stripe-js/9.16.0/2026-09-15/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.15.0--9.16.0/comparison.json)
- [[source-github-stripe-js]] - full details and exact-code grounding

## `@stripe/stripe-js@9.15.0` — Change Set `9c83132` (2026-08-31)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-js` | `9.14.0` | `9.15.0` | 2026-08-31 | `9c83132a5333ffd757be55c75f44524023b5a39e` | Delta |

**Important change:** `ConfirmationTokenCreateParams` adds `metadata?: MetadataParam`, and Elements `Appearance.variables` adds `buttonBoxShadow?: string`.

**Developer or merchant impact:** TypeScript integrations can now pass typed metadata to `stripe.createConfirmationToken()` and type a button shadow in Elements appearance configuration. The package loader and remotely hosted runtime implementation do not change.

**Migration action:** None documented. Existing integrations can adopt either option when needed and should verify Stripe-hosted runtime and server behavior separately from declaration presence.

**Updated source sections:** overview; evidence boundary; grounding excerpts; package status; v9.15.0 delta; compatibility notes; Stripe company; Stripe Elements and Payment Intents concepts; provider index.

**Evidence boundary:** The release is an additive declaration update. Two modified type-test fixtures confirm intended values but remain intentionally excluded from the raw source capsule; their exact diff is retained in the comparison. No dependency, loader, removal, or runtime implementation change is present.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-js/releases/stripe-js/9.15.0/2026-09-01/manifest.json`
- Release notes: `raw/github/stripe/stripe-js/releases/stripe-js/9.15.0/2026-09-01/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/manifest.json`
- Comparison manifest: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.14.0--9.15.0/comparison.json`
- Comparison: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.14.0--9.15.0/comparison.md`
- Exact patch: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.14.0--9.15.0/diff.patch`
- ConfirmationToken types: `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/files/types/api/confirmation-tokens.d.ts`
- Elements appearance types: `raw/github/stripe/stripe-js/snapshots/2026-09-01-9c83132/files/types/stripe-js/elements-group.d.ts`

## `@stripe/stripe-js@9.14.0` — Change Set `8daa6fa` (2026-08-20)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-js` | `9.13.0` | `9.14.0` | 2026-08-20 | `8daa6fad5d318aa9e18aa0e1833e4249c08e4682` | Delta |

**Important change:** Payment Element adds updateable wallet email and phone requirements. Custom Payment Methods gain embedded Payment Element rendering and a beta embedded Express Checkout button surface with dynamic availability keys. Embedded Checkout dynamic shipping updates are deprecated.

**Developer or merchant impact:** Payment Element and Checkout Elements can require wallet-provided email or phone values through `walletOptions`. Custom Payment Method integrations can own render and cleanup callbacks inside Payment Element, and beta-enabled merchants gain corresponding Express Checkout typing. Existing Embedded Checkout integrations using `onShippingDetailsChange` now receive a deprecation signal.

**Migration action:** Distinguish updateable `walletOptions` from creation-only wallet visibility; implement deterministic cleanup for embedded Custom Payment Method UI; verify beta access before using Custom Payment Methods in Express Checkout; and avoid starting new Embedded Checkout dynamic-shipping work without confirming Stripe's current replacement.

**Updated source sections:** evidence boundary; grounding excerpts; package status; v9.14.0 delta; compatibility notes; Stripe company; Elements, Express Checkout, Custom Payment Methods, and Checkout concepts; provider index.

**Evidence boundary:** The upstream release notes retain empty template headings and list commits without classification. The exact comparison establishes the public type changes. The `js-yaml` development lockfile bump is excluded from the retained capsule and has no demonstrated merchant runtime impact. Beta declarations do not prove rollout or account eligibility.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-js/releases/stripe-js/9.14.0/2026-08-21/manifest.json`
- Release notes: `raw/github/stripe/stripe-js/releases/stripe-js/9.14.0/2026-08-21/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/manifest.json`
- Comparison manifest: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.13.0--9.14.0/comparison.json`
- Comparison: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.13.0--9.14.0/comparison.md`
- Exact patch: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.13.0--9.14.0/diff.patch`
- Checkout Elements types: `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/checkout.d.ts`
- Elements group and Custom Payment Method types: `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements-group.d.ts`
- Express Checkout types: `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements/express-checkout.d.ts`
- Payment Element types: `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/elements/payment.d.ts`
- Embedded Checkout types: `raw/github/stripe/stripe-js/snapshots/2026-08-21-8daa6fa/files/types/stripe-js/embedded-checkout.d.ts`

## `@stripe/stripe-js@9.13.0` — Change Set `1a6a2c6` (2026-08-04)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-js` | `9.12.1` | `9.13.0` | 2026-08-04 | `1a6a2c6dc4fd25ccd0c52f42136ee98776f0c2f5` | Delta |

**Important change:** Checkout Form adds `features.promotionCodeCollection` with `auto` and `never` values. Payment Element narrows its typed `update()` input to an explicit subset of creation options.

**Developer or merchant impact:** Promotion-code UI visibility can be suppressed client-side, but only for a Checkout Session that already enables `allow_promotion_codes`; this option does not activate promotion codes. Existing TypeScript code that updates Payment Element `wallets` after creation no longer type-checks, while `defaultValues`, `business`, `paymentMethodOrder`, `fields`, `readOnly`, `terms`, `layout`, and `applePay` remain updateable.

**Migration action:** Run TypeScript checks on every `paymentElement.update()` call, move wallet visibility configuration to Payment Element creation, and keep `allow_promotion_codes` as the server-side prerequisite before using Checkout Form promotion-code display control.

**Updated source sections:** package status; v9.13.0 delta; compatibility notes; Stripe company; Stripe Elements and Stripe Checkout concepts; provider index.

**Evidence boundary:** This is a package declaration delta on the existing `dahlia` train. It proves the public TypeScript contract at the retained SHA, not Stripe-hosted runtime rollout or account eligibility. Tests confirm the intended type boundary but were excluded from the retained source capsule; the exact repository comparison preserves those changes.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-js/releases/stripe-js/9.13.0/2026-08-21/manifest.json`
- Release notes: `raw/github/stripe/stripe-js/releases/stripe-js/9.13.0/2026-08-21/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/manifest.json`
- Comparison manifest: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.12.1--9.13.0/comparison.json`
- Comparison: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.12.1--9.13.0/comparison.md`
- Exact patch: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/9.12.1--9.13.0/diff.patch`
- Checkout Form types: `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/files/types/stripe-js/checkout.d.ts`
- Payment Element types: `raw/github/stripe/stripe-js/snapshots/2026-08-21-1a6a2c6/files/types/stripe-js/elements/payment.d.ts`

## `@stripe/stripe-js@9.12.1` — Change Set `43d35b1` (2026-07-27)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-js` | `8.11.0` | `9.12.1` | 2026-07-27 | `43d35b1b0e324475ea9f9cb867ad2c4e7dabe3f8` | Full |

**Important change:** The exact 9.12.1 release note only bumps `brace-expansion` in the Parcel example. The full retained v8-to-v9 comparison is broader because this is a major-version transition: v9 targets the `dahlia` Stripe.js train, reshapes Checkout into explicit Elements and beta Form SDK contracts, renames Embedded Checkout initialization, expands Elements and Checkout types, removes client-side Source helpers, and adds Shared Payment Token next-action typing.

**Developer or merchant impact:** Existing v8 integrations can encounter compile-time breaks around `initCheckout`, `initEmbeddedCheckout`, Payment Form Element names, `elements.update()`, Source helpers, and several option types. Checkout gains optional-item and surcharge state, validation actions, Contact Details and Terms Elements, and a beta form-owned integration surface.

**Migration action:** Replace `initCheckout()` with `initCheckoutElementsSdk()`, replace `initEmbeddedCheckout()` with `createEmbeddedCheckoutPage()`, migrate Payment Form names to Checkout Form where applicable, remove typed client-side Source calls, await `elements.update()` when sequencing matters, and re-run TypeScript checks across Checkout and Element configuration. Verify account and runtime availability separately from declaration presence.

**Updated source sections:** package status; v9 release train and runtime boundary; Checkout API reshape; Elements changes; client surface and migration; Stripe company; Stripe Elements and Stripe Checkout concepts.

**Evidence boundary:** The dependency bump is the only change attributable specifically to the 9.12.1 patch note. All other findings describe the cumulative exact-SHA difference between the retained 8.11.0 and 9.12.1 capsules. The package continues to load a Stripe-hosted runtime, so declarations do not prove feature rollout or merchant eligibility.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-js/releases/stripe-js/9.12.1/2026-07-30/manifest.json`
- Release notes: `raw/github/stripe/stripe-js/releases/stripe-js/9.12.1/2026-07-30/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/manifest.json`
- Comparison manifest: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/8.11.0--9.12.1/comparison.json`
- Comparison: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/8.11.0--9.12.1/comparison.md`
- Exact patch: `tracking/github/repos/stripe/stripe-js/comparisons/stripe-js/8.11.0--9.12.1/diff.patch`
- Package boundary: `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/README.md`
- Checkout types: `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/types/stripe-js/checkout.d.ts`
- Elements types: `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/types/stripe-js/elements-group.d.ts`
- Stripe client types: `raw/github/stripe/stripe-js/snapshots/2026-07-30-43d35b1/files/types/stripe-js/stripe.d.ts`

## `@stripe/stripe-js@8.11.0` — Change Set `d7bbb14` (2026-03-18)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-js` | Initial retained baseline | `8.11.0` | 2026-03-18 | `d7bbb144b783287300ff7e63aec7c8133b52460e` | Full |

**Important change:** This first retained release establishes the v8 `clover` baseline for the Stripe.js loader and TypeScript declarations. The `8.11.0` release note specifically adds `paymentMethods` to Payment Form Element and renames its `wallets` option to `expressCheckout`.

**Developer or merchant impact:** Consumers gain the package-qualified v8 loader, Elements, Checkout, PaymentIntent, SetupIntent, wallet, and payment-method type baseline. Payment Form Element integrations upgrading to 8.11.0 should use the new option names and re-run TypeScript checks.

**Migration action:** Replace the prior Payment Form Element `wallets` option with `expressCheckout` where applicable, review the added `paymentMethods` option, and verify the integration against the `clover` Stripe.js train. No runtime migration is inferred beyond the release note and retained declarations.

**Updated source sections:** repository responsibility; v8 loading behavior; standard and pure entrypoints; Stripe.js client surface; Elements; Checkout; Stripe Elements and Stripe Checkout concepts.

**Evidence boundary:** This is the initial retained Stripe JS baseline, so no prior exact-SHA comparison exists. The release-specific change comes from upstream release notes; broader findings describe the complete retained 8.11.0 source capsule and must not be attributed solely to this patch.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-js/releases/stripe-js/8.11.0/2026-07-30/manifest.json`
- Release notes: `raw/github/stripe/stripe-js/releases/stripe-js/8.11.0/2026-07-30/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/manifest.json`
- Package manifest: `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/package.json`
- Loader implementation: `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/src/shared.ts`
- Payment Form Element types: `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/types/stripe-js/elements/payment-form.d.ts`
- Checkout types: `raw/github/stripe/stripe-js/snapshots/2026-07-30-d7bbb14/files/types/stripe-js/checkout.d.ts`
