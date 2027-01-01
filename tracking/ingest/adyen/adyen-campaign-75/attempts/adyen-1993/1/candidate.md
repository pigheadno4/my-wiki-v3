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

The December 27, 2026 Adyen for Platforms guide covers API-only online card surcharges using raw, encrypted or stored card details. The platform must agree with its users how acceptance fees are charged. Users can pass those costs to customers. The surcharge defaults to the platform’s liable balance account. A Surcharge split can direct it to a user’s balance account (lines 19–33, 484–495).

## Key takeaways

The guide lists Canada, Europe, Great Britain, New Zealand and the US. Australia’s main card networks prohibit surcharges. The guide excludes EEA-issued consumer cards for EEA payments and debit cards for US payments. The platform must validate compliance and disclose affected methods and costs. Adyen provides no automated global enforcement (lines 36–47).

The platform’s server calls POST /cardDetails. Its own logic determines eligibility and amount. Show the surcharge before payment. Never exceed the displayed amount or surcharge authorization adjustments or overcaptures (lines 37, 53–112, 420–452).

For stored-card one-click payments, reuse the token and shopper reference. Supply encrypted CVC unless skipCvcForOneClick is enabled. Never store CVC (lines 396–418, 464–474). Include surcharge.value in the original amount plus surcharge sent as amount.value in POST /payments (lines 458–482).

Track balance-account credit through captured transfer updates and booked transactions. Reconcile separate surcharge transfers against reports (lines 1392–1416, 1574–1576, 1655–1697, 1722–1732).

> [!warning] Contradiction
> Conflict in both captures between the surcharge split table and payment examples. The table requires splits[].amount.currency, but the illustrated surcharge splits omit it even though the payment has a currency (2026-09-15 lines 340–343, 374–380, 403–410 and 2026-12-27 lines 490–493, 530–536, 559–566, 1322–1328, 1351–1358). The examples do not establish that omission is accepted. The October 16 wiki summary also overstated the September evidence by calling split description optional. Both tables leave its requirement unmarked (2026-09-15 line 345 and 2026-12-27 lines 495–499). Its wording that a booked transaction follows capture also implied an order the guides do not guarantee. Both notifications describe the same balance-account credit (2026-09-15 lines 1307, 1408 and 2026-12-27 lines 1576, 1677).
>
> On 2026-09-15 the guide described a pilot requiring contact with Adyen and documented raw or encrypted card payments (lines 27–33, 57–70, 328). On 2026-12-27 it lists Canada, Europe, Great Britain, New Zealand and the US, identifies the Australian network restriction and adds stored-card one-click payments with a conditional tokenization role and CVC rules (lines 29–37, 396–404, 464–474). The revised wording establishes neither a universal pilot end date nor account eligibility. Both retain local card exclusions, platform compliance checks, the purchase-time display ceiling, the prohibition on surcharging authorization adjustments or overcaptures, and the same default booking and split reporting rules (2026-09-15 lines 19–21, 33–53, 330–344, 1453–1463 and 2026-12-27 lines 21–23, 37–61, 87–91, 480–494, 1722–1732).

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
