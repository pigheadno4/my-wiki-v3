---
title: "Stripe: eftpos Australia"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/eftpos-australia"
raw_files:
  - "stripe-payments-eftpos-australia-2026-12-29.md"
  - "stripe-payments-eftpos-australia-2026-11-07.md"
  - "stripe-eftpos-australia-2025.md"
tags: [stripe, eftpos, australia, local-card-network, least-cost-routing, debit, disclosure, apple-pay]
---

## December 29, 2026 · eftpos Australia

The December 29, 2026 eftpos Apple Pay guide labels `automatic_async` as the default for PaymentIntent `capture_method`. The optional `payment_method_options.card.capture_method` still lists `automatic` as its default.

Both fields allow `automatic_async` and `automatic`. When a customer chooses eftpos on a co-branded card in Apple Pay, the token can route only over eftpos. Manual capture always fails because the token cannot fall back to Visa or Mastercard. If other card payments require manual capture, set `capture_method` to `manual` in the Payment Element configuration before rendering to hide eftpos Apple Pay. Adding `payment_method_options.card.capture_method` set to `manual` after rendering can leave eftpos Apple Pay selectable and cause failure at confirmation.

On November 7, 2026, the guide labeled `automatic` as the default for both PaymentIntent `capture_method` and the optional `payment_method_options.card.capture_method` (line 175). On December 29, 2026, only the PaymentIntent default label changed to `automatic_async` (line 175). Both captures allow both automatic values and retain the same routing and manual capture restrictions (November 7 and December 29, lines 111–114, 153–155 and 173–179). Neither capture identifies an API version or rollout date for the default change.

Evidence — [[raw/stripe-payments-eftpos-australia-2026-12-29|eftpos Australia, December 29]] · Apple Pay support, lines 136–179, especially Manual capture, lines 171–179. General co-branded routing appears under Understand which network processes payments, lines 109–116.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

eftpos is Australia's local debit card network. More than 90% of eftpos cards are co-branded with Visa or Mastercard. Stripe documents acceptance for Australian Stripe accounts in AUD and routing over eftpos or an international scheme according to transaction type, technical availability and authorization considerations. Proprietary eftpos-only cards support in-person payments, not online transactions. The November 2026 capture adds a distinct Apple Pay path and its no-fallback manual-capture limit.

## Key Details

- **Properties and reach:** Customer location Australia; presentment AUD; customer-initiated debit/prepaid card method. The page lists recurring payments, Connect, disputes, full and partial refunds, and standard payout timing, but no eftpos manual capture. Product list: Connect, Checkout, Payment Links, Subscriptions, Invoicing, Elements and Terminal. Express Checkout Element does not support eftpos; Terminal has separate Australian regional requirements. These are documented method properties, not proof of enablement for an individual account. See new raw lines 15-77.
- **Availability:** Australian Stripe accounts, except the seven listed MCC categories: massage parlors (7297); financial institution manual cash disbursements (6010) and merchandise/services (6012); non-financial foreign currency, money orders and travelers' checks (6051); remote stored value load (6530); stored value card purchase/load (6540); and wires/money orders (4829). See new raw lines 79-89.
- **Existing card integration:** The guide says an integration already accepting card payments can also accept eftpos without additional updates. That general card path does not remove the separate Apple Pay iOS enabled-network, wallet and capture conditions below. See new raw lines 91-95, 136-179.
- **General co-branded card routing:** For a payment requiring a hold between authorization and capture, Stripe routes to Visa or Mastercard; other payments generally default to eftpos, subject to transaction type, technical availability and authorization-rate considerations. Contact Stripe support if eftpos must never be the default. This general hold rule must not be applied as a Visa/Mastercard fallback for a selected eftpos Apple Pay token. See new raw lines 109-118, 171-179.
- **Processed-network observation:** For a successful PaymentIntent, inspect its Charge's `payment_method_details.card.network`; `eftpos_au` identifies processing on eftpos. The example's `brand: "visa"` and `network: "eftpos_au"` are distinct values, not a guarantee for another charge. See new raw lines 118-134.
- **Customer notice:** Where eftpos is the default, the page requires telling dual-network debit customers that routing may use the debit network despite the displayed logo, and informing them how routing and processing work. Its recommendations place single-payment notice before checkout completion, new recurring notice at setup and existing recurring notice before future transactions. The suggested text is guidance, not evidence of a merchant's compliance. See new raw lines 95-107.

## Apple Pay eftpos branch (2026-11-07)

For a co-branded card in Apple Pay, the customer selects a card brand on the Apple device. If they choose eftpos, Stripe routes that transaction on eftpos. The documented prerequisites are an Australian Stripe account, AUD presentment, a business outside the restricted categories above, and Apple Pay enabled in Dashboard payment-method settings. For a successful PaymentIntent's Charge, `card.network: "eftpos_au"` together with `card.wallet.type: "apple_pay"` identifies an Apple Pay payment processed on eftpos; customer choice alone does not establish a completed payment. See new raw lines 136-157.

For an **existing iOS Apple Pay integration**, the page shows setting `StripeAPI.additionalEnabledApplePayNetworks = [.eftpos]` when the transaction currency is AUD. This is a scoped Swift client SDK example, not a requirement demonstrated for every web or Android integration. See new raw lines 159-169.

**Manual capture boundary:** An eftpos Apple Pay token has no fallback to Visa or Mastercard. The page says a manual-capture eftpos Apple Pay payment always fails. To accept this path, set the PaymentIntent `capture_method` to `automatic` or `automatic_async`; if setting `payment_method_options.card.capture_method` too, use one of those automatic values. When manual capture is needed for other card payments, configure the Payment Element with `capture_method: "manual"` before it renders so it hides eftpos Apple Pay. Adding `payment_method_options.card.capture_method: "manual"` after render may leave eftpos Apple Pay selectable and fail at confirmation. These are request settings and UI timing conditions, not evidence of any live authorization, capture or settlement. See new raw lines 171-179.

## Dated Comparison

The 2026-05-01 capture already contained the co-branding, AU/AUD, excluded MCCs, customer disclosure, general routing and Charge network example. The 2026-11-07 capture retains those facts and adds Apple Pay guidance. The May capture's silence on Apple Pay does not establish that it was unavailable then. Heading whitespace and see-also links are presentational changes.

## Related Pages

- [[stripe]] — Stripe company route.
- [[eftpos-australia]] — reciprocal network and wallet-token distinction.
- [[source-stripe-cards]] — cards context.

## Raw Sources

- [[raw/stripe-payments-eftpos-australia-2026-12-29|December 29, 2026 · eftpos Australia]]

- [[raw/stripe-payments-eftpos-australia-2026-11-07|2026-11-07 eftpos Australia guide]] — full capture including Apple Pay requirements and capture limits.
- [[raw/stripe-eftpos-australia-2025|2026-05-01 eftpos Australia guide]] — older full capture of general co-branded routing and disclosure.
