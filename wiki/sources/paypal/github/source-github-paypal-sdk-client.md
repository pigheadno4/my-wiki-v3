---
title: "GitHub: paypal/paypal-sdk-client"
type: source
date_ingested: 2026-12-27
original_format: github-repo
raw_files:
  - "github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/manifest.json"
tags: [paypal, github, sdk-client, javascript-sdk, checkout, vault]
---

## Overview

`@paypal/sdk-client` supplies shared browser utilities and a server-side script loader for PayPal/Braintree SDK components. It is a dependency of the PayPal JS SDK assembly, not the merchant-facing `@paypal/paypal-js` loader, its React wrapper or a server SDK for charging stored credentials. This independent baseline covers `@paypal/sdk-client@4.0.206`, tag `v4.0.206` at `b9b0c657f61da1866f403828f3e59d5fec2c6efc`.

## Key takeaways

- **v5 loading after v6:** v5 takes the selected global name. The default `paypal` namespace can still expose v6 through `paypal.v6`, but the reference must come from a separate registry.
- **Returning buyers:** accepting a token as a user ID token is different from extracting a customer ID. An ID token alone satisfies the first check but not the second.
- **Version scope:** the unreleased SDK Release commit `811d1b3` pins this package. Tagged `@paypal/sdk-release@5.0.588` pins `4.0.205`. Neither the package tag nor an assembly pin establishes what is deployed. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

## Details

### `@paypal/sdk-client` v4: `4.0.206` baseline

The package root loads `./server`, which exports `unpackSDKMeta`. The `/src` entry re-exports browser utilities. The automatic component descriptor selects `src/interface` and names `setupClient`; the retained interface exports `setup`, which the bootstrap uses as its fallback. It checks common errors, locates the SDK script and initializes logging. A helper exported from `/src` is not necessarily exposed on `window.paypal`.

#### How v5 handles a pre-existing v6 namespace

1. `setupSDK(components)` reads the script's namespace override or the build default, and takes the SDK version from `getVersion()` (`__VERSION__`). That is not the npm package version.
2. For an existing binding, `if (existingVersion.startsWith("6.")) {` (`src/setup.js:25`) selects the v6 path. It logs `setup_sdk_v6_integration_found` and deletes the window binding without invoking the previous object's destroy hook. For an existing non-v6 version, it calls the internal destroy hook if present, otherwise it throws a collision error.
3. It initializes the selected namespace with the running version. Independently of the collision check, only when the name is `paypal` and the private registry has a truthy v6 reference does it run `window.paypal.v6 = window.__paypal_sdk__.v6;` (`src/setup.js:52-53`). It then sets up components, registers exports and installs its own destroy hook.

For example, with both the existing v6 global and registry entry present, v5 can occupy `window.paypal` while the v6 reference remains reachable at `window.paypal.v6`. The old global alone is insufficient. A custom namespace gets no automatic nested alias. This is not evidence for the reverse load order, shared sessions, or a supported merchant recipe for manipulating private globals. The v6 loader's own namespace checks belong to [[source-github-paypal-js]].

#### Returning-buyer tokens: three different questions

`src/script.js` reads cached script data attributes. These are the SDK's symbolic keys; the external constants package supplies the attribute names. For nonempty tokens:

| Inputs | `getUserIDToken()` | `getSDKToken()` | `getCustomerId()` |
| --- | --- | --- | --- |
| Neither | Unset | Unset | Empty string |
| `USER_ID_TOKEN` only | User ID token | Unset | Empty string |
| `SDK_TOKEN` only | SDK token as fallback | SDK token | Decoded SDK-token customer ID, if present |
| Both | User ID token | Throws when called | Reads the SDK token directly, bypassing the conflicting-token check |

- The fallback is explicit: `return getSDKAttribute(SDK_DATA_ATTRIBUTES.SDK_TOKEN);` (`src/script.js:338`). Do not supply both tokens: `throw new Error("Do not pass SDK token and ID token");` is in `getSDKToken()` (`:349`), not a universal startup check.
- `getCustomerId()` reads only `SDK_TOKEN`. Its decoder parses the second dot-separated segment via `atob` and JSON, then uses `return options.customer_id || "";` (`:360`). No token, unavailable `atob` or a missing ID yields an empty string. A decoding or parsing failure throws `Error decoding SDK token`. This is extraction, not identity verification or authorization to charge.
- `getClientAccessToken()` separately reads `paypal.accessToken` from a decoded `CLIENT_TOKEN`. Shopper session ID, client metadata ID and the namespace-scoped session are separate again. None is a vaulted payment-method ID.
- **Diagnostic trap:** `src/tracking.js:44-58` classifies client token first, then user ID token, then SDK token. With only an SDK token the fallback above already satisfies the user-ID check. A `user-id-token` metric therefore does not prove that a distinct user ID token was supplied. With both tokens, this metric can short-circuit before the throwing getter.

**Which flow does a merchant use?** These are separate integration examples, not additional methods supplied by this package:

