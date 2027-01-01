---
title: "Stripe — Terminal multicapture for card-present payments"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/multicapture"
raw_files:
  - "stripe-terminal-features-multicapture-2026-11-07.md"
tags: [stripe, multicapture]
---

## Overview

The November 7, 2026 Terminal early-access guide described how to capture an eligible card-present PaymentIntent in parts up to the authorized amount. It covered manual capture, payment-specific eligibility, authorization deadlines and final settlement.

## Key takeaways and detail locators

- Stripe described multicapture as an IC+ feature, directed standard-pricing users to [Stripe support](https://support.stripe.com/) and invited email requests for Terminal early access. The registration example identified the preview as `terminal_multicapture_preview` (L11–25).
- The guide restricted Terminal multicapture to `card_present` payments with `capture_method=manual`. It listed American Express, Cartes Bancaires, Diners Club, Discover, JCB, Mastercard and Visa. JCB was limited to Australia, Canada, New Zealand and the United States (L27–36).
- The guide said `automatic` and `automatic_async` could accept `request_multicapture=if_available` and report `available` while automatically capturing the full amount. It warned that a future API version might reject this combination (L38–40).

> [!warning] Contradiction
> The May 11, 2026 online guide described online-only support and a maximum of 50 captures per PaymentIntent. The November Terminal early-access guide explicitly covered card-present payments and allowed up to 50 non-final captures plus one final capture (L31–32, L102). The online restrictions cannot be applied universally.

- The client-side and server-side request instructions specified `payment_method_options.card_present.request_multicapture=if_available` at creation or update and also allowed a request at confirmation. The sandbox instructions used the same `card_present` path and called for checking eligibility after confirmation (L56–70, L141–143).

> [!warning] Contradiction
> The creation example selected `card_present` but sent `payment_method_options[card][request_multicapture]=if_available` (L65–67). The prose and sandbox instructions specified `card_present` in that option path (L58, L143). The guide did not resolve the discrepancy.

- After confirmation, the client checked `latest_charge.payment_method_details.card_present.multicapture.status`. An `unavailable` result called for a single capture. For an `available` PaymentIntent in `requires_capture`, the server supplied `amount_to_capture` and `final_capture=false` to retain the remaining authorization. Each partial capture reduced `amount_capturable`, increased `amount_received` and left the status at `requires_capture` (L72–115).
- A server-side final capture used `final_capture=true` or omitted the flag, released any remainder and moved the PaymentIntent to `succeeded`. After at least one capture, a final capture of zero released the balance without collecting more funds (L117–139).
- Card-present authorization windows could be shorter than online windows. The guide identified `payment_method_details.card.capture_before` on the Charge as the expiry indicator and warned of released funds and cancellation if the deadline passed. It described reversal of the uncaptured authorization at expiry without specifying the resulting PaymentIntent status for a partially captured Terminal payment (L44, L208–212).
- The guide recommended disclosing shipment dates, amounts and refund and cancellation policies, then notifying customers at shipment. Businesses remained responsible for applicable laws, regulations and network rules (L46–54).
- While the PaymentIntent remained in `requires_capture`, repeated refunds were limited to `amount_received` minus `amount_refunded`. The Charge's `refunded` field became true only after final capture and refund of the entire amount received (L145–147).
- Connect excluded separate charges and transfers using `source_transaction`. Setting `application_fee_amount` or `transfer_data[amount]` on the first capture made that parameter mandatory on subsequent captures. Capture-time values overrode earlier settings. Partial refunds excluded `refund_application_fee=true` and `reverse_transfer=true`. Using the separate fee refund or transfer reversal endpoint also precluded the corresponding flag on later refunds (L149–156).
- The guide described `charge.updated` and `payment_intent.amount_capturable_updated` on every capture, `charge.captured` on final capture or authorization reversal at expiry, and `refund.created` on each partial refund. Connected-account fee refunds and transfer reversals had separate events (L158–188, L208–212, L230–234).

## Related

- [[stripe]]
- [[stripe-multicapture]]

## Raw Sources

- [[raw/stripe-terminal-features-multicapture-2026-11-07|terminal/features/multicapture · 2026-11-07]]
