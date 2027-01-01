---
title: "Stripe Issuing card PIN management"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/cards/pin-management"
raw_files:
  - "stripe-issuing-cards-pin-management-2026-12-29.md"
  - "stripe-issuing-cards-pin-management-2026-11-07.md"
tags: [stripe, issuing, pin, authentication]
---

## December 29, 2026 · PIN management

Stripe Issuing API PIN changes take effect immediately for online verification, except that sandbox PINs remain `0000` regardless of change requests. When the cardholder uses the physical card in an offline PIN region after an API PIN change, they must first complete a successful transaction with the previous PIN to update the chip.

- Cardholders who know the current PIN can change it at a supported ATM for immediate online and offline use. France and Spain require API changes. For unlisted countries, contact Issuing support (lines 78–80, 164–173).
- Three consecutive incorrect entries block the PIN. An online block stops all payments until you reactivate the card through the API or Dashboard. An offline block still permits non-PIN use. Change the PIN through the API, even to the same value, or have the cardholder unblock it at a supported ATM. After an API unblock, the cardholder may need to retry the first offline transaction (lines 84–90, 185–197).

The November 7, 2026 regional table listed `NE` (lines 180–195). The December 29, 2026 table lists `NL` in its place (line 171). Both rows describe generally online verification, immediate online API changes and general ATM support without guaranteeing every ATM. The substitution establishes a documentation change only. The Create Card example changed quoting and code formatting, and the encryption heading changed wording. The encrypted parameter and encryption instructions stayed the same (both dates, lines 17–25, 92–105).

Evidence — [[raw/stripe-issuing-cards-pin-management-2026-12-29|PIN management, December 29]] · December 29, 2026, lines 11–30, 34–59, 66–90, 92–105, 158–173 and 175–197.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

[[stripe|Stripe]] Issuing generates a random initial PIN for physical and virtual cards unless one is supplied. Replacement cards do not inherit the original PIN. The guide says sandbox PINs remain `0000` regardless of change requests. [[source-stripe-api-issuing-cards-create#Replacement and optional fields|Card Create]] optionally accepts `pin.encrypted_number`, and [[source-stripe-api-issuing-cards-update#Field locators|Card Update]] accepts the same encrypted field for changes. Neither response returns the PIN (raw lines 9–30 and 62–74). See [[stripe-issuing#Cardholders and cards|Issuing Cards]].

## PIN display and encryption

Stripe.js `issuingCardPinDisplay` renders the PIN in a Stripe-hosted iframe, with the Card ID, nonce and ephemeral-key secret; the plaintext PIN stays off the platform's servers. The guide describes JWE using Stripe's RSA public key, `RSA-OAEP` for wrapping and `A128CBC-HS256` for content encryption. It recommends encrypting on the client, fetching a fresh public key for each operation and avoiding unnecessary retention or reuse of encrypted PINs (raw lines 32–60 and 92–105).

## Online and offline changes and blocks

An API PIN change takes effect immediately for online verification. In an offline PIN region, a successful transaction with the previous PIN synchronizes the physical card's EMV chip. A supported ATM change requires the current PIN and updates online and chip PINs immediately. The regional table lists France and Spain as API-only for changes and qualifies ATM availability elsewhere (raw lines 64–80 and 152–197).

After three consecutive incorrect entries, the PIN blocks. Online blocking sets Card status to `inactive`, stopping all transactions until reactivation in the API or Dashboard. Offline blocking stops PIN-verified transactions and can still permit non-PIN use. Change the offline PIN via API, even to its prior value, or use a supported ATM. After API unblock, an offline transaction may fail once and need a retry (raw lines 82–90 and 205–221).

## Authorization readback

An incorrect PIN declines without `issuing_authorization.request`. Online verification produces an Authorization object on each attempt, with `online_pin_match` or `online_pin_mismatch`. A blocked online decline has `request_history.reason=pin_blocked`. An offline terminal verifies locally. Stripe describes creating an Authorization only after authorization succeeds or all three offline attempts fail, with `offline_pin_match` or `offline_pin_mismatch` readback. A terminal will not attempt offline authorization with a blocked PIN. See [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization request history]] (raw lines 199–221).

## Raw Sources

- [[raw/stripe-issuing-cards-pin-management-2026-12-29|December 29, 2026 · PIN management]]

- [[raw/stripe-issuing-cards-pin-management-2026-11-07|November 7, 2026 capture]]
