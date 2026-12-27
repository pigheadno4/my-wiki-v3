---
title: "GitHub changelog: Adyen/adyen-web"
type: source
date_ingested: 2026-07-26
date_updated: 2026-12-27
original_format: github-repo
raw_files:
  - "github/adyen/adyen-web/snapshots/2026-12-27-1bff093/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.51.0/2026-12-27/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-12-27-b564e6a/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.50.0/2026-12-27/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-12-05-75f5e71/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-12-05-75f5e71-eca246cf/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.49.0/2026-12-05/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-11-08-6ccc03f/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-11-08-6ccc03f-543c5280/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.48.1/2026-11-08/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-11-08-a05c118/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/manifest.json"
  - "github/adyen/adyen-web/releases/adyen-web/6.48.0/2026-11-08/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-10-19-6068f43/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-22-386715e/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-22-386715e-542cc72c/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-22-0d1e033/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-22-0d1e033-6cf5ddf4/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-14-b29934f/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-14-f10995d/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-14-f10995d-55e9e1ba/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-09-14-b989173/manifest.json"
  - "github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-08-09-1e157f8/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-08-09-c98ea8a/manifest.json"
  - "github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/manifest.json"
tags: [adyen, checkout, web-sdk, changelog, github-repository]
---

## Overview

Chronological release synthesis for `Adyen/adyen-web`. Cumulative implementation knowledge belongs in [[source-github-adyen-web]] and the linked immutable snapshots.

## `@adyen/adyen-web@6.51.0` (2026-12-16)

`@adyen/adyen-web@6.50.0` -> `@adyen/adyen-web@6.51.0` at `1bff093b2b61639be8d3a276839d16cae0a79d01`. Delta ingest on 2026-12-27 after completing 6.50.0, with focused reading and 16 same-SHA supplements.

**Changes:** [UIElement](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/UIElement/UIElement.tsx) falls back to the payment method's configured disclaimer when the merchant message is blank or absent. Embedded and standalone [Click to Pay](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/internal/ClickToPay/components/CtPCards/CtPCards.tsx) now display it. The [BECS form](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/files/packages/lib/src/components/BECS/components/BECSComponent.tsx) links the agreement before confirmation. Long Pay labels wrap.

**Upgrade checks:** Review blank overrides, HTTPS links, custom buttons, Click to Pay visibility, mandate translations and fixed-height CSS. See the 6.51.0 section of [[source-github-adyen-web]], [[adyen-web-disclaimers]], [[adyen-becs-direct-debit]] and [[adyen-online-payments]].

> [!warning] Contradiction
> The [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.51.0/2026-12-27/release-notes.md) describe Stylelint 18.0.0. The tagged [library manifest](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-1bff093/files/packages/lib/package.json) pins `stylelint` 18.1.0 and `stylelint-config-standard-scss` 18.0.0. Use the manifest for the development dependencies. Neither change is a checkout runtime upgrade.

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-1bff093/manifest.json), [release record](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.51.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.51.0/2026-12-27/release-notes.md), [16 supplemental files](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-1bff093-1163b1d7/manifest.json), [attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-afb9d3a0e05c1d628625/attachment.json), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.50.0--6.51.0/comparison.json), [patch](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.50.0--6.51.0/diff.patch).

## `@adyen/adyen-web@6.50.0` (2026-12-08)

`@adyen/adyen-web@6.49.0` -> `@adyen/adyen-web@6.50.0` at `b564e6a0ad2af9cef92bff70f069467db779e05b`. Full additive ingest on 2026-12-27 with focused reading and 32 exact-SHA supplements. The new direct debit flow warranted full mode despite the generated delta suggestion.

**Changes:** [BECS](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/BECS/BECS.tsx) adds an Australian mandate form and a separate result view. [Secured Fields](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/files/packages/lib/src/components/internal/SecuredFields/SFP/SecuredFieldsProviderHandlers.ts) adds load and configuration timeout analytics (`504` and `505`) alongside the existing iframe-reported `503`. Postcode and IBAN validation, Donation and Voucher links, and Bento v2 theme variables also change.

