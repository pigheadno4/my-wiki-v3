---
title: "Stripe Dashboard Mobile App"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/dashboard/mobile"
raw_files:
  - "stripe-dashboard-mobile-2026-12-29.md"
  - "stripe-dashboard-mobile-2026-11-07.md"
tags: [stripe, dashboard, mobile, payouts, tap-to-pay]
---

## December 29, 2026 · Stripe Dashboard mobile app

Stripe recommends the Terminal app for dedicated in-person payment collection with more payment methods and no exposure of broader business data. The Dashboard mobile app combines payment collection with live-mode business monitoring, customer management and payout initiation on iOS and Android.

- Use an active Stripe account with two-factor authentication and a verified phone number. Connected accounts need full Stripe Dashboard access. Support specialists cannot sign in, and View only users cannot create payments, refunds or payouts.
- Both platforms list Tap to Pay, manual card entry and basic invoice creation. Check country support for contactless payments. Payment Links, QR codes, subscription management and adding a card on file are listed for iOS only. Deactivating a Payment Link takes effect immediately without confirmation and can be reversed with **Activate**.

On November 7, 2026, the payment capability table led directly into Dashboard payment instructions (lines 112–134). On December 29, 2026, Stripe added a recommendation for the dedicated Terminal app between the table and those instructions (lines 83–106). The platform distinctions and payment prerequisites stayed the same. The capability and widget tables were reformatted without changing their listed features (November lines 27–54 and 99–110, December lines 27–33 and 78–81).

Evidence — [[raw/stripe-dashboard-mobile-2026-12-29|Stripe Dashboard mobile app, December 29]] · Use the mobile app and App capabilities, lines 17–37. Accept payments on mobile, lines 83–110. Payment Link deactivation, lines 129–133. Payout eligibility and timing, lines 142–154.

Related — [[stripe]] · [[stripe-dashboard]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-dashboard-mobile-2026-12-29|December 29, 2026 · Stripe Dashboard mobile app]]

- [[raw/stripe-dashboard-mobile-2026-11-07|Stripe Dashboard mobile app guide]]
