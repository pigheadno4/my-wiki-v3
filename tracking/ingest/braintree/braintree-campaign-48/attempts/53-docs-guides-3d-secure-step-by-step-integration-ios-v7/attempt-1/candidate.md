---
title: "Braintree 3DS step-by-step integration (iOS v7)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/step-by-step-integration/ios/v7"
raw_files:
  - "braintree/docs/guides/3d-secure/step-by-step-integration/ios/v7-2026-12-26.md"
tags: [braintree, 3d-secure, ios]
---

## Overview

The December 26, 2026 iOS v7 guide covers client and server 3DS card authentication. Custom UI assumes integrated card payments. Initialize the SDK with a server-generated client token matching the subsequent transaction or verification’s merchant account. Supply `amount` and `nonce`. Generate vaulted-card nonces on the server. Implement `onLookupComplete`, optionally inspect the result and call `next()` to continue. Send the successful result’s nonce to the server for a transaction. Retry with a fresh nonce (lines 43–45, 85, 125–129, 162–239).

Server GraphQL lookup requires device data via `prepareLookup` or browser fields and may consume the payment method and return a new single-use one. Launch `initializeChallenge` only if required (lines 244–276, 337–350).

> Braintree ended CocoaPods publishing November 1, 2026 at iOS SDK 7.13.1. Existing pods still build. Migrate for updates. The guide retains a March 30, 2026 certificate expiry warning advising iOS 6.17.0+ and warning of total traffic failure for older builds left in use. It links to v6, mixes `start` and `startPaymentFlow` and duplicates the client class name (lines 17–39, 125, 194–227, 259).

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/step-by-step-integration/ios/v7-2026-12-26|December 26, 2026 website snapshot]]
