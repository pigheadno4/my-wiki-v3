---
title: "GitHub changelog: paypal/paypal-sdk-client"
type: source
date_ingested: 2026-12-27
original_format: github-repo
raw_files:
  - "github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/manifest.json"
tags: [paypal, github, sdk-client, javascript-sdk, changelog]
---

## Overview

Package history for `paypal/paypal-sdk-client`. For implementation details and evidence limits, read [[source-github-paypal-sdk-client]] alongside this timeline. The assembly's separate dependency history lives in [[changelog-github-paypal-sdk-release]].

## `@paypal/sdk-client` v4

### 2026-12-10 | Initial baseline: `@paypal/sdk-client@4.0.206`

- **Identity:** no earlier retained release -> `@paypal/sdk-client@4.0.206`, tag `v4.0.206`, SHA `b9b0c657f61da1866f403828f3e59d5fec2c6efc`. Release record: 2026-12-10T16:38:03Z. Collected and ingested 2026-12-27 as one full work item [github-d527760f862a53243c37](../../../../tracking/github/repos/paypal/paypal-sdk-client/ingest-packets/github-d527760f862a53243c37/packet.md). Complete reading: 39 retained files, two manifests and the empty notes file. No prior comparison or separate release notes.
- **Bootstrap:** when v5 encounters a `6.` version, it replaces the namespace binding. Only `paypal` automatically reattaches an available `window.__paypal_sdk__.v6` as `paypal.v6`. Neither reverse load order nor shared sessions are established.
- **Buyer identity:** `getUserIDToken()` accepts an SDK-token fallback. `getSDKToken()` rejects both inputs together. `getCustomerId()` decodes only the SDK token's `options.customer_id`. An SDK token alone can be counted as `user-id-token`. This does not establish a new saved-payment UI or charge flow.
- **Metadata:** browser metadata carries the script URL and selected attributes. The server loader handles legacy, Payments SDK and Web SDK bridge paths. The bridge contract version defaults to the package version, not the hosted SDK version.
- **Impact and migration:** first independent baseline, not a diff against `4.0.205`. No merchant migration or hosted rollout is implied by the newer pin in unreleased SDK Release `811d1b3`. Compare later releases against this exact tag.
- **Sections established:** entry points, namespace handling, token matrix and diagnostics, child-window metadata, orders and eligibility, and release scope. See [[paypal-checkout]] and [[paypal-vault]].

> [!warning] Contradiction - metadata helper casing
> The README shows `getSdkMeta`; `src/meta.js` exports `getSDKMeta`. The source page records the implementation spelling.

## Related

- [[paypal]], [[source-github-paypal-sdk-client]], [[source-github-paypal-sdk-release]]

## Raw Sources

- [Snapshot and file hashes](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/manifest.json), [release record](../../../../raw/github/paypal/paypal-sdk-client/releases/sdk-client/4.0.206/2026-12-27/manifest.json), [empty release notes](../../../../raw/github/paypal/paypal-sdk-client/releases/sdk-client/4.0.206/2026-12-27/release-notes.md).
- Package and namespace: [package.json](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/package.json), [src/setup.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/setup.js), [src/global.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/global.js).
- Token handling and metrics: [src/script.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/script.js), [src/tracking.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/tracking.js).
- Metadata contract: [README.md](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/README.md), [src/meta.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/meta.js), [server/meta.jsx](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/server/meta.jsx), [server/constants.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/server/constants.js).
- Orders and eligibility: [src/api.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/api.js), [src/graphql.js](../../../../raw/github/paypal/paypal-sdk-client/snapshots/2026-12-27-b9b0c65/files/src/graphql.js).
