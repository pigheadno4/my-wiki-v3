---
title: "Stripe Treasury for platforms"
type: concept
category: technology
tags: [stripe, treasury, connect, financial-accounts]
---

## Overview

> [!warning] Contradiction
> For recipient onboarding updates, the [[source-stripe-treasury-connect-build-an-integration#December 29, 2026 · Build an integration with Treasury for platforms|recipient guide]] puts only the owning connected account ID in `Stripe-Context` and the recipient ID in the update path. The [[source-stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules#December 29, 2026 · Cross-border payouts and automatic transfer rules|example]] puts both IDs in `Stripe-Context` for that update. The captures do not resolve precedence. Payout method setup separately uses both IDs.
>
> The [[source-stripe-treasury-connect-requirements#December 29, 2026 · Treasury for platforms requirements|eligibility requirements]] limit Treasury for platforms to B2B use and exclude consumer purposes. The [[source-stripe-treasury-connect#December 29, 2026 · Treasury for platforms|overview]] lists marketplace consumer storage and respending in private preview. The listing alone establishes neither an exception to the B2B restriction nor access to the feature.

Treasury for platforms lets a Connect platform offer financial services to eligible connected accounts. The November 2026 guides distinguish newer integrations from the legacy v1 flow. Keep account eligibility, supported capabilities and money movement rules tied to the integration version. See [[stripe-treasury-financial-accounts]] for the legacy account model and [[stripe-money-management-v2]] for v2 API references.

## Sources

- [[source-stripe-treasury-connect]] — November 2026 Treasury for platforms overview covering connected-account services, regional and feature previews, and sales access requests.
- [[source-stripe-treasury-connect-account-management-connected-accounts]] — Accounts v2 preview guide to Treasury for platforms eligibility, connected account onboarding, capability status and recipient payout methods.
- [[source-stripe-treasury-connect-build-an-integration]] — Treasury for platforms v2 preview sandbox guide to connected account onboarding, simulated funding and third-party bank payouts.

> [!warning] Contradiction
> The guide’s outbound payment description conflicted with its instructions about the source and destination, and the example showed unequal USD debit and credit amounts without explanation. See [[source-stripe-treasury-connect-build-an-integration]].

- [[source-stripe-treasury-connect-examples-closed-loop-respend-wallet]] — US early-access guide to the Marketplace closed-loop respend wallet for supported Custom Connect platforms and its FDIC pass-through insurance conditions.
- [[source-stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules]] — Treasury for platforms sandbox guide to scheduled GBP funding and a v2 preview cross-border payment to a property manager’s Norwegian recipient.

> [!warning] Contradiction
> The sandbox guide contains conflicting country, currency, header and onboarding details. Its quote and payment samples do not establish a single completed transaction. See [[source-stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules]].

- [[source-stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion]] — Treasury for platforms sandbox example covering v2 multi-currency storage, simulated GBP funding, GBP-to-EUR conversion and preparation for a supplier payout.
- [[source-stripe-treasury-connect-examples-multi-financial-accounts]] — Treasury for platforms v2 preview sandbox example covering US restaurant onboarding, two USD storage accounts, simulated ACH funding and a same-owner outbound transfer.
- [[source-stripe-treasury-connect-fraud-guide]] — November 2026 Treasury for platforms and Issuing fraud guide covering return windows, APP scams, automatic controls and private-preview Radar options.
- [[source-stripe-treasury-connect-handle-complaints]] — November 2026 complaint handling guide for Treasury for platforms and Issuing, covering classification, executive escalation, customer contact and monthly reporting.

> [!warning] Contradiction
> The guide gives conflicting deadlines for executive notification (1 versus 1–2 business days) and monthly reporting (by versus before the 10th). (L15, L21–L22, L133) See [[source-stripe-treasury-connect-handle-complaints]].

- [[source-stripe-treasury-connect-how-treasury-for-platforms-works]] — Accounts v2 guide to Treasury for platforms onboarding, financial account limits, money movement by owner and API request context.
- [[source-stripe-treasury-connect-legacy-v1]] — Legacy Treasury for platforms v1 overview covering the warning against new integrations, financial account features and stablecoin early-access requests.
- [[source-stripe-treasury-connect-legacy-v1-access]] — Legacy v1 API access guide covering sandbox activation, connected-account capability selection, Dashboard testing and live approval.
- [[source-stripe-treasury-connect-legacy-v1-account-management-accounts-structure]] — Legacy Treasury for platforms v1 guide to Connect account eligibility, platform responsibilities, financial account access and funds movement.

> [!warning] Contradiction
> The diagram suggested two-way movement between each account’s balances, but the text prohibited transfers from an end-user’s financial account to their connected account (L34–L35). See [[source-stripe-treasury-connect-legacy-v1-account-management-accounts-structure]].

- [[source-stripe-treasury-connect-legacy-v1-account-management-connected-accounts]] — Legacy Treasury for platforms v1 guide to connected account eligibility, required capabilities, owner verification and onboarding completion.

> [!warning] Contradiction
> The legacy v1 creation examples disagreed on the capability set, and the two-option onboarding introduction omitted the separately documented embedded flow. See [[source-stripe-treasury-connect-legacy-v1-account-management-connected-accounts]].

- [[source-stripe-treasury-connect-legacy-v1-account-management-issuing-cards]] — Legacy Treasury for platforms v1 guide to enabling Issuing on connected accounts, assigning card funding accounts and understanding authorization restrictions.
- [[source-stripe-treasury-connect-legacy-v1-account-management-supportability]] — Legacy v1 guide to connected account supportability reviews, API and Dashboard status indicators, and appeals of prohibited or restricted business classifications.
- [[source-stripe-treasury-connect-legacy-v1-cash-rewards]] — Legacy Treasury for platforms v1 guide to the cash rewards preview, payout configuration and account prerequisites.
- [[source-stripe-treasury-connect-legacy-v1-examples-fraud-guide]] — Legacy v1 Treasury for platforms fraud guide covering platform liability, automatic restrictions, ACH return deadlines and account recovery.
- [[source-stripe-treasury-connect-legacy-v1-examples-onboarding-guide]] — Legacy v1 connected account onboarding guide covering up-front KYC and KYB collection, onboarding methods and changing verification requirements.
- [[source-stripe-treasury-connect-legacy-v1-examples-sample-app]] — Legacy v1 Next.js sample guide covering Connect onboarding, Issuing cards, simulated funding and payouts from a connected account’s payments balance.
- [[source-stripe-treasury-connect-legacy-v1-examples-webhooks]] — Legacy Treasury for platforms v1 and Issuing webhook catalog covering connected-account event triggers and the synchronous authorization subscription exception.
- [[source-stripe-treasury-connect-legacy-v1-fifth-third]] — Legacy Treasury for platforms v1 guide to adding Fifth Third Bank for existing platforms, covering connected-account onboarding, migration, payouts and reversals.

> [!warning] Contradiction
> The guide gave conflicting descriptions of bank feature parity, existing-card redirection, ACH acceleration and instant manual payout timing. See [[source-stripe-treasury-connect-legacy-v1-fifth-third]].

- [[source-stripe-treasury-connect-legacy-v1-fifth-third-get-started]] — Legacy v1 Fifth Third Bank guide covering live compliance approval, disclosures, financial account features, transfer cutoffs and payout comparisons.
- [[source-stripe-treasury-connect-legacy-v1-handling-complaints]] — Legacy Treasury for platforms v1 and Issuing guide to complaint classification, escalation, customer contact restrictions, recordkeeping and monthly reporting.

> [!warning] Contradiction
> The guide conflicted on executive notification deadlines and whether monthly reporting could be completed on the 10th (L19, L25–L26, L137). See [[source-stripe-treasury-connect-legacy-v1-handling-complaints]].

- [[source-stripe-treasury-connect-legacy-v1-how-financial-accounts-for-platforms-works]] — Legacy v1 guide to connected-account eligibility, platform responsibilities, financial account structure and money movement.

> [!warning] Contradiction
> The legacy v1 guide listed multiple financial accounts but conditioned them on preview enrollment in its architecture section, despite a January 2025 general-availability announcement for Treasury-enabled accounts. The applicable enrollment rule remained unresolved. See [[source-stripe-treasury-connect-legacy-v1-how-financial-accounts-for-platforms-works]].

- [[source-stripe-treasury-connect-legacy-v1-marketing-financial-accounts]] — US legacy v1 messaging guide covering financial account terminology, cash back marketing and required FDIC eligibility disclosures.
- [[source-stripe-treasury-connect-legacy-v1-requirements]] — Legacy v1 requirements guide covering US business eligibility, connected account restrictions and platform fraud management obligations.

> [!warning] Contradiction
> The legacy v1 guide listed money services and currency exchange and multi-level marketing as both prohibited and restricted, with no precedence rule or assurance of approval. See [[source-stripe-treasury-connect-legacy-v1-requirements]].

- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-manage-external-recipients]] — Legacy Treasury for platforms v1 guide to external recipient verification, capability checks and recipient-owned payout methods using v2 preview APIs.
- [[source-stripe-treasury-connect-marketing]] — November 2026 Treasury for platforms marketing guide covering account terminology, cash back disclosures and conditional FDIC pass-through insurance messaging.
- [[source-stripe-treasury-connect-onboard-with-card-creator]] — US private preview guide to Accounts v2 onboarding and financial account-funded Issuing through embedded components or the Issuing API.
- [[source-stripe-treasury-connect-prebuilt-embedded-finance]] — US private preview implementation guide for embedding Treasury and Issuing components with Connect Accounts v2, capability onboarding and Account Sessions.

> [!warning] Contradiction
> The Issuing component table required active money_manager capabilities before requesting card_creator, but both account creation examples requested them together. The guide left the sequence unresolved. See [[source-stripe-treasury-connect-prebuilt-embedded-finance]].

- [[source-stripe-treasury-connect-prebuilt-embedded-finance-aff]] — Prebuilt embedded finance guide to administrative facilitation fee eligibility, calculation, monthly payouts and reconciliation for US Connect platforms.
- [[source-stripe-treasury-connect-requirements]] — November 2026 Treasury for platforms requirements guide covering regional previews, B2B eligibility, fraud controls and business restrictions.

> [!warning] Contradiction
> The guide classified money services and currency exchange and multi-level marketing as both prohibited and restricted, without specifying which classification prevailed. See [[source-stripe-treasury-connect-requirements]].

## Related

- [[stripe-treasury-financial-accounts]]
- [[stripe-money-management-v2]]
- [[stripe-treasury-money-movement]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-treasury-connect-examples-issuing-v2-financial-account#December 29, 2026 · Integrate Treasury with Issuing|Integrate Treasury with Issuing]] — Stripe Treasury for platforms preview API guide to matching an Issuing program, creating cards funded by a connected account’s v2 storage account and activating and testing them in a GB sandbox using GBP.
- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1#December 29, 2026 · Use v2 APIs with Financial Accounts v1|Use v2 APIs with Financial Accounts v1]] — Treasury for platforms `2026-12-16.preview` guide to using legacy v1 Financial Account balances for v2 OutboundPayments after asynchronous projection with active `treasury` and an independent v2 payout capability request.
- [[source-stripe-treasury-connect-savings-financial-accounts#December 29, 2026 · Savings financial accounts|Savings financial accounts]] — Stripe Treasury for platforms `2026-12-16.preview` guide to separate savings access for UK Accounts v2 connected accounts, GBP capability activation, closed-loop transfers, interest reconciliation and closure forwarding.

- [[source-stripe-treasury-connect-account-management-connected-accounts#December 29, 2026 · Connected account financial accounts|Connected account financial accounts]] — Stripe Treasury for platforms Accounts v2 preview guide to connected account eligibility, capability activation, recipient payout methods and sandbox Confirmation of Payee tests.
- [[source-stripe-treasury-connect-build-an-integration#December 29, 2026 · Build an integration with Treasury for platforms|Build an integration with Treasury for platforms]] — Stripe Treasury for platforms v2 preview sandbox guide to connected account and recipient request contexts, simulated funding and third-party bank payouts.
- [[source-stripe-treasury-connect-prebuilt-embedded-finance#December 29, 2026 · Prebuilt embedded finance|Prebuilt embedded finance]] — US private preview guide to embedding Stripe Treasury and Issuing with Connect Accounts v2, connected account updates and capability onboarding.
- [[source-stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules#December 29, 2026 · Cross-border payouts and automatic transfer rules|Cross-border payouts and automatic transfer rules]] — Stripe Treasury for platforms `2026-12-16.preview` sandbox guide to scheduled GBP transfers, received-credit events and a UK-to-Norway landlord payout.
- [[source-stripe-treasury-connect-fraud-guide#December 29, 2026 · Manage fraud|Manage fraud]] — December 2026 Stripe Treasury for platforms and Issuing fraud guide covering inbound transfer holds, return risk, APP scams and private-preview Radar controls.
- [[source-stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion#December 29, 2026 · Create a multi-currency Financial Account|Create a multi-currency Financial Account]] — Stripe Treasury for platforms `2026-06-24.preview` sandbox example covering multi-currency storage, GBP funding and funds availability, GBP-to-EUR conversion and supplier payout preparation.
- [[source-stripe-treasury-connect-examples-multi-financial-accounts#December 29, 2026 · Multiple financial accounts and external funding|Multiple financial accounts and external funding]] — Stripe Treasury for platforms `2026-06-24.preview` sandbox example for US restaurant onboarding, simulated ACH funding and transfers between two restaurant-owned USD storage accounts.
- [[source-stripe-treasury-connect-requirements#December 29, 2026 · Treasury for platforms requirements|Treasury for platforms requirements]] — December 2026 Stripe Treasury for platforms requirements guide covering regional previews, B2B eligibility, fraud controls and business restrictions.
- [[source-stripe-treasury-connect#December 29, 2026 · Treasury for platforms|Treasury for platforms]] — December 2026 Treasury for platforms overview covering eligible connected accounts, regional preview classifications and feature-specific access requirements.
