# Stripe S26 source-generation notes

Use the assigned approved pinned capture and target. Read rules/ingest-roles.md, the trusted order and both semantic answers. Complete a full numbered raw read through EOF for drafting and the initial independent review. Preserve canonical metadata, existing provenance and original nonempty body lines. Use the exact listed heading in the approved substantive section and include the path-qualified exact raw filename in Raw Sources.

Use the exact REST Upgrade header rather than the changelog-family URL. Retain distinct October, November, December and January Clover and preview tracks. The January OpenAPI announcement is scoped to repository artifacts and uses no REST header. Distinguish release prose, REST tables, concrete fixtures, language bindings and SDK or webhook upgrade guidance. Escape wiki-link alias pipes in Markdown tables.

The October Mobile Customer Session note covers both mobile components on Create and the object. The mobile_payment_element snippet includes separate save, redisplay and removal flags. Its old ephemeral-key example pins later Endive and the new example contains no header. Keep these distinct from the October Clover upgrade version, Settings Sheet's own payload and outcome.

Keep October Invoice Payment Record reporting and attachment distinct from moving or refunding funds. Retain unresolved attachment timing, exact operation-specific parameters, and different current InvoicePayment and Credit Note routes. Keep both per-recipient and historical card details in their exact record objects.

November automatic PaymentIntent tax commitment concerns an integrated Stripe Tax flow at capture. It adds the hooks.inputs.tax.calculation object locator and announces TaxAssociation and Find. The unnamed REST row repeats an object link and does not prove an identical input schema for every listed operation. Keep May preview rename and separate custom transaction recording routes.

December Accounts v2 capability migration removes returned requested from named response hashes. Preserve the four status values, the null condition for never requested or unrequested capabilities, and unchanged capability management as the source describes. Separate exact December preview response and upgrade proof from the GA-channel statement and previous-version example. Keep configuration, request and transition rules independent.

iDEAL issuer releases are point additions. Keep separate dated country and product scopes and avoid generalizing issuer counts, account access, or availability beyond the capture. Verify all older context and companion evidence in the approved routing receipt before adding a new qualifier.

October Accounts v1 representative attestation and Accounts v2 preview representative attestation use different fields and operation scopes. Preserve the exact v2 pluralized requirements discrepancy and separately versioned example. Do not infer a required user-agent field or uniform country rules. Keep the December digital attestation and prior beneficial ownership source dated and separately scoped.

Keep sample Accounts v2 November requirements collection, future requirements, Storer EUR and December GA rollout separate. Distinguish explicit requirement fields and include controls from where examples say they appear. November Storer EUR can be requested in supported regions as documented, with no observed approval or region list. The December removal of response requested does not erase previous request syntax or imply how live configurations change.

PayPay September single-use, November preview Connect, January preview Accounts v1 onboarding and older August v1 settings have separate chronology and authority. Preserve the account and capability types, field paths and literal versions. The current product guides remain separately dated.

TWINT October Checkout reuse control is a versioned API setting. Preserve the product caveats from the later setup guide rather than asserting a general on-session or off-session availability rule from the schema. Keep PaymentIntent card-present capture options separate from the March Interac migration and traditional merchant-set manual capture behavior.

The October Portal Configuration payment methods release is independent of both Checkout dynamic-method setup and the November or later Portal release notes. Flag the baseline concept's unqualified Requirement for a precise checkout-scoped correction. Keep selection at Configuration separate from Create a Portal Session, and the default separate from an observed configuration outcome.

December and January cross-border payout notes document different expansions. Preserve the date, recipient-country condition and country pairs, named read-only versus writable fields, and separate setup, transfer, payout and readback surfaces. Keep the original April Global Payouts preview launch unchanged. January external credential references name GbBankAccount as a literal resource. Carry no extra currency or region inference from that name.

For October Core Vault US Bank Account microdeposits, place the exact fourth-level heading inside the existing October preview release section. Keep Core Vault separate from v1 PaymentIntent and SetupIntent verification. For December and January Money Management entries use distinct headings near the named preview sequence. Preserve existing dates and original order.

Keep November events envelope representation, generation failure alerts and v2 List filters as separate captures and surfaces. Keep uploaded File purposes, Terms of Service consent and Customer identity separate where their release notes distinguish them. Avoid inferring deployment, acknowledgement, settlement or transport contracts from dated API or SDK names.

