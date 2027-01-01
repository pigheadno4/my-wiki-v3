---
title: "Adyen · Reveal a PIN using secured sessions"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/manage-card-data/reveal-pin-sessions"
raw_files:
  - "adyen/docs/issuing/manage-card-data/reveal-pin-sessions/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

The Adyen Issuing guide explains how cardholders can reveal the PIN of their Adyen-issued card in an iOS app using secured sessions. The Adyen Issuing SDK communicates directly with Adyen over an end-to-end encrypted connection, keeping sensitive PIN data off your server (lines 27–29, 46–55).

## Key takeaways

Your integration must support Adyen Issuing. The Session authentication API credential needs the `PaymentInstrument: Pin Reveal` role. Check the SDK’s iOS, Swift and Xcode requirements, obtain an application certificate from Adyen, integrate the iOS SDK and follow its starting guide prerequisites (lines 31–42).

Load the certificate when the app starts. When the cardholder selects PIN reveal, initialize the SDK with the certificate and the target environment, `.test` or `.live`. Define a token provider that passes the session token from your backend to the client and supply it with the configuration to `CardSession` (lines 70–74, 85–130).

The client calls `CardSession.revealPin` with the card’s `paymentInstrumentId`. This triggers the backend to POST `/sessions` with `product` set to `platform`, `policy.resources.type` set to `paymentInstrument`, the matching `policy.resources.paymentInstrumentId` and `PaymentInstrument: Pin Reveal` in `policy.roles`. Each session is single-use and scoped to a particular card and operation (lines 53–54, 132–156). The test request examples appear at lines 158–394.

Check that the response contains a `token` and pass it through the token provider to the SDK. On success, the SDK retrieves the encrypted PIN directly from Adyen and decrypts it automatically without additional calls. `CardSession.revealPin` returns a string containing the decrypted PIN. Show it to the cardholder in the app, then delete it from the app’s memory (lines 396–420).

For an expired token, create a new session from your server. For `Unauthorized`, check the credential’s Session authentication API access and the PIN reveal role in the session request. For `Forbidden`, check that the payment instrument ID matches the one in POST `/sessions` (lines 422–431).

> [!info] Scope and limitations
> The December 27 guide limits each secured session to one use for a specific card and operation. It directs your server to create a new session if the token expires but gives no token lifetime (lines 53–54, 422–428).

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/manage-card-data/reveal-pin-sessions/2026-12-27|December 27, 2026 snapshot]]
