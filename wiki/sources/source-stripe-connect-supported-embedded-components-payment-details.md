---
title: "November 2026 Connect embedded payment details"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/payment-details"
raw_files:
  - "stripe-connect-supported-embedded-components-payment-details-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-payment-details-2026-11-07.md"
tags: [stripe, connect, embedded-components, payments]
---

## December 29, 2026 · Payment details

Stripe’s `payment-details` component opens the Payments detail overlay from a platform’s own UI. Connected accounts see full direct charge details and can refund, manage disputes or capture payments when the platform enables the corresponding capabilities.

For destination charges and separate charges and transfers, pass the associated charge ID belonging to the connected account. Ordinarily only limited transfer information appears. For destination charges with `on_behalf_of` set to that account, enable `destination_on_behalf_of_charge_management` in v1 or `manage_destination_on_behalf_of_charges` in private-preview v2, plus the relevant refund and dispute permissions. Both examples leave destination management off. Enabling it removes charge-status and payment-method filters and some export columns.

- Component refunds automatically reverse destination transfers and leave application fees unrefunded for every charge type. Stripe debits the platform for destination dispute amounts and fees regardless of `on_behalf_of`.
- The platform can reverse immediately on acceptance. If challenging, wait and reverse only on loss. After an early reversal and a win, insufficient platform funds or cross-border restrictions can prevent repayment.

> [!warning] Contradiction
> The November 2026 wiki chapter reports that the configuration migration guide ruled out connected-account refund and dispute management for all indirect charges regardless of settings. The December Payment details guide explicitly documents an exception for destination charges with `on_behalf_of` set to the connected account and the required permissions. This evidence establishes the component instructions only.

On 2026-11-07 the guide used per-component `features` for Account Sessions (lines 21–31, 51–67). On 2026-12-29 it labels that path v1 and adds private-preview v2 with session-wide `scopes` (lines 21–62, 81–111). The v1 account placeholder changed only in the example. Both captures retain the connected-account charge ID rule and refund and dispute consequences (2026-11-07 lines 49, 69–93 and 2026-12-29 lines 79, 113–137).

Evidence — [[raw/stripe-connect-supported-embedded-components-payment-details-2026-12-29|Payment details, December 29]] · 2026-12-29 lines 13–19, 21–62, 64–79, 81–111, 113–137 and 139–157

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect embedded payment details

[[stripe|Stripe]] Payment Details opens the same overlay as selecting a row in Payments. Enable `components.payment_details` in the connected account’s Account Session. The example enables refund management, dispute management and capture while leaving destination management off. The preview demo differs from production. The guide gives connected Custom accounts without Stripe Dashboard access as a production example that needs no user authentication. [Overlay, demo and session](../../raw/stripe-connect-supported-embedded-components-payment-details-2026-11-07.md#L5-L34)

Direct charges show complete details and allow enabled refund, dispute and capture actions. Ordinary destination charges and separate charges and transfers show limited details from the associated transfer. Pass the associated charge ID belonging to the connected account for these indirect charge types, since the PaymentIntent exists on the platform. In JavaScript use `setPayment` and register `setOnClose` to enable dismissal. React requires both `payment` and `onClose`. Omitting the payment ID renders nothing. The capture gives no invalid-ID error contract. [Charge type and identifier](../../raw/stripe-connect-supported-embedded-components-payment-details-2026-11-07.md#L13-L17) · [Render and dismiss](../../raw/stripe-connect-supported-embedded-components-payment-details-2026-11-07.md#L36-L49) · [JS and React parameters](../../raw/stripe-connect-supported-embedded-components-payment-details-2026-11-07.md#L95-L113)

For a destination charge with `on_behalf_of` set to the connected account, enable `destination_on_behalf_of_charge_management` to present it. Also enable `refund_management` for refunds or `dispute_management` for submitting or updating evidence, countering or accepting disputes. With destination charge management enabled, charge-status and payment-method filters and some export columns are unavailable. The separate [[source-stripe-connect-charges#November 2026 supported Connect configuration migration|configuration migration guide]] broadly says connected accounts cannot manage refunds or disputes for indirect charges regardless of settings. The captures leave the overlap unresolved. [Overlay feature gates](../../raw/stripe-connect-supported-embedded-components-payment-details-2026-11-07.md#L51-L67) · [Migration guide scope](../../raw/stripe-connect-configuration-migration-guide-2026-11-07.md#L9-L21)

The overlay automatically reverses the associated transfer when refunding a destination charge. It leaves application fees unrefunded for every charge type. For disputes Stripe debits the platform for amounts and fees on destination charges with or without `on_behalf_of`. The platform can reverse the transfer immediately if it accepts the dispute, or wait for the outcome if it challenges and reverse only on loss. Repaying a connected account after an early reversal and a later win can fail for insufficient platform balance or cross-border restrictions. With `debit_negative_balances=true` and a negative connected account balance, Stripe attempts a debit from the connected account’s external account. The capture provides no observed refund or dispute outcome. [Refund behavior](../../raw/stripe-connect-supported-embedded-components-payment-details-2026-11-07.md#L69-L73) · [Dispute and reversal rules](../../raw/stripe-connect-supported-embedded-components-payment-details-2026-11-07.md#L75-L93)

## Related Pages

- [[source-stripe-api-account-sessions#Session lifecycle]]
- [[source-stripe-connect-disputes#Transfer reversal timing and destination workflows]]
- [[source-stripe-connect-charges#Direct and indirect charges]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-payment-details-2026-12-29|December 29, 2026 · Payment details]]

- [[raw/stripe-connect-supported-embedded-components-payment-details-2026-11-07|Connect embedded Payment Details]]
