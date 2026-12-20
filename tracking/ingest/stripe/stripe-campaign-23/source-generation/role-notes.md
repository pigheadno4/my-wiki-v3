# Stripe S23 source-generation notes

Use the pinned, individually approved source-required capture and exact target. Read rules/ingest-roles.md and the trusted invocation. The primary must be fully read through EOF before drafting and on complete first independent review. Use the exact promotion routing heading with logically related placement in the target. Keep existing captures, canonical provenance and nonempty body lines, and list the assigned raw path both in the raw metadata sequence and as a path-qualified Raw Sources entry. Include numbered raw citations and preserve release-specific scope. The REST Changes, SDK Changes, and SDK package Upgrade sections are separate authorities. Distinguish versioned additions from current reference behavior. Linked documents and incomplete examples provide navigation under the approved Q2 boundaries.

## Acacia distinctions

October Korea launch lists five REST Checkout methods and four REST Invoice/Subscription settings excluding Samsung Pay. Python's SDK matrix groups five methods with Invoice/Subscription labels. PHP and Go have incidental Alma entries. Broad product and impact text gives neither a Payment Link enum map nor a per-method capture/saving guarantee. November Checkout is separate and distinguishes five method-specific manual capture options and three future-use options described in prose. Preserve the method paths and generic hyperlink targets separately.

October Billing Credits has distinct Credit Grant, Invoice/Line Item, and Credit Note captures. For the Invoice note, retain total_pretax_credit_amounts and pretax_credit_amounts on the exact resource and reporting scope. Do not treat the Impact reference to credit notes as an exact Credit Note schema.

November ABA/SWIFT beneficiary details include four fields. December IBAN/sort_code/SPEI/zengin includes two address fields. They are separate releases despite identical titles. Distinguish FundingInstructions from PaymentIntent next-action display and preserve the literal Issuing anchor mismatch where it appears. Include no broader field presence, input, settlement or access claims.

October retail_delivery_fee has a distinct flat_amount and rate_type addition alongside the tax-type enum. November service_tax has a mislabeled Tax Transaction versus Tax Calculation link around a shipping breakdown. Preserve REST operation/resource coverage, separate SDK listings and avoid legal/eligibility claims. Treat each tax registration and Tax ID type matrix as a separate dated scope.

Multiple Financial Accounts covers Treasury v1 and historical eligibility, with FinancialAccount Close and field changes, OutboundTransfer destination request vs return type/details, and ReceivedCredit linked-flow response vs List filter documented separately. January Pay by Bank launch does not establish reusable SetupIntent behavior. February bank debit target_date uses exact covered method and lifecycle prose.

November Person authorizer Create example, REST Account Persons list/object label, and Token Create row are separate evidence. January directorship, beneficial-owner verification exemption, and document upload/attachment are separate. Preserve exact paths, qualified requirements, historical country limits and proof boundaries. Issuing test helper amounts are request controls, with the separate respond object entry carrying its own scope.

January Charge outcome advice_code and December network_advice_code/network_decline_code have distinct field, object and operation ranges. Nothing here warrants inferred advice enums, retry policy or presence across API errors.

## Basil distinctions

Basil adds Invoice Payment relationships and supports multiple partial payments, alongside separate Invoice, Invoice Item and Invoice Line Item parent fields. Keep exact removed, replacement and new field listings in each capture separate. Follow Credit Note evidence only within its own REST rows. Distinguish Checkout custom UI mode REST API changes from initCheckout Stripe.js, Elements and embedded initializer contracts. Preserve literal date/version, case, and operation examples. Use the Session currency integration amount and presentment_details buyer amount/currency distinction from the specific March note, preserving the future removal wording and source-family scope.

For the Basil subscription completion note, distinguish the raw literal checkout_session.completed from the independently documented checkout.session.completed. Preserve invoice and subscription sequencing and treat the historical Ruby comment about checkout_session.payment_intent as illustrated, with no claim of universal field presence. Verify the fallback predicates and the embedded-all versus initial-subset distinction separately on the Basil multi-payment note.

