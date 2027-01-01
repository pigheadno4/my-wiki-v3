---
title: "Adyen for Platforms UI components"
type: concept
category: technology
tags: [adyen, platforms, ui-components, onboarding, reporting]
---

## Definition

Adyen for Platforms UI components are embeddable libraries for platform user flows before, during, and after payment. The 2026-09-15 overview includes bank-instrument, Checkout, transaction, payout, report, dispute, payment-link, and Capital views. A platform backend validates the user and creates a role-bearing authentication session; the client initializes the component with that token. [[source-adyen-docs-platforms-components-overview]]

## Evidence boundary

Component availability depends on product, region, user role, and each child guide. Business-financing components have narrower regional availability, and the snapshot's cashout/Capital-update roadmap is future-looking. Component rendering, a session token, or a displayed status does not establish a completed payment, transfer, bank receipt, dispute outcome, or financing grant.

## December 27, 2026 guide revisions

The Issuing-path Transactions guide still requires Adyen for Platforms. Its September 15 Type table explicitly grouped `grant`, `repayment` and `capitalFundsCollection` under Capital. The December table omits that mapping. Neither a change in runtime classification nor a loss of transaction support follows from the omission. [[source-adyen-docs-issuing-components-overview-after-payment-transactions-component]]

> [!warning] Contradiction
> **Marketplace payouts.** For a separate Payout Details view, the example placeholder suggests a payout ID. Both the September and December parameter tables specify the balance account ID, consistent with the selection callback. Pair it with the payout date. December documents optional `currencyCode` from library version 1.14.4 for distinguishing currencies on the same date. The underlying report covers automatic payouts with the default settlement delay and excludes manual, pass-through and sales day T+0 payouts. [[source-adyen-docs-marketplaces-components-overview-after-payment-payouts-component]]

> [!warning] Contradiction
> **Transactions filter by guide.** The Platforms guide changed in the opposite direction to the Issuing guide above. Its September 15 Transactions-only Type table had no separate Capital entry. On December 27 it groups `grant`, `repayment` and `capitalFundsCollection` under Capital and retains Other. The documentation differs by path. Neither capture establishes whether the runtime mapping changed, when any such change occurred or how earlier versions grouped those transactions. [[source-adyen-docs-platforms-components-overview-after-payment-transactions-component]]

> [!warning] Contradiction
> **Platforms payouts.** Both snapshots use a placeholder that suggests a payout ID in the linked-record example. For separate Payout Details, the parameter table and selection callback support passing the balance account ID as `id` with the ISO payout date. December documents optional `currencyCode` from library version 1.14.4 to distinguish currencies for the same account and date. [[source-adyen-docs-platforms-components-overview-after-payment-payouts-component]]

> [!warning] Contradiction
> **Session Authentication API v1.** The earlier wiki incorrectly described setups and integrations as generating keys. September 15 instructed you to use the Customer Area for platform and marketplace setups and the Balance Platform Customer Area for Issuing. December 27 links to test and live Customer Areas without resolving whether the earlier Issuing instructions still apply. [[source-adyen-api-explorer-sessionauthentication-latest-overview]]
>
> September marked `allowOrigin` required in `POST /sessions`. December 27 marks it optional in the table but expressly requires it for Platform Experience and Onboarding. Omission produces an unusable session token. Both versions require an SSL-protected HTTPS URL in live. The change does not establish a specific HTTP status for omission. [[source-adyen-api-explorer-sessionauthentication-latest-post-sessions]]

## Sources

- [[source-adyen-api-explorer-sessionauthentication-latest-post-sessions]] — 2026-12-27 · The 2026-12-27 Session Authentication API v1 POST /sessions reference covers session tokens for Adyen for Platforms Onboarding and Platform Experience UI components.


- [[source-adyen-api-explorer-sessionauthentication-latest-overview]] — 2026-12-27 · The 2026-12-27 Session authentication API v1 overview covers component JWTs and lists POST /sessions for session token creation.


- [[source-adyen-docs-marketplaces-components-overview-during-payment]] — 2026-09-15 short Marketplace-path during-payment navigation page linking Checkout components and the component library; no implementation or outcome proof.


- [[source-adyen-docs-marketplaces-components-overview-before-payment]] — 2026-09-15 Marketplace before-payment Onboarding component hub linking Individual Legal Entity, Terms of Service and Transfer Instrument child guides; card text is navigation, not verification or payout proof.


- [[source-adyen-docs-marketplaces-components-overview-after-payment]] — 2026-09-15 Marketplace after-payment component hub linking Transactions, Payouts, Reports, Disputes, Pay by Link and Capital child guides; navigation does not prove financial or dispute outcomes.


- [[source-adyen-docs-marketplaces-build-user-dashboards]] — 2026-09-15 Marketplace-path Platform Experience dashboard hub routing Transactions, Payouts, Reports, Disputes and Pay by Link child component guides.


- [[source-adyen-docs-marketplaces-components-overview-before-payment-terms-of-service-component]] — 2026-09-15 Marketplace Accept/Manage Terms of Service component overview for LEM v3/v4 entities; 4.0.x integration details are a placeholder pointing to 3.32.x, with other onboarding API steps still required.


- [[source-adyen-docs-marketplaces-components-overview-before-payment-individual-legal-entity-component]] — 2026-09-15 Marketplace Individual Legal Entity onboarding-component overview for LEM v3/v4 entities, Create/Manage Individual functions and API-only-flow boundaries; captured v4.0.x section lacks integration steps and refers to v3.32.x.


