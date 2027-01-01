---
title: "Online card surcharges | Adyen for Platforms"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/online-payments/surcharge"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/online-payments/surcharge/2026-12-27.md"
  - "adyen/docs/platforms/online-payments/surcharge/2026-09-15.md"
tags: [adyen, platforms, online-payments, surcharge, split-payments, pilot]
---

## Overview

The December 27, 2026 Adyen for Platforms guide covers API-only online card surcharges using raw, encrypted or stored card details. Platforms must agree with users how acceptance fees are charged. Users can pass those costs to customers. Surcharges default to the platform’s liable balance account. A Surcharge split can direct them to a user’s balance account (lines 19–33, 484–495).

## Key takeaways

The guide lists Canada, Europe, Great Britain, New Zealand and the US. Australia’s main card networks prohibit surcharging. Exclusions include EEA payments with EEA-issued consumer cards and payments in the US with any debit card. Platforms must validate compliance and disclose affected methods and costs. Adyen provides no automated global enforcement (lines 36–47).

Collecting raw card data requires full PCI compliance. Raw card lookup requires at least the first eight digits (lines 119–128). The platform’s server calls POST /cardDetails. Its logic determines eligibility and amount. Display the surcharge before payment. Never exceed the displayed amount or surcharge authorization adjustments or overcaptures (lines 37, 53–112, 420–452).

Stored-card lookup requires the API tokenise payment details role. For one-click payment, reuse the token and original shopper reference. Supply encrypted CVC unless skipCvcForOneClick is enabled. Never store CVC (lines 32–33, 396–418, 464–474).

Send surcharge.value and the original amount plus surcharge as amount.value in POST /payments. Track balance-account credit through captured transfer updates and booked transactions. Reconcile separate surcharge transfers against reports (lines 458–482, 1392–1416, 1576, 1655–1697, 1722–1732).

> [!warning] Contradiction
> Conflict identified by the wiki in both captures. The surcharge split tables require splits[].amount.currency, but the payment examples omit it from the surcharge split even though the payment has a currency. The examples do not establish that omission is accepted (2026-09-15 lines 340–343, 374–380, 403–410 and 2026-12-27 lines 490–493, 530–536, 559–566, 1322–1328, 1351–1358).
>
> The 2026-10-16 wiki summary’s wording about a US debit-card payment could incorrectly suggest an issuing-country restriction. Both guides exclude payments made in the US with a debit card, without limiting that exclusion to US-issued cards. Only the EEA example specifies both payment location and card issuance, excluding EEA payments with EEA-issued consumer cards (2026-09-15 line 41 and 2026-12-27 line 45).
>
> The 2026-10-16 wiki summary also overstated the evidence by calling the split description optional. Both tables leave its requirement unmarked (2026-09-15 line 345 and 2026-12-27 lines 495–499). Its wording that a booked transaction follows capture implied a delivery order neither guide guarantees. Both notifications describe the same balance-account credit (2026-09-15 lines 1307, 1408–1422 and 2026-12-27 lines 1576, 1677–1691).
>
> On 2026-09-15 the guide described a pilot, directed platforms to contact Adyen to join and documented raw or encrypted online card payments (lines 27–33, 57–70, 328). On 2026-12-27 it lists Canada, Europe, Great Britain, New Zealand and the US, identifies the Australian network restriction and adds customer-selected stored-card one-click payments with a conditional tokenization role and CVC rules (lines 29–37, 85–112, 396–404, 464–474). The revised wording establishes neither a universal pilot end date nor individual account eligibility.
>
> Both guides require full PCI compliance for raw card collection and at least the first eight digits for raw lookup (2026-09-15 lines 57–69 and 2026-12-27 lines 119–128). Both retain platform compliance checks, the purchase-time display ceiling, the prohibition on surcharging authorization adjustments or overcaptures, default booking to the liable balance account and the same split reporting rules (2026-09-15 lines 19–21, 33–53, 330–344, 1453–1463 and 2026-12-27 lines 21–23, 37–61, 87–91, 480–494, 1722–1732).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2023-last-modified [[adyen]] for Platforms guide, captured 2026-09-15, describes a **pilot** for a platform's user to pass payment-acceptance costs to a customer as an online card-payment surcharge. The customer-paid surcharge, platform **commission**, and underlying **transaction/payment fees** are distinct amounts. By default the surcharge books to the platform's liable balance account; an explicit `Surcharge` split can book it to a user's balance account. The guide is not proof of pilot enrollment, legal compliance, card acceptance, payment authorization or final fund movement. [[adyen-platforms]]