**Upgrade checks:** Keep `shopperEmail` outside `paymentMethod`, preserve leading zeros and distinguish result presentation from payment outcome. Separate frame diagnostics from declines. Review client validation and custom button colors. See the 6.50.0 section of [[source-github-adyen-web]], [[adyen-becs-direct-debit]], [[adyen-online-payments]] and [[adyen-giving]].

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-27-b564e6a/manifest.json), [release record](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.50.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.50.0/2026-12-27/release-notes.md), [32 supplemental files](../../../../raw/github/adyen/adyen-web/supplements/2026-12-27-b564e6a-fd1a8f70/manifest.json), [attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-d0fb0fe98867ea06ed23/attachment.json), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.49.0--6.50.0/comparison.json), [patch](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.49.0--6.50.0/diff.patch).

## `@adyen/adyen-web@6.49.0` (2026-12-02)

`@adyen/adyen-web@6.48.1` -> `@adyen/adyen-web@6.49.0`; exact SHA `75f5e714266df596f14eb7246954ccca88497d3a`. Full additive ingest with focused reading and eight same-SHA supplemental files on 2026-12-05. Full mode overrides the generated high-priority delta recommendation because checkout behavior changes across multiple wallet, action, and Donation paths.

**Changes:** Sessions wallet cancellation no longer invokes the SDK's `onPaymentFailed` for Apple Pay, Google Pay, Amazon Pay, or ANCV; wallet-specific failure responses remain. ANCV skips payment without an order. Sessions Donation decline attempts cancellation and reports `didDonate: false` even if cancellation fails. `onAdditionalDetails` explicitly admits an undefined Component, non-reinitializing secondary-amount updates can reuse the current amount, and `UIElement.onActionComplete` is an internal rename. Drop-in fixes combined-list keyboard selection and hides missing deducted amounts. Secured Fields gains configuration-failure analytics code `503`; PayPal JS moves to `11.3.0`.

**Migration:** Guard the Component argument, separate cancellation from failure telemetry, and do not interpret the declined-donation callback as token-cancellation acknowledgement. Retest those flows and mixed stored/regular payment selection on upgrade. No runtime verification or merchant enablement claim.

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-12-05-75f5e71/manifest.json), [release manifest](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.49.0/2026-12-05/manifest.json), [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.49.0/2026-12-05/release-notes.md), [eight-file supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-12-05-75f5e71-eca246cf/manifest.json), [attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-8de73c4b19aad005bc70/attachment.json), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.48.1--6.49.0/comparison.json). See [[source-github-adyen-web]] for exact implementation qualifications. All earlier releases, raw links, and the 6.45.1 warning remain in place.

## `@adyen/adyen-web@6.48.1` (2026-11-05)

`@adyen/adyen-web@6.48.0` -> `@adyen/adyen-web@6.48.1`; exact SHA `6ccc03f83b064c2171bc836edd9b35444e582823`; approved additive delta with focused reading on 2026-11-08, only after 6.48.0 completed. Includes the one-file exact-SHA constants supplement; all earlier history/warnings retained.

**Code-backed changes:** hosted SF_VERSION 6.4.0 -> 6.4.1; PayPal JS 11.2.0 -> 11.2.1. Other constants and package exports remain unchanged. Development tooling/build:size changes are not new merchant runtime capabilities. Neither a hosted version pin nor a PayPal dependency bump proves remote behavior.

**Qualified announcements:** IRIS mobile displays a bank list without QR; UPI receives regulatory-related updates; secured-fields URL validation allows checkoutshopper-beta. IRIS/UPI/shared-QR complete implementations remain outside this capsule; hosted validation code is uncollected. No device-detection recipe, legal-compliance guarantee, merchant eligibility or payment success inferred.

**Migration/read scope:** recheck affected beta-host/card and IRIS/UPI journeys. Two modified package manifests and complete constants supplement read with prior context; 220 unchanged retained files and generated/duplicated inventories verified mechanically. Both 222-file snapshots pass all 444 size/SHA-256/Git blob checks. Effective reading 14 paths / 353,098 bytes; 81 upstream dispositions (two retained, 79 excluded), no gaps/unclassified changes. Cumulative source/history/links preserved; online-payments concept updated first, then company/catalog/logs. No new source/comparison, count change, further collection, SDK build/upstream/browser/compliance/payment test, commit or push.

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-6ccc03f/manifest.json), [release](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.1/2026-11-08/manifest.json), [notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.1/2026-11-08/release-notes.md), [supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-6ccc03f-543c5280/manifest.json), [attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-63a67800194fcf63cd6f/attachment.json), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.48.0--6.48.1/comparison.json). Qualifications and grounding: [[source-github-adyen-web]].