Keep the two October Core Vault previews adjacent under the exact October preview release heading, with separate per-capture source sections. Do not conflate Core Vault account listing, verification or action states with Intent, Financial Connections or legacy External Accounts operations.

Keep the January amount-off forever restoration as a separate dated child within or adjacent to the March Basil restriction and reversal history. Preserve the distinct creation, fresh use, existing coupons, Dashboard and Checkout scopes described by each authority. For January Adjustable Quantity, use a peer section immediately after the dated Checkout reconciliation and do not imply it depends on completed payment. For November Meter Usage, qualify the later fixture adjacent to the query examples, keep September's separately dated response map unchanged, and avoid combining filters beyond the primary evidence.

## Exact source-section titles

- changelog-clover-2025-10-29-crypto-wallet-errors uses October 2025 preview Outbound Setup Intent crypto wallet errors in wiki/sources/source-stripe-api-changelog.md.
- changelog-clover-2025-10-29-cs-add-tax-id-element-to-customer-session uses October 2025 preview Customer Session Tax ID Element in wiki/sources/source-stripe-api-customer-sessions-create.md.
- changelog-clover-2025-10-29-customer-portal-payment-method-configurations uses October 2025 Clover Portal payment method configuration in wiki/sources/source-stripe-api-customer-portal-configurations-create.md.
- changelog-clover-2025-10-29-customer-sessions-mpe-customer-sheet uses October 2025 Clover mobile Customer Session components in wiki/sources/source-stripe-api-customer-sessions-create.md.
- changelog-clover-2025-10-29-invoicing-payment-records uses October 2025 Clover attaching Payment Records to invoices in wiki/sources/source-stripe-api-invoices-attach-payment.md.
- changelog-clover-2025-10-29-klarna-line-item-reference uses October 2025 Clover Klarna line-item references in wiki/sources/source-stripe-payment-line-items.md.
- changelog-clover-2025-10-29-list-bank-accounts uses October 2025 preview Core Vault bank account listing in wiki/sources/source-stripe-api-changelog.md.
- changelog-clover-2025-10-29-mb-way-payment-link-checkout-sessions uses October 2025 Clover MB WAY Checkout and Payment Links in wiki/sources/source-stripe-mb-way.md.
- changelog-clover-2025-10-29-microdeposits-us-bank-accounts uses October 2025 preview Core Vault US Bank Account microdeposits in wiki/sources/source-stripe-api-changelog.md.
- changelog-clover-2025-10-29-payment-method-location-source uses October 2025 preview Stripe Tax payment method location in wiki/sources/source-stripe-api-v2-core-accounts-update.md.
- changelog-clover-2025-10-29-representative-declaration uses October 2025 Clover Accounts v1 representative declaration in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-clover-2025-10-29-stablecoin-refunds-reference-details uses October 2025 Clover stablecoin refund reference details in wiki/sources/source-stripe-api-refunds-object.md.
- changelog-clover-2025-10-29-tax-provider-customer-location uses October 2025 preview Customer tax location provider in wiki/sources/source-stripe-api-customers-object.md.
- changelog-clover-2025-10-29-twint-checkout-sessions uses October 2025 Clover TWINT Checkout reuse override in wiki/sources/source-stripe-twint-save-during-payment.md.
- changelog-clover-2025-10-29-update-financial-account uses October 2025 preview Money Management Financial Account update in wiki/sources/source-stripe-api-treasury-financial-accounts.md.
- changelog-clover-2025-10-29-v2-representative-declaration uses October 2025 preview Accounts v2 representative attestation in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-clover-2025-11-17-account-v2-storer-config-eur uses November 2025 preview Accounts v2 Storer euro capability in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-clover-2025-11-17-accounts-v2-future-requirements uses November 2025 preview Accounts v2 future requirements in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-clover-2025-11-17-accounts-v2-konbini-payments uses November 2025 preview Accounts v2 Konbini and Japanese descriptors in wiki/sources/source-stripe-api-v2-core-accounts-update.md.
- changelog-clover-2025-11-17-accounts-v2-requirements-collection uses November 2025 preview Accounts v2 requirements collection in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-clover-2025-11-17-card-present-capture-method uses November 2025 Clover card-present PaymentIntent capture options in wiki/sources/source-stripe-payment-intents.md.
- changelog-clover-2025-11-17-customer-balance-transactions-list-created uses November 2025 Clover Customer Balance Transaction creation filters in wiki/sources/source-stripe-customer-balance.md.
- changelog-clover-2025-11-17-event-generation-failure-alert uses November 2025 preview event generation failure alert in wiki/sources/source-stripe-api-v2-core-events-event-types.md.
- changelog-clover-2025-11-17-financial-connections-client-secret uses November 2025 Clover Financial Connections client secret in wiki/sources/source-stripe-api-financial-connections-sessions-object.md.
- changelog-clover-2025-11-17-fraud-risk-assessments-for-issuing-authorizations uses November 2025 Clover Issuing fraud risk assessments in wiki/sources/source-stripe-api-issuing-authorizations-object.md.
- changelog-clover-2025-11-17-ideal-payments-finom uses November 2025 Clover Finom iDEAL issuer in wiki/sources/source-stripe-ideal-accept-payment.md.
- changelog-clover-2025-11-17-ideal-transaction-id uses November 2025 Clover iDEAL transaction ID in wiki/sources/source-stripe-ideal.md.
- changelog-clover-2025-11-17-industry-fields-cards-klarna uses November 2025 preview industry fields for cards and Klarna in wiki/sources/source-stripe-industry-metadata.md.
- changelog-clover-2025-11-17-issuing-fraud-warnings uses November 2025 Clover Issuing fraud warnings in wiki/sources/source-stripe-api-issuing-cards-object.md.
- changelog-clover-2025-11-17-mb-way-twint-destination-details-for-refunds uses November 2025 Clover MB WAY and TWINT refund destination details in wiki/sources/source-stripe-refunds.md.
- changelog-clover-2025-11-17-meter-usage-tenant-dimension-filters uses November 2025 preview Meter Usage tenant and dimension filters in wiki/sources/source-stripe-billing-subscriptions-usage-based-analytics.md.
- changelog-clover-2025-11-17-payment-intents-tax-support uses November 2025 Clover automatic PaymentIntent tax commitment in wiki/sources/source-stripe-checkout-collect-taxes.md.
- changelog-clover-2025-11-17-paypay-connect uses November 2025 preview PayPay Connect capability in wiki/sources/source-stripe-paypay.md.
- changelog-clover-2025-11-17-portal-payment-method-configuration uses November 2025 Clover Portal payment method configuration in wiki/sources/source-stripe-api-customer-portal-configurations-object.md.
- changelog-clover-2025-11-17-stablecoin-fa-tos uses November 2025 preview stablecoin Financial Account terms in wiki/sources/source-stripe-api-v2-core-accounts-update.md.
- changelog-clover-2025-11-17-tax-assocation-transaction-attempts uses November 2025 preview Tax Association transaction attempt presence in wiki/sources/source-stripe-api-tax-associations-object.md.
- changelog-clover-2025-11-17-thin-events-changes uses November 2025 preview thin event envelope changes in wiki/sources/source-stripe-api-v2-core-events-object.md.
- changelog-clover-2025-11-17-tokenized-account-numbers uses November 2025 Clover tokenized account number lifecycle in wiki/sources/source-stripe-api-financial-connections-accounts-object.md.
- changelog-clover-2025-12-15-accounts-digital-attestation uses December 2025 Clover Accounts v1 digital attestation in wiki/sources/source-stripe-api-accounts-update.md.
- changelog-clover-2025-12-15-accounts-v2 uses December 2025 Clover Accounts v2 Connect rollout in wiki/sources/source-stripe-api-v2-core-accounts.md.
- changelog-clover-2025-12-15-accounts-v2-capabilities-remove-requested uses December 2025 preview Accounts v2 capability requested field removal in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-clover-2025-12-15-accounts-v2-responsibilities uses December 2025 preview Accounts v2 included responsibilities in wiki/sources/source-stripe-api-v2-core-accounts-retrieve.md.
- changelog-clover-2025-12-15-card-payment-method-details-payment-record uses December 2025 Clover Payment Record card details in wiki/sources/source-stripe-api-payment-record-object.md.
- changelog-clover-2025-12-15-cross-border-payouts-new-countries uses December 2025 Money Management v2 cross-border payout preview in wiki/sources/source-stripe-api-changelog.md.
- changelog-clover-2025-12-15-customer-balance-transations-list-invoice uses December 2025 Clover Customer Balance Transaction invoice filter in wiki/sources/source-stripe-customer-balance.md.
- changelog-clover-2025-12-15-customer-portal-billing-cycle-anchor uses December 2025 Clover Portal billing-cycle anchor in wiki/sources/source-stripe-api-customer-portal-configurations-create.md.
- changelog-clover-2025-12-15-expandable-price-details-price uses December 2025 Clover expandable invoice Price details in wiki/sources/source-stripe-api-invoiceitems-object.md.
- changelog-clover-2025-12-15-expected-debit-date-on-charges uses December 2025 Clover expected bank debit date fields in wiki/sources/source-stripe-bank-debits.md.
- changelog-clover-2025-12-15-generic-error-types-payout-methods uses December 2025 preview Payout Method errors in wiki/sources/source-stripe-api-changelog.md.
- changelog-clover-2025-12-15-payout-method-created-event uses December 2025 preview Payout Method created event in wiki/sources/source-stripe-api-v2-core-events-event-types.md.
- changelog-clover-2025-12-15-payto uses December 2025 Clover PayTo API support in wiki/sources/source-stripe-payto.md.
- changelog-clover-2025-12-15-transfers-to-financial-accounts uses December 2025 preview connected-account Transfer reconciliation in wiki/sources/source-stripe-api-v2-money-management-received-credits-object.md.
- changelog-clover-2026-01-28-3d-secure-version-support uses January 2026 Clover 3D Secure version support in wiki/sources/source-stripe-3ds-import.md.
- changelog-clover-2026-01-28-accounts-paypay-onboarding uses January 2026 preview PayPay Accounts v1 onboarding parameters in wiki/sources/source-stripe-paypay.md.
- changelog-clover-2026-01-28-alternative-reference-field uses January 2026 Money Management v2 external credential references preview in wiki/sources/source-stripe-api-changelog.md.
- changelog-clover-2026-01-28-bulgaria-currency-mapping-bgn-to-eur uses January 2026 Clover Bulgaria Terminal tipping currency in wiki/sources/source-stripe-terminal-tipping-config.md.
- changelog-clover-2026-01-28-card-payout-methods-fingerprint-property uses January 2026 preview card Payout Method fingerprint in wiki/sources/source-stripe-api-changelog.md.
- changelog-clover-2026-01-28-cross-border-payouts-new-countries uses January 2026 preview cross-border payout country expansion in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-clover-2026-01-28-detach-payment-from-invoice uses January 2026 preview Invoice payment detachment in wiki/sources/source-stripe-api-invoices-object.md.
- changelog-clover-2026-01-28-financial-connections-relink uses January 2026 preview Financial Connections relinking in wiki/sources/source-stripe-api-financial-connections-sessions-create.md.
- changelog-clover-2026-01-28-line-items-adjustable-quantity uses January 2026 Clover LineItem adjustable quantity readback in wiki/sources/source-stripe-checkout-adjustable-quantities.md.
- changelog-clover-2026-01-28-line-of-credit-event uses January 2026 preview Capital line-of-credit events in wiki/sources/source-stripe-api-capital-financing-summary-object.md.
- changelog-clover-2026-01-28-monitor-reserve-activity-on-balance-transactions uses January 2026 Clover Balance Transaction reserve activity in wiki/sources/source-stripe-api-balance-transactions-object.md.
- changelog-clover-2026-01-28-openapi-with-v2-apis uses January 2026 Clover unified OpenAPI artifacts in wiki/sources/source-stripe-api-v2-overview.md.
- changelog-clover-2026-01-28-outbound-setup-intents-error-codes uses January 2026 preview Outbound Setup Intent errors in wiki/sources/source-stripe-api-changelog.md.
- changelog-clover-2026-01-28-reintroduce-forever-amount-off-coupon uses January 2026 Clover amount-off forever coupon restoration in wiki/sources/source-stripe-subscriptions-coupons.md.
- changelog-clover-2026-01-28-stripe-balance-remove-source-type uses January 2026 preview Stripe Balance PaymentMethod source type in wiki/sources/source-stripe-api-payment-methods-object.md.
