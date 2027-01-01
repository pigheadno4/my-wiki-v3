---
title: "Adyen · Reveal card details using secured sessions"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/manage-card-data/reveal-card-details-sessions"
raw_files:
  - "adyen/docs/issuing/manage-card-data/reveal-card-details-sessions/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

The December 27, 2026 Adyen Issuing guide explains how to let cardholders reveal their Adyen-issued card’s PAN, expiry date and CVC in an iOS app using secured sessions. The backend creates a scoped session, while the Adyen Issuing SDK for iOS communicates directly with Adyen over an end-to-end encrypted connection and decrypts the details on the client (lines 19–29, 46–55, 409–418).

## Key takeaways

Your integration must support Adyen Issuing. Obtain a Session authentication API credential with the `PaymentInstrument: Card Reveal` role and an application certificate from Adyen. Check the SDK’s iOS, Swift and Xcode requirements, integrate the iOS SDK and follow its getting-started prerequisites (lines 31–42).

Load the certificate at app startup. When the cardholder selects the option to reveal card details, initialize the SDK. Configure `CardSessions.Configuration` with the certificate and the target `.test` or `.live` environment. Define a token provider that retrieves the session token from your backend and supply it when creating `CardSession` (lines 70–74, 85–130).

The client calls `CardSession.revealCardDetails` with the card’s `paymentInstrumentId`. This triggers the backend to POST `/sessions` to the Session authentication API. Set `product` to `platform`, set `policy.resources.type` to `paymentInstrument`, supply the same card ID in `policy.resources.paymentInstrumentId` and include `PaymentInstrument: Card Reveal` in `policy.roles` (lines 132–156). Each session is single-use and scoped to a specific card and operation (lines 52–55). The test request examples appear at lines 158–394.

Check that the response contains a `token` and pass it from the backend to the SDK through the token provider. On success, the SDK establishes the session, retrieves the encrypted details from Adyen and decrypts them automatically without further calls from you. The method returns the decrypted PAN, expiry date and CVC. Show them to the cardholder and then delete them from app memory (lines 396–420).

For an expired token, create a new session on the server. For `Unauthorized`, check the credential’s Session authentication API access and the reveal role in the session request. For `Forbidden`, check that the card ID matches the one in POST `/sessions` (lines 422–431).

> [!info] Scope and limitations
> Each iOS secured session is single-use and limited to a specific card and operation. The server avoids handling PAN and CVC, but the app receives decrypted details and must delete them from memory after display. The guide gives no token lifetime and instructs you to create a new session on the server if the token expires (lines 46–55, 409–420, 428).

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/manage-card-data/reveal-card-details-sessions/2026-12-27|December 27, 2026 snapshot]]