## `@adyen/adyen-web@6.48.0` (2026-10-28)

`@adyen/adyen-web@6.47.0` -> `@adyen/adyen-web@6.48.0`; exact SHA `a05c1184195fa73ce7dc9e956fa080cb40638209`; approved additive delta with focused reading on 2026-11-08, including the five-file exact-SHA supplement. All earlier release knowledge and the 6.45.1 do-not-use warning remain preserved.

**Session continuation:** exported OrderUpdatedData adds optional sessionData beside order. Ordinary UIElement partial-order handling waits for Core.update/reinitialization before forwarding data; review-page Core.processPayment forwards the current Session blob without that extra update branch. Session already persisted refreshed blobs, so this is new callback exposure, not first-time persistence. No final-payment or fulfillment proof follows.

**Lifecycle/error fixes:** challenge and fingerprint skip callbacks after promise settlement when their DOM root is detached, with Node.isConnected supporting attached shadow trees. Listener removal at settlement and normal unmount remain distinct from immediate raw-DOM teardown or backend cancellation. Apple Pay catches completePayment exceptions and guards abort failures; rejection reasons without numeric status become STATUS_FAILURE. Abort failure returns without another onError; other wallet selection handlers are not universally newly protected.

**Diagnostics/dependencies:** secured-field invalid-hosting/insecure-domain messages become optional analytics with 501/502 fallbacks after existing message guards, not direct merchant validation/payment rejection. Hosted SF_VERSION advances 6.3.0 -> 6.4.0; hosted validation internals remain unverified. PayPal JS 11.1.0 -> 11.2.0; no delegated capability inferred. Address-query preservation and Click to Pay/Modal null-safety remain release-note-qualified.

**Migration and updated pages:** guard optional continuation data, retain path-specific refresh/merchant recovery responsibilities, and regression-test 3DS teardown, wallet cancellation and diagnostics. Existing online-payments, review-page and 3D Secure concepts updated first, then source/company/catalog/logs. No new comparison/source or source-count change; no SDK build, upstream/browser/payment tests or extra collection.

**Read/evidence:** 222-file capsules, 10 modified/212 unchanged; all 444 current/prior size/SHA-256/Git blob checks plus five supplemental identities pass. All changed retained files, complete supplemental files, affected prior/dependency context and cumulative history read; inventories, unchanged history and duplicated diff checked mechanically. Effective assignment 26 paths / 587,140 bytes; 75 upstream dispositions (10 retained, 65 excluded), no gaps/unclassified changes.

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-11-08-a05c118/manifest.json), [release](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.0/2026-11-08/manifest.json), [notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.48.0/2026-11-08/release-notes.md), [supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-11-08-a05c118-97e12dcc/manifest.json), [attachment](../../../../tracking/github/repos/adyen/adyen-web/evidence-attachments/github-7af6b1df429e8b0d75bf/attachment.json), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.47.0--6.48.0/comparison.json). Code, five grounding excerpts and historical sections: [[source-github-adyen-web]].

## `@adyen/adyen-web@6.47.0` (2026-10-15)

`@adyen/adyen-web@6.46.0` -> `@adyen/adyen-web@6.47.0`; SHA `6068f43579dfbf50bad7505113b369e4e0d4df54`; additive full ingest on 2026-10-19, with the user-approved focused-reading exception overriding the generated delta/high recommendation.

**Changes:** suppressible multiple-checkout warning based on a cumulative construction counter, not simultaneous mounted instances; optional numeric installment values with conditional numeric UI and supported revolving/bonus choices; Drop-in scroll anchoring/overflow/reduced-motion and tap-highlight fixes; stored-method confirmation uses shared buttons/new CSS modifiers and the removal link uses `label`. 3DS2 checks a missing challenge result before inspecting error fields, guards optional callbacks/form references, and supplies fallback size/data keys and Core translations. Existing validation, Sessions installment ownership and review/action responsibilities remain.

