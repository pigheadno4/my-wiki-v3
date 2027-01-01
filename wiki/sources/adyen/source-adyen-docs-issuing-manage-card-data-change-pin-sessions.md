---
title: "Adyen · Change a PIN using secured sessions"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/manage-card-data/change-pin-sessions"
raw_files:
  - "adyen/docs/issuing/manage-card-data/change-pin-sessions/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

The December 27, 2026 Adyen Issuing guide explains how to let cardholders replace the PIN of their Adyen-issued card through your iOS application. The Adyen Issuing SDK uses a secured session with end-to-end encryption between the client and Adyen, keeping sensitive PIN data off your server (lines 19–23, 40–49).

## Key takeaways

Your integration must support Adyen Issuing. Obtain a Session authentication API credential with the `PaymentInstrument: Pin Change` role and an application certificate from Adyen. Check the linked iOS, Swift and Xcode requirements, integrate the iOS Issuing SDK and follow its starting guide prerequisites (lines 25–36).

Load the certificate when the app starts. When the cardholder selects the PIN change option, initialize the SDK with the certificate and target environment (`.test` or `.live`). Configure a token provider to pass the session token from your backend to the client and supply it alongside the configuration when initializing `CardSession` (lines 63–67, 78–123).

Call `CardSession.changePin` from the client with the card's `paymentInstrumentId` and `newPin`. This triggers a backend request to the Session authentication API. For `POST /sessions`, set `product` to `platform`, set `policy.resources.type` to `paymentInstrument`, supply the same card ID in `policy.resources.paymentInstrumentId` and include `PaymentInstrument: Pin Change` in `policy.roles` (lines 125–154). The backend request examples use the test environment (lines 156–392).

Verify that the response contains a `token` and pass it to the SDK through the token provider. On a successful request, the SDK establishes the secured session and sends the encrypted new PIN directly to Adyen. No additional calls are needed. The SDK handles key exchange and PIN encryption and decryption (lines 40–49, 394–407).

Each session is single-use, scoped to a specific card and operation, and active for five minutes. If the token expires, create a new session from your server. For `Unauthorized`, check the credential's Session authentication API access and the PIN change role in the session request. For `Forbidden`, check that the payment instrument ID matches the one in `POST /sessions` (lines 47–48, 409–420).

> [!info] Scope and limitations
> The five-minute lifetime does not permit reuse of a secured PIN change session. A returned token lets the iOS SDK establish the session and send the encrypted PIN. The guide does not identify token receipt as confirmation that the PIN has been replaced (lines 42–49, 394–409).

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/manage-card-data/change-pin-sessions/2026-12-27|December 27, 2026 snapshot]]
