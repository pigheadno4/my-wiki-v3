---
title: "Adyen Bank Transfer"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/bank-transfer"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/bank-transfer/2026-12-27.md"
  - "adyen/docs/payment-methods/bank-transfer/2026-09-15.md"
tags: [adyen, bank-transfer, virtual-bank-account, asynchronous, api-only]
---

## Overview

Adyen Bank Transfer lets shoppers initiate asynchronous payments for invoices or high-value B2B and B2C purchases. The December 27 guide lists Web Drop-in and Web Components for websites, plus API-only integration for a custom website, iOS or Android UI (2026-12-27, lines 17–21 and 62–76).

## Key takeaways

When the shopper selects Bank Transfer, show the unique virtual bank account number and country-specific or regional transfer details returned by the payment request. Explain how to complete payment and when the order will be delivered. The shopper initiates the transfer through online or mobile banking (2026-12-27, lines 31–34 and 60).

The payment remains Open until Adyen receives the funds on the virtual account. Adyen then sends a webhook confirming receipt. Inform the shopper and fulfill the order after that notification. Adyen subsequently settles funds to the merchant account, which can take a few days (2026-12-27, lines 35–38 and 52–57).

The table lists International, EUR and Additional action. It marks refunds, partial refunds and multiple partial refunds as supported, and separate, partial and multiple partial captures and chargebacks as unsupported. Recurring is checked with “See note,” but the overview gives no recurring procedure or conditions (2026-12-27, lines 23–25).

> [!warning] Contradiction
> Conflict. On 2026-09-15, the overview listed support only for API-only integrations (lines 37–45). On 2026-12-27, it explicitly adds Web Drop-in and Web Components for websites while retaining API-only custom UI for websites, iOS and Android (lines 62–76). The September API-only restriction no longer describes the December guide. Both captures keep the payment Open until Adyen receives funds and place shopper notification and fulfillment after the funds webhook (2026-09-15, lines 23–29, and 2026-12-27, lines 31–37). December adds a seventh step and a diagram showing subsequent settlement to the merchant account, which can take a few days (2026-12-27, lines 38–57). September ended the sequence at fulfillment (2026-09-15, line 29). The checkout instructions and capability marks remain unchanged (2026-09-15, lines 31–35, and 2026-12-27, lines 23–25 and 60).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 Bank Transfer overview describes an asynchronous, shopper-initiated bank-transfer option for invoices or high-value B2B and B2C transactions. A payment response supplies a unique virtual bank account and country/region-specific details; the shopper separately initiates the transfer in their banking environment. The payment remains `Open` until Adyen receives funds, after which Adyen sends a webhook and the merchant can inform the shopper and fulfill. This is distinct from a merchant-initiated direct-debit mandate. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The merchant shows the virtual account and other required transfer details returned by the payment request. The shopper copies them into online or mobile banking and initiates the transfer. Because settlement is asynchronous, the checkout must clearly explain how to complete payment and when the order will be delivered; selection of Bank Transfer or issuance of account details is not proof of funds (raw lines 19-31).
- The source's payment-status sequence is explicit: `Open` lasts until Adyen receives funds on the virtual account, then Adyen sends a webhook, and the merchant informs the shopper and fulfills. Fulfillment should follow received-funds notification rather than the initial payment response (raw lines 23-29).
- The snapshot capability table labels the method `Bank transfer` with `Additional action`, countries `International`, currency EUR, recurring and refunds/partial refunds/multiple partial refunds marked available, and separate/partial/multiple partial captures and chargebacks marked unavailable. The recurring cell says “See note,” but this captured page gives no recurring procedure or conditions; do not infer automatic bank debit, mandate authorization or current account/country eligibility from the marks (raw lines 33-35).
- This overview says Bank Transfer is supported for API-only integrations and links a child guide whose UI can be built for a website, iOS or Android app. That is an integration route, not evidence that Web Drop-in/Components or native SDK method modules implement this bank-transfer flow (raw lines 37-45).

### Detail locators · 2026-09-15

- Purpose, virtual-account handoff, `Open` state, funds webhook and fulfillment: raw lines 15-31.
- Snapshot capability marks and missing recurring detail: raw lines 33-35.
- API-only route and channel UI link: raw lines 37-45.

### Related raw API references · 2026-09-15

- [[raw/adyen/docs/payment-methods/bank-transfer/api-only/2026-09-15|Bank Transfer API-only child guide (unread navigation)]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/bank-transfer/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/bank-transfer/2026-09-15|Bank Transfer overview (2026-09-15 snapshot)]]