**Dependencies and qualified announcements:** PayPal JS 11.0.0 -> 11.1.0; Google Pay types 0.7.12 -> 0.7.13; Preact unchanged at 10.29.8. Gift-card placeholder/balance/loading fixes, requested-locale formatting, wider wallet/shared-field null-safety, Riverty fallback and SDK-wide font inheritance are release-note-qualified, not fully reviewed implementation. No delegated-runtime capability is inferred from a version bump.

**Migration:** recheck intentional multiple checkout construction, omitted/empty installment values and plan switches, custom stored-method CSS, reduced-motion layout and malformed/timeout 3DS paths. Suppressing the warning is not lifecycle cleanup. Card/UIElement status signatures and Sessions-only `processPayment` are not newly changed. Preserve 6.45.1's do-not-use warning as historical evidence.

**Reading and pages:** all 34 changed retained files fully read with affected prior code/dependencies; both 222-file snapshots hash/size verified. The 188 unchanged current files, generated inventories and duplicated comparison were mechanically checked under explicit approval; full-mode effective reading expands to 231 paths. Repository-wide packet dispositions cover 349 changes; package-scoped comparison covers 279 paths. No supplement or complete upstream-tree read is claimed. Updated online-payments and 3D Secure concepts first, then source/changelog, company, provider index and logs; prior release sections and source count preserved. No build, upstream tests, browser, accessibility, payment or delegated runtime execution.

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-19-6068f43/manifest.json), [release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.47.0/2026-10-19/manifest.json), [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.47.0/2026-10-19/release-notes.md), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.46.0--6.47.0/comparison.json). Exact source links and five grounding excerpts: [[source-github-adyen-web]].

## `@adyen/adyen-web@6.46.0` (2026-09-28)

`@adyen/adyen-web@6.45.2` -> `@adyen/adyen-web@6.46.0`; SHA `d77a5f76b7e37edcd785aa8f98a837ff081954b1`; approved additive full ingest with a one-item focused-reading exception, overriding generated delta for a public status signature change.

**Changes:** disclaimer configuration moves from Card field wrappers to the shared PayButton/UIElement surface. Ordered placeholder/link arrays, plain-text fallbacks, button description association and disclaimer preservation with hidden SDK buttons are code-grounded. Branded express/wallet buttons are explicitly excluded. Card/UIElement status methods drop their second props argument; Drop-in retains explicit two-argument overrides and action-component forwarding. Upstream reports the inherited-property initialization fix; it was not reproduced in a browser.

**Other implementation findings:** structured core/action/callback/error types; encoded risk getter renamed to `riskData`, returning null before validity; guarded analytics config serialization. HTTP's temporary typed promise still permits undefined on 204/non-fatal runtime paths. PayPal JS dependency changes 10.1.0 -> 11.0.0; delegated runtime is not verified. Japan localized address/Prefecture and gift-card balance-check loading are release-note announcements only, not complete code-reviewed flows.

**Migration:** review two-argument Card/status calls and additional-details typing, internal risk getter/sentinel use, custom disclaimer positioning and custom-button accessibility. Keep payment-method-specific configuration, review/action cleanup and backend responsibilities. Preserve the 6.45.1 warning without assuming it automatically describes 6.46.0.

**Reading and pages:** all 30 changed retained files and seven exact-SHA supplemental files fully read; retained diffs and affected prior reference/status context reviewed. All 443 prior/current retained file hashes and seven supplemental hashes verified. The 192 unchanged current files and large manifest/comparison inventories were checked mechanically. This is not a semantic read of the entire 7,415-line upstream patch or whole repository. Added [[adyen-web-disclaimers]], updated [[adyen-review-page-checkout]], cumulative source, company, index and logs; older history and source count preserved. No build, upstream tests, payment, browser or accessibility execution.

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-10-02-d77a5f7/manifest.json), [supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-10-02-d77a5f7-8f8a28a7/manifest.json), [release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.46.0/2026-10-02/manifest.json), [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.46.0/2026-10-02/release-notes.md), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.45.2--6.46.0/comparison.json). Implementation links and five grounding excerpts: [[source-github-adyen-web]].

