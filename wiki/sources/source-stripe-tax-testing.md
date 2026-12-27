---
title: "Stripe — Testing Stripe Tax"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/testing"
raw_files:
  - "stripe-tax-testing-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how to test automatic tax calculations in a sandbox, investigate zero-tax outcomes and verify that Stripe Tax recorded test transactions.

## Key takeaways and detail locators

- Sandbox tax settings were separate from live settings. Testing required at least one sandbox registration because Stripe Tax calculated tax only in registered jurisdictions. Sandbox registrations did not affect live calculations (L17–27).
- The guide cited some classes of digital goods in California as an example of a sales tax exemption. It recommended testing in states with fewer product-specific exemptions, such as Idaho or New Jersey (L25).
- For Dashboard tests, the guide instructed users to create an Invoice or Payment Link with **Use automatic tax calculation** turned on (L33–35).
- For Checkout Sessions, Subscriptions and Invoices API tests, the guide specified `automatic_tax[enabled]=true` and a customer address in a registered location. It directed custom Tax API users to a separate integration guide (L37–46).
- After a completed payment with automatic tax enabled, users could open the payment under **Transactions** and review **Tax calculation**. The **Taxability** field indicated whether tax was collected or explained why none applied. The example showed a missing registration for the tax location (L54–63).
- Payment details review was unavailable for tax transactions created through the Tax API. The **Tax Transactions** page covered all account tax transactions and provided breakdowns by jurisdiction and product (L52, L65–67).
- The guide directed users to confirm recording on **Tax Transactions** and select a location under **Locations** for filing and reporting data. Completed transactions could take up to 24 hours to appear in reports (L71).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-testing-2026-11-07|tax/testing · 2026-11-07]]
