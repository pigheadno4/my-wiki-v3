---
title: "GitHub: paypal/paypal-checkout-components"
type: source
date_ingested: 2026-09-01
date_updated: 2026-12-19
original_format: github-repo
raw_files:
  - "github/paypal/paypal-checkout-components/snapshots/2026-12-19-4d94f89/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-12-12-0a3828b/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-12-12-1d854fc/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-11-19-19a756d/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-11-19-e477310/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-27-1f668d5/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/manifest.json"
tags: [paypal, checkout, javascript-sdk, github-repository, venmo, pay-later]
---

## Overview

`paypal/paypal-checkout-components` contains the browser runtime that renders PayPal funding buttons and launches PayPal checkout experiences. This cumulative page preserves the package-qualified `@paypal/checkout-components@4.1.47` baseline and extends ingested history through `@paypal/checkout-components@5.0.436` at exact SHA `5b2afe08b007bd026083492b8242d65047b7d3b8`. The latest patch changes a conditional Canadian French Pay Later label. The `5.0.435` iframe-title regression coverage, `5.0.434` checkout-child window-name monitoring, iframe aria-label addition in `5.0.432`, and revert in `5.0.433` remain documented.

Repository: <https://github.com/paypal/paypal-checkout-components>

Current ingested stable release: `@paypal/checkout-components@5.0.442` (2026-12-12 ingest). The earlier status paragraphs describe their own historical checkpoints, not the current release.

The separately ingested unreleased `default-branch@4d94f89` (2026-12-19) adds a saved-payment-methods iframe height rule without advancing the tagged release baseline.

## Unreleased `default-branch@4d94f89` (2026-12-11 UTC)

Approved focused delta `github-fdcd441407a41906f0c2` from `@paypal/checkout-components@5.0.442` (`0a3828bfd09969d3ab526fe855659f61f29b1027`) to main (`4d94f894d08b45e66d3a6a7b2ac35c0857b6bf63`), ingested 2026-12-19. The exact upstream diff modifies only `src/zoid/saved-payment-methods/container.jsx`, adding `height: 100%` to the direct child iframe CSS. Both component and prerender frames share that selector. The parent remains relatively positioned and initialized from the component's dimensions (400px width, 30px height); the existing height-only auto-resize and container resize-event handler update the parent's dimensions. Render visibility and prerender cleanup are unchanged. The intended effect is that the frames track their container's height; no observed browser layout or payment outcome was tested.

The new snapshot contains 212 files, 211 identical to the prior 218-file snapshot. Six previously retained release-specific paths (publish workflows, changelog, generated button bundle and release scripts) are absent under current selection, but their Git blob IDs at the ending SHA match the prior manifest exactly; none was removed upstream. Both snapshot inventories (430 files), comparison and packet were verified. This fixes presentation only: it does not change `createOrder`, `createVaultSetupToken`, saved-token exchange, edit-session approval, merchant eligibility, or the hosted v6 callback implementation. It does not establish deployment or change the SDK Release assembly pin. Earlier releases and raw evidence remain intact.

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-12-19-4d94f89/manifest.json) | [Comparison manifest](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/0a3828b--4d94f89/comparison.json) | [Patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/0a3828b--4d94f89/diff.patch) | [Container](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-12-19-4d94f89/files/src/zoid/saved-payment-methods/container.jsx) | [Component settings](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-12-19-4d94f89/files/src/zoid/saved-payment-methods/component.jsx)

## `@paypal/checkout-components@5.0.442` (2026-12-04)

Focused delta from `5.0.441` to exact SHA `0a3828bfd09969d3ab526fe855659f61f29b1027`. This changes release tooling, not authored checkout runtime. The stable workflow restricts versioning to the default branch and atomically pushes the release commit and Git tag. A separate Node 24 publish job checks out that tag and uses npm trusted publishing via OIDC. The alpha workflow builds on a feature branch, transfers a prerelease tarball to a separate publish job, and uses an `alpha-<short-sha>` npm tag without pushing a version commit or Git tag. The workflow configuration establishes intent, not evidence of a successful npm run or hosted SDK rollout.

The scoped comparison has four newly retained paths, three modified and 211 unchanged. The generated bundle changed, but no authored checkout source changed between the tags. No separate GitHub release notes were available; the tagged changelog records the publishing change.

Grounding: stable `.github/workflows/publish.yml` declares `id-token: write` and `npm publish --ignore-scripts --tag latest`; `scripts/postversion.sh` uses `git push --atomic origin HEAD "v$version"`.

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-12-12-0a3828b/manifest.json) | [Release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.442/2026-12-12/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.441--5.0.442/comparison.json)

## `@paypal/checkout-components@5.0.441` (2026-11-30)

Focused delta from `5.0.440` to exact SHA `1d854fc3e9263de78f7fd8acd96dd8061c7ac08e`. The Card Fields container obtains `disableSetCookie` from the SDK client, declares it as an optional boolean query parameter, and passes the parent value to its child field frames. This confirms the sender-side configuration only; it does not establish the receiving frame's cookie behavior, a merchant-facing configuration option, or a hosted rollout.

The cumulative changelog identifies the ACDC/Card Fields fix. The bounded comparison has four modified retained files and 210 unchanged, with the generated bundle verified mechanically. No separate GitHub release notes were available.

Grounding in `src/zoid/card-fields/component.jsx`: `disableSetCookie?: boolean,` (line 79), `value: ({ props }) => props.parent.props.disableSetCookie,` (line 262), and `value: getDisableSetCookie,` (parent property).

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-12-12-1d854fc/manifest.json) | [Release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.441/2026-12-12/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.440--5.0.441/comparison.json)

## `@paypal/checkout-components@5.0.440` (2026-11-12)

Full SHA: `19a756da76bf476cbb4e54d55021e75fa4b9c1d1`. Boundary: `5.0.439` to `5.0.440`; Delta ingest on 2026-11-19 using focused reading.

This tag reverts the buyer-IP masking metadata and interaction relay from `5.0.439`. The masking module is removed; the shared library barrel and 13 component files match the tagged `5.0.438` source byte for byte. The protected Hosted Buttons `allowIframe` export is byte-identical to `5.0.439` and `f2c422a`. Its security helper is unchanged, so this is not a new merchant iframe permission.

The retained net change from `5.0.438` consists of the Hosted Buttons interface, package version, changelog and generated button bundle. Upstream also retains the Vitest fork-pool change: `vite.config.js` is omitted from the ending capsule, not deleted upstream. The rollback is recorded in the repository changelog; no separate GitHub release notes were available. Retained comparison against `5.0.439`: 17 modified, two absent and 197 unchanged; only one of the absent paths is the deleted masking helper. Focused review compared the authored rollback and affected prior code, and checked generated and unchanged evidence mechanically. No hosted rollout, external logger behavior, payment API or merchant migration was verified.

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-19-19a756d/manifest.json) | [Release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.440/2026-11-19/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.439--5.0.440/comparison.md)


