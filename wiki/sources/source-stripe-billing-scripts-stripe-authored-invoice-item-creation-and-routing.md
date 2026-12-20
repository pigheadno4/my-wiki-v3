---
title: "Stripe-Authored Invoice Item Creation and Routing Scripts"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/stripe-authored/invoice-item-creation-and-routing"
raw_files:
  - "stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing-2026-11-07.md"
tags: [stripe, billing, scripts, invoice-items, prorations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes three prebuilt [[stripe-billing-scripts|Billing Scripts]] for Subscription invoice item creation and routing. Configure them under **Billing customizations → Invoice item creation and routing**. If a script returns an invalid result, throws or times out, the guide says Stripe uses standard functionality for the affected operation (raw lines 7–17, 27–35, 74–91 and 120–129).

## Separate invoice for metered items

The script needs no additional parameters. It splits mixed metered and licensed items by usage type and makes the licensed invoice the Subscription's latest invoice. The example splits USD 20 of licensed fees and USD 15 of metered usage into separate invoices (raw lines 19–54).

## Skip creating a partial period proration item

Skip credits and debits marked as prorations with a non-whole proration factor and a matching Product metadata key and value. Whole-number factors, including zero and negative whole numbers, stay invoiced. A credit associated with a debit suppressed in the same input is suppressed even if the credit would not match alone. Future credits for a previously suppressed debit are outside that association rule. This script checks Product metadata on the Product associated with a Price. Keys match exactly. Values ignore case and surrounding whitespace. The remaining items stay together on one invoice (raw lines 56–108).

## Remove zero-quantity metered items before creation

Skip metered credits and debits with exactly zero quantity. Licensed items and nonzero quantities, including negative quantities, remain. The script leaves existing invoice items and subscription quantities unchanged. With no metadata matcher, scope includes metered Prices, rate-card rates and custom-pricing-unit overage rates. The optional matcher limits suppression to matching Products associated with Prices, so rate-card and overage-rate items remain. It uses exact keys and case-insensitive, trimmed values (raw lines 110–151).

## Related Pages

- [[stripe-billing-scripts]] — Script families.
- [[source-stripe-billing-scripts-item-handling]] — Typed item handling and grouping.
- [[source-stripe-billing-scripts-configure]] — Dashboard configuration.
- [[stripe-subscriptions-prorations]] — Standard proration behavior.
- [[stripe-usage-based-billing]] — Usage billing and metered items.

## Raw Sources

- [[raw/stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing-2026-11-07|Stripe guide captured November 7, 2026]]
