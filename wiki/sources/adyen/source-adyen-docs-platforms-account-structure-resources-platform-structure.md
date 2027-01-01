---
title: "Adyen platform payment-facilitator account structure"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/account-structure-resources/platform-structure"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/account-structure-resources/platform-structure/2026-12-27.md"
  - "adyen/docs/platforms/account-structure-resources/platform-structure/2026-09-15.md"
tags: [adyen, platforms, payment-facilitators, account-structure, balance-accounts]
---

## Overview

The December 27, 2026 Adyen for Platforms guide distinguishes platform resources from user resources. Users contract with payment methods and typically interact directly with customers. The platform can process online and in-person payments for users. Payment-facilitator onboarding applies if the platform is already registered as one with Visa or Mastercard, has individual users who want to accept in-person payments, or has users with high-risk merchant category codes (lines 23–33).

## Key takeaways

The platform must have a balance platform and merchant account in each region where it is registered and wishes to acquire payments (line 37). Example Travel LLC has EU and US merchant accounts and balance platforms, a company account, a liable account holder and liable balance account for platform funds, and a legal entity per acquiring region for KYC (lines 39–59).

Each example user's stores connect to regional merchant accounts. Each operating country has at least one account holder and a user legal entity. Each legal entity has one or more business lines. Each account holder has at least one balance account with a defined base currency. Each balance account has a verified bank account for payout (lines 61–76).

The Amsterdam example illustrates EU processing and settlement, a platform-specified split and payout of the user's share (lines 86–92).

> [!warning] Contradiction
> Conflict. The summary of the 2026-09-15 guide described individual users already accepting in-person payments. Both the 2026-09-15 and 2026-12-27 guides say that individual users who want to accept in-person payments trigger payment-facilitator onboarding for the platform. Existing acceptance is unnecessary. The underlying condition did not change (2026-09-15 lines 29–33, 2026-12-27 lines 29–33).
>
> On 2026-09-15, Example Travel LLC had three merchant accounts organized by country or region, stores linked by operating country and Amsterdam payments processed in ExampleTravel_NL (lines 47–51, 64–68 and 88–91). On 2026-12-27, the example uses two regional merchant accounts. Amsterdam and Berlin stores share ExampleTravel_EU, New York uses ExampleTravel_US and the Amsterdam payment is processed in ExampleTravel_EU (lines 47–50, 63–66 and 86–89). Both captures call the Amsterdam store TravelAgency_AMS in the resource list and ExampleTravel_AMS in the payment flow (2026-09-15 lines 66 and 90, 2026-12-27 lines 65 and 88). The guide does not resolve the discrepancy.
>
> The 2026-09-15 example described a business line per operating country (lines 76–78). The 2026-12-27 example specifies one or more business lines per legal entity while retaining a user legal entity per operating country (lines 74–76). Both captures require a merchant account and balance platform in each region where the platform is registered and wishes to acquire payments (line 37 in each). The revised example establishes no one-account maximum or mandatory migration. EU settlement, the platform-specified split and payout to a verified bank account remain unchanged (2026-09-15 lines 91–94, 2026-12-27 lines 89–92).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms page explains a **payment-facilitator account-structure example**, separating resources that belong to the platform from those assigned to each platform user. It says platform users have the contractual relationship with payment methods, while the platform maintains a relationship with its users and customers typically interact with those users. The **EU/US Example Travel LLC** names, regions, stores and fund flow are illustrative. The page does not determine the legal seller or merchant of record for every transaction, establish a particular business's account eligibility or prove a payment, settlement or bank payout.

### Key takeaways · 2026-09-15

- The page distinguishes this setup from general Platforms where the business is already Visa/Mastercard-registered as a payment facilitator, has individual users accepting in-person payments, or has users with high-risk MCCs. In those cases it says onboarding is as a payment facilitator. This is a conditional integration model, not a blanket classification for every platform.
- For each region where a platform is registered and wishes to acquire, the guide says it must have a **balance platform and merchant account**. Its example has one company account, three merchant accounts across NL/DE/US, two balance platforms across EU/US, a **liable account holder and liable balance account for platform funds**, and a platform legal entity per acquiring region for KYC.
- Each example user has physical-location stores tied to the respective merchant account, at least one account holder **per country of operation** defining payment-processing capabilities, at least one **base-currency balance account per account holder** for user funds, and a **verified transfer instrument** for each balance account's payout. It also lists a user legal entity and business line per operating country for KYC and industry information. These account holders, legal entities, balance accounts, merchant accounts and transfer instruments are separate resources, not interchangeable labels.
- The Amsterdam example routes a customer's payment through a user store to the Dutch merchant account, settles funds into balance accounts on the EU balance platform, splits between platform liable and user balance accounts, holds the user share until payout, then pays to that account holder's verified bank-account transfer instrument. It is a design illustration, not a live trace or bank-receipt proof; split configuration and actual processing must be assessed separately.
- The page provides no role/credential specification, account-creation procedure, verification-status result, contractual seller allocation, country eligibility decision, actual split instruction or payout confirmation. Follow the resource-specific guides and current account state for those questions.

### Detail locators · 2026-09-15

- Raw lines 15–33: platform/user/customer relationship and conditional payment-facilitator triggers.
- Raw lines 35–60: per-acquiring-region requirement and illustrative platform company/merchant/balance/liable/legal-entity resources.
- Raw lines 62–78: user stores, per-country account holder/legal entity/business line, balance accounts and verified transfer instruments.
- Raw lines 80–84: example resource-relationship diagram.
- Raw lines 86–94: illustrative Amsterdam payment, split, balance retention and payout sequence.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-platforms]] — platform account, onboarding, verification and money-flow context.
- [[adyen-pos-payment-facilitators]] — distinct POS payment-facilitator integration details.

## Raw Sources

- [[raw/adyen/docs/platforms/account-structure-resources/platform-structure/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/account-structure-resources/platform-structure/2026-09-15|Platform structure, fetched 2026-09-15]]