## `@paypal/checkout-components@5.0.439` (2026-11-09)

Full SHA: `e4773108247739bb4fb69b89bc4c76e5a374c729`. Boundary: `5.0.438` to `5.0.439`; Full additive ingest on 2026-11-19 using focused reading.

The tagged release retains the PayPal-domain-protected Hosted Buttons `allowIframe` export first observed at `f2c422a`. The interface implementation is unchanged from that checkpoint. This fixes the missing helper with Hosted Buttons-only loading, not a merchant-facing iframe permission. The Vitest fork pool (1-4) is retained as test configuration, not runtime behavior.

The authored `src/lib/fpti-ip-masking.js` registers `{ maskIP: true }` before buyer interaction. The first notification flushes before flipping module-local state and relays `hasInteracted: true` to live instances across 13 Zoid factories. Buttons, Card Fields and Saved Payment Methods provide notification callbacks; Card Fields children inherit the parent flag. There is no local rejection/reset handler on the initial flush. This is metadata and internal component wiring, not verified IP anonymization, a consent API or new merchant payment capability.

The repository changelog entry mentions the Hosted Buttons fix but omits the telemetry change. No separate GitHub release notes were available. Package metadata changes only version. The collector recommended full mode because the capsule policy changed; the focused review used authored changes and affected context, with generated artifacts and unchanged retained evidence checked mechanically. Retained comparison: 18 modified, two added and 196 unchanged. The two prior main checkpoints and all earlier published history remain separate.

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-19-e477310/manifest.json) | [Release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.439/2026-11-19/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.438--5.0.439/comparison.md)


Newest ingested unreleased ref: `default-branch@f2c422a` at `f2c422afd638eb3f7e4c8a46b3a998ddbad0fc75`, committed November 6 and collected/delta-ingested November 9, 2026 with focused reading. Hosted Buttons gains the existing PayPal-domain-protected `allowIframe` export. This repairs the hosted-buttons-only entry, not a new merchant API or arbitrary-origin iframe permission. The accepted package release remains `@paypal/checkout-components@5.0.438`; this unreleased checkpoint does not update independent PayPal JS, React or assembly history.

Previous ingested unreleased ref: `default-branch@dcd6abf` at `dcd6abfc340371666a0428d7292a2cab32c2bbca`, committed October 28, collected November 2 and full additively ingested November 3, 2026 with focused reading. This adds pre-interaction masking metadata and cross-component interaction-state relay, plus Vitest fork-pool configuration. It is separate from the release history: the accepted package release remains `@paypal/checkout-components@5.0.438`, and the unchanged package version at this later SHA does not make the new code part of that published release.

Newest ingested release: `@paypal/checkout-components@5.0.438` at `294b50a11d61ccb458877776e5ba8d481781014b`, dated October 19 and collected/ingested October 24, 2026. The authored Buttons code adds experiment-gated `tools *` iframe permission; the package adds a Webpack development range. The new changelog omits the permission change and the retained bundle does not independently substantiate it. All earlier sections and raw evidence remain below.

Prior October 15 checkpoint: `@paypal/checkout-components@5.0.437` at `7e1f97d5f50f6cc81a86932fa00c9258f8f7e3f9`, dated October 9 and collected/ingested October 15, 2026. This additive delta delegates the payment Permissions Policy feature to an explicit PayPal domain in Buttons and Checkout iframe configuration. The prior overview and version sections remain historical evidence, not an assertion that `5.0.436` is still the latest ingested version.

## Evidence boundary

- The v4 snapshot proves the implementation shipped in `@paypal/checkout-components@4.1.47`, released on 2019-02-07. The v5 snapshot proves the source retained at `5.0.425`, released on 2026-07-22. Neither is a substitute for current integration guidance.
- The repository owns checkout presentation and funding-button behavior. The separately collected `paypal/paypal-js` repository owns loader, wrapper, and TypeScript package evidence.
- Historical funding eligibility does not prove current product availability, merchant enablement, geographic eligibility, or account configuration.
- The exact `5.0.425` patch forwards browser back-forward-cache events via post-robot. Broader capability statements below describe the accumulated v5 source, not features introduced by that one patch.
- The exact `5.0.426` release is a maintenance boundary: it upgrades formatting and repository tooling, raises the declared Node/npm development baseline, and moves the Zoid runtime dependency. Its retained package manifest reports no public export change, and the release does not establish new merchant payment behavior.
- The exact `5.0.427` release adds Austria to existing Germany-specific Pay Later label and label-sizing branches. This proves browser presentation behavior for an eligible `AT` variant, not Austrian product availability, buyer eligibility, or merchant enablement.
- The exact `5.0.428` release changes only the no-funding-source iframe title to address a duplicate PayPal screen-reader announcement. It does not change merchant callbacks, eligibility, or payment execution.
- The exact `5.0.429` release reverts the `5.0.428` title fix completely. Preserve `5.0.428` for version-specific history, but do not describe `PayPal Payment Buttons` as the current title in `5.0.429` or later without new evidence.
- The exact `5.0.430` release changes the package version, cumulative changelog, and generated bundles only. It carries forward `5.0.429` behavior and establishes no new source-level implementation fact.
- The exact `5.0.431` release has the same release-only shape as `5.0.430` and likewise carries forward `5.0.429` behavior.

## Grounding excerpts

- `export const allowIframe: LazyProtectedExport<typeof _allowIframe> = {` - `raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/files/src/interface/hosted-buttons.js:34`.
- `  __get__: () => protectedExport(_allowIframe),` - same interface, line 35.
- `  isPayPalDomain() ? unprotectedExport : undefined;` - same snapshot, `files/src/lib/security.js:30`.

- `getLogger().addMetaBuilder(() => (hasInteracted ? {} : { maskIP: true }));` - `raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/files/src/lib/fpti-ip-masking.js:32`.
- `if (hasInteracted || isFlushing) {` - same helper, line 43.
- `.immediateFlush()` - same helper, line 49; the fulfillment handler begins at line 50.
- `hasInteracted = true;` - same helper, line 51, after the flush fulfills.
- `instance.updateProps({ hasInteracted: true }).catch(() => {` - same helper, line 56.

- `isWebMCPEnabled?: boolean,` - `raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/files/src/types.js:74`.
- `iframe: props.experiment?.isWebMCPEnabled` - same snapshot, `files/src/zoid/buttons/component.jsx:252`.
- ``allow: `${baseIframeAttributes.allow}; tools *`,`` - same component, line 255.
- `"webpack": "^4.47.0"` - same snapshot, `files/package.json:112`.

> "A set of components allowing easy integration of PayPal Buttons and PayPal Checkout into your site"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/README.md:6-7`

> "Expected a promise for a string order id to be passed to createOrder"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/buttons/component.jsx:150-169`

> "Do not pass both createOrder and createBillingAgreement"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/buttons/component.jsx:193-205`

> "eligibleFunding = eligibleFunding.slice(0, 2)"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/funding/funding.js:38-50`

