---
title: "Stripe Dashboard Linked External Accounts"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/linked-external-accounts"
raw_files:
  - "stripe-get-started-account-linked-external-accounts-2026-11-07.md"
tags: [stripe, dashboard, bank-accounts, financial-connections]
---

## November 2026 Stripe linked external accounts

Linking an external bank account from the merchant Dashboard grants Stripe consented read access. Payout destinations receive money and are administered separately in Payout settings. Stripe can use linked account and routing information to verify an account for payouts.

The guide also describes linked data use for risk and reserve reviews, Issuing underwriting and ongoing credit-limit adjustment, and Capital eligibility and loan offers. Available data and retrieval frequency depend on the account, permissions and Stripe products.

### Link, manage sharing or remove an account

Under **Linked external accounts**, choose **Add account**, or follow the **Link bank account** prompt. Choose the provider, authenticate, select account types and confirm. The settings page shows linked accounts and lets you enable or disable sharing for individual products. Opting out might affect eligibility.

Use the account’s overflow menu and **Remove account** to stop Stripe obtaining new data from that connection. Payouts use the separately configured payout destination and are unaffected by this removal. Unlinking can affect Issuing card use or eligibility for products such as Issuing and Capital. Stripe may request financial statements or other evidence. The capture routes retention to the Privacy Policy and supplies no retention period or deletion-on-unlink rule.

## Related Pages

- [[stripe]]
- [[source-stripe-payouts#Bank accounts and currencies]]
- [[source-stripe-financial-connections-fundamentals#November 2026 Financial Connections integration fundamentals]]

## Raw Sources

- [[raw/stripe-get-started-account-linked-external-accounts-2026-11-07|November 2026 capture]]
