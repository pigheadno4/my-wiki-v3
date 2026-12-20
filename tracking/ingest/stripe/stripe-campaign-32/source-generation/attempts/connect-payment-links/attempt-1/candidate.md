---
title: "Connect Payment Links"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/payment-links"
raw_files:
  - "stripe-connect-payment-links-2026-11-07.md"
tags: [stripe, connect, payment-links, application-fees]
---

## November 2026 Connect Payment Links

The November 7, 2026 [[stripe|Stripe]] guide describes Payment Links for connected accounts and optional application fees. Its all-charge-types description includes a Dashboard path for separate charges and transfers. The Payment Links API cannot create that flow.

### Charge creation and settlement

- **Direct.** Use the connected account’s Dashboard context. Through the API, create the Product, Price and Payment Link authenticated as the connected account, shown with `Stripe-Account` in the request example.
- **Destination.** Create the Product, Price and link on the platform and set `transfer_data[destination]` to the connected account. The platform receives the charge and automatically transfers funds less the application fee. In the example without `on_behalf_of`, the platform is merchant of record. Set `on_behalf_of` to make the connected account the settlement merchant and affect statement descriptor, address/phone, settlement currency and branding.
- **Separate charges and transfers.** Leave **Split the payment with a connected account** unchecked when creating the Dashboard link. After payment, manually send funds from the connected account details page. Reduce the transfer by any fee the platform retains. Funds do not automatically transfer through this flow.

See [direct and destination](../../raw/stripe-connect-payment-links-2026-11-07.md#L13-L98), [the separate-transfer branch](../../raw/stripe-connect-payment-links-2026-11-07.md#L100-L116) and [[source-stripe-connect-charges#Direct and indirect charges|Connect charge types]].

### Application fees and branding

In the Dashboard, a single payment uses a fixed fee for each payment from the same link, independent of quantity, discounts or taxes. Recurring transactions apply a percentage of the full transaction. Through the Payment Links API, a link with only one-time prices supports fixed `application_fee_amount`. A link with a recurring price can use `application_fee_percent` between 0 and 100 with at most two decimal places. See [the application fee settings](../../raw/stripe-connect-payment-links-2026-11-07.md#L186-L234).

The Payment Links guide’s direct-charge explanation shows Stripe fees deducted from the connected balance and the application fee transferred to the platform. Its linked [[source-stripe-connect-accounts-v2-connected-account-configuration#November 2026 Connect direct charge fee payer behavior|direct-charge fee responsibility guide]] is broader and distinguishes connected-account and platform processing-fee payer configurations. The inline description does not make the connected balance a universal fee payer.

Direct and destination-with-`on_behalf_of` links use connected-account branding. Destination without `on_behalf_of` uses platform branding. The platform and connected accounts with full Dashboard access can use Branding settings. For accounts without full Dashboard access, the platform can set the connected Account’s `settings.branding` through Account Update. See [branding controls](../../raw/stripe-connect-payment-links-2026-11-07.md#L235-L253).

### Fulfillment boundary

The signed Ruby webhook fixture checks JSON and signature and returns HTTP 400 on either error. It forwards `checkout.session.completed` with `event['account']` to a placeholder handler. See [the signed completion fixture](../../raw/stripe-connect-payment-links-2026-11-07.md#L118-L184). The fixture does not implement delayed-payment confirmation or show a completed order. Use [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods|the separate Checkout fulfillment route]] for payment-method timing. The capture shows no live transaction or transfer.

## Related Pages

- [[stripe-payment-links#Key Constraints|Payment Links constraints]]
- [[source-stripe-connect-charges#Direct and indirect charges|Connect direct and indirect charges]]

## Raw Sources

- [[raw/stripe-connect-payment-links-2026-11-07|Create payment links with Connect (2026-11-07)]]