## `@adyen/adyen-web@6.45.2` (2026-09-21)

`@adyen/adyen-web@6.45.1` -> `@adyen/adyen-web@6.45.2`; SHA `386715eebb31dd703168ecdecb1477b3311f85cf`; approved delta ingest.

**Changes:** upstream reverts the BaseElement/UIElement refactor to fix payment-action mounting. Status props and earlier reference wiring return; form/type changes also roll back. The retained UIElement, Core, Card, Drop-in and DropinComponent implementations match 6.45.0. Review-page APIs remain, rather than being removed by the fix.

**Net result versus 6.45.0:** six retained files still differ: two package manifests, formatting in Card/types.ts, ClickToPayHolder, ClickToPayWrapper and the Card story. Runtime dependencies are unchanged. This is not proof of whole-repository equality or a complete rollback of all 6.45.1 changes.

**Impact and migration:** use the upstream replacement for the warned-against 6.45.1, then verify action mounting and integration type checks. Some TypeScript fields become required again; this restores the earlier type surface, not new server requirements. Preserve merchant-owned action/error cleanup. No runtime reproduction or upstream tests were performed.

**Reading and pages:** all ten changed retained files, four supplements, complete diff/records and cumulative history read; 211 unchanged files and inventories checked mechanically. Updated source, review-page concept, company, provider index and logs without replacing older versions or changing source count.

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-386715e/manifest.json), [supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-22-386715e-542cc72c/manifest.json), [release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.2/2026-09-22/manifest.json), [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.2/2026-09-22/release-notes.md), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.45.1--6.45.2/comparison.json). Implementation links and excerpts: [[source-github-adyen-web]].

## `@adyen/adyen-web@6.45.1` (2026-09-16)

`@adyen/adyen-web@6.45.0` -> `@adyen/adyen-web@6.45.1`; SHA `0d1e03308389f42fdd880ca476aa463f7e4c7c62`; additive full ingest with user-approved focused reading.

> [!warning] Do not use
> Upstream warns that 6.45.1 contains a payment-action handling bug and directs users to 6.45.2.

**Changes:** BaseElement/UIElement and useForm refactoring includes runtime ref-wiring and status-prop changes, not only types. Card/UIElement status methods lose their second parameter. Link styling changes and the address-lookup story switches to an errorMessage object. Runtime dependency versions remain unchanged.

**Impact and migration:** preserve this release for regression history, not deployment guidance. The exact causal mechanism was not reproduced. User-approved full mode reflects the public signature change; 14 changed retained files, four supplements, complete diff and prior wiki history were read, while 207 unchanged files and inventories were hash-checked. Updated cumulative source, review-page warning, company, index and logs; older history and source count retained. No runtime tests executed.

**Evidence:** [snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-22-0d1e033/manifest.json), [supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-22-0d1e033-6cf5ddf4/manifest.json), [release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.1/2026-09-22/manifest.json), [release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.1/2026-09-22/release-notes.md), [comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.45.0--6.45.1/comparison.json). Exact implementation links: [[source-github-adyen-web]].

## `@adyen/adyen-web@6.45.0` (2026-09-10)


| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/adyen-web` | `6.44.0` | `6.45.0` | `b29934f6cf5de6e1912039f669b48ae45b75d3fd` | Full, additive |

**Important findings:** opt-in review-page checkout introduces `onReview`, `onAction`, and Sessions-only `processPayment`. Supported submit paths validate and return review data before payment; final confirmation and action presentation become merchant responsibilities. Payment-method exceptions, gift-card partial payments, and branch-specific PayByBankPix behavior prevent treating this as a universal review flow. Donation amount gains a checkout fallback; Google Pay gains nonce forwarding; address validation permits ordinary punctuation while rejecting invalid characters; Drop-in avoids repeated payment-method rendering. Select receives spacing/color adjustments.

**Dependencies:** PayPal JS 10.0.3 to 10.1.0, Preact 10.29.7 to 10.29.8, Google Pay types 0.7.11 to 0.7.12. These are independently versioned dependencies, not proof of delegated runtime behavior.

**Migration:** `processPayment` returns void and does not repeat Component validation or `beforeSubmit`. Preserve transformations, prevent repeated/stale confirmation, mount/dispose actions, and implement errors plus remaining-order handling. Advanced integrations retain their backend payment path. `onAction` also changes ordinary mounted UIElement response handling. The stories demonstrate intent but print the full payment payload and omit production recovery/cleanup; do not copy those omissions. Recheck address validation, Google Pay CSP setup and custom Select styling.

> [!warning] Contradiction
> Retained ADRs lag code: response types already include `askDonation`; `processPayment` calls `onOrderUpdated` without the described `core.update`; PayByBankPix exclusion depends on its branch. The cumulative source and [[adyen-review-page-checkout]] record the implementation-qualified interpretation.

**Mode and updated pages:** user-approved full ingest reflects the new cross-component lifecycle. The generated security signal is CSP, not a confirmed vulnerability. Added the 6.45.0 source section, five exact-code grounding excerpts, review-page concept, company/index/log updates; preserved all older sections and kept source count unchanged.

**Evidence boundary:** serial reading of the assigned packet, comparison and 26-file exact-SHA supplement, including two ADRs and three stories. Standard capsule: 221 files, 13 modified and 208 unchanged. No upstream test, browser, payment, screen-reader or delegated runtime validation. Full does not mean every upstream file was retained.

**Evidence:**

- [Snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b29934f/manifest.json)
- [Supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b29934f-d296b082/manifest.json)
- [Release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.0/2026-09-14/manifest.json)
- [Release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.45.0/2026-09-14/release-notes.md)
- [Comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.44.0--6.45.0/comparison.json)
- [[source-github-adyen-web]] - implementation details and grounding

## `@adyen/adyen-web@6.44.0` (2026-08-19)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/adyen-web` | `6.43.0` | `6.44.0` | `f10995d33491d8107c01a27dec2bc1fc4d6e28b0` | Delta |

**Important findings:** shared keyboard dispatch moves to keydown while retaining `onEnterKeyPressed`; nested controls isolate action keys and dual-brand selection retains native button activation. CVC error keys gain Amex-specific resolution; release notes report expiry/CVC format guidance in error states. Form defaults tolerate null inputs, and CardInput normalizes partial-address country to uppercase. Loading, final QR status, card error clearing, and repeated screen-reader messages gain targeted lifecycle fixes.

**Dependencies:** Preact 10.29.2 to 10.29.7; Secured Fields constant 6.2.1 to 6.3.0. PayPal JS remains 10.0.3. The changed 3DS2 files are formatting-only, not a new passkey feature.

**Merchant/developer impact and migration:** recheck Enter-key callbacks, nested controls, Amex custom translations, null form initialization, lowercase country values, and assistive announcements. Required validation remains in place. No incompatible top-level export or broad checkout architecture change was established.

**Updated source sections:** overview/evidence boundary, additive 6.44.0 behavior and grounding excerpts, raw links; co-badged-cards keyboard evidence; company/index/logs. Earlier releases remain intact; source count is unchanged. No new concept, cross-company comparison, or contradiction entry was warranted.

**Mode decision:** the generated full/high recommendation remains unchanged. Its security keyword matched "security code" (CVC), not evidence of a vulnerability. The user approved delta after review of the assigned current source and 40-file supplement bounded the changes.

**Evidence boundary:** the 221-file standard capsule has 24 modified, one added, and 196 unchanged files; the supplement retains 40 files. Translation JSONs and the external Secured Fields runtime were not audited. Standalone tests were excluded; diff test excerpts are not executed proof. No browser, screen-reader, or payment runtime verification was performed.

**Evidence:**

- [Snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-f10995d/manifest.json)
- [Supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-f10995d-55e9e1ba/manifest.json)
- [Release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.44.0/2026-09-14/manifest.json)
- [Release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.44.0/2026-09-14/release-notes.md)
- [Comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.43.0--6.44.0/comparison.json)
- [Source details and implementation links](source-github-adyen-web.md)

## `@adyen/adyen-web@6.43.0` (2026-08-12)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/adyen-web` | `6.42.0` | `6.43.0` | `b98917359c0b5b701ef99b583aef44f447e73bf6` | Delta |