> "Pass bfcache events via post-robot"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/CHANGELOG.md:1-3`

> "flows: [BUTTON_FLOW.PURCHASE, BUTTON_FLOW.VAULT_WITHOUT_PURCHASE]"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/funding/venmo/config.jsx:27`

> "export const SavedPaymentMethods"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/interface/saved-payment-methods.js:9-11`

> "upgrade prettier to v3"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/files/CHANGELOG.md:1-3`

> `"node": "^22"`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/files/package.json:43-46`

> `"@krakenjs/zoid": "^10.6.0"`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/files/package.json:113-126`

> "Feature/austria geo expansion paylater button"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/CHANGELOG.md:1-3`

> `["DE", "AT"].includes(paylater?.products?.paylater?.variant)`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/src/funding/paylater/config.jsx:32-36`

> `paylater?.products?.paylater?.variant === "AT"`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/src/ui/buttons/styles/styleUtils.js:228-236`

> `font-family: PayPalOpen-Regular`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/src/ui/buttons/styles/page.js:5-8`

> "Fix duplicate PayPal screen reader announcement"
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/CHANGELOG.md:1-3`

> `// avoid title colliding when no fundingSource is set`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/src/zoid/buttons/component.jsx:233-237`

> `` `${FUNDING_BRAND_LABEL.PAYPAL} Payment Buttons` ``
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/src/zoid/buttons/component.jsx:234-243`

> `role: "presentation"`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/src/zoid/buttons/component.jsx:239-245`

> `Revert "Fix duplicate PayPal screen reader announcement  (#2655)"`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/files/CHANGELOG.md:1-3`

> `` title: `${FUNDING_BRAND_LABEL.PAYPAL}${fundingSource}` ``
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/files/src/zoid/buttons/component.jsx:233-243`

> `chore(release): 5.0.429`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/files/CHANGELOG.md:1-3`

> `"version": "5.0.430"`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/files/package.json:1-4`

> `"sha":"1e6da3424d7bb5654bf4a2479702b521dc69aa01"`
>
> `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.430/2026-09-01/manifest.json`

> `chore(release): 5.0.430`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/files/CHANGELOG.md:1-3`

> `"version": "5.0.431"`
>
> `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/files/package.json:1-4`

> `"sha":"9bb1162373b4dd96d5a3196dbfab41990f606bb7"`
>
> `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.431/2026-09-01/manifest.json`

## Repository responsibility and architecture

The README identifies this repository as the implementation of PayPal Buttons and PayPal Checkout, powered by Zoid. The v4 runtime defines separate `paypal-buttons` and `paypal-checkout` components. Buttons collect merchant callbacks and funding configuration; Checkout manages the buyer-facing PayPal window.

Checkout prefers a pop-up when the browser supports one and falls back to an iframe. The public interface always exports `Buttons`, but it exposes the lower-level `Checkout`, `PopupOpenError`, and `allowIframe` members only when executing on a PayPal domain.

## Merchant callback contract

The decorated `createOrder` callback receives an `actions.order.create()` helper and must resolve to a nonempty string order ID. The component rejects a missing or non-string result before checkout continues.

`createOrder` and `createBillingAgreement` are mutually exclusive. The billing-agreement path also requires the SDK to be loaded with `vault=true`. These are historical client-runtime guards; merchants still need matching server-side order or billing-agreement handling.

The v4 source contains a USD 0.01 fallback order when no merchant callback is supplied. That fallback is implementation behavior, not a production integration recommendation. Merchant integrations should create and validate their own order on the server.

For approval handling, the historical default captures automatically only when the intent is `CAPTURE` and `commit` is true. Other flows require the merchant's `onApprove` implementation.

## Funding eligibility and presentation

Funding sources pass through several gates before rendering:

1. The server-provided funding record must exist, be eligible, and not set `branded` to false.
2. The source must support the selected button layout and detected platform.
3. A remembered-only source must appear in the buyer's remembered funding list.
4. Eligible sources are ordered by the repository's funding priority.

Horizontal layouts retain at most two eligible funding sources. The historical priority starts with PayPal, Venmo, and Credit, followed by local methods and cards. Most alternative payment methods are constrained to vertical layouts and cannot be the primary button.

## Historical Venmo behavior

In `4.1.47`, the Venmo funding configuration:

- supports only the mobile platform;
- uses the shared PayPal Checkout URL;
- supports blue and silver button colors; and
- sets `allowPrimary: false`, making Venmo a secondary funding choice.

This is a version-qualified implementation fact. It must not be used to deny current desktop Venmo QR support, which was added in later product/runtime generations.

## Version 5 accumulated architecture

The `5.0.425` source retains the public `Buttons` interface and adds distinct interfaces for Marks, Card Fields, Payment Fields, Hosted Buttons, Wallet, and Saved Payment Methods. Lower-level Checkout, Venmo, QR Code, and other Zoid components remain protected exports in the button interface. This demonstrates a broader runtime architecture than v4, but each integration still depends on the matching JS SDK loader and product eligibility.

The v5 Venmo funding configuration allows purchase and vault-without-purchase flows. Vault-without-purchase is gated by the `venmoVaultWithoutPurchase` experiment, and shipping callbacks are rejected when the display-only state is vaultable because native app-switch and QR flows do not support that combination. Mobile Venmo requires both native and popup capabilities; the accumulated changelog records later desktop handling and QR component work that superseded v4's mobile-only presentation.

The separate Venmo Zoid component accepts order creation or vault setup-token creation and distinguishes desktop-web from mobile-web channels. The Saved Payment Methods component carries order callbacks, app-switch preferences, shipping callbacks, funding eligibility, customer identity, and style validation. These are implementation contracts, not proof that a merchant account is enabled for every flow.

The exact `5.0.425` release entry is narrowly about forwarding bfcache events through post-robot. The major-version comparison is used as a full historical baseline because the change from `4.1.47` to `5.0.425` spans the accumulated v5 component system.

## Version 5.0.426 maintenance boundary

The `5.0.426` changelog records a Prettier 3 upgrade. The package moves its declared development engines from Node `^18` and npm `8` to Node `^22` and npm `10`; the retained `.nvmrc` pins `22.22.3`, and the repository's version-check script rejects a runtime that does not satisfy that pin. Prettier moves from `^2.5.1` to `^3.9.6`, with `prettier-plugin-sh` moving from `^0.10.0` to `^0.19.0`.

The runtime dependency on `@krakenjs/zoid` moves from `^10.5.3` to `^10.6.0`. The package comparison reports no public API export change, and the broad source diff is dominated by formatting plus removal of legacy repository tooling and Flow declaration files. Treat the Node/npm declarations as contributor and build-environment compatibility evidence, not as a browser requirement imposed on merchants integrating the hosted JavaScript SDK.

## Version 5.0.427 Austria Pay Later presentation

For an eligible Pay Later product whose backend-provided variant is `AT`, the browser runtime now uses the same German-language `Später Bezahlen` label as the existing `DE` branch. Both responsive-style paths also classify `AT` as a label that needs the smaller sizing treatment, covering normal responsive buttons and the disable-max-height path.

The release also replaces the `PayPal Plain` CSS family with `PayPalOpen-Regular` in the rebranded button label, powered-by treatment, page root, PayPal app-switch overlay, and 3DS overlay. This is a presentation change rather than a public JavaScript API change. The package pins `@percy/playwright` from `^1.0.4` to `1.1.1`, which affects visual-test tooling only.

The added generic Pay Later demo selects buyer country and currency, loads the local SDK, checks Pay Later eligibility, and renders country-specific buttons. It is development evidence for the new `AT` branch; it does not make buyer-country override, funding eligibility, or an Austrian offer merchant-configurable in production.

## Version 5.0.428 screen-reader title fix

The Buttons Zoid iframe keeps a funding-qualified title such as `PayPal-paypal` when `fundingSource` is present. When no funding source is set, `5.0.428` replaces the prior plain `PayPal` title with `PayPal Payment Buttons`. The inline comment says this avoids a title collision, and the changelog identifies the user-facing result as fixing a duplicate PayPal screen-reader announcement.

The iframe's `role="presentation"` remains unchanged. No public API export or dependency range changes are reported, so this is an internal accessibility and presentation fix rather than a merchant integration migration.

## Version 5.0.429 accessibility fix revert

The next release reverts the `5.0.428` title branch in full. `5.0.429` again builds an optional `-<fundingSource>` suffix and assigns `PayPal${fundingSource}` as the iframe title, which means a no-funding-source Buttons iframe returns to plain `PayPal`. The `role="presentation"` attribute remains.

The changelog names the reverted duplicate-announcement fix but gives no reason for the rollback and no replacement mitigation. Therefore, `5.0.428` is a short-lived accessibility behavior, not a safe description of `5.0.429`; affected assistive-technology conditions and the reason for reverting remain unknown.

## Version 5.0.430 release-only boundary

The retained comparison contains only `CHANGELOG.md`, `package.json`, and generated `dist` bundles. The package version advances to `5.0.430`, while the changelog entry is only `chore(release): 5.0.429`. No retained authored source file changed, and no public API export or dependency range change is reported, so `5.0.430` carries forward the `5.0.429` iframe-title behavior without establishing a new merchant or runtime capability.

## Version 5.0.431 release-only boundary

The `5.0.430` to `5.0.431` comparison again contains only `CHANGELOG.md`, `package.json`, and generated `dist` bundles. The changelog records `chore(release): 5.0.430`; no retained authored source file changed, and no public API export or dependency range change is reported. Consequently, `5.0.431` still carries the `5.0.429` iframe-title revert and establishes no new merchant or runtime capability.

## Version 5.0.432 iframe accessibility label

Released September 1, 2026; collected and delta-ingested September 20. The only changed authored implementation adds `"aria-label": "Payment Button"` to the Buttons Zoid iframe attributes:

```js
title: `${FUNDING_BRAND_LABEL.PAYPAL}${fundingSource}`,
"aria-label": "Payment Button",
role: "presentation",
```

The existing optional `-<fundingSource>` suffix remains. Unlike `5.0.428`, this does not change the generic title to `PayPal Payment Buttons`; it supplies a separate, unconditional accessible-label attribute. The changelog describes a fix for duplicate PayPal screen-reader announcements. No browser/screen-reader validation was run, so that outcome is upstream intent rather than independently reproduced proof.

Package JSON changes only its version. There are no detected dependency, public-export, merchant-callback or payment-flow changes. No merchant API migration is documented; this release does not establish additional payment-method availability.

The comparison contains four retained changes: changelog, package manifest, authored component and generated `dist/button.js`; the generated test bundle is policy-excluded. All 210 unchanged retained files were verified byte-equal. The generated bundle changes but contains neither `Payment Button` nor `allowpaymentrequest` in either snapshot; it does not independently substantiate this source-level iframe change. No bundle semantic-equivalence or hosted deployment claim is made.

User-approved focused-reading exception: complete authored component and package reads, new changelog entry review, unchanged-history and bundle mechanical checks. The full upstream changelog, generated bundle and large diff were not all semantically reread. Raw evidence and the 13-path packet remain immutable. Review record: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-ac14a515.md`.

