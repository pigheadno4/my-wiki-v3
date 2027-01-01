---
title: "Braintree 3DS step-by-step integration (Android v5)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/step-by-step-integration/android/v5"
raw_files:
  - "braintree/docs/guides/3d-secure/step-by-step-integration/android/v5-2026-12-26.md"
tags: [braintree, 3d-secure, android]
---

## Overview

The December 26, 2026 Android v5 guide covers client and server 3DS flows. Use a server-generated client token matching the subsequent transaction or verification’s merchant account and declare a return URL scheme. Supply amount and nonce, generating vaulted-card nonces on the server. Continue with the returned nonce if no challenge is needed, or launch the challenge and call `tokenize()` in the callback. Success completes the challenge (lines 28–35, 101–109, 147–217).

Server-side `performThreeDSecureLookup` requires device data via `dfReferenceId` or `browserInformation` and may consume the card payment method, returning a new single-use one. Initialize a client challenge only if required (lines 323–356, 417–442).

The March 30, 2026 SSL warning predicts total traffic failure for affected older app versions without forced upgrade or retirement. Its platform text runs together. Examples use 5.8.0, but request links target Android v4 and SDK 3.21.1 (lines 24, 60–75, 105–111). Drop-in deprecation began October 1, 2026, ending features and fixes. Migrate to the Braintree Android SDK. Support ends October 1, 2027, when processing may be suspended (lines 313–318).

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/step-by-step-integration/android/v5-2026-12-26|December 26, 2026 website snapshot]]
