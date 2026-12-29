---
title: "GitHub changelog: stripe/react-stripe-js"
type: source
date_ingested: 2026-07-30
date_updated: 2026-12-29
original_format: github-repo
raw_files:
  - "github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-15-d270c7e/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-09-01-e814674/manifest.json"
  - "github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/manifest.json"
  - "github-react-stripe-js.md"
tags: [stripe, react, stripe-js, elements, checkout, changelog, github-repository]
---

## Overview

Chronological release synthesis for `stripe/react-stripe-js`. Cumulative implementation knowledge belongs in [[source-github-react-stripe-js]] and the linked immutable evidence.

## Unreleased `default-branch@9bc4341` (2026-12-22 UTC)

Full additive ingest with focused reading on 2026-12-29, `@stripe/react-stripe-js@8.0.1` (`ab956d5fc5c12ede0e754120ac703b27727e8c35`) to `default-branch@9bc4341` (`9bc4341eff30239ad2161f3cf8e1f0d719b2f63d`) on `master`, item `github-0c59ef15267bbb35433b`.

- **Change:** The [old Checkout Form demo](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/examples/hooks/13-Checkout-Form.tsx#L57) requested `custom_checkout_habanero_1`. The [new demo](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/examples/hooks/13-Checkout-Form.tsx#L55) calls `loadStripe(pk)` and no longer logs the Stripe promise and client secret. No other file changed.
- **Impact:** The package stays at [8.0.1](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/files/package.json#L3). No wrapper, peer or confirmation change and no package migration. The example does not grant compact layout access. See [[source-github-react-stripe-js#Checkout Form demo at 9bc4341|the demo and beta-access distinction]].
- **Evidence:** [8.0.1 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/manifest.json), [9bc4341 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-9bc4341/manifest.json), [comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/default-branch/ab956d5--9bc4341/comparison.json), [summary](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/default-branch/ab956d5--9bc4341/comparison.md) and [exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/default-branch/ab956d5--9bc4341/diff.patch).

## `@stripe/react-stripe-js@8.0.1` - Change Set `ab956d5` (2026-12-15 UTC)

Delta ingest with focused reading on 2026-12-29, `@stripe/react-stripe-js@8.0.0` (`47045c6cec0672cd00d5ab5b519657ccd6ed5453`) to `@stripe/react-stripe-js@8.0.1` (`ab956d5fc5c12ede0e754120ac703b27727e8c35`), item `github-0fa801af42d093ba5cac`.

- **Change:** The [version](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/package.json#L3) advances and [publishing login hints](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/8.0.0--8.0.1/diff.patch#L22) now specify the npm registry for npm and Yarn. The other 64 retained files match `8.0.0`. No dependency, export, React component or example changed.
- **Impact:** No merchant migration from `8.0.0`. The [Stripe.js peer floor](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/files/package.json#L152) stays at `10.3.0`. The optional Form amount summary requires newer declarations; see [[source-github-react-stripe-js#Checkout Form compatibility in 8.0.1|the version checks]].
- **Evidence:** [8.0.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/manifest.json), [8.0.1 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-29-ab956d5/manifest.json), [release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.1/2026-12-29/manifest.json), [release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.1/2026-12-29/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/8.0.0--8.0.1/comparison.json), [summary](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/8.0.0--8.0.1/comparison.md) and [exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/8.0.0--8.0.1/diff.patch).

## `@stripe/react-stripe-js@8.0.0` - Change Set `47045c6` (2026-12-03 UTC)

Full additive ingest with focused reading on 2026-12-13, from `7.1.0` (`d6670a276b1271b934b3fd58359ec554a6fe30ec`) to `8.0.0` (`47045c6cec0672cd00d5ab5b519657ccd6ed5453`), item `github-59106c85cb5563387aac`.

- **Breaking change:** Removes the `FinancialAccountDisclosure` implementation and root export. Use the already-available `TreasuryDisclosure` with the same reviewed props and update test mocks to the new hosted factory name. The replacement implementation and its error/lifecycle limits are unchanged from v7.1.0.
- **Other changes:** Version and Storybook resolution in the manifest, development lockfile changes, and removal of the old component test. Checkout Form forwarding and peer ranges are unchanged. No hosted rollout or account compatibility was tested.
- **Evidence:** [snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-12-13-47045c6/manifest.json), [release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.0/2026-12-13/manifest.json), [notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/8.0.0/2026-12-13/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.1.0--8.0.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.1.0--8.0.0/diff.patch) and [[source-github-react-stripe-js]].

## `@stripe/react-stripe-js@7.1.0` - Change Set `d6670a2` (2026-11-13 UTC)

Full additive ingest on 2026-11-29 from `@stripe/react-stripe-js@7.0.1` (`ee4edbcd46348fd5ac8818de5267369f2a6265b3`) to `@stripe/react-stripe-js@7.1.0` (`d6670a276b1271b934b3fd58359ec554a6fe30ec`).

Raises the Stripe.js peer floor to 10.3.0 while preserving React and React DOM ranges. The beta `/pricing` subpath adds a provider and localized price, currency, and token hooks; beta `onFieldChange` reaches the standard and Checkout Elements Payment Element wrappers. Full mode records the compatibility change and new integration surface without replacing v6 or earlier v7 entries. Nine retained files added, three modified, 54 unchanged. Manifest and source evidence do not prove published bundle behavior or hosted rollout.

- [7.1.0 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.1.0/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.1.0/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.0.1--7.1.0/comparison.json) and [exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.0.1--7.1.0/diff.patch)
- [Package manifest](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/package.json), [Pricing provider](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/pricing/PricingProvider.tsx), [Pricing hooks](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/pricing/index.ts), [Hook refresh logic](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/pricing/useRequestOnChange.tsx), [Element event binding](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/components/createElementComponent.tsx), [React props](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-d6670a2/files/src/types/index.ts)

## `@stripe/react-stripe-js@7.0.1` - Change Set `ee4edbc` (2026-10-26 UTC)

Delta ingest on 2026-11-29 from `@stripe/react-stripe-js@7.0.0` (`3b42f3d838c5f2279e719a4faac93b617c7e83af`) to `@stripe/react-stripe-js@7.0.1` (`ee4edbcd46348fd5ac8818de5267369f2a6265b3`).

Fixes wrapper attribution by passing the actual Stripe instance to registration after the Embedded Checkout context updates. The internal helper now guards both registration methods. No public export, Stripe.js peer-range, or checkout-flow change was found. Three retained files changed and 54 were unchanged. Tests were not executed. Prior history is preserved.

- [7.0.1 snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.1/2026-11-29/manifest.json) and [notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.1/2026-11-29/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.0.0--7.0.1/comparison.json) and [exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/7.0.0--7.0.1/diff.patch)
- [Provider](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/src/components/EmbeddedCheckoutProvider.tsx), [Registration helper](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/src/utils/registerWithStripeJs.ts), [Package manifest](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-11-29-ee4edbc/files/package.json)

## `@stripe/react-stripe-js@7.0.0` - Change Set `3b42f3d` (2026-10-01)

Approved full ingest on 2026-10-16 from `@stripe/react-stripe-js@6.12.0` (`fd7981cbe61020b3cebd29157d098950e4e7cfdf`) to `@stripe/react-stripe-js@7.0.0` (`3b42f3d838c5f2279e719a4faac93b617c7e83af`). Additive major baseline; all prior release knowledge retained.

**Changes:** removes root `PaymentRequestButtonElement`, related React props/component types and lookup overload, plus both example/story pairs. Stripe JS peer range becomes `>=10.0.0 <11.0.0`; React and React DOM remain `>=16.8.0 <20.0.0`. Development tooling upgrades to React 19.1/types 19, TypeScript 5.6.3 and Jest 29.7.0, not a React-19-only peer requirement. Standard Elements adds a context-initialization ref guard for React 19 StrictMode; provider-specific Checkout hooks memoize before wrong-provider guards. Existing providers and other retained components remain.

**Migration and contradiction:** upgrade the Stripe JS dependency, remove deleted imports/types, and implement the appropriate Express Checkout flow rather than renaming a component. No blanket removal of lower-level Payment Request APIs is established. `useCheckout()` is still implemented and exported, despite its JSDoc promising removal in v7; the source, Elements and Checkout concepts record this contradiction and prefer provider-specific hooks.

**Reading and limits:** all 57 retained current files, four assigned deleted prior demo/story files, release notes and complete cumulative wiki context read. Generated manifests/inventories and duplicated diff mechanically checked under explicit approval. Current/prior 57/61 hashes and sizes verified; 18 retained modified, four removed and 39 unchanged, with all 35 upstream changes classified and no evidence gaps. Tests remain policy exclusions. No build, SDK tests, browser/payment execution, beta eligibility or hosted-runtime proof. The empty generated public-API-change list does not negate the observed export removal.

**Updated sections:** existing Elements, Checkout and Express Checkout concepts first; cumulative source overview/status/compatibility/surface/history, this ledger, company, provider index and logs. No new source/concept or cross-company comparison; source count unchanged. Wrapper evidence does not replace separately collected Stripe JS declaration/runtime history.

- [Snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-10-16-3b42f3d/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.0/2026-10-16/manifest.json)
- [Release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/7.0.0/2026-10-16/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.12.0--7.0.0/comparison.json)
- [[source-github-react-stripe-js]] - exact-source grounding, migration and historical knowledge

## `@stripe/react-stripe-js@6.12.0` - Change Set `fd7981c` (2026-09-23)

Approved delta from `6.11.0` to `6.12.0`, exact SHA `fd7981cbe61020b3cebd29157d098950e4e7cfdf`, ingested 2026-09-29.

**Change:** root `TreasuryDisclosure` export and standalone Financial Accounts disclosure wrapper. Own Stripe prop, optional business name/link, and load/error callbacks; dependency ranges and checkout source remain unchanged.

**Limits:** returned errors invoke `onError`, but promise rejections are not caught. Disclosure creation lacks post-await unmount and stale-request guards; callback identity changes can rerun creation. Static evidence only, not tested runtime failures or verified eligibility/compliance. No replacement of existing disclosure components is inferred.

**Scope:** one retained file added, two modified, 58 unchanged; all four upstream paths classified. Added test patch read, not executed. Created the narrow [[stripe-financial-account-disclosures]] concept first; updated source, company, provider index and logs while preserving history and source count. No cross-company comparison or contradiction.

- [Snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-fd7981c/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.12.0/2026-09-27/manifest.json)
- [Release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.12.0/2026-09-27/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.11.0--6.12.0/comparison.json)
- [[source-github-react-stripe-js]] - exact-code grounding and lifecycle caveats.

## `@stripe/react-stripe-js@6.11.0` - Change Set `1a31984` (2026-09-21)

Approved delta from `6.10.0` to `6.11.0`, exact SHA `1a3198458d1c0d6d0b4f54ad3fe4eed5425e7723`, ingested 2026-09-27.

**Changes:** Checkout providers surface asynchronous Stripe validation/rejection and synchronous SDK initialization failures; StrictMode observes discarded derived promises. Separate SDK/session contexts, memoized checkout hook results and reference-equality shortcuts reduce unnecessary work. Public entrypoints and peer ranges remain unchanged.

**Migration and limits:** handle hook loading/error states, retain stable initialization inputs and immutable option updates. Invalid synchronous Stripe props still throw during render. No automatic retry or new payment capability is established. Test patches were read but not executed; hosted runtime remains unverified.

**Updated:** existing Elements/Checkout concepts first, cumulative source, company, index and logs. Six retained files modified, 54 unchanged, all 13 upstream paths classified; prior history and source count preserved.

- [Snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-27-1a31984/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.11.0/2026-09-27/manifest.json)
- [Release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.11.0/2026-09-27/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.10.0--6.11.0/comparison.json)
- [[source-github-react-stripe-js]] - implementation details, qualifications and raw grounding.

## `@stripe/react-stripe-js@6.10.0` - Change Set `d1750b0` (2026-09-10)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@stripe/react-stripe-js` | `6.9.0` | `6.10.0` | `d1750b056f363f9a44fd70ecbe8d0a1bba3e3f4d` | Delta |

**Change and impact:** adds beta `LinkSignupElement` exports and props for standard Elements and Checkout Elements. Checkout Form is unsupported; creation checks for the SDK factory and throws when absent. `onReady` receives the Element instance, and the root lookup overload returns the instance or null. No public typed `onChange` is added. The existing lifecycle does not recreate an Element when options change and skips updates when no `update` member exists.

**Migration:** Stripe JS peer floor rises from 9.10.0 to 9.16.0, still below 10; development dependency and lockfile also advance to 9.16.0. Use the matching provider/entrypoint, verify beta access independently, and rerun application type/build checks. React and React DOM ranges are unchanged.

**Updated sections:** cumulative source status, compatibility, exports and additive version history; existing Elements, Checkout and Link concepts first, then company, provider index and logs. Earlier versions and source count preserved. This separately supplies React binding evidence, without changing the ownership of Stripe.js declaration history.

**Evidence boundary:** six modified retained files, 54 unchanged. Tests, mocks and lockfile are comparison-only exclusions; the added tests were read as patch evidence, not executed. No hosted signup, consent, eligibility or payment behavior was verified. The packet's empty `public_api_changes` list is not proof of no API additions: full source review identifies the new additive exports and types. This remains a contained approved delta.

- [Snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d1750b0/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.10.0/2026-09-15/manifest.json)
- [Release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.10.0/2026-09-15/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.9.0--6.10.0/comparison.json)
- [Exact patch](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.9.0--6.10.0/diff.patch)
- [[source-github-react-stripe-js]] - full findings, source links and grounding excerpts

## `@stripe/react-stripe-js@6.9.0` - Change Set `d270c7e` (2026-09-03)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@stripe/react-stripe-js` | `6.8.2` | `6.9.0` | `d270c7e5f01e1b8c3614aefc39eb5c57e7131c19` | Delta |

**Change and impact:** Stripe JS peer floor rises from 9.5.0 to 9.10.0, still below 10. React/React DOM ranges and public implementation remain unchanged. The development Stripe JS range was already `^9.10.0`. CI gains read-only contents permissions and an exact-minimum-peer typecheck/build job; lockfile updates include fast-uri 3.1.7 and Browserslist 4.28.8.

**Migration:** upgrade resolved Stripe JS versions below 9.10.0 and rerun application checks. No new Link Signup component or merchant payment behavior belongs to this release. No vulnerability fix is inferred from dependency versions alone.

**Updated sections:** source overview/status, compatibility and additive history; existing Elements concept, company, provider index and logs. Older versions and source count preserved; no new concept, comparison or contradiction needed.

**Evidence boundary:** 60 retained files, one modified and 59 unchanged. CI and lockfile changes are comparison-only exclusions. No upstream CI, tests, build or payment runtime was executed.

- [Snapshot](../../../../raw/github/stripe/react-stripe-js/snapshots/2026-09-15-d270c7e/manifest.json)
- [Release identity](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.9.0/2026-09-15/manifest.json)
- [Release notes](../../../../raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.9.0/2026-09-15/release-notes.md)
- [Comparison](../../../../tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.2--6.9.0/comparison.json)
- [[source-github-react-stripe-js]] - detailed findings and exact-code grounding

## `@stripe/react-stripe-js@6.8.2` - Change Set `c48d651` (2026-08-20)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/react-stripe-js` | `6.8.1` | `6.8.2` | 2026-08-20 | `c48d6515c48da2fa5e2eefc9c8168b95e3026ef2` | Delta |

**Important change:** The Checkout Sessions README example now uses trusted server-side pricing, validates the returned client secret, checks `checkout.canConfirm`, handles loading and error states, prevents duplicate confirmation, and displays Session line items and totals.

**Developer or merchant impact:** The documented client pattern handles both `checkout.confirm()` error results and thrown exceptions, supplies the client secret as a checked fetch promise, and nests Appearance under `elementsOptions`. These are stronger integration examples, not new React Stripe.js APIs.

**Migration action:** New Checkout Elements implementations should adopt the readiness, submission, error, and server-response checks. Existing Payment Intents integrations are not deprecated by the README shortening and do not require migration solely because of `6.8.2`.

**Updated source sections:** evidence boundary; package status; version history; integration guidance; Stripe company; Stripe Checkout concept.

**Evidence boundary:** Only `README.md` and the package version changed from `6.8.1`. No retained runtime source, public export, dependency, or peer-dependency range changed.

**Evidence:**

- Release manifest: `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.2/2026-09-01/manifest.json`
- Release notes: `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.2/2026-09-01/release-notes.md`
- Snapshot manifest: `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/manifest.json`
- README: `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/files/README.md`
- Package manifest: `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-c48d651/files/package.json`
- Comparison manifest: `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.1--6.8.2/comparison.json`
- Comparison summary: `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.1--6.8.2/comparison.md`
- Exact patch: `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.1--6.8.2/diff.patch`

## `@stripe/react-stripe-js@6.8.1` - Change Set `e814674` (2026-08-10)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/react-stripe-js` | `6.8.0` | `6.8.1` | 2026-08-10 | `e8146742ffe374ff54301cbdc6fb566e3218a220` | Delta |

**Important change:** The README and demos now emphasize Checkout Sessions with `ui_mode: 'elements'`, `CheckoutElementsProvider`, and `useCheckoutElements()` as the recommended path for most new custom payment forms. The lower-level Payment Intents example remains for existing integrations and finer-grained control.

**Developer or merchant impact:** All retained demos move from JavaScript to typed TSX and receive Storybook stories. Storybook advances to v10 and the repository development environment moves to Node 24. These changes improve the maintained examples and contributor workflow but do not add or remove a public React Stripe.js API.

**Migration action:** New custom checkout implementations should evaluate the Checkout Sessions path first. Existing Payment Intents implementations do not need to migrate solely because of `6.8.1`; continue using that path when its lower-level control justifies the additional code and maintenance.

**Updated source sections:** evidence boundary; package status and compatibility; version history; integration guidance; Stripe company; Stripe Checkout concept.

**Evidence boundary:** Changes across retained `src/` files are formatting-only under the upgraded Prettier configuration. PostCSS, `fast-uri`, Storybook, Prettier, Babel, and Node changes affect repository tooling or development dependencies; the package's public entrypoints, peer ranges, and retained runtime behavior are unchanged.

**Evidence:**

- Release manifest: `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.1/2026-09-01/manifest.json`
- Release notes: `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.1/2026-09-01/release-notes.md`
- Snapshot manifest: `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-e814674/manifest.json`
- README: `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-e814674/files/README.md`
- Package manifest: `raw/github/stripe/react-stripe-js/snapshots/2026-09-01-e814674/files/package.json`
- Comparison manifest: `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.0--6.8.1/comparison.json`
- Comparison summary: `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.0--6.8.1/comparison.md`
- Exact patch: `tracking/github/repos/stripe/react-stripe-js/comparisons/react-stripe-js/6.8.0--6.8.1/diff.patch`

## `@stripe/react-stripe-js@6.8.0` — Change Set `a742a10` (2026-07-15)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/react-stripe-js` | Legacy retained `6.3.0` context | `6.8.0` | 2026-07-15 | `a742a105cdf297aa28f87bac5292c27a60defad3` | Full |

**Important change:** The exact `6.8.0` release note adds Terms Element. The full baseline additionally records the current root and `/checkout` package surfaces, provider-specific Checkout hooks, beta Checkout Form support, Issuing components, SSR handling, component lifecycle, and peer-dependency boundaries.

**Developer or merchant impact:** React integrations can use typed Terms components under standard Elements or Checkout Elements, but both exports require beta access. Existing code should move from deprecated `useCheckout()` to `useCheckoutElements()` or `useCheckoutForm()` according to its provider. Consumers must pair this release with `@stripe/stripe-js >=9.5.0 <10.0.0` and React/React DOM `>=16.8.0 <20.0.0`.

**Migration action:** Verify beta access before adopting Terms Element, replace deprecated `useCheckout()` calls with the matching provider-specific hook, keep Stripe and initialization-secret props stable, and run package and TypeScript compatibility checks when upgrading React Stripe.js together with Stripe.js.

**Updated source sections:** evidence boundary; package shape and compatibility; standard Elements; Checkout Elements and Form; Embedded Checkout and SSR; version history; Stripe company; Stripe Elements and Checkout concepts.

**Evidence boundary:** Adding Terms Element is the only change attributable specifically to the `6.8.0` release note. No immutable automated comparison exists from the legacy `6.3.0` manual capsule, so broader findings describe the complete retained `6.8.0` baseline rather than an exhaustive `6.3.0--6.8.0` diff. React exports do not prove Stripe-hosted runtime rollout or merchant eligibility.

**Evidence:**

- Release manifest: `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.0/2026-07-30/manifest.json`
- Release notes: `raw/github/stripe/react-stripe-js/releases/react-stripe-js/6.8.0/2026-07-30/release-notes.md`
- Snapshot manifest: `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/manifest.json`
- Package manifest: `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/package.json`
- Root exports: `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/index.ts`
- Checkout exports: `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/checkout/index.ts`
- Checkout hook contracts: `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/checkout/components/CheckoutContext.tsx`
- Standard provider: `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/components/Elements.tsx`
- Shared Element lifecycle: `raw/github/stripe/react-stripe-js/snapshots/2026-07-30-a742a10/files/src/components/createElementComponent.tsx`

## Legacy `@stripe/react-stripe-js@6.3.0` Context (2026-05-08 review)

The pre-collector manual capsule established the React wrapper's standard Elements, Checkout Elements, Embedded Checkout, hooks, shared Element factory, TypeScript props, and representative Payment Element integrations at commit `58e7e27bfc6560db3636791496958e5c6ccda9ee`.

This context remains useful for historical queries, but it is not represented as a package release record or immutable collector snapshot. The `6.8.0` baseline adds to this history and does not erase it.

**Evidence:**

- Legacy capsule pointer: `raw/github-react-stripe-js.md`
- Legacy README: `raw/github-react-stripe-js/README.md`
- Legacy root exports: `raw/github-react-stripe-js/src/index.ts`
- Legacy standard provider: `raw/github-react-stripe-js/src/components/Elements.tsx`
- Legacy Checkout provider: `raw/github-react-stripe-js/src/checkout/components/CheckoutElementsProvider.tsx`
