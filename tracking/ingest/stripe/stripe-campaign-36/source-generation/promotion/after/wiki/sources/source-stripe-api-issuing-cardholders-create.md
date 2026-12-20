---
title: "Stripe Issuing — Create a cardholder"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cardholders/create"
raw_files:
  - "stripe-issuing-other-choose-cardholder-2026-11-07.md"
  - "stripe-api-issuing-cardholders-create-2026-11-07.md"
tags: [stripe, issuing, cardholders, cards, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/cardholders` for creating the Issuing Cardholder to whom cards can be issued. It requires a billing address and printed name. The name is limited to 24 characters and cannot contain numbers or special characters. On success, the endpoint returns a Cardholder (raw lines 5–7, 70–76 and 125–127).

- [[source-stripe-issuing-agents-mcp]] — November 2026 Stripe guide — Manage Issuing cards with AI agents.

## Cardholder type and program requirements

`type` is optional and can be `individual` or `company`. Company use depends on the program. The Create reference specifically requires individual users of Celtic Spend Cards to accept Authorized User Terms before card activation (raw lines 116–123).

The separate November [Choose a cardholder type guide](https://docs.stripe.com/issuing/other/choose-cardholder) describes `individual` as the default and says the type cannot be changed after creation. It separately instructs individual cardholders to provide first and last names and proof of terms acceptance. Company administration depends on the program and account onboarding review. The guide reports `Cardholder type must be individual` for restricted accounts (type guide capture lines 9–15 and 30–45).

- [[source-stripe-issuing-integration-guides-b2b-payments]] — November 2026 Stripe guide — B2B payments integration guide.

- [[source-stripe-issuing-program-management]] — November 2026 Stripe guide — Program management.

### November 2026 choosing an Issuing cardholder

The November 7, 2026 guide uses `individual` when issuing to a person, such as an employee, contractor or connected-account owner. It uses `company` for cards issued directly to an entity, including programmatic purchases for the entity and vehicle cards that stay with a shared vehicle. The Dashboard’s Card programs page gives program context. Company Cardholder access depends on the use case Stripe reviewed during onboarding (type guide raw lines 13–41).

After a card links to a Cardholder, the guide says the associated Cardholder cannot be changed. If no cards are linked and the type is wrong, create a new Cardholder with the correct type. Stripe says the existing unlinked record usually need not be deleted (type guide raw lines 43–49).

## Contact, review and authorization

`phone_number` is generally optional but required for cardholders who will create EU cards. Stripe normalizes it to E.164. Ordered preferred locales affect 3D Secure and one-time password message language. See raw lines 92–105 for locales and cardholder-wide spending controls.

Cardholder status defaults to `active`, but incomplete identity review can still block authorizations. `inactive` on the Cardholder causes attached cards to decline with `cardholder_inactive`. The separate [[source-stripe-api-issuing-cards-create|Card Create reference]] documents a Card's own default `inactive` status and the `card_inactive` decline reason (Cardholder raw lines 107–114 and Card Create capture lines 169–176).

The `2026-10-28.endive` request example supplies individual type, name, billing and contact data. Its non-live response is `active` with `requirements.past_due`. This does not establish completed identity review, successful authorization or a resulting card (raw lines 9–24 and 41–67).

## Related

- [[source-stripe-api-issuing-cardholders-object]] — Cardholder states and verification fields.
- [[stripe-issuing#Cardholders and cards]] — issuer workflow and separate resources.
- [[source-stripe-radar-issuing]] — risk evaluation at authorization.

## Raw Sources

- [[raw/stripe-issuing-other-choose-cardholder-2026-11-07|Choose a cardholder type, captured 2026-11-07]]
- [[raw/stripe-api-issuing-cardholders-create-2026-11-07|Create an Issuing Cardholder, captured 2026-11-07]]