Grounding under `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/files/`: `CHANGELOG.md:3` says "Fix duplicate PayPal announcement for screen readers via distinct iframe aria-label"; `src/zoid/buttons/component.jsx:244` adds `"aria-label": "Payment Button"`; line 245 retains `role: "presentation"`; `package.json:3` declares `"version": "5.0.432"`. Upstream release notes are unavailable; the retained changelog supplies release intent.

## Version 5.0.433 iframe label revert

Released September 4, 2026; delta-ingested September 20. The only authored implementation change removes `"aria-label": "Payment Button"` from the Buttons iframe. The complete component is byte-identical to `5.0.431`, including the existing funding-qualified title and `role="presentation"`. This is the reversal of the second accessibility attempt, not the older `5.0.428` title fix (already reverted in `5.0.429`).

```diff
 title: `${FUNDING_BRAND_LABEL.PAYPAL}${fundingSource}`,
-"aria-label": "Payment Button",
 role: "presentation",
```

The changelog explicitly records the revert but does not explain the reason or provide a replacement mitigation. Keep `5.0.432` as version-specific history; do not promise its label in `5.0.433`. No merchant API migration, dependency-range change or payment-flow change is established. No browser or screen-reader behavior was independently tested.

Four retained files change: component, package version, new changelog prefix and generated bundle; 210 other retained files are byte-equal. The generated bundle differs but contains no `Payment Button` literal in either version, so the authored component is the authority for this change. The approved item-specific focused-reading exception covered full authored component/package reads and mechanical bundle/history checks; it did not authorize semantic claims about unread generated code. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-645ba7c9.md`.

Grounding under `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/files/`: `CHANGELOG.md:3` names the revert; `src/zoid/buttons/component.jsx:243-244` retains the title immediately followed by `role: "presentation"`; `package.json:3` declares `5.0.433`. Separate release notes remain unavailable.

## Version 5.0.434 checkout window-name monitoring

Released September 9, 2026; collected and delta-ingested September 20. The checkout component calls `spyOnWindowNameAssignment()` only when `component.isChild()`. The helper captures the existing name and installs a configurable getter/setter on that child window's `name` property. It does not install this hook on arbitrary merchant parent windows or the Buttons iframe.

Names matching `/^__zoid__.+__$/` update the stored value silently. Other assignments log `checkout_window_name_overwritten`, then update the stored value on the normal logging path. Matching the name shape is not authentication of the writer or origin. This helper observes assignments; it does not reject, restore or sanitize unexpected names.

Both the new value embedded in the error message and the original value are truncated to 50 characters. Truncation is not redaction. Installation failures log `checkout_window_name_spy_error`. The surrounding try/catch executes during installation, not future setter invocations: if logging throws inside a later setter call, the following value update may not execute. No cleanup/restoration is implemented in this helper, and no browser/navigation lifecycle testing was performed here.

The package differs only in version; no dependency-range, public export or merchant-callback change is established. The Buttons component is unchanged, retaining the `5.0.433` aria-label revert. No merchant API migration is documented, and source evidence does not prove hosted SDK deployment.

The upstream comparison changes only `CHANGELOG.md`, `package.json` and `src/zoid/checkout/component.jsx`. The packet also reports `dist/button.js` removed from retained evidence; that capsule difference is not an upstream file deletion. All 210 common unchanged retained files are byte-equal. The approved focused-reading exception covered complete authored component/package reads, new changelog entry and mechanical history/generated-evidence verification; no semantic full-read claim for the prior generated bundle. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-c58f0a0c.md`.

