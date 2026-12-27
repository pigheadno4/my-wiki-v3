---
title: "Stripe — Automatically collect tax on Payment Links"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/payment-links"
raw_files:
  - "stripe-tax-payment-links-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how to enable automatic tax calculation and collection on new or existing Payment Links through the Dashboard or API, configure business tax ID collection and check verification results.

## Key takeaways and detail locators

- The guide called for complete Stripe Tax settings and an active tax registration in the customer’s jurisdiction. Without a registration there, the calculation returned zero tax (L13, L19).
- For digital products, the guide separately described Managed Payments as a merchant of record option for transferring sales tax, VAT or GST liability to Stripe (L15–17).
- In the Dashboard, merchants selected **Collect tax automatically** when creating or editing a link. When editing, they could also select **Collect customers’ addresses** to improve accuracy and then save with **Update link**. The Payment Links API examples sent `automatic_tax[enabled]=true` in the request body for both creation and update (L21–57).
- Under **Advanced options**, merchants could allow business customers to provide tax IDs or require them in supported countries. On API creation or update, `tax_id_collection[enabled]=true` allowed optional entry. The `tax_id_collection[required]` setting defaulted to `never`. With `if_supported`, customers in supported countries had to provide an ID before completing payment. Customers in unsupported countries could still pay without one (L59–89).
- The guide limited Dashboard verification results to IDs saved to an existing Customer. Customer **Details** showed pending, verified, unverified or unavailable status and any returned registration information. Default one-time links normally used guests, whose collected IDs were unavailable on the Customers page. Subscription links and links that saved payment details created new Customers. The guide left verification visibility for those new Customers unclear (L91–104).
- Stripe Tax used product and price information for tax codes and tax behavior, falling back to Tax Settings defaults when these were not explicitly configured (L106–110).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-payment-links-2026-11-07|tax/payment-links · 2026-11-07]]
