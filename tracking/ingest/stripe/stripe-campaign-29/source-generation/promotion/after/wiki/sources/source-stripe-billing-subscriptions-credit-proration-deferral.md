---
title: "Stripe — Defer Credit Prorations"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/credit-proration-deferral"
raw_files:
  - "stripe-billing-subscriptions-credit-proration-deferral-2026-11-07.md"
tags: [stripe, billing, subscriptions, prorations, public-preview]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture describes an account-level **public preview** that can keep a credit proration pending until the corresponding debit is paid. The setting applies to subscriptions created on the account and requires no API integration changes. The captured workflow leaves preview access and treatment of other original-invoice statuses open (raw lines 9–27).

## Account setting and credit timing

In Dashboard **Settings → Billing → Subscriptions and emails**, set **Manage subscription credit prorations → Deferral behavior**. Enable it in a sandbox to test it. The setting controls newly created subscription-generated credit proration invoice items according to the source Subscription’s `collection_method` (raw lines 15 and 25–46).

| Setting | Coverage |
| --- | --- |
| **Never deferred** (default) | Credit proration items are not deferred, even when the debit invoice is unpaid. |
| **Deferred for charge automatically** | Defers credit proration items from `charge_automatically` subscriptions. Items from `send_invoice` subscriptions are outside this setting. |
| **Always deferred** | Applies to subscription-generated credit proration items regardless of collection method. |

Covered items carry `invoicing_rules` type `defer_until_credited_items_resolved`. The guide distinguishes three states. If the debit is still pending and uninvoiced, the debit and credit are swept onto the same invoice. If the debit is invoiced and unpaid, the credit stays pending until the debit is paid. If the debit is paid, the credit is eligible for the next invoice. The rule name and the guide’s reference to a “resolved state” leave the behavior of void and uncollectible invoices unspecified (raw lines 13–23).

- [[raw/stripe-changelog-endive-2026-09-30-invoicing-rules-for-invoice-items-2026-11-07]] — 2026-09-30.endive reference. Dated Invoice Item invoicing rules and credit timing.

## Inspect or release the credit

The API response shows the gate in `invoicing_rules` and the related invoice and debit lines in `proration_details.credited_items`. To release the credit before payment, clear the rules on the **pending invoice item while it remains unattached**. The item then reports `invoicing_rules: []` and becomes eligible for the next invoice (raw lines 48–75).

- [[source-stripe-subscriptions-invoices#September 2026 Endive Invoice Item invoicing rules clearing]] — 2026-09-30.endive reference. Dated Invoice Item Update clearing and separate deferred credit behavior.

## Unpaid invoices, cancellation and disabling

An update while the original invoice is unpaid can leave the customer with two outstanding invoices. In the described case, the new invoice contains only the debit. Paying the original invoice releases the credit for the next invoice rather than applying it immediately to the updated invoice. Cancellation before debit payment can leave the deferred credit uninvoiced. The guide describes creating an invoice manually to pick up released credit items. Disabling the account setting stops deferral for newly created credits only. Previously tagged pending credits remain deferred until the debit is paid (raw lines 77–96).

## Related Pages

- [[stripe-subscriptions-prorations#Unpaid invoice edge case]] — general proration controls and the preview deferral boundary.
- [[source-stripe-subscriptions-prorations#Unpaid invoices]] — the general guide’s separate `proration_behavior=none` route.
- [[source-stripe-subscriptions-invoices#Update an Invoice Item]] — Invoice Item update reference.
- [[source-stripe-api-invoiceitems-object]] — Invoice Item rule and attribution fields.

## Raw Sources

- [[raw/stripe-billing-subscriptions-credit-proration-deferral-2026-11-07|Stripe guide captured November 7, 2026]]