Grounding under `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/files/`: `CHANGELOG.md` records "observe window name"; the checkout component defines `WINDOW_NAME_LOG_TRUNCATION_LENGTH = 50`, the Zoid-name regex, `Object.defineProperty(window, "name", ...)`, and both named log events. Separate upstream release notes are unavailable; motivation beyond the named observation change is undocumented.

## Version 5.0.435 iframe-title regression coverage

Released September 21, 2026; collected and delta-ingested September 27 as `github-b87716491900a0da3802`. The upstream change adds two tests of the existing Buttons iframe attributes: no funding source yields `FUNDING_BRAND_LABEL.PAYPAL`, while `fundingSource: "venmo"` yields that label plus `-venmo`. The test mocks Zoid's `create()` to capture the real component configuration. It checks configuration output, not rendered browser or screen-reader behavior, and was not executed here.

No authored runtime implementation changes. Package JSON changes only the version; dependency ranges and public exports are unchanged. The prior changelog is an identical suffix below the new entry. Both generated bundle diffs become byte-identical after consistent normalization of seven `data-v-xxxxxxxx` scoped-style identifiers. This narrow mechanical result is not a runtime, visual, or hosted-deployment test.

The existing `5.0.433` aria-label revert and `5.0.434` window-name monitoring therefore remain the relevant authored-source history. This release does not restore `PayPal Payment Buttons` or add a new accessibility fix. No merchant API migration is documented.

**Evidence scope:** user-approved focused reading of the package, new changelog entry, authored test diff, comparison and complete cumulative wiki history; snapshot hashes, unchanged files, old changelog history and generated bundles checked mechanically. All 213 prior and 214 current retained file hashes passed; 211 files are unchanged. The packet calls `dist/button.js` added because it was absent from the prior capsule, but the upstream comparison records it as modified, not newly introduced. Tests remain excluded from raw capsules; their exact added text is preserved in the comparison patch. Separate upstream release notes are unavailable. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-b8771649.md`.

**Grounding:** current raw `files/CHANGELOG.md:3` says "chore: add test for button iframe title"; `files/package.json:3` declares `"version": "5.0.435"`; the comparison's added `src/zoid/buttons/component.test.js` says "uses the plain PayPal label when no funding source is set" and "appends the funding source to the label when one is set".

## Version 5.0.436 Canadian French Pay Later label

Released September 29, 2026; collected and delta-ingested October 4 as `github-05de85883ddb6e597928`. The only authored implementation edit in the [complete Pay Later configuration](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/files/src/funding/paylater/config.jsx) changes the label when `fundingEligibility.paylater.products.paylater` is eligible, its variant is `CA`, and `locale.lang` is `fr`:

```diff
 if (
   paylater?.products?.paylater?.eligible &&
   paylater?.products?.paylater?.variant === "CA" &&
   lang === "fr"
 ) {
-  labelText = "Payer en 4";
+  labelText = "Payer plus tard";
 }
```

These are independent `if` statements, not mutually exclusive branches. A later eligible `payIn4` product overwrites the label with `Pay in 4`; the France-specific condition can then overwrite it with `Payer en plusieurs fois`. The Canadian French result therefore applies only when a later branch does not replace it. This preserves the helper's existing precedence rather than introducing a new priority rule.

Both legacy and rebranded `Logo` branches use `getLabelText(fundingEligibility, locale)` with a `Pay Later` fallback. The configuration's `labelText` property also calls the helper, retaining its existing funding-enum fallback expression. The edit is conditional button presentation, not new Canadian eligibility, installment terms, merchant enablement, or a payment-session feature. Package JSON changes only version; no dependency-range, public-export or merchant API migration is detected. Earlier version knowledge remains intact.

**Evidence boundary:** user-approved, item-specific focused reading of the complete changed/prior authored configuration and package, new raw changelog entry, authored patch sections and complete cumulative wiki history. Both 214-file snapshots were verified by size, SHA-256 and Git blob ID; 210 retained paths are unchanged. The prior raw changelog is an identical suffix. The generated bundle contains the new literal with the CA/fr condition and later override, but its changes are not reducible to the label substitution plus scoped-style identifiers; no full generated-code semantic-equivalence or hosted-deployment claim is made. The excluded generated test bundle remains in the comparison patch, not the raw capsule. Separate upstream notes are unavailable. No build, browser/visual, screen-reader or payment test was performed. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-05de8588.md`.

**Grounding:** current raw `src/funding/paylater/config.jsx:59` reads `paylater?.products?.paylater?.variant === "CA" &&`; line 60 reads `lang === "fr"`; line 62 reads `labelText = "Payer plus tard";`; lines 65-66 read `if (paylater?.products?.payIn4?.eligible) {` followed by `labelText = "Pay in 4";`. `CHANGELOG.md:3` records "feat: update ca button label text".

## Version 5.0.437 origin-qualified iframe payment permission

The two complete authored runtime files add the same iframe attribute:

```js
allow: `payment ${getPayPalDomain()}`,
```

The Buttons iframe retains `allowpaymentrequest: "allowpaymentrequest"`, its funding-qualified title, `scrolling: "no"`, and `role: "presentation"`. The Checkout iframe retains `scrolling: "yes"`; its existing `defaultContext` still chooses a popup when `supportsPopups()` is true and otherwise `CONTEXT.IFRAME`. This change does not force checkout into an iframe or expose a new merchant callback or prop. Remaining hunks in these two runtime files are trailing-comma/indentation changes, including the existing window-name logger, not a new monitoring behavior. Test changes remain outside the retained capsule.

**Upstream rationale:** both comments explain that Zoid navigates the frames via `window.location` or form POST rather than setting `src`, and that bare `allow="payment"` would not match the eventual checkout origin. The new attribute explicitly uses the same `getPayPalDomain()` helper used to construct each component URL. The Checkout comment identifies PaymentRequest in iframe fallback as the intended use. The helper comes from external `@paypal/sdk-client`, and navigation comes from external Zoid; this capsule does not independently establish their entire implementation, resolved dependency versions or browser-policy enforcement.

