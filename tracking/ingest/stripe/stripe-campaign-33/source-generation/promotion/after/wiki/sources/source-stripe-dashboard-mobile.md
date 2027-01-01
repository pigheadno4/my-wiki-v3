---
title: "Stripe Dashboard Mobile App"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/dashboard/mobile"
raw_files:
  - "stripe-dashboard-mobile-2026-11-07.md"
tags: [stripe, dashboard, mobile, payouts, tap-to-pay]
---

## November 2026 Stripe Dashboard mobile app

The November 7 [[stripe|Stripe]] guide describes the live-mode Dashboard app on iOS and Android, including connected accounts with full Stripe Dashboard access. Use an active account, two-factor authentication and a verified phone number. Support specialists and inactive accounts cannot sign in. The View only role cannot create payments, refunds or payouts. The guide lists in-app account creation on iOS. [App access and roles](../../raw/stripe-dashboard-mobile-2026-11-07.md#L17-L58)

### Payments and customer tasks

Both platforms list Tap to Pay, manual card entry and basic invoices. Check country support for contactless payments. Payment Links and QR codes, subscription management, and adding a card on file are labeled iOS-only in the capability lists. The later customer instructions mention adding a card without restating that platform label. iOS subscription creation uses existing products with recurring Prices, and cancellation of an active subscription can be immediate or at period end. An iOS Payment Link deactivates immediately without a confirmation prompt, and the app lets you reactivate it. The payment management procedures start from a successful payment for refunds and viewing or sending receipts. [Platform matrix](../../raw/stripe-dashboard-mobile-2026-11-07.md#L27-L48) · [Payment and subscription actions](../../raw/stripe-dashboard-mobile-2026-11-07.md#L112-L167) · [Customer instructions](../../raw/stripe-dashboard-mobile-2026-11-07.md#L183-L196)

### Balance and payout scope

Link the debit card or external account through the Web Dashboard. The app can initiate a standard payout with a positive balance. For Instant Payouts, use a supported linked destination and an account Stripe has verified as eligible. The guide says card funds are available for instant payout when the charge completes, while ACH or bank debit funds must first settle in Stripe. It describes settlement within 30 minutes as typical for eligible Instant Payouts. The standard first payout estimate is around seven days, with timing depending on country, industry and first-payout status. [Payout requirements and timing](../../raw/stripe-dashboard-mobile-2026-11-07.md#L169-L181)

Home charts estimate conversions into the default currency using sample exchange rates, so shown amounts can differ from the actual settled amounts. Financial Account tools include currency conversion where available. [Chart estimates](../../raw/stripe-dashboard-mobile-2026-11-07.md#L60-L74) · [Financial Account tools](../../raw/stripe-dashboard-mobile-2026-11-07.md#L198-L207)

## Related Pages

- [[source-stripe-dashboard-basics#November 2026 Stripe Web Dashboard basics]]
- [[source-stripe-terminal-tap-to-pay#Relevant Wiki Pages]]
- [[source-stripe-payouts-instant#Related Pages]]

## Raw Sources

- [[raw/stripe-dashboard-mobile-2026-11-07|Stripe Dashboard mobile app guide]]