**Important findings:** internal Select options gain tags with info/success variants. Supporting text moves below the option name and disappears from the collapsed control. Filterable wrapper clicks toggle the list while clicks on the open filter input keep it open. Long-name layout can shrink beside tags; the existing result-announcement region uses a dedicated visually-hidden class. The PayPal JS dependency changes from 10.0.2 to 10.0.3.

**Merchant/developer impact:** selected supporting text is no longer persistently visible, so recheck affected UX and custom CSS. Tags are literal presentation labels, not translated keys or payment eligibility/pricing logic. Internal Select/Tag types are not a new top-level merchant API.

**Migration action:** no breaking public export change is established. Recheck collapsed dropdown labels, long names, keyboard/read-only behavior, and custom styling. Consult the independent PayPal JS source for delegated dependency behavior.

**Updated source sections:** overview and evidence boundary, 6.43.0 grounding and minor-release behavior, immutable links; Adyen company/index/log. Previous versions remain intact. Concept audit found no new product or relevant concept change; no cross-company comparison or contradiction entry was warranted.

**Evidence boundary:** standard capsule has two modified package manifests and 218 unchanged files. The approved supplement adds 14 exact-SHA Select/Tag source/style files including three stories. Tests were not collected as standalone supplement files or executed; generated diff excerpts may contain upstream test changes. No browser, screen-reader, payment runtime, or delegated PayPal runtime test was performed.

**Evidence:**

- [Snapshot](../../../../raw/github/adyen/adyen-web/snapshots/2026-09-14-b989173/manifest.json)
- [Supplement](../../../../raw/github/adyen/adyen-web/supplements/2026-09-14-b989173-20c08eb4/manifest.json)
- [Release identity](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.43.0/2026-09-14/manifest.json)
- [Release notes](../../../../raw/github/adyen/adyen-web/releases/adyen-web/6.43.0/2026-09-14/release-notes.md)
- [Comparison](../../../../tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.42.0--6.43.0/comparison.json)
- [Source details and exact implementation links](source-github-adyen-web.md)

## `@adyen/adyen-web@6.42.0` (2026-08-04)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/adyen-web` | `6.41.1` | `6.42.0` | `1e157f8bc62b9519d68becedd9c1267180810e77` | Delta |

**Important findings:** Drop-in emits a new `paymentListDisplayed` analytics event with rendered methods, display modes, display order, and unavailable `/paymentMethods` entries. Partial billing-address forms retain the merchant country so US ZIP and ZIP+4 formatting and validation apply. 3DS2 iframes gain permission-policy attributes for payment, WebAuthn, and SPC challenges, with an internal Visa passkey path adding credential creation and sandbox controls.

**Developer or merchant impact:** Drop-in telemetry can distinguish what shoppers were shown from methods returned but not rendered. US partial-address checkout no longer loses country-specific postal rules. Passkey-capable 3DS challenges receive the iframe permissions required for delegated credential operations.

**Migration action:** No breaking migration is documented. Review analytics governance for the new payment-list event, and retest partial US billing addresses if the integration supplies country without rendering a country field. The passkey switch is internal and is not evidence of a general merchant configuration surface.

**Updated source sections:** Evidence boundary; 3D Secure 2 and action safety; analytics, risk, and sensitive-data boundary; `6.42.0` minor-release behavior; Adyen company summary and provider index.

**Evidence boundary:** The exact-SHA snapshot retains the checkout-facing Drop-in and 3DS2 files. The approved supplement retains the changed internal Address and IFrame files. Tests remain excluded by collection policy, and server-side analytics use or passkey eligibility is outside this repository capsule.

**Evidence:**

- Release manifest: `raw/github/adyen/adyen-web/releases/adyen-web/6.42.0/2026-08-09/manifest.json`
- Release notes: `raw/github/adyen/adyen-web/releases/adyen-web/6.42.0/2026-08-09/release-notes.md`
- Snapshot manifest: `raw/github/adyen/adyen-web/snapshots/2026-08-09-1e157f8/manifest.json`
- Comparison manifest: `tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.41.1--6.42.0/comparison.json`
- Human-readable comparison: `tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.41.1--6.42.0/comparison.md`
- Source supplement: `raw/github/adyen/adyen-web/supplements/2026-08-09-1e157f8-b6a47e83/manifest.json`

