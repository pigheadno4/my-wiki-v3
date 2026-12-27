---
title: "Stripe — Testing the Salesforce B2C Commerce Cloud SFRA integration"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/testing"
raw_files:
  - "stripe-use-stripe-apps-salesforce-commerce-cloud-testing-2026-11-07.md"
tags: [stripe, salesforce-commerce]
---

## Overview

The November 7, 2026 guide described how to test storefront checkout in a Salesforce B2C Commerce Cloud sandbox after installing and integrating the Stripe cartridge. It covered standard credit card checkout and the Payment Request Button in Chrome.

## Key takeaways and detail locators

- The guide required both the test secret key and the test publishable key for test cards. Real card numbers could not be used with test keys. It advised monitoring and testing the integration in the Stripe Dashboard before switching both keys to go live (L9–L13).
- Both checkout examples allowed guest or signed-in checkout and called for a shipping address and shipping method before proceeding to payment (L17–L23, L37–L43).
- For standard checkout, the tester supplied billing and contact details, selected **Credit card**, entered test data and clicked **Next: Place Order**. A successful test transaction opened the confirmation page (L25–L31).
- The Payment Request Button example required at least one saved address and one credit card in Chrome. The tester clicked **Pay now**, entered payment information in the dialog, clicked **Pay**, entered a CVC and clicked **Confirm**. This returned the tester to the final checkout page, where **Place Order** opened the confirmation page (L35–L57).
- The standard example paired `4242424242424242` with any CVV and expiration date. The Chrome example allowed any CVC. These instructions were specific to the examples and did not establish what validation the integration performed (L25, L51).

## Related

- [[stripe]]
- [[stripe-salesforce-commerce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-commerce-cloud-testing-2026-11-07|use-stripe-apps/salesforce-commerce-cloud/testing · 2026-11-07]]