### Prerequisites, compliance and amount boundaries · 2026-09-15

- The documented route requires Adyen for Platforms with **API-only online card payments** using raw or encrypted card data, an API key with the **Checkout webservice role**, a server able to receive and accept Standard webhooks, and optional Transfer/Transaction webhook subscriptions to track balance movements. Raw card data collection requires full PCI compliance in this guide; encrypted-card collection uses the Custom Card Component path. These channel and credential conditions do not establish an account's actual pilot or payment eligibility.
- The pilot may have restrictions, and the page says to contact Adyen to join. Surcharges cannot be added to **authorization adjustments or overcaptures**, and the amount cannot exceed what was shown to the customer at purchase. Compliance with legal, regional and card-scheme rules remains the platform's responsibility; the feature has **no automated global compliance enforcement**. As dated examples, the page says an EEA-issued consumer card cannot be surcharged for a payment in the EEA and a US debit-card payment cannot be surcharged in the US. These examples are not a current exhaustive legal analysis; the guide points to its surcharge-compliance source and legal advice.
- The platform's server calls `/cardDetails` using raw or encrypted card-number input and merchant account, then uses returned brand, funding source, commercial/consumer flag and issuing country to make its own surcharge decision and calculation. The raw-card `cardNumber` route specifies at least the first eight digits and recommends a full number for best result, subject to full PCI compliance; `encryptedCardNumber` is the alternative route. Card details inform the decision but do not themselves approve or collect a surcharge.

### Payment, booking and evidence · 2026-09-15

- Before payment, display the surcharge to the customer. The `/payments` request includes a `surcharge.value`, with `amount.value` equal to the original transaction amount **plus** surcharge. A split item with `type: Surcharge` can direct that surcharge to the user's balance-account ID; the field table marks `account`, `amount.currency`, `amount.value` and `type` required, recommends a reconciliation `reference`, and leaves `description` optional. The illustrated EUR 400 request separates EUR 394 sale value to user, EUR 2 surcharge to user, EUR 4 platform commission, and separate user-booked transaction fees. These example amounts and test API responses are not a universal pricing formula or completed payment. **Source discrepancy:** the table marks `amount.currency` required for the surcharge split but the illustrated JSON omits currency inside its split amounts; confirm the actual Checkout API contract before using the example.
- The page routes fund tracking through `balancePlatform.transfer.created`/`.updated` and `balancePlatform.transaction.created` webhooks. The illustrated surcharge transfer progresses `received` → `authorised` → `captured` with a `transactionId`, followed by a booked transaction; `platformPaymentType: Surcharge` distinguishes the surcharge from other split items. A received or authorised transfer is not a captured credit; a sample captured/booked balance-account event is still not seller bank receipt. Example payloads use a test environment, and their dates, balances and IDs are illustrative.
- For reconciliation, the guide strongly recommends a **Surcharge Amount** column in the Payment Accounting and Settlement Detail reports. When a `Surcharge` split type is specified in a request or split configuration, it says a separate incoming transfer is generated, with extra lines in the Balance Platform Accounting and Balance Platform Statement reports. Report lines support matching, not proof of bank payout.

### Detail locators · 2026-09-15

- **Surcharge purpose/default destination, pilot, card-channel/role/webhook gates and legal examples:** raw lines 15–53.
- **`/cardDetails` raw/encrypted conditions and response factors:** raw lines 55–322; test `/cardDetails` example starts at line 77.
- **`/payments` amount, surcharge/split fields, table/example discrepancy and EUR booking example:** raw lines 324–420; versioned test snippets continue through line 1122.
- **Transfer/transaction webhook status sequence and sample identifiers:** raw lines 1123–1451.
- **PAR/SDR recommendation and BPAR/BPSR surcharge lines:** raw lines 1453–1463.

### Related · 2026-09-15

- [[adyen-platforms]]
- [[adyen-online-payments]] — separate online card-payment context
- [[adyen-pci-dss-compliance]] — separate PCI context

## Raw Sources

- [[raw/adyen/docs/platforms/online-payments/surcharge/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/online-payments/surcharge/2026-09-15|Adyen Platforms online surcharge — collected 2026-09-15]]
