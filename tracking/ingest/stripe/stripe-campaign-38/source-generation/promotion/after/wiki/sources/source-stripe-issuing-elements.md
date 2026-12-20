---
title: "Stripe Issuing — Using Issuing Elements"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/elements"
raw_files:
  - "stripe-issuing-elements-2026-11-07.md"
tags: [stripe, issuing, stripe-js, elements, ephemeral-keys, connect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide documents Issuing Elements in Stripe.js for rendering sensitive card fields in Stripe-hosted iframes. The guide says those fields stay outside the platform’s servers and are removed from the returned `result.issuingCard` payload. See [[stripe-issuing#Cardholders and cards]] and the [[source-stripe-api-account-sessions-object#November 2026 Connect embedded issuing card|separate Account Session embedded card component]], which uses its own connected-account permissions and callback (Elements raw lines 5–17 and 437–457).

- [[raw/stripe-js-element-issuing-2026-11-07]] — November 2026 raw reference — Issuing Elements.

## Per-card nonce and ephemeral key

1. Initialize Stripe.js in the browser and create a single-use nonce for the requested card. Send `card_id` and `nonce` to the authenticated platform server endpoint (raw lines 11–23, 95–129).
2. The endpoint verifies the user can view that specific card, exchanges the nonce and `issuing_card` for a card-scoped key with the server credential, and returns the `ephemeralKeySecret`. The stated minimum API version is `2020-03-02`. The standard fixture uses `2026-10-28.endive`, and the Connect fixture uses `2026-01-28.clover` with the connected-account scope. See [[source-stripe-api-ephemeral-keys-create#Resource scope|Ephemeral Keys Create resource selectors]] for the separate API reference (Elements raw lines 19–60 and 73–93).
3. Call `retrieveIssuingCard` with the card ID, ephemeral secret and nonce before creating and mounting a card Element. For Connect, request feature access, pass the connected-account context on the server and client, and initialize Stripe.js with the documented beta flags. The guide says missing feature access causes authorization errors on a Connect key request, and missing card retrieval causes the `issuing_elements_2` Connect element to fail creation. An Issuing Elements key expires after 15 minutes. The guide directs the platform to refresh the key every 15 minutes during a user session, then pass the new nonce and key to the Element’s update method (raw lines 131–198).

- [[raw/stripe-js-issuing-create-ephemeral-key-nonce-2026-11-07]] — November 2026 raw reference — Create an ephemeral key nonce.

- [[raw/stripe-js-issuing-retrieve-issuing-card-2026-11-07]] — November 2026 raw reference — Retrieve an Issuing card.

## Display, copy, and wallet availability

- The guide defaults live PAN and CVC displays to virtual cards. Its sandbox returns those fields for any card type. For live physical cards, the documented exception requires access to `allow_retrieve_physical_card_details` and the `issuing_elements_2` beta flag. Card detail display inputs include the card ID, nonce and ephemeral key secret (raw lines 200–254).
- The copy action runs inside Stripe’s iframe. Its prose lists number, expiry and CVC, and the options table also lists `pin`. PIN display has a separate requirement for platform-implemented 2FA before granting access to a page with the PIN Element. Stripe may suspend access to that Element if measures are inadequate. The guide distinguishes the browser Element from the mobile SDK verification integration (raw lines 274–287, 437–441).
- The private-preview web Add to Wallet Element illustrates Apple and Google provisioning, with a wallet selector and separate `click` and `success` events. Issuing Elements has no direct native application integration in the guide. Its documented native path is a web view pointing to the hosted web integration (raw lines 360–435, 443–462).

- [[raw/stripe-js-issuing-elements-create-2026-11-07]] — November 2026 raw reference — Create an Element.

## Raw Sources

- [[raw/stripe-issuing-elements-2026-11-07|November 7, 2026 capture]]