## `@adyen/adyen-web@6.41.1` (2026-07-30)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/adyen-web` | `6.41.0` | `6.41.1` | `c98ea8a7fe3c504075509755a0eda2264042d076` | Delta |

**Important findings:** OpenInvoice error focus is scoped to the active Component container; interactive selectors stop Enter-key events from reaching the root payment submission handler; address formatting defers trimming until blur to prevent duplicate IME characters; and BIN lookup gains narrower internal Card element types. The patch also updates `@paypal/paypal-js` from `10.0.0` to `10.0.2` and `@types/googlepay` from `0.7.10` to `0.7.11`.

**Developer or merchant impact:** Merchants with multiple OpenInvoice Components avoid cross-instance error focus. Keyboard users can activate selectors without accidentally submitting payment, and shoppers using input method editors avoid duplicated address characters.

**Migration action:** No breaking migration is documented. Upgrade when affected by these accessibility, keyboard, or IME issues, and recheck custom keyboard handlers that wrap Adyen controls.

**Updated source sections:** Evidence boundary; PayPal Fastlane dependency; `6.41.1` patch behavior; Adyen company summary and provider index.

**Evidence boundary:** Release notes identify the fixes, while the approved exact-SHA supplement retains the changed implementation files that fell outside the standard checkout capsule. Tests remain excluded by collection policy. The dependency bump does not prove behavior inside the independently versioned PayPal runtime.

**Evidence:**

- Release manifest: `raw/github/adyen/adyen-web/releases/adyen-web/6.41.1/2026-08-09/manifest.json`
- Release notes: `raw/github/adyen/adyen-web/releases/adyen-web/6.41.1/2026-08-09/release-notes.md`
- Snapshot manifest: `raw/github/adyen/adyen-web/snapshots/2026-08-09-c98ea8a/manifest.json`
- Comparison manifest: `tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.41.0--6.41.1/comparison.json`
- Human-readable comparison: `tracking/github/repos/adyen/adyen-web/comparisons/adyen-web/6.41.0--6.41.1/comparison.md`
- Source supplement: `raw/github/adyen/adyen-web/supplements/2026-08-09-c98ea8a-4b5b69c5/manifest.json`

## `@adyen/adyen-web@6.41.0` (2026-07-16)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/adyen-web` | Initial baseline | `6.41.0` | `b19eec7054340a1526c87d450fd7dfff75794ed9` | Full |

**Important findings:** The release propagates `healthcare` through `onBinLookup`, detects a missing valid domain in a 3DS2 challenge notification URL, replaces deprecated `keypress` handling, removes explicit `any` types in several Components, hides component-level installments in Sessions, and restores Drop-in `aria-checked` state when the first method remains closed.

**Developer or merchant impact:** Define installments when creating the Session, not on the Card Component, for Sessions integrations. Invalid 3DS2 challenge notification domains now fail before an unfinishable challenge is rendered. Drop-in integrations using `openFirstPaymentMethod=false` gain corrected assistive state.

**Migration action:** Review any Sessions integration that supplies Card installments locally and move that configuration to Session creation. No other breaking migration is documented for this patch.

**Updated source sections:** Sessions and advanced flow; Card behavior; 3D Secure 2 and action safety; accessibility; Adyen company summary; co-badged-cards implementation evidence.

**Evidence boundary:** This is the first retained Adyen Web baseline, so no prior exact-SHA comparison exists. Patch findings come from upstream release notes and the complete retained source capsule; broader source-page findings describe accumulated `6.41.0` behavior.

**Evidence:**

- Release manifest: `raw/github/adyen/adyen-web/releases/adyen-web/6.41.0/2026-07-26/manifest.json`
- Release notes: `raw/github/adyen/adyen-web/releases/adyen-web/6.41.0/2026-07-26/release-notes.md`
- Snapshot manifest: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/manifest.json`
- Card session guard: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/Card/Card.tsx`
- 3DS2 challenge validation: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/ThreeDS2/components/Challenge/PrepareChallenge3DS2.tsx`
- Drop-in payment-method item: `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/files/packages/lib/src/components/Dropin/components/PaymentMethod/PaymentMethodItem/PaymentMethodItem.tsx`
