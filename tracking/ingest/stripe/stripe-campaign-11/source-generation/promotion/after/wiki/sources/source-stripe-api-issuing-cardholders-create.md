---
title: "Stripe Issuing — Create a cardholder"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cardholders/create"
raw_files:
  - "stripe-api-issuing-cardholders-create-2026-11-07.md"
tags: [stripe, issuing, cardholders, cards, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/cardholders` for creating the Issuing Cardholder to whom cards can be issued. It requires a billing address and printed name. The name is limited to 24 characters and cannot contain numbers or special characters. On success, the endpoint returns a Cardholder (raw lines 5–7, 70–76 and 125–127).

## Cardholder type and program requirements

`type` is optional and can be `individual` or `company`. Company use depends on the program. The Create reference specifically requires individual users of Celtic Spend Cards to accept Authorized User Terms before card activation (raw lines 116–123).

The separate November [Choose a cardholder type guide](https://docs.stripe.com/issuing/other/choose-cardholder) describes `individual` as the default and says the type cannot be changed after creation. It separately instructs individual cardholders to provide first and last names and proof of terms acceptance. Company administration depends on the program and account onboarding review. The guide reports `Cardholder type must be individual` for restricted accounts (type guide capture lines 9–15 and 30–45).

## Contact, review and authorization

`phone_number` is generally optional but required for cardholders who will create EU cards. Stripe normalizes it to E.164. Ordered preferred locales affect 3D Secure and one-time password message language. See raw lines 92–105 for locales and cardholder-wide spending controls.

Cardholder status defaults to `active`, but incomplete identity review can still block authorizations. `inactive` on the Cardholder causes attached cards to decline with `cardholder_inactive`. The separate [[source-stripe-api-issuing-cards-create|Card Create reference]] documents a Card's own default `inactive` status and the `card_inactive` decline reason (Cardholder raw lines 107–114 and Card Create capture lines 169–176).

The `2026-10-28.endive` request example supplies individual type, name, billing and contact data. Its non-live response is `active` with `requirements.past_due`. This does not establish completed identity review, successful authorization or a resulting card (raw lines 9–24 and 41–67).

## Related

- [[source-stripe-api-issuing-cardholders-object]] — Cardholder states and verification fields.
- [[stripe-issuing#Cardholders and cards]] — issuer workflow and separate resources.
- [[source-stripe-radar-issuing]] — risk evaluation at authorization.

## Raw Sources

- [[raw/stripe-api-issuing-cardholders-create-2026-11-07|Create an Issuing Cardholder, captured 2026-11-07]]