- **Direct PayPal v5:** request a user ID token on the server with the returning payer's `target_customer_id`. The script receives the token in `data-user-id-token`, not a bare customer ID. See [[source-paypal-save-payment-methods]] and [[paypal-vault]].
- **Direct PayPal v6:** the independent sample at `a318bcf` requests a browser-safe `client_token` with `target_customer_id` or vault/billing-agreement claims, then uses `createPayPalEditSavedPaymentSession()`. This sample does not establish a raw `customerId` option for the SDK or universal availability. See [[source-github-v6-web-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-sample-integration]].
- **Braintree:** `preferredPaymentMethodToken` belongs to Braintree client-token generation. See [[paypal-braintree-integration]].

The script getters above do not by themselves render saved methods, authorize a payment or exchange vault tokens.

#### Child windows and the metadata contract

`getSDKMeta()` base64-encodes the parent script URL and selected attributes for an iframe or popup. The allowlist includes merchant/partner settings, client metadata ID, script UID and CSP nonce; it does not list the three token attributes above. This is not a general mechanism for transferring the buyer's tokens.

On the server, `unpackSDKMeta()` decodes the payload and validates a supplied URL before `getSDKLoader({ nonce })` renders the script. The Payments SDK, legacy `checkout.js` and `/web-sdk/v.../bridge` paths have distinct checks. The bridge defaults `data-sdk-meta-contract-version` to the package version (`4.0.206` here); a supplied valid data attribute can override it. Without a URL, the fallback tries legacy window-name loading and an ancestor's `/sdk/js` script, not a v6 core loader.

> [!warning] Contradiction - metadata helper casing
> The README child-window example uses `getSdkMeta`. The retained browser export is `getSDKMeta` (`src/meta.js:20` via `src/index.js`). Use the implementation spelling for this tag.

#### Orders, eligibility and release scope

- The internal `createOrder` helper checks intent and purchase-unit currency against script settings, obtains an access token using the client ID, posts to `/v2/checkout/orders` and returns the order ID. It does not call the customer-ID decoder or implement a stored-method charge. The GraphQL funding query sends settings including client, merchant, buyer country, currency, intent, commit, vault and funding filters, not the decoded customer ID.
- An optional `venmoVaultWithoutPurchase` first-render experiment field is a type declaration, not a rollout or eligibility decision. The session, telemetry, Fraudnet and DPoP helpers likewise do not establish a merchant payment flow.
- The stable release script tests, bumps and pushes the commit and tag atomically on the default branch. Packaging and npm publication are separate steps. The alpha workflow uses a branch-specific prerelease without a release tag. No package, browser or payment execution was performed for this ingest.

**Evidence boundary:** the release record is dated 2026-12-10 UTC. Full baseline collected and ingested 2026-12-27, work item [github-d527760f862a53243c37](../../../../tracking/github/repos/paypal/paypal-sdk-client/ingest-packets/github-d527760f862a53243c37/packet.md). All 42 assigned paths were read: 39 retained files, two manifests and the empty notes file. The snapshot excludes 14 test files. There is no prior retained SDK Client release or comparison and no GitHub release notes. These are behaviors observed at this tag, not changes attributed to this patch.

## Related

- Company: [[paypal]]
- Concepts: [[paypal-checkout]], [[paypal-vault]], [[paypal-braintree-integration]]
- History: [[changelog-github-paypal-sdk-client]]
- Separate repositories: [[source-github-paypal-sdk-release]], [[source-github-paypal-checkout-components]], [[source-github-paypal-js]]

## Raw Sources

- [Snapshot and file hashes](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/manifest.json), [release record](../../../../raw/github/paypal/paypal-sdk-client/releases/sdk-client/4.0.206/2026-12-27/manifest.json), [empty release notes](../../../../raw/github/paypal/paypal-sdk-client/releases/sdk-client/4.0.206/2026-12-27/release-notes.md).
- Package and entries: [package.json](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/package.json), [README.md](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/README.md), [index.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/index.js), [server/index.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/server/index.js), [src/index.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/index.js), [__sdk__.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/__sdk__.js), [src/interface.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/interface.js).
- Bootstrap and script settings: [src/setup.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/setup.js), [src/global.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/global.js), [src/script.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/script.js), [src/tracking.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/tracking.js).
- Metadata bridge: [src/meta.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/meta.js), [server/meta.jsx](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/server/meta.jsx), [server/constants.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/server/constants.js), [server/util.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/server/util.js).
- Order, eligibility and session helpers: [src/api.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/api.js), [src/config.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/config.js), [src/domains.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/domains.js), [src/graphql.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/graphql.js), [src/session.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/session.js), [src/paypalSession.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/paypalSession.js), [src/types.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/types.js).
- Additional browser helpers: [src/fraudnet.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/fraudnet.js), [src/dpop.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/dpop.js), [src/logger.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/logger.js).
- Release process: [publish.sh](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/publish.sh), [.github/workflows/publish.yml](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/.github/workflows/publish.yml), [.github/workflows/publish-alpha.yml](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/.github/workflows/publish-alpha.yml).
