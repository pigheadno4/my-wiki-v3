---
title: "Stripe Issuing Connect Cardholders and Cards"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/connect/cardholders-and-cards"
raw_files:
  - "stripe-issuing-connect-cardholders-and-cards-2026-12-29.md"
  - "stripe-issuing-connect-cardholders-and-cards-2026-11-07.md"
tags: [stripe, issuing, connect, cardholders, cards]
---

## December 29, 2026 · Connected accounts, cardholders, and cards

For digital wallets, the December 29, 2026 Stripe Connect guide requires a valid Cardholder phone number or email address. The Connect platform supplies the connected account’s ID in `Stripe-Account` when managing its Cardholders and Cards.

- Each wallet contact field is required only if the other is absent. The guide treats both as optional for physical cards. P.O. boxes, highway contract boxes and private mailboxes are allowed for shipping but excluded from Cardholder billing.
- Cardholders default to `active`, though Stripe identity screening can still block authorizations. Cards default to `inactive` if status is omitted. Deactivation is reversible and cancellation is permanent. Both prevent new approvals but allow approval of authorizations opened before the change.

On November 7, 2026, the guide required both wallet contacts. On December 29, 2026, it required either one. Both captures kept them optional for physical cards and showed both in the example (each capture, lines 23–32 and 39–40). December corrected the Cardholder list link from Cards to Cardholders without changing the request path (both dates, lines 130–135). Renamed account and Cardholder ID placeholders were example edits (both dates, lines 81–82 and 401–402).

Evidence — [[raw/stripe-issuing-connect-cardholders-and-cards-2026-12-29|Connected accounts, cardholders, and cards, December 29]] · December 29, 2026, Create cardholders lines 23–32 and 55–63, Create cards through Cancel cards lines 67–119, List Cardholders lines 130–138 and List cards lines 220–228 and 396–403.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 2026 [[stripe|Stripe]] guide connects business accounts, their Cardholders and the physical or virtual Cards issued to those Cardholders. The Connect platform uses a `Stripe-Account` header containing the connected-account ID for the documented v1 creation, update and list requests. See [[stripe-issuing#Cardholders and cards|Issuing Cardholders and Cards]] (raw lines 9–37 and 78–125).

## Distinct creation and status rules

- **Cardholder.** The guide says digital wallets need valid phone and email. It lists those contact fields as optional for physical cards in this passage. The separate [[source-stripe-api-issuing-cardholders-object#Contact, locale and cardholder type|Cardholder Object]] requires a phone number for Cardholders who will create EU cards (Cardholder Object raw lines 83–84). The [[source-stripe-issuing-3d-secure#Enrollment and authentication|Issuing 3DS guide]] separately specifies a valid phone on file for cards issued in the UK or EU (Issuing 3DS raw lines 43–45). The Connect guide excludes P.O. boxes, highway contract boxes and private mailboxes from Cardholder billing, while allowing them for shipping in this passage. On creation Stripe documents `issuing_cardholder.created`. A Cardholder defaults to `active`, which expresses platform enablement. Stripe screening can still block attached-card authorizations. Updating the Cardholder to `inactive` makes those authorizations decline with `cardholder_inactive`. See [[source-stripe-api-issuing-cardholders-object#Status, verification and decline reasons|Cardholder status]] and its separate contact-field scope (raw lines 21–63).
- **Card.** Create with Cardholder ID, card type, supported currency and a shipping address for physical cards. Stripe documents `issuing_card.created`. If omitted at creation, Card status defaults to `inactive`. Activate the Card before approving new authorizations. Changing it back to `inactive` is reversible; `canceled` is terminal. Both states block new approvals. The guide says authorizations opened before the state change can still be approved, without guaranteeing approval or capture. See [[source-stripe-api-issuing-cards-object#Card activation and cancellation|Card status]] and [[source-stripe-api-issuing-cards-update#Status and cancellation|Card Update]] (raw lines 65–125).

## Account-scoped lists

The List Cardholders paragraph hyperlinks Cards List, while the command and example response use `/v1/issuing/cardholders`. The separate Cards list uses `/v1/issuing/cards`, with the optional Cardholder filter documented in the guide's final request. Both requests use the connected-account header. The list fixtures are non-live and do not establish live authorization or wallet status (raw lines 128–138, 157–176, 213–228, 273–310 and 396–403).

## Raw Sources

- [[raw/stripe-issuing-connect-cardholders-and-cards-2026-12-29|December 29, 2026 · Connected accounts, cardholders, and cards]]

- [[raw/stripe-issuing-connect-cardholders-and-cards-2026-11-07|November 7, 2026 capture]]
