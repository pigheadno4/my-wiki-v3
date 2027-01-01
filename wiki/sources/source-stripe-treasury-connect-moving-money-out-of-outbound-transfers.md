---
title: "Stripe — Treasury for platforms v2 outbound transfers between same-owner accounts"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/moving-money/out-of/outbound-transfers"
raw_files:
  - "stripe-treasury-connect-moving-money-out-of-outbound-transfers-2026-12-29.md"
  - "stripe-treasury-connect-moving-money-out-of-outbound-transfers-2026-11-07.md"
tags: [stripe, money-management-v2]
---

## December 29, 2026 · Transfer money between same-owner accounts

Stripe’s December 29, 2026 Treasury for platforms v2 guide lists `bank_accounts.fedwire` as the US USD private-preview wire recipient capability. The `OutboundTransfer` request still sets `delivery_options.bank_account` to `wire`.

- Use `OutboundTransfer` for a financial account’s transfer to another financial account or external bank account under the same ownership. Use `OutboundPayment` between different owners’ financial accounts. Omit `Stripe-Context` when both financial accounts belong to the platform (L5–L11, L42–L65).
- Outbound transfers require a `FinancialAddress`. For a connected account’s own bank account, also create a `PayoutMethod`. Initiate GB Confirmation of Payee and acknowledge if needed. The intra-EU private preview requires Verification of Payee and acknowledgement of a partial match or mismatch (L68–L74, L164–L213, L343–L408).
- In the US USD private preview, add the bank account through a recipient `OutboundSetupIntent`. A Fedwire routing number is optional for wire support. Stripe describes automatic routing between FedWire and CHIPS (L31–L40, L242–L252, L410–L412, L469).

> [!warning] Contradiction
> The USD table estimates one business day for wire arrival, while the wire instructions describe typical same-business-day completion (L39, L440–L442). Neither guarantees delivery. The UK and EU examples include credentials on `pending` addresses with `livemode=false`. The provisioning instructions say to retrieve and share credentials to receive funds when the address becomes `active` (L112–L162).

On November 7, 2026, the US USD private-preview table listed `bank_accounts.wire` and the wire example used `2026-10-28.preview` (L31–L39, L440–L464). On December 29, 2026, the table listed `bank_accounts.fedwire` and the example used `2026-12-16.preview` (L31–L39, L440–L464). Both examples set `delivery_options.bank_account` to `wire`. Both captures retained optional Fedwire routing details, automatic FedWire or CHIPS routing and the differing timing estimates (L39, L242–L252, L442–L469 in each). The financial address example retained `2026-06-24.preview` (L76–L85 in each). The captures do not establish a runtime migration requirement.

Evidence — [[raw/stripe-treasury-connect-moving-money-out-of-outbound-transfers-2026-12-29|Transfer money between same-owner accounts, December 29]] · L31–L40 for USD recipient capabilities and arrival estimates, L215–L252 for US bank setup, L410–L469 for ACH and wire requests and routing.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Treasury for platforms guide documented Money Management v2 `OutboundTransfer` for moving funds from a financial account to another financial account or external bank account owned by the same entity. It directed transfers between financial accounts with different owners to `OutboundPayment` (L5–L11).

## Key takeaways and detail locators

- For transfers between financial accounts, the guide showed connected-account context and instructed platforms to omit `Stripe-Context` when both accounts belonged to the platform. The GBP, EUR and USD tables estimated immediate arrival for internal transfers (L13–L44). The transfer example used `2026-10-28.preview` (L46–L65).
- Outbound transfers required a `FinancialAddress`. Transfers to a connected account’s own bank account also required a `PayoutMethod`. The financial address example used `2026-06-24.preview`, with the address type selected according to the financial account’s country (L68–L87, L164–L168).
- The guide described financial addresses as initially `pending` while Stripe provisioned bank details. It instructed users to retrieve and share credentials to receive funds when the address became `active` (L162).

> [!warning] Contradiction
> The UK and EU example responses included credentials while the addresses were `pending` with `livemode=false` (L112–L160). Despite the presence of credentials, these examples did not establish readiness to receive funds or live availability. The provisioning instructions identified `active` as the point to retrieve and share credentials (L162).

- For GBP, the guide estimated immediate arrival through UK Faster Payments with `bank_accounts.local`. It instructed users to initiate Confirmation of Payee when creating the GB bank account, check its status and acknowledge if needed (L13–L20, L170–L213, L317–L341).
- The EUR and intra-EU private preview listed AT, BE, BG, HR, CY, EE, FI, FR, DE, GR, IE, IT, LV, LT, LU, MT, NL, PT, SK, SI and ES. The guide estimated one business day for SEPA transfers from a connected account’s financial account to its own Eurozone bank account with `bank_accounts.local` (L22–L29, L343–L345).
- The intra-EU flow required Verification of Payee through Recipient Verifications and acknowledgement of a partial match or mismatch. The `2026-10-28.preview` examples showed verification details and expiration, then passed the verification ID in the transfer request (L343–L408).
- The guide described `OutboundSetupIntent` for bank payout method setup in more than 50 countries. Its GB example used `usage_intent=payment` and `livemode=false`. The payout method showed `requires_action` for payments and `eligible` for transfers. This example did not establish live transfer eligibility or extend the regional previews (L254–L310).
- The USD private preview was limited to the US. The guide instructed users to add the US bank account through a recipient `OutboundSetupIntent`. ACH used `bank_accounts.local` with an estimated two to three business days. The table listed immediate instant delivery with `card`, but the USD transfer instructions covered only ACH and wire (L31–L40, L410–L469).
- US bank account setup allowed an optional Fedwire routing number. Wire used `bank_accounts.wire`, and the transfer example set `delivery_options.bank_account` to `wire`. Stripe described automatic routing between FedWire and CHIPS (L39, L215–L252, L440–L469).

> [!warning] Contradiction
> The USD table estimated wire arrival in one business day (L39), while the wire instructions described typical completion on the same business day (L440–L442). Neither estimate guaranteed delivery.

- The webhook list named `created`, `posted`, `returned`, `updated`, `failed` and `canceled` events without defining a complete transfer lifecycle or return window (L471–L480).

## Related

- [[stripe]]
- [[stripe-money-management-v2]]

## Raw Sources

- [[raw/stripe-treasury-connect-moving-money-out-of-outbound-transfers-2026-12-29|December 29, 2026 · Transfer money between same-owner accounts]]

- [[raw/stripe-treasury-connect-moving-money-out-of-outbound-transfers-2026-11-07|treasury/connect/moving-money/out-of/outbound-transfers · 2026-11-07]]
