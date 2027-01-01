---
title: "Stripe Checkout: Email Receipts and Paid Invoices"
type: source
date_ingested: 2026-04-20
date_updated: 2026-12-02
original_format: webpage
raw_files:
  - "stripe-changelog-basil-2025-07-30-checkout-payment-link-invoice-rendering-templates-2026-11-07.md"
  - "stripe-checkout-receipts-2025.md"
tags: [stripe, checkout, receipts, invoices, invoice-creation, email, localization]
---

## Summary

Guide for sending email receipts and paid invoices from Stripe Checkout. Covers automated receipt setup, customization, paid invoice generation (`invoice_creation`), the `invoice_data` customization hash, delayed PM behavior, and receipt/invoice localization logic.

## Key Takeaways

- **Receipts**: Dashboard → Customer emails → Successful payments toggle; only sent on successful payment; customized via Branding + Public details settings
- **`payment_intent_data.description`**: custom text on receipt (goods description, auth code, cancellation policy)
- **Receipts from Charge**: receipt data comes from `Charge` object — to update post-charge, update Charge directly (not PaymentIntent)
- **Paid invoices**: `invoice_creation: { enabled: true }` on session create; one-time payments only (subscriptions auto-generate); **priced separately** from Invoicing product
- **Prerequisites for invoices**: "Successful payments" email toggle must be on; incompatible with `payment_intent_data.capture_method: 'manual'`
- **Delayed PMs**: invoices sent after payment succeeds (not on session completion) — later delivery for ACH, Bacs, etc.
- **`invoice.paid` event**: programmatic access to invoice after payment

## Receipt Customization

| Option | Where to configure |
| --- | --- |
| Logo, colors | Dashboard → Branding settings (logo max 512KB, 128×128px min, JPG/PNG/GIF) |
| Contact info, website | Dashboard → Public details settings |
| Custom text on receipt | `payment_intent_data.description` on session create |

## Invoice Creation

```js
stripe.checkout.sessions.create({
  mode: 'payment',
  invoice_creation: {
    enabled: true,
    invoice_data: {
      description: 'Invoice for Product X',
      metadata: { order: 'order-xyz' },
      account_tax_ids: ['DE123456789'],
      custom_fields: [{ name: 'Purchase Order', value: 'PO-XYZ' }],
      rendering_options: { amount_tax_display: 'include_inclusive_tax' },
      footer: 'B2B Inc.',
    },
  },
  ...
})
```

`invoice_data` fields: `description`, `metadata`, `account_tax_ids`, `custom_fields`, `rendering_options`, `footer`.

- [[source-stripe-api-invoice-rendering-template-object]] — Separate Invoice rendering template object and versioning.

### July 2025 Basil post-payment invoice rendering templates

The July 30, 2025 Basil changelog adds `invoice_creation.invoice_data.rendering_options.template` for applying an [[source-stripe-api-invoice-rendering-template-object|Invoice Rendering Template]] to a post-payment invoice. The REST row lists [[source-stripe-api-checkout-sessions-create|Checkout Session Create]], [[source-stripe-api-payment-link-create#Line items, currency and fees|ordinary Payment Link Create]] and [[source-stripe-payment-links#Update an existing Payment Link|Payment Link Update]] as request paths. It also lists the Checkout Session and Payment Link objects for readback. The direct header is `Stripe-Version: 2025-07-30.basil`. The note gives no template precedence, value validation or issuance fixture. (Changelog raw lines 7–21 and 63–72.)

Ruby, Python, Java and Node.js list changes for all three request and both object bindings. Go and .NET list the object and Create-linked bindings, with no separate Update binding row. PHP lists no binding change, separately from its upgrade instructions. (Changelog raw lines 23–61 and 98–105.)

## Localization Priority

1. `Account.defaults.locales` (Accounts v2) or `Customer.preferred_locales` (Customers v1)
2. Dashboard language setting (if customer set but no preferred locales)
3. Browser locale of user opening the Checkout Session URL (if no customer set)

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page
- [[source-stripe-checkout-fulfillment]] — Post-payment fulfillment guide

## Raw Sources

- [[raw/stripe-changelog-basil-2025-07-30-checkout-payment-link-invoice-rendering-templates-2026-11-07|July 30, 2025 Basil post-payment invoice rendering templates changelog]]
- [[stripe-checkout-receipts-2025]] — Email receipts: automatic setup, branding, custom text, paid invoice creation, invoice_data, delayed PMs, localization (3 CDN images)
