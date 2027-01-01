---
title: "November 2026 Stripe Hosted Invoice Page"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/hosted-invoice-page"
raw_files:
  - "stripe-invoicing-hosted-invoice-page-2026-12-29.md"
  - "stripe-invoicing-hosted-invoice-page-2026-11-07.md"
tags: [stripe, invoicing, hosted-invoice-page, payment-methods]
---

## December 29, 2026 · Hosted invoice page

Stripe hosts a private invoice page where customers can review the invoice, pay and download invoice and receipt PDFs. Draft invoices reflect business name changes, but finalization fixes the name on that invoice.

- Update Public business information to change the business name, support email or support address. Stripe uses the business address if no support address is set. The page customization list includes brand color and icon.
- A customer can use their default payment method even if the invoice configuration omits it. Before saving reusable payment methods, check applicable consent requirements.

> [!warning] Contradiction
> Under `offer`, the guide says integrations using card installments lack the consent checkbox and do not save the method. The overrides section says Stripe always saves a reusable method when installments are enabled on the invoice and by the customer. The guide does not resolve precedence (lines 85–88 and 129–137).

November 7, 2026 listed brand color, logo and icon. December 29, 2026 retains brand color and icon but drops logo from the list, without establishing a rendering change (November lines 54–62, December lines 54–61). Both describe public contact information. December adds the support address fallback and explains when the invoice business name becomes fixed (November lines 148–150, December lines 147–151).

Evidence — [[raw/stripe-invoicing-hosted-invoice-page-2026-12-29|Hosted invoice page, December 29]] · Page customization, lines 54–61. Public support information, lines 147–151.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe Hosted Invoice Page

The November 7, 2026 guide describes a private invoice URL for checking invoice details and status, paying with enabled methods, and downloading invoice and receipt PDFs (raw lines 5–18).

### URL generation, expiry and recovery

The unique URL expires 30 days after the due date, or 30 days after finalization if there is no due date, with a maximum 120-day expiration window. The guide separately guarantees at least ten days of validity for URLs shown in Dashboard or retrieved through the API. Expired links normally redirect with HTTP 302. Associated recipients of an invoice sent through Dashboard or API can enter their email address to get a fresh copy of the original email with working links. The general expiration page provides the business's contact information (raw lines 20–36).

A non-browser request for an expired PDF returns HTTP 400 with `URL expired` when Stripe identifies the client. Re-fetch the Invoice or Credit Note resource for a working PDF URL (raw lines 38–40).

When configured, the link appears in invoice email, the PDF footer and the Invoice response's `hosted_invoice_url`. The Dashboard can send it or provide it for manual sharing. This guide lists Dashboard customization for brand color, logo and icon. The separate [[source-stripe-invoicing-customize#November 2026 Stripe invoice customization|invoice customization guide]] marks Logo as **No** for the Hosted Invoice Page in its account branding surface table. The two captures leave actual logo rendering unresolved (Hosted raw lines 54–62 and Customize raw lines 42–47). The Hosted guide also allows default or per-invoice payment methods. A customer's default payment method can remain usable on the page even when absent from the invoice's method configuration (raw lines 42–70).

### One-time payment method saving and redisplay

| Configuration | One-time save and redisplay |
| --- | --- |
| Offer | Ask with a checkbox. Save only on consent and set `allow_redisplay=always` if selected or `limited` otherwise. The guide calls this the default for new accounts created after May 30, 2025. |
| Never | Do not save. The guide specifies `allow_redisplay=limited`. |
| Always | Save without asking in the page. The guide specifies `allow_redisplay=limited` and flags the need to check applicable consent rules. |

For one-off invoices, the separate [[source-stripe-invoicing-ach-direct-debit#November 2026 invoicing with ACH Direct Debit|ACH invoicing guide]] describes automatically saving bank information after payment through an invoice link. The Hosted guide describes the configurable modes above and the Offer checkbox default for the stated new accounts. The two captures leave how those statements interact for ACH unresolved (ACH raw line 16 and Hosted raw lines 72–94).

Dashboard controls saving and whether to ask customers. On connected Accounts v1, Create or Update accepts `settings.invoices.hosted_payment_method_save` of `offer`, `never` or `always`. The guide lists cards, Link, pre-authorized debit, BECS, Bacs, SEPA and ACH Direct Debit as reusable saveable types. Returning customers are shown only saved Card, Link, ACH Direct Debit or SEPA Debit methods with `allow_redisplay=always` (raw lines 72–128).

### Reusable-method overrides

For an attached subscription, the guide says the payment method is saved only if the customer lacks a default invoice payment method. It says saving always occurs when a customer schedules an eligible payment or the attached PaymentIntent has `setup_future_usage` of `off_session` or `on_session`. Deprecated Sources lacks the Offer consent checkbox and does not save under Offer (raw lines 130–138).

> [!warning] Contradiction
> Offer says integrations using card installments suppress the consent checkbox and the method is not saved in that configuration. Overrides separately says the reusable method is always saved when installments are enabled on the invoice and by the customer. The guide leaves precedence across those configurations unresolved (raw lines 84–89 and 130–138).

The guide also describes IP-based presentment currency with Adaptive Pricing, an option to enable partial payments, and public support details on invoices (raw lines 140–150).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-invoicing-link#Hosted URL and Invoice Status|Hosted URL and invoice state]]
- [[source-stripe-api-accounts-update#March 2025 Basil Hosted Invoice Page payment method saving|Basil connected-account saving field]]
- [Invoice payment methods](https://docs.stripe.com/invoicing/payment-methods.md) and [scheduled invoice payments](https://docs.stripe.com/invoicing/hosted-invoice-page/scheduled-payments.md)

## Raw Sources

- [[raw/stripe-invoicing-hosted-invoice-page-2026-12-29|December 29, 2026 · Hosted invoice page]]

- [[raw/stripe-invoicing-hosted-invoice-page-2026-11-07|November 2026 Stripe Hosted Invoice Page guide]]
