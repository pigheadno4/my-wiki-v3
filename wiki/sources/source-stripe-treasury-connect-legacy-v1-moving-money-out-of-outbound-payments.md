---
title: "Stripe — Moving money using OutboundPayment objects in legacy Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/out-of/outbound-payments"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-payments-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how legacy Treasury for platforms v1 used `OutboundPayment` to push funds from a financial account to a third party’s external bank account over ACH or wire, or to another financial account on the same platform over the Stripe network. It warned against new v1 integrations and pointed to Treasury for platforms v2 (L5–L15).

## Key takeaways and detail locators

- Creation used `POST /v1/treasury/outbound_payments` with the amount in cents, `usd` as the only supported currency, the funding `financial_account` and either a saved destination or inline destination data. A saved `PaymentMethod` required outbound setup through a `SetupIntent` and the matching Customer ID. A legacy BankAccount attached to the Customer was an alternative. The Customer was optional with inline data (L19–L26, L103–L107).
- Stripe-network payments required inline `destination_payment_method_data` identifying the receiving financial account and a form-urlencoded request body. Both accounts had to belong to the same platform and different connected accounts. The guide directed transfers within one connected account to `OutboundTransfer` (L157–L173, L184–L191).
- The guide required collecting the transfer creator’s IP address for risk and compliance. Requests on a user’s behalf set `end_user_details.present=true` and supplied that user’s IP address. For transfers on the requester’s own behalf, the guide advised setting `present=false`. Metadata could only be set at creation (L116–L129, L197–L210).
- Same-day ACH was a limited preview. Access requests went to treasury-support@stripe.com, and calls containing same-day parameters returned an error until access was granted. Same-business-day arrival depended on successful completion before a linked cutoff whose time the guide did not specify. The US bank account options required `network=ach` and `ach.submission=same_day` (L133–L139).
- A bank could use different ACH and wire routing numbers. If an unsupported routing number caused a wire creation error, the guide required a new payment method with the bank’s wire routing number (L141–L143).
- Wires required ACH metadata, the recipient’s name and every billing address field for the receiving account holder. An incomplete address caused an error. The fallback to the primary Stripe account holder’s legal entity when all address fields were omitted applied separately to `OutboundTransfer` wires (L145–L151).
- NACHA required originators to identify ACH payroll payments explicitly. The guide specified `purpose=payroll` (L153–L155).
- Creation immediately held funds in a pending Transaction while they remained in the current balance. A `processing` payment could be canceled while `cancelable=true`. Network submission changed that flag to `false`, after which cancellation returned an error. Failure or cancellation voided the pending Transaction and restored the funds (L337–L344, L353–L363, L420–L422).
- In the ordinary lifecycle, `posted` meant funds had left the account. If delivery subsequently failed, the payment became `returned`. The original Transaction remained posted and a separate `returned_details.transaction` credited the balance (L342–L344, L423–L424).
- The retrieval example documented a changeable expected arrival date and network tracking details that could appear after cancellation became unavailable. The list query required `financial_account` and allowed status and Customer filters. Webhooks covered creation, status changes, revised arrival dates and tracking updates (L287–L292, L321–L335, L387–L412, L499–L510).
- For end-to-end testing, the guide recommended a test `SetupIntent`. Direct ACH or wire test tokens still required a Customer ID, but any existing test Customer qualified. Live mode required the Customer attached to the existing PaymentMethod. Other test inputs included bank routing and account numbers or an existing test financial account on the platform (L426–L435).
- Test creation returned `processing`. The fixture table included returns after posting, while test helpers could move a payment directly from `processing` to `posted`, `failed` or `returned`. The return helper accepted an optional `returned_details.code` in the request body and defaulted to `declined`. The tracking update helper was limited to test objects. Webhooks and subsequent retrieval exposed simulated transitions (L437–L456, L458–L476, L495–L497).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-payments-2026-11-07|treasury/connect/legacy/v1/moving-money/out-of/outbound-payments · 2026-11-07]]
