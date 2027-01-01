---
title: "Stripe — SEPA Direct Debit payments with Sources"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/sepa-debit"
raw_files:
  - "stripe-sources-sepa-debit-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented the legacy Sources integration for Stripe users in Europe and the United States accepting EUR-denominated SEPA Direct Debit payments from customers in SEPA countries. Stripe had deprecated the Sources API, planned to remove local payment method support and required existing SEPA Direct Debit integrations using Sources to migrate to the Payment Methods API. The guide linked to the migration and current integration guides without confirming that removal had occurred (L9–17).

## Key takeaways and detail locators

- The guide described a reusable, asynchronous debit initiated by the merchant. It listed a €10,000 limit per transaction and an additional €10,000 weekly limit for new users that increased with processing activity (L17–19).
- Before creating a Source, the merchant had to obtain mandate acceptance and display the standard authorization text with its company name near the confirmation button. The merchant had to share the resulting `sepa_debit[mandate_url]` on the confirmation page or by email (L21–33).
- Stripe recommended Stripe.js and the IBAN Element to keep bank details off the merchant’s server. A custom client form could call `stripe.createSource`. Merchants passing bank information through their servers had to safeguard it (L35–55).
- Custom creation used `type=sepa_debit`, `currency=eur`, the IBAN and the account holder’s full name. The owner address, including `country` and `line1`, was required only for IBAN country codes AD, PF, TF, GI, GB, GG, VA, IM, JE, MC, NC, BL, PM, SM, CH and WF. The guide listed creation errors separately (L43–73, L121–130).
- Creation moved no funds. After IBAN collection and mandate acceptance, the Source was immediately `chargeable` without further customer action. Attachment to a Customer was required for reuse. The attached-source example used both IDs to create a `pending` Charge (L115, L134–162).
- The integration needed webhooks for Source and Charge status notifications. A Charge could remain pending for up to 14 business days from creation, averaging around five. Stripe advised confirming the order after `charge.succeeded` and notifying the customer immediately on `charge.failed`. Waiting for success before fulfillment was optional. Country-specific test IBANs covered success, failure and immediate dispute after success (L166–181, L183–329, L331–333).
- An unconfirmed Charge moved from `pending` to `failed`. Stripe also marked the Source `failed` if it expected subsequent charges to fail. A charge rejected with `charge_exceeds_source_limit` because of rolling processing limits could be retried later (L333–337).
- Each debit required notice. The guide recommended at least 14 calendar days before payment creation unless the mandate specified shorter notice. Stripe’s mandate specified up to two calendar days in advance of future payments and allowed notification during charge creation. One notice could cover multiple dated debits of the same recurring amount. Required notice contents appear at L345–351 (L339–351).
- `mandate[notification_method]` defaulted to `none`, leaving notices entirely to the merchant, and could be changed later. At Charge creation, `email` triggered Stripe emails and `manual` triggered `source.mandate_notification` for the merchant to send the notice. The guidance on obtaining a creditor identifier from a financial institution in the country of the main office or residence applied only to EU businesses (L353–373).
- The guide used different starting points for dispute periods. Banks automatically honored disputes within eight weeks of the account debit. For the period beyond eight weeks from payment creation and up to 13 months, customers could dispute only debits they considered unauthorized. Stripe supplied the mandate automatically, but the bank could still grant a refund (L383–385).
- A bank could reclaim funds by dispute if it funded a successful Charge and subsequently could not debit the account. Stripe sent `charge.dispute.created` and deducted the disputed amount plus a fee based on default settlement currency. Disputes were final with no appeal. Agreed repayment required a new payment (L181, L387–401).
- Refund requests had to be submitted within 180 days of the original charge. Partial refunds required the API because the Dashboard did not support them. Full or partial refunds requested while payment was pending proceeded only on `succeeded` and were canceled on `failed` (L405–413).
- Refund processing typically took three to four business days. The guide advised immediately telling customers that arrival could take up to five business days. A merchant refund and a bank dispute could produce duplicate credits (L411, L415–419).

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-sepa-debit-2026-11-07|sources/sepa-debit · 2026-11-07]]
