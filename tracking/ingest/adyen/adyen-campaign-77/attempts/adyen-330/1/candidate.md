---
title: "Adyen · Integration overview of Intelligent Money Movement"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/intelligent-money-movement/integration-overview"
raw_files:
  - "adyen/docs/intelligent-money-movement/integration-overview/2026-12-27.md"
tags: [adyen, financial-products, docs]
---

## Overview

Adyen’s Intelligent Money Movement integration overview helps you plan an end-to-end enterprise integration around selected offerings. It connects online and in-person payment acceptance with risk and revenue optimization, enterprise accounts, payouts, business card issuing, event tracking and financial reconciliation (December 27, 2026, lines 19–64).

## Key takeaways

For online payments, choose Sessions or Advanced based on your use cases and integration effort. The guide describes one API request for Sessions and three for Advanced. Drop-in and Components offer prebuilt or customizable interfaces. API-only integration requires Advanced and your own UI. If you are not an Adyen technology or service partner, a plugin is another option. Support 3DS2 wherever mandatory, including the EEA under the SCA requirements described here (lines 93–131, 154–158).

Tokenization supports returning shoppers and recurring payments you initiate. Uplift’s Tokenize module specifies shopper consent. Express checkout lets shoppers skip manual entry of payment and shipping details. The guide does not describe shipping-address acceptance, rejection or recalculation. Uplift also covers fraud protection, authentication, routing and checkout optimization (lines 164–180, 275–291).

After authorization, you must capture the payment to transfer funds from the shopper to your account. You can capture manually or configure automatic capture. Manual capture lets you check stock, wait for shipment or capture a partial amount. Cancel before capture to release reserved funds, refund all or part of a captured payment, or use a reversal when the state is unknown so Adyen can choose between cancellation and refund (lines 188–224).

For in-person payments, Terminal API uses Adyen-supplied terminals. Standalone terminals let you initiate transactions directly without integration work. If you enable standalone fallback on integrated terminals, staff can start payments there when the integration temporarily cannot reach them. For the mobile SDK route, integrate the POS system with Terminal API first, add the Mobile SDK to the POS app and install it on the device. Tap to Pay also offers a connection to an Adyen Payments app containing the SDK. Users of a participating partner platform can integrate through a plugin (lines 241–273).

Enterprise accounts require use of Payouts or Enterprise issuing. Account identification details such as an IBAN let you receive funds from third-party bank accounts and send funds to third-party bank accounts or cards. Payouts need not relate directly to an acquired payment. You can pay business funds from your balance account to your verified bank account on a schedule or on demand (lines 297–325).

For third-party bank payouts, API verification of the counterparty’s name is limited to the EU and UK. Adyen recommends calculating available transfer routes before paying a new counterparty because additional restrictions can cause failures. Third-party Mastercard or Visa payouts can be one-off or recurring. You can tokenize card details for reuse. Funds typically become available to the cardholder within 30 minutes, subject to issuer processing times (lines 331–355).

Enterprise issuing supports virtual and physical business cards linked to balance accounts. Cards use a Visa or Mastercard pre-approved scheme program. Physical card designs require scheme approval, and PCI requirements depend on use case and card type. You can suspend, reactivate or permanently close a card. You can fund the balance accounts from a verified bank account you own (lines 361–390).

Adyen performs internal payment checks. You can add transaction rules, respond to relayed authorization webhooks using your own business logic, or combine both. When combined, rules filter attempts before Adyen sends the webhook. Network tokens let cardholders pay or add cards to wallets without using sensitive card details directly (lines 396–419).

Choose webhook subscriptions for payment processing, terminals, balance platform resources, transfers, issued cards and reports. Transfer webhooks track fund movements from initiation through completion. Transaction webhooks indicate booking. An issued-card authentication event can indicate success, failure or expiry (lines 425–497).

Reports can run on demand or on a schedule. Complete monthly financial reconciliation requires both Adyen account and balance platform reports. The guide marks the Payment accounting report, Settlement details report, Monthly invoice and Balance Platform Statement Report as required. The Balance Platform Accounting Report is optional for this purpose and can help confirm balance changes reported through webhooks (lines 499–516, 530–535).

> [!info] Scope and limitations
> The December 27 guide makes enterprise accounts conditional on using Payouts or Enterprise issuing. Selecting fund management in the overview does not establish that a particular business qualifies for an enterprise account (lines 19–33, 297–305).

## Related

- [[adyen]] · [[adyen-financial-products]]

## Raw Sources

- [[raw/adyen/docs/intelligent-money-movement/integration-overview/2026-12-27|December 27, 2026 snapshot]]