This is version-qualified internal permission delegation, not a new payment method, merchant enablement, Apple Pay compatibility guarantee, v6 saved-payment integration, or a React wrapper API. It does not prove that ancestor/browser restrictions can be overridden. Existing lower-level Checkout export restrictions, funding eligibility, accessibility-revert history and payment finalization responsibilities remain. No merchant API migration is documented, and the package manifest changes only `version`; all dependency ranges and other fields are identical to `5.0.436`. Separately collected `paypal-js` and SDK assembly histories are not automatically upgraded by this repository release.

**Grounding excerpts** under `raw/github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/files/`:

- `CHANGELOG.md:3`: "Delegate payment Permissions Policy to buttons and checkout iframes".
- `src/zoid/buttons/component.jsx:242`: "Named origin, not bare" (the comment explains the explicit-domain choice).
- `src/zoid/checkout/component.jsx:100`: "Delegates the Permissions Policy 'payment' feature so PaymentRequest".
- `src/zoid/checkout/component.jsx:112`: `defaultContext: supportsPopups() ? CONTEXT.POPUP : CONTEXT.IFRAME,`.

**Evidence and reading boundary:** approved delta with an item-specific focused-reading exception. Fully read both changed authored components (1,920 lines total), the current package, new upstream changelog entry, authored comparison sections, affected prior attributes/context and complete cumulative wiki source/changelog. Verified all 428 prior/current file sizes and SHA-256 values; five retained files changed, 209 unchanged, no retained additions/removals. All eight upstream paths have dispositions: five retained and three test exclusions. The old raw changelog is an identical suffix. Manifest/comparison inventories, unchanged history and generated code were checked mechanically, not claimed as full semantic reads. Separate release notes are unavailable; the empty notes file and manifest explicitly record that absence.

The retained `dist/button.js` is 408,914 bytes in both snapshots but differs beyond scoped-style identifier normalization. Neither contains the literal `allowpaymentrequest`. This mechanical check does not independently substantiate the new frame configuration or establish full generated-code semantic equivalence. Claims above rest on authored implementation, not a hosted CDN build, SDK assembly rollout, browser, accessibility or payment test. No upstream code/tests were executed. Review receipt: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-54919ba6.md`.

## Version 5.0.438 experiment-gated tools permission

Released October 19, 2026 at `294b50a11d61ccb458877776e5ba8d481781014b`, compared with `5.0.437` at `7e1f97d5f50f6cc81a86932fa00c9258f8f7e3f9`. Approved serial delta `github-11e76802c5be6fb12f4d`, collected/ingested October 24.

The [internal experiment type](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/files/src/types.js) adds optional `isWebMCPEnabled`. The complete [Buttons component](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/files/src/zoid/buttons/component.jsx) extracts its existing iframe attributes into `baseIframeAttributes`, preserving `allowpaymentrequest`, origin-qualified payment permission, scrolling, funding-qualified title and presentation role. Only a truthy flag adds the tools directive:

```js
iframe: props.experiment?.isWebMCPEnabled
  ? {
      ...baseIframeAttributes,
      allow: `${baseIframeAttributes.allow}; tools *`,
    }
  : baseIframeAttributes,
```

For the production domain used by the upstream configuration tests, absent/false yields `payment https://www.paypal.com`; enabled yields `payment https://www.paypal.com; tools *`. The origin still comes from `getPayPalDomain()`, not a hard-coded production URL. Those added tests mock Zoid to inspect configuration output and are not browser/permission-enforcement tests; they were not executed here.

The existing `experiment` prop has `value: getButtonExperiments`. The retained [utility](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/files/src/zoid/buttons/util.js) merges `getVenmoEligibility()` and `getFirstRenderExperiments()`, the latter imported from external SDK-client code. This capsule does not establish experiment assignment, rollout or a supported merchant-side method of forcing it. The authored delta adds permission configuration, not a WebMCP tool registration/implementation, agent checkout API, new funding method, saved-payment feature or React wrapper. Do not infer that ancestor restrictions can be overridden or that browsers honor the directive. Checkout's separate component is byte-identical to `5.0.437`.

**Build dependency:** [package metadata](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/files/package.json) adds `devDependencies.webpack: ^4.47.0`. Runtime dependency ranges, engines and public export declarations remain unchanged. The automated dependency scan reports no changes, but this direct development dependency is demonstrably added; do not treat the scan as exhaustive. No merchant API migration is documented.

> [!warning] Changelog wording and evidence gap
> The new raw changelog entry says only "fix: pin webpack version", omitting the experiment-gated permission change. Its caret range is not an exact pin. Both old and new retained `dist/button.js` files are 408,914 bytes and contain neither `isWebMCPEnabled` nor literal `tools *`. They remain different after normalizing seven scoped-style identifiers, so there is no full generated-code equivalence result and no independent bundle confirmation of this branch. Literal absence alone does not prove that a production feature is absent: hosted builds, browser support and experiment rollout were not verified. The same limits are recorded in [[paypal-checkout]] and [[changelog-github-paypal-checkout-components]].

**Reading boundary:** approved item-specific focused reading: complete authored Buttons component (1,477 lines), complete changed types/package, new changelog entry, authored comparison/test sections, affected prior attributes and complete cumulative wiki source/changelog. Generated bundle/diff, manifests, inventories and unchanged changelog history checked mechanically. Both 214-file snapshots pass all 428 file size/SHA-256/Git blob-ID checks; five retained changes, 209 unchanged, no retained additions/removals. All seven upstream paths have dispositions (five retained, two test exclusions); old raw changelog is an identical suffix. Release/packet/comparison hashes pass; separate upstream release notes remain unavailable. No build, upstream test suite, browser, accessibility, payment or hosted-deployment test was run.

## Unreleased ref `default-branch@dcd6abf`: interaction-state logging

**Exact boundary:** released `5.0.438` SHA `294b50a11d61ccb458877776e5ba8d481781014b` to main SHA `dcd6abfc340371666a0428d7292a2cab32c2bbca`; approved full additive ingest `github-7eb03c30a9c79e1870cd`, completed November 3, 2026. The package manifest is byte-identical and still declares `5.0.438`. This is an unreleased SHA-qualified checkpoint, not a new package release or a revision of the published release's behavior.

### Masking metadata and flush ordering

The complete [new helper](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/files/src/lib/fpti-ip-masking.js) registers a logger metadata builder at module evaluation. Initially `hasInteracted` and `isFlushing` are false; the builder returns `{ maskIP: true }`. After the interaction state becomes true, this builder returns `{}` rather than an explicit `maskIP: false`:

```js
getLogger().addMetaBuilder(() => (hasInteracted ? {} : { maskIP: true }));
```

The first notification sets `isFlushing = true`, calls `getLogger().immediateFlush()`, and changes `hasInteracted` only inside its fulfillment handler. It then walks each registered factory's live `.instances` and calls `updateProps({ hasInteracted: true })`. Calls while flushing or after interaction return immediately. There is no per-order/session reset in this helper; these are module-local flags, not newly stored consent or payment state. The flush-before-transition ordering is implementation evidence, not independent verification of the external logger's transport or metadata timing.

### Component propagation