Distinguish October embedded component authentication option controls from the November Account Session response requiredness and January Issuing/Treasury Create enumeration. Refund event coverage and Refund BLIK/Swish code disclosure are independent. Version-specific card and wallet details provide schema scope, with population timing only when the specific capture states it.

On Basil Pay with Stripe Balance, the current concept's Reporting line groups the two connected-account enum values under negative. Propose one independently reviewed concept replacement for that exact sentence. Preserve the negative connected-account payment debit and explicitly positive connected-account refund debit reversal, dated to the Basil evidence. The positive platform payment uses the existing payment type. Keep the current platform object locator and the independent concept reporting-category context.

The December Charge network transaction ID note lists returned, omitted and null cases with different brand and outcome scopes. Do not project the Interac fragment into a common exact JSON path. The November Treasury InboundTransfer nullable response field is distinct from the Create requirement, and its hyperlink names origin_payment_method_details separately from the changed origin_payment_method.

## Exact source-section titles

- changelog-acacia-2024-10-28-alma uses October 2024 Acacia Alma API support in wiki/sources/source-stripe-alma.md.
- changelog-acacia-2024-10-28-billing-credits-credit-note uses October 2024 Acacia Credit Note pre-tax credits in wiki/sources/source-stripe-api-credit-notes-object.md.
- changelog-acacia-2024-10-28-billing-credits-invoice uses October 2024 Acacia pre-tax credit reporting in wiki/sources/source-stripe-api-invoices-object.md.
- changelog-acacia-2024-10-28-customer-portal-schedule-downgrades uses October 2024 Acacia scheduled Portal downgrades in wiki/sources/source-stripe-api-customer-portal-configurations-create.md.
- changelog-acacia-2024-10-28-disable-stripe-user-authentication-account-sessions uses October 2024 Acacia component authentication controls in wiki/sources/source-stripe-api-account-sessions-object.md.
- changelog-acacia-2024-10-28-pricing-groups-account-objects uses October 2024 Acacia Account pricing groups in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-acacia-2024-10-28-refund-webhook-update uses October 2024 Acacia refund webhook coverage in wiki/sources/source-stripe-refunds.md.
- changelog-acacia-2024-10-28-south-korean-payment-methods uses October 2024 Acacia South Korean payment method API surfaces in wiki/sources/source-stripe-korea-payment-methods.md.
- changelog-acacia-2024-10-28-tax-retail-delivery-fee uses October 2024 Acacia retail delivery fee tax type in wiki/sources/source-stripe-api-tax-rates-object.md.
- changelog-acacia-2024-10-28-tax-validate-location-auto uses October 2024 Acacia automatic tax location validation in wiki/sources/source-stripe-api-customers-update.md.
- changelog-acacia-2024-11-20-account-disabled-reason uses November 2024 Acacia Account disabled reason types in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-acacia-2024-11-20-account-sessions-stripe-authentication-response uses November 2024 Acacia Account Session authentication response in wiki/sources/source-stripe-api-account-sessions-object.md.
- changelog-acacia-2024-11-20-adaptive-pricing-param uses November 2024 Acacia Adaptive Pricing override in wiki/sources/source-stripe-api-checkout-sessions-create.md.
- changelog-acacia-2024-11-20-add-merchant-currency-and-merchant-amount-on-create-testmode-authorization-method uses November 2024 Acacia test-mode authorization amounts in wiki/sources/source-stripe-api-issuing-authorizations-test-mode-create.md.
- changelog-acacia-2024-11-20-authorizer-person-api uses November 2024 Acacia Person authorizer relationship in wiki/sources/source-stripe-api-persons-object.md.
- changelog-acacia-2024-11-20-inbound-transfers-optional-pm uses November 2024 Acacia InboundTransfer origin payment method in wiki/sources/source-stripe-api-treasury-inbound-transfers-object.md.
- changelog-acacia-2024-11-20-new-bank-transfer-beneficiary-information uses November 2024 Acacia bank transfer beneficiary details in wiki/sources/source-stripe-customer-balance-funding-instructions.md.
- changelog-acacia-2024-11-20-refunds-network-decline-code uses November 2024 Acacia refund network decline codes in wiki/sources/source-stripe-refunds.md.
- changelog-acacia-2024-11-20-service-tax uses November 2024 Acacia service tax type in wiki/sources/source-stripe-api-tax-rates-object.md.
- changelog-acacia-2024-11-20-south-korea-payment-methods uses November 2024 Acacia South Korean Checkout capture and saving in wiki/sources/source-stripe-api-checkout-sessions-create.md.
- changelog-acacia-2024-11-20-submit-type-recurring-cpl uses November 2024 Acacia recurring Checkout submit type in wiki/sources/source-stripe-api-checkout-sessions-create.md.
- changelog-acacia-2024-12-18-add-disabled-reason uses December 2024 Acacia automatic tax disabled reason in wiki/sources/source-stripe-api-invoices-object.md.
- changelog-acacia-2024-12-18-add-trial-days-update-payment-links-api uses December 2024 Acacia Payment Link trial period update in wiki/sources/source-stripe-payment-links.md.
- changelog-acacia-2024-12-18-billing-credits-invoice-voiding uses December 2024 Acacia billing credits after invoice voiding in wiki/sources/source-stripe-usage-based-billing-credits-overview.md.
- changelog-acacia-2024-12-18-business-profile-revenue-worker-count uses December 2024 Acacia optional business profile response fields in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-acacia-2024-12-18-cards-sources-allow-redisplay uses December 2024 Acacia Card and Source redisplay controls in wiki/sources/source-stripe-api-cards-object.md.
- changelog-acacia-2024-12-18-charge-display-network-transaction-id uses December 2024 Acacia Charge network transaction ID in wiki/sources/source-stripe-api-charges-object.md.
- changelog-acacia-2024-12-18-charge-pm-details uses December 2024 Acacia Amazon Pay and Revolut Pay funding details in wiki/sources/source-stripe-api-charges-object.md.
- changelog-acacia-2024-12-18-issuing-auths-when-stripe-unavailable uses December 2024 Acacia Issuing network fallback authorizations in wiki/sources/source-stripe-api-issuing-authorizations-object.md.
- changelog-acacia-2024-12-18-issuing-merchant-tax-id uses December 2024 Acacia Issuing merchant tax ID in wiki/sources/source-stripe-api-issuing-authorizations-object.md.
- changelog-acacia-2024-12-18-network-advice-code-network-decline-code uses December 2024 Acacia network advice and decline codes in wiki/sources/source-stripe-api-errors.md.
- changelog-acacia-2024-12-18-new-bank-transfer-beneficiary-information uses December 2024 Acacia bank transfer beneficiary addresses in wiki/sources/source-stripe-bank-transfers-accept-payment.md.
- changelog-acacia-2024-12-18-payout-minimum-balance uses December 2024 Acacia payout minimum balance transactions in wiki/sources/source-stripe-payouts-minimum-balance.md.
- changelog-acacia-2024-12-18-portal-config-schedule-at-period-end-required uses December 2024 Acacia Portal schedule response requiredness in wiki/sources/source-stripe-api-customer-portal-configurations-object.md.
- changelog-acacia-2024-12-18-tax-ids-19-new-countries uses December 2024 Acacia tax IDs for 19 countries in wiki/sources/source-stripe-billing-customer-tax-ids.md.
- changelog-acacia-2024-12-18-trace-id-sdk uses December 2024 Acacia payout trace ID requiredness in wiki/sources/source-stripe-api-payouts-object.md.
- changelog-acacia-2025-01-27-add-phone-number-collection-update-payment-links-api uses January 2025 Acacia Payment Link phone collection update in wiki/sources/source-stripe-payment-links.md.
- changelog-acacia-2025-01-27-charge-outcome-advice-code uses January 2025 Acacia Charge outcome and error advice codes in wiki/sources/source-stripe-api-charges-object.md.
- changelog-acacia-2025-01-27-directorship-declaration uses January 2025 Acacia directorship declaration in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-acacia-2025-01-27-issuing-treasury-embedded-components uses January 2025 Acacia Issuing and Treasury embedded components in wiki/sources/source-stripe-api-account-sessions.md.
- changelog-acacia-2025-01-27-multi-fa uses January 2025 Acacia multiple Treasury Financial Accounts in wiki/sources/source-stripe-api-treasury-financial-accounts.md.
- changelog-acacia-2025-01-27-ownership-exemption-reason-accounts-api uses January 2025 Acacia ownership exemption reason in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-acacia-2025-01-27-pay-by-bank-lpm uses January 2025 Acacia Pay by Bank API support in wiki/sources/source-stripe-pay-by-bank.md.
- changelog-acacia-2025-01-27-paypal-country uses January 2025 Acacia PayPal buyer country in wiki/sources/source-stripe-api-charges-object.md.
- changelog-acacia-2025-01-27-proof-of-ultimate-beneficial-ownership-document-support uses January 2025 Acacia beneficial ownership document in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-acacia-2025-02-24-billing-credits-price-level-applicability uses February 2025 Acacia Billing Credit price scope in wiki/sources/source-stripe-usage-based-billing-credits-setup.md.
- changelog-acacia-2025-02-24-checkout-sessions-collected-info uses February 2025 Acacia Checkout collected information in wiki/sources/source-stripe-api-checkout-sessions-object.md.
- changelog-acacia-2025-02-24-cs-make-billing-country-and-email-field-optional-for-klarna-payments uses February 2025 Acacia Klarna optional billing fields in wiki/sources/source-stripe-klarna-accept-payment.md.
- changelog-acacia-2025-02-24-products-default-price-data-metadata-field uses February 2025 Acacia inline default Price metadata in wiki/sources/source-stripe-products-prices.md.
- changelog-acacia-2025-02-24-target-date uses February 2025 Acacia bank debit target date in wiki/sources/source-stripe-bank-debits.md.
- changelog-basil-2025-03-31-add-billie uses March 2025 Basil Billie API support in wiki/sources/source-stripe-billie.md.
- changelog-basil-2025-03-31-add-checkout-session-custom-ui-mode uses March 2025 Basil Checkout custom UI mode in wiki/sources/source-stripe-api-checkout-sessions-create.md.
- changelog-basil-2025-03-31-add-support-for-multiple-partial-payments-on-invoices uses March 2025 Basil multiple partial payments on invoices in wiki/sources/source-stripe-api-invoices-object.md.
- changelog-basil-2025-03-31-add-pay-with-stripe-balance-bt-types uses March 2025 Basil Pay with Stripe Balance transaction types in wiki/sources/source-stripe-api-balance-transactions-object.md.
- changelog-basil-2025-03-31-add-presentment-details uses March 2025 Basil Adaptive Pricing presentment details in wiki/sources/source-stripe-adaptive-pricing.md.
- changelog-basil-2025-03-31-adds-new-parent-field-to-invoicing-objects uses March 2025 Basil invoicing parent migration in wiki/sources/source-stripe-api-invoices-object.md.
- changelog-basil-2025-03-31-adds-requirement-error-codes uses March 2025 Basil requirement error codes in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-basil-2025-03-31-availability-of-additional-kyc-data uses March 2025 Basil read-only KYC fields in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-basil-2025-03-31-billing-credit-webhooks uses March 2025 Basil Billing Credit webhook types in wiki/sources/source-stripe-api-events-types.md.
- changelog-basil-2025-03-31-checkout-legacy-subscription-upgrade uses March 2025 Basil subscription Checkout completion in wiki/sources/source-stripe-api-checkout-sessions-object.md.
- changelog-basil-2025-03-31-checkout-session-remove-shipping-details uses March 2025 Basil Checkout shipping details migration in wiki/sources/source-stripe-api-checkout-sessions-object.md.
- changelog-basil-2025-03-31-default-layout-of-payment-element uses March 2025 Basil Payment Element layout defaults in wiki/sources/source-stripe-payment-element.md.
- changelog-basil-2025-03-31-default-value-payment-links-custom-fields uses March 2025 Basil Payment Link custom field defaults in wiki/sources/source-stripe-payment-links.md.
- changelog-basil-2025-03-31-deprecate-interac-present-manual-capture-method uses March 2025 Basil Interac capture method migration in wiki/sources/source-stripe-terminal-regional.md.