- [[source-adyen-docs-marketplaces-components-overview-after-payment-capital-component]] — 2026-09-15 Marketplace-path Capital Overview/Offer UI guide for required disclosures, eligible offer/action/status and term-sheet views; credit-after-information versus approval-and-signature wording conflicts.


- [[source-adyen-docs-marketplaces-components-overview-before-payment-transfer-instrument-component]] — 2026-09-15 Marketplace Configuration/Management bank-instrument UI guide for LEM v3/v4, legal-entity/role-scoped onboarding sessions, conditional US/CA property and submission events; other onboarding and verification outcomes remain separate.


- [[source-adyen-docs-marketplaces-components-overview-after-payment-reports-component]] — 2026-09-15 Marketplace Platform Experience Reports Overview guide for account-holder-scoped Payout report CSV access, automatic-payout coverage limits, UTC filters, session role and versioned UI customization.


- [[source-adyen-docs-marketplaces-components-overview-after-payment-pay-by-link-component]] — 2026-09-15 Marketplace-path Platform Experience Pay by Link component guide for portal link management, role/store setup, link states and split-routing boundary.


- [[source-adyen-docs-marketplaces-components-overview-after-payment-payouts-component]] — 2026-12-27 · The December 27, 2026 Adyen Marketplaces guide covers embedding Platform Experience Payouts Overview and Payout Details for automatic payout reporting.


- [[source-adyen-docs-marketplaces-components-overview-after-payment-transactions-component]] — 2026-09-15 Marketplace-path Platform Experience Transactions Overview/Details guide for account-holder-scoped sessions, balance-account views, first-100 CSV export and role-gated refund requests; UI status is not final refund proof.


- [[source-adyen-docs-marketplaces-components-overview-after-payment-disputes-component]] — 2026-09-15 Marketplace Disputes Overview/Management component guide for account-holder-scoped views and conditional chargeback defense/acceptance, with version, split-access, upload and refund limits.


- [[source-adyen-docs-marketplaces-checkout-components]] — 2026-09-15 Marketplace-path Web Components/Sessions checkout guide for payment-server, client and webhook roles, redirect handling and test-to-live conditions; UI/session result is not split booking or payout proof.


- [[source-adyen-docs-marketplaces-components-overview]] — 2026-09-15 Marketplace UI component-suite inventory, including legal-entity/Terms of Service before-payment routes, server role-bearing sessions, regional/product limits and future cashout/Capital-update roadmap; UI is not outcome proof.


- [[source-adyen-docs-issuing-components-overview-after-payment-transactions-component]] — 2026-12-27 · The Issuing-path Platform Experience guide covers Transactions Overview and Transaction Details for Adyen for Platforms user portals.


- [[source-adyen-docs-platforms-build-user-dashboards]] — 2026-09-15 Platform Experience user-dashboard hub linking Transactions, Payouts, Reports, Disputes and Pay by Link component guides; inventory, not operation proof.


- [[source-adyen-docs-platforms-components-overview-before-payment]] — 2026-09-15 before-payment onboarding-components navigation hub linking the Transfer Instrument guide; child pages own integration and verification detail.


- [[source-adyen-docs-platforms-components-overview-after-payment]] — 2026-09-15 after-payment Platform Experience hub linking Transactions, Payouts, Reports, Disputes, Pay by Link and Capital child guides; navigation, not financial-outcome proof.


- [[source-adyen-docs-platforms-components-overview-after-payment-reports-component]] — 2026-09-15 Platform Experience Reports Overview guide for scoped Payout report downloads, automatic-payout coverage limits, session roles and optional dashboard customization.


- [[source-adyen-docs-platforms-components-overview-after-payment-capital-component]] — 2026-09-15 Capital UI component guide for disclosure, offer/action/status and term-sheet views with version and eligibility limits; screens do not prove grant funding or repayment.


- [[source-adyen-docs-platforms-components-overview-before-payment-transfer-instrument-component]] — Transfer Instrument Configuration/Management, LEM v3/v4 and legal-entity-scoped onboarding session (2026-09-15).


- [[source-adyen-docs-platforms-components-overview-after-payment-payouts-component]] — 2026-12-27 · The 2026-12-27 Adyen for Platforms guide covers embedding Platform Experience Payouts Overview and Payout Details for balance-account payout reporting.


- [[source-adyen-docs-platforms-components-overview-after-payment-transactions-component]] — 2026-12-27 · The December 27, 2026 Adyen for Platforms guide covers integrating Transactions Overview and Transaction Details into a platform’s user portal.


- [[source-adyen-docs-platforms-components-overview-after-payment-pay-by-link-component]] — 2026-09-15 Platform Experience guide to role-gated Pay by Link portal components, store/terms setup, link state, versioned integration and unchanged payment split routing.


- [[source-adyen-docs-platforms-components-overview]] — 2026-09-15 Platforms component-suite overview for the inventory, session integration, availability boundaries, and dated roadmap.

- [[source-adyen-docs-platforms-components-overview-during-payment]] — 2026-09-15 short Platforms during-payment navigation page pointing to Checkout components and their dedicated integration guide.


- [[source-adyen-docs-platforms-components-overview-after-payment-disputes-component]] — 2026-09-15 Platforms Disputes Overview/Management component guide for account-holder-scoped viewing and conditional chargeback actions, with version, access, evidence and refund limits.


## Related

- [[adyen-platforms]] — parent platform context.
