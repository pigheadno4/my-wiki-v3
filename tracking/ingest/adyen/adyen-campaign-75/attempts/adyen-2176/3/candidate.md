---
title: "Adyen POS card acquisition"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/card-acquisition"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/card-acquisition/2026-12-27.md"
  - "adyen/docs/point-of-sale/card-acquisition/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, card-acquisition, shopper-identifiers]
---

## Overview

Adyen’s Terminal API lets a merchant POS obtain card and shopper identifiers from a payment terminal before or outside payment. Configure identifier receipt first. Card acquisition excludes payment details for QR code wallets and digit-based methods such as BLIK and MB WAY (2026-12-27, lines 19–41).

## Key takeaways

The POS sends a Service-class CardAcquisition request with a required, possibly empty CardAcquisitionTransaction. CARD_ACQ_COMPLETED in AdditionalResponse signals successful acquisition. The alias identifies the shopper but cannot fund a payment (lines 94–114, 181–213, 225–234).

For payment after successful acquisition, copy the acquisition response’s POIData.POITransactionID timestamp and transaction ID into PaymentData.CardAcquisitionReference and supply the final RequestedAmount. A shopper who tapped for acquisition must tap again if the amount was omitted or differs from the payment amount, unless Support has enabled single tap (lines 51–68, 225, 296–299).

To finish a completed acquisition without payment, the POS sends EnableServiceRequest with TransactionAction set to AbortTransaction. EnableServiceResponse.Response.Result of Success confirms cancellation. The terminal discards the data and subsequent payment using that reference fails (lines 444–465, 547–574).

To stop before receiving the acquisition response while the terminal still prompts for a card, the POS sends AbortRequest referencing the original acquisition. HTTP 200 with no body acknowledges the request. Verify prompt removal and Failure with Aborted in CardAcquisitionResponse (lines 578–601, 631–640).

> [!warning] Contradiction
> Conflict within both captures concerns the payment-reference examples. The wiki finds that the field table and JSON use the acquisition response’s POIData.POITransactionID timestamp and transaction ID, while the Java payment example reuses the payment’s local transactionID variable and generates a fresh timestamp. The separate saleID variable identifies the POS component in the message header (2026-09-15, lines 223, 296–299, 317–331, 343–345, 354, 361–362, 373–377, and 2026-12-27, lines 225, 298–301, 319–333, 345–347, 356, 363–364, 375–379).
>
> The 2026-10-13 wiki summary overstated the contactless second-tap rule by omitting the condition that the shopper tapped for acquisition. Both guides require a second tap in that case if the acquisition amount was omitted or differs from the payment amount, unless Support has enabled single tap (2026-09-15, lines 61–66, and 2026-12-27, lines 63–68).
>
> The 2026-09-15 guide excluded QR code wallet details and one-time numeric code details from card acquisition (line 37). The 2026-12-27 guide excludes payment details for QR code wallets and digit-based payment methods, explicitly naming BLIK and MB WAY (line 39). The revised wording establishes neither an implementation change date nor previous support for those methods.
>
> Both guides let the merchant choose a referenced payment or cancellation after successful acquisition. Successful EnableService cancellation discards the terminal’s acquired data and invalidates the reference. To stop before receiving the acquisition response while the card prompt remains active, the POS sends AbortRequest. Prompt removal and Failure with Aborted in CardAcquisitionResponse confirm the abort (2026-09-15, lines 45–55, 271–297, 442–463, 545–576, 596–599, 629–638, and 2026-12-27, lines 47–57, 273–299, 444–465, 547–578, 598–601, 631–640).

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Terminal API card acquisition flow lets a POS obtain card and shopper identifiers from a payment terminal before a payment or outside a payment flow. The acquisition is a separate terminal interaction: the POS decides whether to follow it with a Terminal API payment referencing the acquired data or to cancel and discard that data. The page does not establish that acquiring identifiers alone authorizes or captures a payment.

### Key takeaways · 2026-09-15

- This flow requires a Terminal API integration with payment terminals. Set up receipt of identifiers in Terminal API responses before using them. QR-code wallet details and one-time numeric-code details cannot be obtained by card acquisition. The returned card alias can identify a shopper, but cannot itself be used to make payments. Availability of particular response fields depends on request options or enabling their receipt; see `## Requirements` and the response-parameter table in the raw.
- A card acquisition request uses a Service-class `CardAcquisition` message. After the shopper presents an instrument, a successful response carries `CARD_ACQ_COMPLETED` in `AdditionalResponse`. For a subsequent payment, retain the acquisition response's `POIData.POITransactionID` timestamp and transaction ID and place them in `PaymentData.CardAcquisitionReference` of a separate Payment request. The final payment amount is supplied in that payment request. See the request/response tables and `## Finish with a payment` in the raw.
- To finish a completed acquisition without payment, send `EnableServiceRequest` with `TransactionAction: AbortTransaction`; the terminal discards the acquired data. A later payment referring to that canceled acquisition fails with `No prior card acquisition data available`. To stop an acquisition while the terminal is still prompting for a card, send an `AbortRequest` referencing the in-progress acquisition and verify the terminal prompt disappears and the card acquisition response reports `Failure`/`Aborted`.
- With contactless, the shopper needs to tap again when the acquisition omitted an amount or its amount differs from the payment amount. Adyen says to ask Support to enable single tap to avoid the second tap; do not assume it is enabled for a merchant.

### Detail locators · 2026-09-15

- Identity, use cases, prerequisites and limits: `# Card acquisition`, raw lines 15–39. The autonomous-store, refund-check, loyalty, and tax-free cases under `## Scenarios` are examples, not a general authorization/capture guarantee.
- Acquisition request fields, identifiers, and response conditions: `## Make a card acquisition request`, raw lines 90–269. `SaleData.TokenRequestedType: Customer` requests an alias in `TokenValue`; the alias is also stated to appear in `AdditionalResponse`.
- Payment reference and amount fields: `## Finish with a payment`, raw lines 270–438. The prose and field table require the acquisition response's `POIData.POITransactionID` values (lines 223 and 295–297). The Java sample instead sets `CardAcquisitionReference` from a local `transactionID` variable (lines 373–377); verify that sample before implementation.
- Completed cancellation and its invalidated reference: `## Finish with a cancellation`, raw lines 440–572. In-progress abort and response check: `## Stop an in-progress card acquisition`, raw lines 574–678.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-terminal-api]] — Terminal API message and payment boundary. This website guide has separate provenance from versioned GitHub Postman examples or SDK implementations.
- [Receive card and shopper identifiers](https://docs.adyen.com/point-of-sale/card-acquisition/identifiers) — linked setup and field detail; navigation only, not read as evidence for this entry.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/card-acquisition/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/card-acquisition/2026-09-15|Adyen Docs: Card acquisition (2026-09-15 snapshot)]]
