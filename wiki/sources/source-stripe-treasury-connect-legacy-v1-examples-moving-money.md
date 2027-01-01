---
title: "Stripe — Moving money with Treasury for platforms legacy v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/examples/moving-money"
raw_files:
  - "stripe-treasury-connect-legacy-v1-examples-moving-money-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide used the fictitious Homebox platform to illustrate external bank account ownership, PaymentMethod attachment, authorization and verification for Treasury for platforms v1. It identified v1 as a legacy integration lacking many v2 features and explicitly warned against building new v1 integrations (L5–L13).

## Key takeaways and detail locators

- For a connected account holder’s own external bank account, the guide used a `SetupIntent` with `attach_to_self=true`. An `InboundTransfer` pulled funds into the financial account and required the holder to verify ownership. An `OutboundTransfer` sent funds back to the holder’s external account without requiring verification (L25–L41).
- Homebox’s US bank account setup specified both flow directions and recorded online mandate acceptance. The guide described testing with Stripe’s test account numbers before establishing a live link (L57–L80).
- For Financial Connections, the server created the `SetupIntent` and passed its client secret, the account ID and the platform’s publishable key to the front end. The client collected bank details, including the required account holder’s name, and displayed mandate terms for authorization (L134–L169, L178–L205).

> [!warning] Contradiction
> The instructions specified `instant` verification, while the server example used `automatic` (L138–L156). The instructions and client code used `collectBankAccountForSetup`, while the accompanying explanation named `collectUsBankAccountForSetup` (L140, L182, L200). The prose described verification after acceptance, but the confirmation code also handled failure requiring a different payment method and pending microdeposit verification (L210–L229). The microdeposit explanation and sample specified amounts, while the hosted verification instructions requested a descriptor code. `SM11AA` was for sandboxes only (L235, L252–L270).

- In the USD 200 inbound example, the `Stripe-Account` header identified the owner of both the verified origin PaymentMethod and the receiving financial account. The non-live response showed `processing` and included a hosted regulatory receipt URL (L276–L310).
- For a third-party vendor, the guide required a saved PaymentMethod to be attached to a `Customer` and said the destination bank account did not require verification. Homebox used the vendor’s customer ID and an outbound-only `SetupIntent` without `attach_to_self`. The recurring-payment example ended with successful non-live setup and showed no payment scheduling or execution (L46–L50, L319–L328, L364–L414).
- For a one-off USD 50 vendor payment, Homebox supplied bank details directly in `destination_payment_method_data` without saving a PaymentMethod. The non-live `OutboundPayment` response showed `processing`, with no posted timestamp or evidence of completed delivery (L416–L449, L478–L492).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-examples-moving-money-2026-11-07|treasury/connect/legacy/v1/examples/moving-money · 2026-11-07]]