Thirteen factories register: Buttons, Card Fields, Card Form, Checkout, Installments, Menu, Modal, Payment Fields, Pixel, QR Code, Saved Payment Methods, Venmo and Wallet. Each gains optional Boolean `hasInteracted` with `queryParam: true`; Card Fields also passes the parent value into its child fields. Buttons, Card Fields and Saved Payment Methods supply an optional `onUserInteraction` function whose configured value is `notifyUserInteraction`. The retained changes supply the callback, not the child-side DOM event emitters or a supported merchant API for manually signaling consent.

Relay errors are isolated: a rejected per-instance `updateProps()` is caught without retry, and an exception constructing/walking one factory is caught so others can proceed. The flush itself has no local rejection catch or guard reset. If that external promise rejects, this helper's fulfillment handler would not run and `isFlushing` would remain true; whether the external SDK-client logger actually rejects, recovers or guarantees delivery is outside this evidence. Do not present this conditional limitation as a reproduced production failure.

> [!warning] Evidence boundary - metadata is not masking proof
> `{ maskIP: true }` requests behavior through logging metadata; this repository does not establish actual IP anonymization, server enforcement, regulatory compliance, complete interaction detection or hosted rollout. External `@paypal/sdk-client`, Zoid instance behavior and hosted child implementations are not included as independent implementation evidence. No browser, privacy/network, payment or upstream runtime tests were run. These limits are also recorded in [[paypal-checkout]] and [[changelog-github-paypal-checkout-components]].

### Tooling, scope and preserved history

The complete retained [Vitest configuration](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/files/vite.config.js) changes the test pool to `forks`, with `minForks: 1` and `maxForks: 4`. Its comment describes CI memory pressure as the motivation; no benchmark or upstream test run independently verifies that outcome. The exact comparison has no net fallback-transport addition. Package version, dependency ranges and retained public interface files are unchanged. Internal helper exports and component props change, but no new merchant payment method, React wrapper, v6 returning-buyer editing integration or merchant API migration is established. Independent `paypal-js` and SDK assembly histories are not promoted by this ref ingest.

