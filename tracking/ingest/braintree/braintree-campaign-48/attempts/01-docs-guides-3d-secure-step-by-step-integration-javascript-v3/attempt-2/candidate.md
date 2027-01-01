---
title: "Braintree 3DS step-by-step integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/step-by-step-integration/javascript/v3"
raw_files:
  - "braintree/docs/guides/3d-secure/step-by-step-integration/javascript/v3-2026-12-26.md"
tags: [braintree, 3d-secure, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 guide covers client-side 3DS verification and server-side lookup. Generate the client token on the server using the same merchant account ID as the subsequent transaction or verification (lines 9–13).

- 3DS support with Hosted Fields requires Braintree JavaScript SDK 3.92.0 or higher. Optional additional device data collection starts at 3.94.0. Use 3DS version 2 because version 1 is deprecated. Pass `amount`, `nonce` and `bin` to `verifyCard()` and implement `onLookupComplete`. The issuer may challenge an enrolled cardholder (lines 58–171).
- Server-side GraphQL `performThreeDSecureLookup` requires device data via client `prepareLookup` or direct browser fields. It may consume the payment method and return a new single-use payment method. Launch the client iframe only if a challenge is required (lines 201–231, 289–307).

The converted HTML shows bare script URLs and labels GraphQL examples as Ruby (lines 74–81, 233–287).

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/step-by-step-integration/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
