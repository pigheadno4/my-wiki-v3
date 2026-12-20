---
title: "November 2026 automatic invoice advancement"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/integration/automatic-advancement-collection"
raw_files:
  - "stripe-invoicing-integration-automatic-advancement-collection-2026-11-07.md"
tags: [stripe, invoicing, automation, collection]
---

## November 2026 automatic invoice advancement

The November 7, 2026 guide says invoices start in `draft` and must become `open` before accepting payment. Dashboard-created invoices have automatic advancement on by default. For invoices created through the API, the guide directs setting `auto_advance=true` to enable it. Only `draft` and `open` invoices can change the setting. `paid`, `void` and `uncollectible` invoices have it off (raw lines 5–31).

In the Dashboard invoice details menu, use **Turn on/off automatic reminders**. Invoices that charge the stored payment method instead show **Turn on/off automatic collection**. Both control automatic advancement. With `auto_advance=false`, the business manages transitions and when to send the invoice (raw lines 9–25 and 33–40).

### Collection features and the receipt exception

| Feature in the guide | Behavior with automatic advancement off |
| --- | --- |
| Invoice emails, email and charge retries, general reminders and 3D Secure reminders | Disabled |
| Automatic payment attempts on auto-charge invoices | Disabled |
| Automatic finalization of draft subscription invoices | Disabled |
| Stripe Automation | Disabled |
| Email receipts | Still configurable |

The feature table qualifies availability with advancement enabled by settings and describes automatic subscription-draft finalization after approximately one hour. For webhook-specific timing and exceptions, follow the separate subscription guide. The table describes automation, while the invoice's `collection_method` remains the separate collection control (raw lines 42–61).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-api-invoices-create#Automatic advancement and collection|Invoice Create defaults and collection controls]]
- [[source-stripe-subscriptions-webhooks#Invoice finalization and delivery|Webhook timing for finalization and delivery]]
- [Invoice lifecycle](https://docs.stripe.com/invoicing/overview.md#invoice-lifecycle) and [Stripe Automations](https://docs.stripe.com/billing/automations.md)

## Raw Sources

- [[raw/stripe-invoicing-integration-automatic-advancement-collection-2026-11-07|November 2026 automatic invoice advancement guide]]