**Reading and integrity:** all 16 changed retained files (5,914 lines) read fully, with affected prior code, complete cumulative source/changelog and comparison; unchanged evidence, generated manifests/inventories and historical generated/changelog content checked mechanically under the explicit focused-reading approval. All 428 prior/current files pass size, SHA-256 and Git blob-ID checks; 198 common paths are byte-equal. Current snapshot: 214 files / 665,938 bytes; 14 modified and two newly retained paths (the helper and Vitest configuration). Prior `CHANGELOG.md` and `dist/button.js` are no longer selected, not upstream deletions; their immutable prior evidence and all historical wiki knowledge remain. All 26 upstream file changes have dispositions: 16 retained and 10 excluded tests. Packet rebuild and comparison hashes pass, with no evidence gaps/unclassified changes. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-7eb03c30-2026-11-03.md`.

## Unreleased ref `default-branch@f2c422a`: Hosted Buttons iframe helper export

**Exact boundary:** main SHA `dcd6abfc340371666a0428d7292a2cab32c2bbca` to `f2c422afd638eb3f7e4c8a46b3a998ddbad0fc75`; approved delta `github-9a387d85474ea0fe16cd`, ingested November 9, 2026. This is one unreleased commit, not a new semantic release. Package metadata is unchanged, and the latest accepted package release remains `@paypal/checkout-components@5.0.438`.

The complete [Hosted Buttons interface](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/files/src/interface/hosted-buttons.js) now imports the existing helper and adds the same lazy protected export already used by the Buttons interface:

```js
export const allowIframe: LazyProtectedExport<typeof _allowIframe> = {
  __get__: () => protectedExport(_allowIframe),
};
```

Its comment identifies the failure case: checkout calls `paypal.allowIframe()` before iframe rendering, but the member was undefined when only `components=hosted-buttons` was loaded. This fixes interface availability inside the supported PayPal context; it does not add a new iframe-selection algorithm.

The complete [security helper](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/files/src/lib/security.js) is byte-identical to the prior snapshot. `protectedExport` returns the helper only on a PayPal domain, otherwise `undefined`; the helper itself also throws outside that domain. In its supported context it returns true when popups are unsupported, or when a parent component window exists and is same-domain; otherwise false. External domain/popup/cross-domain utilities and hosted browser behavior were not independently tested. This is not a merchant recipe for calling `paypal.allowIframe()`, bypassing origin restrictions or forcing arbitrary iframe checkout. No new React API, v6 saved-payment flow, payment method or merchant migration is established.

**Selection and historical evidence:** the packet's `vite.config.js` removal is only a retained-capsule omission. Exact ending-tree metadata has the same blob ID `da7523b49c4835c2b3f79933a7e22ae6e05317f3` and 2,118-byte size as the prior manifest. It was not deleted upstream; preserve the prior fork-pool configuration and its evidence. Two added test paths are recorded as policy-excluded, not runtime proof. No build, upstream test, browser or payment execution was performed, and source evidence does not establish hosted deployment or inclusion in an SDK assembly.

**Reading and integrity:** approved focused reading covered complete current/prior affected source, helper/context, assigned prior Vite configuration, both packet files, comparison/patch and cumulative repository source/changelog. Manifests and relevant shared-page sections were reviewed under the explicit exception. All 427 prior/current file sizes, SHA-256 and Git blob IDs passed; 212 common files are unchanged, one common implementation file is modified and one prior-only Vite file is not selected. Packet/snapshot/comparison hashes passed. All three upstream paths have dispositions: one implementation change and two excluded test additions. Review: `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-9a387d85-2026-11-09.md`. All earlier release/ref sections, warnings and raw references remain.

## Public and security boundary

The browser-facing `Buttons` component is public on merchant pages. Lower-level checkout controls remain PayPal-domain-only. The iframe helper is therefore not a merchant escape hatch for forcing an unsupported presentation mode.

The exact snapshot also shows that layout, platform, remembered funding, and server eligibility jointly determine button visibility. A configured funding source is not proof that its button will render for a particular buyer.

## Related

- [[changelog-github-paypal-checkout-components]] — package-qualified release ledger
- [[source-github-paypal-js]] — independent loader, wrapper, and TypeScript package history
- [[paypal-checkout]] — cumulative PayPal Checkout concept
- [[paypal-vault]] — setup-token and stored-payment-method concepts
- [[paypal-expanded-checkout]] — Card Fields and 3DS concepts
- [[paypal-pay-later]] — version-qualified Pay Later button presentation and product-documentation boundaries
- [[source-paypal-pay-with-venmo]] — current product documentation for mobile app switch and desktop QR

## Raw sources

- [Unreleased f2c422a snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/manifest.json), complete [Hosted Buttons interface](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/files/src/interface/hosted-buttons.js) and unchanged [security helper](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/files/src/lib/security.js)
- [Exact dcd6abf to f2c422a comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/dcd6abf--f2c422a/comparison.json), [authored patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/dcd6abf--f2c422a/diff.patch) and [delta packet](../../../../tracking/github/repos/paypal/paypal-checkout-components/ingest-packets/github-9a387d85474ea0fe16cd/packet.md); inventories verified mechanically under the approved exception

- [Unreleased dcd6abf snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/manifest.json), complete [masking helper](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/files/src/lib/fpti-ip-masking.js), [Card Fields propagation](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/files/src/zoid/card-fields/component.jsx) and [Vitest configuration](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/files/vite.config.js)
- [Exact released-SHA to main comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/294b50a--dcd6abf/comparison.json), [authored patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/294b50a--dcd6abf/diff.patch) and [full-mode review packet](../../../../tracking/github/repos/paypal/paypal-checkout-components/ingest-packets/github-7eb03c30a9c79e1870cd/packet.md); manifest inventories mechanically verified under focused-reading approval

- [Snapshot 5.0.438](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/manifest.json), [release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.438/2026-10-24/manifest.json) and [empty separate-notes record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.438/2026-10-24/release-notes.md)
- [Comparison 5.0.437 to 5.0.438](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.437--5.0.438/comparison.json) and [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.437--5.0.438/diff.patch); generated sections verified mechanically

- [Snapshot 5.0.437](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/manifest.json) and [release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.437/2026-10-15/manifest.json)
- Complete authored [Buttons](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/files/src/zoid/buttons/component.jsx) and [Checkout](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/files/src/zoid/checkout/component.jsx) components; [package](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/files/package.json)
- [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.436--5.0.437/comparison.json) and [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.436--5.0.437/diff.patch); generated sections checked mechanically

- [Snapshot 5.0.436](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/manifest.json) and [release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.436/2026-10-04/manifest.json)
- [Pay Later configuration](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/files/src/funding/paylater/config.jsx), [package](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/files/package.json), and [changelog](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/files/CHANGELOG.md) (new entry read; prior raw history checked mechanically)
- [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.435--5.0.436/comparison.json) and [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.435--5.0.436/diff.patch) (authored sections read; generated sections checked mechanically)

- [Snapshot 5.0.435](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-09-27-1f668d5/manifest.json)
- [Release 5.0.435](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.435/2026-09-27/manifest.json)
- [Package](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-09-27-1f668d5/files/package.json) and [changelog](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-09-27-1f668d5/files/CHANGELOG.md) (new entry read; history checked mechanically)
- [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.434--5.0.435/comparison.json) and [patch containing the added test](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.434--5.0.435/diff.patch)

- Snapshot (`5.0.434`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/manifest.json`
- Release (`5.0.434`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.434/2026-09-20/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.433--5.0.434/comparison.json`
- Checkout component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/files/src/zoid/checkout/component.jsx`
- Package: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/files/package.json`
- Changelog (new entry reviewed; prior history verified unchanged): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/files/CHANGELOG.md`

- Snapshot (`5.0.433`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/manifest.json`
- Release (`5.0.433`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.433/2026-09-20/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.432--5.0.433/comparison.json`
- Authored component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/files/src/zoid/buttons/component.jsx`
- Package: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/files/package.json`
- Changelog (new entry reviewed; prior history verified unchanged): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/files/CHANGELOG.md`

- Snapshot (`5.0.432`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/manifest.json`
- Release (`5.0.432`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.432/2026-09-20/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.431--5.0.432/comparison.json`
- Authored iframe attributes: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/files/src/zoid/buttons/component.jsx`
- Package: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/files/package.json`
- Changelog (new release entry reviewed; prior body verified unchanged): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/files/CHANGELOG.md`

- Snapshot manifest (`5.0.431`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/manifest.json`
- Release manifest (`5.0.431`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.431/2026-09-01/manifest.json`
- Patch comparison (`5.0.430` to `5.0.431`): `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.430--5.0.431/comparison.json`
- `5.0.431` package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/files/package.json`
- `5.0.431` changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/files/CHANGELOG.md`
- Snapshot manifest (`5.0.430`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/manifest.json`
- Release manifest (`5.0.430`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.430/2026-09-01/manifest.json`
- Patch comparison (`5.0.429` to `5.0.430`): `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.429--5.0.430/comparison.json`
- `5.0.430` package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/files/package.json`
- `5.0.430` changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/files/CHANGELOG.md`
- Snapshot manifest (`5.0.429`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/manifest.json`
- Release manifest (`5.0.429`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.429/2026-09-01/manifest.json`
- Patch comparison (`5.0.428` to `5.0.429`): `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.428--5.0.429/comparison.json`
- `5.0.429` Buttons component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/files/src/zoid/buttons/component.jsx`
- `5.0.429` package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/files/package.json`
- `5.0.429` changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/files/CHANGELOG.md`
- Snapshot manifest (`5.0.428`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/manifest.json`
- Release manifest (`5.0.428`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.428/2026-09-01/manifest.json`
- Patch comparison (`5.0.427` to `5.0.428`): `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.427--5.0.428/comparison.json`
- `5.0.428` Buttons component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/src/zoid/buttons/component.jsx`
- `5.0.428` package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/package.json`
- `5.0.428` changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/CHANGELOG.md`
- Snapshot manifest (`5.0.427`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/manifest.json`
- Release manifest (`5.0.427`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.427/2026-09-01/manifest.json`
- Patch comparison (`5.0.426` to `5.0.427`): `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.426--5.0.427/comparison.json`
- `5.0.427` Pay Later label logic: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/src/funding/paylater/config.jsx`
- `5.0.427` responsive label sizing: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/src/ui/buttons/styles/styleUtils.js`
- `5.0.427` generic Pay Later demo: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/demo/dev/button-paylater-generic.htm`
- `5.0.427` package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/package.json`
- `5.0.427` changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/CHANGELOG.md`
- Snapshot manifest (`5.0.426`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/manifest.json`
- Release manifest (`5.0.426`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.426/2026-09-01/manifest.json`
- Patch comparison (`5.0.425` to `5.0.426`): `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.425--5.0.426/comparison.json`
- `5.0.426` package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/files/package.json`
- `5.0.426` changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/files/CHANGELOG.md`
- Snapshot manifest (`5.0.425`): `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/manifest.json`
- Release manifest (`5.0.425`): `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.425/2026-07-23/manifest.json`
- Major comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/4.1.47--5.0.425/comparison.json`
- Release history: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/CHANGELOG.md`
- v5 public interfaces: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/interface/`
- v5 Venmo funding config: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/funding/venmo/config.jsx`
- v5 Venmo component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/zoid/venmo/component.jsx`
- v5 Saved Payment Methods component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/zoid/saved-payment-methods/component.jsx`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/manifest.json`
- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/4.1.47/2026-07-23/manifest.json`
- README: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/README.md`
- Buttons component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/buttons/component.jsx`
- Funding eligibility: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/funding/funding.js`
- Venmo funding config: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/funding/venmo/config.jsx`
- Public button interface: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/interface/button.js`
