---
title: "Stripe — SCA migration guide for Connect platforms"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/strong-customer-authentication/connect-platforms"
raw_files:
  - "stripe-strong-customer-authentication-connect-platforms-2026-11-07.md"
tags: [stripe, 3d-secure]
---

## Overview

The November 7, 2026 capture described how Connect platforms could identify charges affected by Strong Customer Authentication (SCA), migrate to Checkout or Payment Intents, and coordinate changes with connected accounts.

## Key takeaways and detail locators

- The introduction described EEA businesses accepting online payments from customers located in the EEA. The suggested communication to connected accounts instead referred to the business and the cardholder’s bank both being in the EEA. The guide dated SCA to September 14, 2019 and warned that banks might decline noncompliant transactions. (L9, L67)
- The guide called for updates for direct charges on EEA connected accounts and destination charges with `on_behalf_of` identifying an EEA connected account. For separate charges and transfers, either an EEA platform or `on_behalf_of` identifying an EEA connected account triggered the update guidance. (L11–15)
- Stripe recommended hosted Checkout when its features met the platform’s needs, including subscriptions, direct charges and destination charges. For custom payments, it recommended Payment Intents because the legacy Charges API was not SCA-ready. The guide linked separate [Checkout migration](https://docs.stripe.com/payments/checkout/migration.md) and [Payment Intents migration](https://docs.stripe.com/payments/payment-intents/migration.md) instructions. (L21–23, L57)
- The guide said `transfer_data[destination]` and `transfer_data[amount]` had replaced `destination`, `destination[account]` and `destination[amount]` in both APIs. Its comparison table retained the older Charges parameters as migration examples. It mapped `application_fee` to `application_fee_amount` for Payment Intents. (L29–37)
- For Payment Intents, a platform remaining merchant of record could set `transfer_data[destination]` to transfer funds after payment. To make the connected account the settlement merchant, the table specified `on_behalf_of` alone without a separate transfer, or both parameters set to that account’s ID with a transfer. Partial transfers used `transfer_data[amount]`. (L33–37)
- Checkout and Payment Intents used Radar rules for dynamic 3D Secure. Platform rules applied only to payments created on the platform account. Direct payments used the connected account’s rules. Stripe advised testing successful and unsuccessful authentication with 3D Secure test cards. (L39–41, L59)
- The guide required authentication when saving a card to obtain permission and qualify for later off-session exemptions. Cloning a saved payment method to a connected account also shared permission without requiring fresh authentication for that reuse. A subsequent off-session payment could still require the customer to return and authenticate again. (L19, L45–47)
- Connected accounts generally needed no additional work after the platform migrated. A platform offering its own payments API could require account changes. In the subscription example, both the platform API and Stripe API had to be SCA-ready. (L49–53)
- Stripe advised communicating the impact, readiness timeline and any required actions even when connected accounts needed no changes. Platforms choosing against migration were advised to contact accounts with significant European customer business so they could switch solutions before experiencing declines. (L63–77)

## Related

- [[stripe]]
- [[stripe-3d-secure]]

## Raw Sources

- [[raw/stripe-strong-customer-authentication-connect-platforms-2026-11-07|strong-customer-authentication/connect-platforms · 2026-11-07]]
