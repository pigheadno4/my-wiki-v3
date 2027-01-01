---
title: "Adyen Network Tokenization"
type: concept
category: technology
tags: [adyen, network-tokenization, cards, recurring-payments]
---

## Definition

Adyen network tokenization uses a card-network-issued token as an alternative to the PAN for online card payments. It is distinct from [[adyen-tokenization]], where Adyen stores payment details in its Vault and returns a token for later payments. The retained guide limits network tokenization to payments acquired by Adyen, not external acquirer connections.

## Implementation boundary

Adyen can manage network tokens and automatically substitute them for card details or a `storedPaymentMethodId`. That route can use Adyen Vault tokenization. Self-managed network tokens cannot be combined with Adyen tokenization. The December 27 guide adds an option for fully PCI-compliant merchants managing their own tokens to supply the underlying PAN so Adyen can attempt recovery after a refusal. Recovery is not guaranteed. [[source-adyen-docs-online-payments-network-tokenization]]

> [!warning] Contradiction
> Both snapshots leave two questions open. The Adyen-managed heading contains a Support instruction for self-management. Confirm enablement with Adyen. For self-managed tokens, save the initial `networkTxReference`. Subsequent subscription and automatic top-up requests map it to `paymentMethod.networkPaymentReference`. The subsequent one-off table and example omit this field despite general instructions to use the reference. Verify the one-off contract before relying on either reading. [[source-adyen-docs-online-payments-network-tokenization]]

## Sources

- [[source-adyen-docs-online-payments-tokenization-forward-payment-details]] — 2026-09-15 Adyen webpage guide to forwarding network tokens to a PCI-compliant third party through `/forward`, with a same-card Adyen token and conditional fallback.


- [[source-adyen-docs-online-payments-network-tokenization]] — 2026-12-27 · Adyen’s 2026-12-27 online card payments guide covers Adyen-managed and merchant-managed network tokens, including optional PAN fallback for fully PCI-compliant merchants managing their own tokens.
