---
title: "Stripe — Salesforce B2C Commerce Shopfront cartridge component overview"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/component-overview"
raw_files:
  - "stripe-use-stripe-apps-salesforce-commerce-cloud-component-overview-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 snapshot described how the Stripe cartridge for Salesforce B2C Commerce Shopfront reference architecture used the Payment Element and Stripe.js to tokenize payment data and process storefront payments. It also documented configurable address verification failures and storefront compatibility.

## Key takeaways and detail locators

- Stripe.js tokenized payment information directly between the customer’s browser and Stripe. Commerce Cloud servers never received unmasked card data, and Commerce Cloud did not store it. Card data retrieved from Stripe was masked, tokenized, or both. (L9–L15, L31–L33)
- At checkout, the cartridge created a PaymentIntent for each new card or alternate payment method the customer entered. A PaymentIntent worked with Stripe.js on authentication and could produce at most one successful charge. (L11–L19)
- A successfully created and submitted Basket generated a Stripe Charge against a Stripe payment source. Business Manager configuration determined whether the system authorized or captured the payment. (L21)
- Site administrators could select address verification (AVS) statuses that would automatically fail an order. If the charge returned a selected status for either `address_line1_check` or `address_zip_check`, the order failed and the charge was reversed. These settings could also be managed in the Stripe Dashboard. (L23–L25)
- The guide reported availability since Commerce Cloud Platform Release 16.8, SFRA version 4.4. It described installation on storefronts that support both controller and SFRA SiteGenesis implementations. (L27–L29)

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-commerce-cloud-component-overview-2026-11-07|use-stripe-apps/salesforce-commerce-cloud/component-overview · 2026-11-07]]
