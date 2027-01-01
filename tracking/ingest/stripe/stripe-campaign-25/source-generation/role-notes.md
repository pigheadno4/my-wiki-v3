# Stripe S25 source-generation notes

Use the assigned capture and approved target. Read rules/ingest-roles.md, the trusted order and the routing receipt. Complete a full numbered raw read through EOF when drafting and in the initial independent review. Keep all canonical metadata, existing provenance and original nonempty lines. Use the exact listed new heading at the approved substantive section and add the path-qualified exact raw filename in Raw Sources. Distinguish the archived prose, REST coverage, SDK surface and SDK-upgrade variants.

Copy the exact Stripe-Version from the upgrade instruction. July and August contain separate Basil and dated preview notes. September and October contain separate Clover and dated preview notes. The seven Stripe.js September releases use the dated Stripe.js release designation without assigning a REST version header. In Markdown tables escape wiki-link alias pipes.

Keep the dated PayPay release notes distinct. The August PayPay Accounts v1 settings and September public preview have distinct proof and scopes. In the September preview, the REST schema rows list SetupIntent surfaces but the prose limits the public preview to single-use payments. Qualify duplicated or mismatched endpoint anchors. Current PayPay and Connect guides remain separately dated.

The September inline product unit label has distinct dated preview and Clover notes. Distinguish exact REST operations and nested parameter paths from the prose rationale and the APIs only listed in Impact. July invoice-template selection concerns post-payment invoice creation and ordinary Payment Link Create, Update and object pairs. Preserve the separate SDK coverage.

Keep July Balance Settings settlement override rename, July schedule customization, August payments wrapper, September Clover Balance Settings and September preview per-currency limits separately dated. Preserve surrounding evidence about different surfaces, old Accounts v1 settlement limits, and no runtime outcomes. The October Balance Settings update event is a separate source with exact event type and payload boundary.

Keep the July schedule phase duration introduction, August iterations preview removal, and September Clover removal separately dated. September shows both the earlier header in an old request example and the actual Clover upgrade pin. Scope the historical examples, inputs and readback before qualifying current guide prose.

Keep the Accounts v2 Connect Account Links and Accounts v2 configuration changes separate from Accounts v1 errors. For the September defaults profile move, retain the exact old and replacement paths, update behavior and distinct later authorities. Keep v1 risk review, legal hold, business type and verification data errors independently dated and scoped.

For the August Charge readback, preserve the complete named method list and exact nested surfaces. The July Cash App and earlier network transaction ID entries have different coverage. The July Pix Checkout future-use limitation and August Pix IOF object additions have different operation scope. Preserve the separately dated save guide. The July UPI settings preview concerns versioned Invoice and Subscription mandate fields and readback. Treat the QuotePreviewInvoice labels separately and keep actual mandate execution and Checkout Session scope separate.

Keep the September Discount source-property migration separate from the same-date Promotion Code coupon-to-promotion request and object migration. Keep September Checkout conversion removal adjacent to the March presentment transition. Cite exact integration-currency and presentment-currency paths by surface. Keep July Portal quantity adjustment and September Portal trial behavior separate and record operation-specific fields.

August Payment Records and September itemized proration changes require exact versions and independent report/create/readback coverage. Preserve amount signs, discount object structures and all source-specific limits without extrapolating from current operation docs.

The archived July Instant Payouts promotion notes document the same component on distinct preview and Basil API tracks. Place the dated subsections together under Client secret and component permissions. Distinguish the available amount, the offer to initiate and the payout result. For the August Payout Details notes, share the same parent and keep separate exact-source sections. The public-preview product status shares the Basil header. Avoid invented general availability, sequencing or payout execution.

The August and September flexible billing defaults preserve distinct preview and Clover deployment scope. Limit the September older-version statement to the non-preview comparison. Distinguish explicit request overrides, API and Dashboard surfaces, Dashboard cohorts, and already existing subscriptions.

Balance Settings Clover documents Retrieve and Update for platforms and a particular empty override input. Its preview link does not change the Clover REST pin. The earlier Balance Settings versions are historical. The September Radar Review Clover enum additions stand alongside the July dated preview prose/table conflict. The Clover note gives neither an event mapping nor a runtime fixture. Keep Issuing risk readback values and test-helper input fields in distinct scopes.

The September Meter Usage preview has exact request and response rename directions and moves row pagination to a wrapper. Keep current operation references separate, preserve or move the preexisting navigational link without duplicate rows, and avoid a cursor iteration or account-access inference.

Use Stripe.js release scope for browser changes. The saved-payment-method defaults distinguish Session customer ID redisplay from the save option collection and each explicit browser opt-out. The postal-code note enumerates Canada, the United Kingdom and Puerto Rico for the old automatic behavior. Preserve the disabled-automatic-tax remediation scope, required Checkout collecting the full address, and custom Payment Element fields without implying AVS or acceptance.

For the Stripe.js client-secret change, keep the exact allowed or rejected Intent states, Elements initialization and form rendering separate from server confirmation or status transitions. For hosted redirect removal, distinguish client API removal, hosted Session URL usage and Payment Link navigation. For deprecated Elements, reproduce the exact literal removed functions, two replacement functions and failure scope, with no unsupported package minimum or method removal implication.

## Exact source-section titles

- changelog-basil-2025-07-30-balance-settings-delay-days-rename uses July 2025 preview Balance Settings settlement timing rename in wiki/sources/source-stripe-payouts.md.
- changelog-basil-2025-07-30-billing-thresholds uses July 2025 Basil flexible-billing thresholds in wiki/sources/source-stripe-usage-based-billing-thresholds-setup.md.
- changelog-basil-2025-07-30-cancel-at-enums uses July 2025 Basil flexible billing cancellation enums in wiki/sources/source-stripe-subscriptions-cancel.md.
- changelog-basil-2025-07-30-checkout-origin-context uses July 2025 Basil Checkout app-to-web origin context in wiki/sources/source-stripe-api-checkout-sessions-create.md.
- changelog-basil-2025-07-30-checkout-payment-link-invoice-rendering-templates uses July 2025 Basil post-payment invoice rendering templates in wiki/sources/source-stripe-checkout-receipts.md.
- changelog-basil-2025-07-30-cs-upi-pmo-subscription-support uses July 2025 preview UPI mandates on Invoices and Subscriptions in wiki/sources/source-stripe-upi-autopay.md.
- changelog-basil-2025-07-30-customer-portal-subscription-update-quantity-limits uses July 2025 Basil Portal quantity adjustment in wiki/sources/source-stripe-api-customer-portal-configurations-create.md.
- changelog-basil-2025-07-30-disable-future-usage-of-pix-in-checkout-sessions uses July 2025 Basil Pix Checkout future-use restriction in wiki/sources/source-stripe-pix-accept-payment.md.
- changelog-basil-2025-07-30-enable-v2-account-links-api-for-connect uses July 2025 preview Connect Account Links in wiki/sources/source-stripe-api-v2-core-account-links-create.md.
- changelog-basil-2025-07-30-instant-payouts-promotion-embedded-component uses July 2025 preview embedded Instant Payouts promotion in wiki/sources/source-stripe-api-account-sessions-object.md.
- changelog-basil-2025-07-30-instant-payouts-promotion-embedded-component-ga uses July 2025 Basil embedded Instant Payouts promotion in wiki/sources/source-stripe-api-account-sessions-object.md.
- changelog-basil-2025-07-30-payout-method-updated-webhook-event uses July 2025 preview Global Payouts payout method update event in wiki/sources/source-stripe-api-v2-core-events-event-types.md.
- changelog-basil-2025-07-30-payout-schedule-customization-on-balance-settings uses July 2025 preview Balance Settings payout schedule in wiki/sources/source-stripe-payouts.md.
- changelog-basil-2025-07-30-support-mixed-intervals uses July 2025 Basil mixed interval subscriptions in wiki/sources/source-stripe-subscriptions-mixed-interval.md.
- changelog-basil-2025-08-27-3p-tax uses August 2025 Basil flexible billing third-party tax in wiki/sources/source-stripe-subscriptions-billing-mode.md.
- changelog-basil-2025-08-27-add-preventions-to-dispute uses August 2025 Basil Dispute Preventions in wiki/sources/source-stripe-disputes-api.md.
- changelog-basil-2025-08-27-add-invoice-items-metadata-and-period uses August 2025 Basil schedule invoice item metadata and period in wiki/sources/source-stripe-subscriptions-schedules.md.
- changelog-basil-2025-08-27-add-paypay-payments-settings uses August 2025 Basil PayPay Accounts v1 onboarding in wiki/sources/source-stripe-paypay.md.
- changelog-basil-2025-08-27-balance-settings-nested-in-payments-field uses August 2025 preview Balance Settings payments wrapper in wiki/sources/source-stripe-payouts-minimum-balance.md.
- changelog-basil-2025-08-27-cs-add-excluded-payment-method-types-pi uses August 2025 Basil PaymentIntent payment method exclusions in wiki/sources/source-stripe-payment-intents.md.
- changelog-basil-2025-08-27-embedded-payout-details uses August 2025 Basil embedded Payout Details in wiki/sources/source-stripe-api-account-sessions-object.md.
- changelog-basil-2025-08-27-embedded-payout-details-public-preview uses August 2025 Basil embedded Payout Details public preview in wiki/sources/source-stripe-api-account-sessions-object.md.
- changelog-basil-2025-08-27-financial-account-display-name uses August 2025 preview Money Management FinancialAccount display name in wiki/sources/source-stripe-api-treasury-financial-accounts.md.
- changelog-basil-2025-08-27-issuing-custom-expiration-dates uses August 2025 Basil Issuing virtual card expiration in wiki/sources/source-stripe-api-issuing-cards-create.md.
- changelog-basil-2025-08-27-make-cvc-optional uses August 2025 Basil simulated reader CVC optionality in wiki/sources/source-stripe-terminal-testing.md.
- changelog-basil-2025-08-27-mandates-listing-support uses August 2025 preview Mandates List and latest active mandate in wiki/sources/source-stripe-api-mandates-object.md.
- changelog-basil-2025-08-27-payment-records uses August 2025 preview Payment Records field migration in wiki/sources/source-stripe-payment-records.md.
- changelog-basil-2025-08-27-pix-payments-iof-tax uses August 2025 Basil Pix IOF tax fields in wiki/sources/source-stripe-pix.md.
- changelog-basil-2025-08-27-remove-schedule-phase-iterations uses August 2025 preview schedule iterations removal in wiki/sources/source-stripe-subscriptions-schedules.md.
- changelog-basil-2025-08-27-terminal-paynow-api uses August 2025 Basil Terminal PayNow Charge details in wiki/sources/source-stripe-api-charges-object.md.
- changelog-basil-2025-08-27-transaction-id uses August 2025 Basil Charge payment-method transaction IDs in wiki/sources/source-stripe-api-charges-object.md.
- changelog-basil-2025-08-27-v2-accounts-configuration-deactivation uses August 2025 preview Accounts v2 configuration deactivation in wiki/sources/source-stripe-api-v2-core-accounts-update.md.
- changelog-clover-2025-09-30-add-discount-source-property uses September 2025 Clover Discount source migration in wiki/sources/source-stripe-api-discounts-object.md.
- changelog-clover-2025-09-30-add-japan-fields-to-terminal-locations uses September 2025 Clover Terminal Location fields in Japan in wiki/sources/source-stripe-terminal-locations-and-zones.md.
- changelog-clover-2025-09-30-add-paypay-public-preview uses September 2025 PayPay single-use preview in wiki/sources/source-stripe-paypay.md.
- changelog-clover-2025-09-30-add-product-data-unit-label-preview uses September 2025 preview inline product unit labels in wiki/sources/source-stripe-products-prices.md.
- changelog-clover-2025-09-30-balance-settings-ga uses September 2025 Clover Balance Settings launch in wiki/sources/source-stripe-payouts.md.
- changelog-clover-2025-09-30-billing-cycle-anchor-resets-during-phase-computation uses September 2025 Clover schedule phase end computation in wiki/sources/source-stripe-subscriptions-schedules.md.
- changelog-clover-2025-09-30-billing-mode-default-flexible uses September 2025 Clover flexible billing default in wiki/sources/source-stripe-subscriptions-billing-mode.md.
- changelog-clover-2025-09-30-business-type-error-code uses September 2025 Clover business type verification error in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-clover-2025-09-30-checkout-capture-method-per-payment-method uses September 2025 Clover Checkout capture method overrides in wiki/sources/source-stripe-api-checkout-sessions-create.md.
- changelog-clover-2025-09-30-checkout-sessions-tax-and-invoice-settings uses September 2025 preview Checkout Session tax and invoice updates in wiki/sources/source-stripe-api-checkout-sessions-update.md.
- changelog-clover-2025-09-30-client-secret-reuse uses September 2025 Clover Stripe.js Intent state validation in wiki/sources/source-stripe-web-elements-overview.md.
- changelog-clover-2025-09-30-custom-checkout-saved-payment-method-defaults uses September 2025 Clover Stripe.js saved payment method defaults in wiki/sources/source-stripe-save-during-payment-elements.md.
- changelog-clover-2025-09-30-customer-business-individual-names uses September 2025 Clover Customer business and individual names in wiki/sources/source-stripe-api-customers-create.md.
- changelog-clover-2025-09-30-customer-portal-trial-behavior uses September 2025 Clover Portal trial update behavior in wiki/sources/source-stripe-api-customer-portal-configurations-create.md.
- changelog-clover-2025-09-30-expanded-risk-requirement-descriptions uses September 2025 Clover risk review and legal hold requirements in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-clover-2025-09-30-financial-connections-payment-method-error-codes uses September 2025 Clover Financial Connections payment method errors in wiki/sources/source-stripe-api-errors.md.
- changelog-clover-2025-09-30-issuing-card-second-line uses September 2025 Clover Issuing Card second line in wiki/sources/source-stripe-api-issuing-cards-object.md.
- changelog-clover-2025-09-30-itemize-proration-discount-amounts uses September 2025 Clover itemized proration discounts in wiki/sources/source-stripe-subscriptions-billing-mode.md.
- changelog-clover-2025-09-30-minimum-balance-by-currency-on-balance-settings uses September 2025 preview per-currency payout minimums in wiki/sources/source-stripe-payouts-minimum-balance.md.
- changelog-clover-2025-09-30-moving-identity-fields uses September 2025 preview Accounts v2 defaults profile migration in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-clover-2025-09-30-payments-field-optional-for-update-balance-settings uses September 2025 preview Balance Settings payments optionality in wiki/sources/source-stripe-api-balance-balance-object.md.
- changelog-clover-2025-09-30-polymorphic-coupon uses September 2025 Clover promotion code coupon migration in wiki/sources/source-stripe-subscriptions-coupons.md.
- changelog-clover-2025-09-30-postal-code-in-card-form-for-non-us-countries uses September 2025 Clover Stripe.js regional card postal codes in wiki/sources/source-stripe-how-checkout-works.md.
- changelog-clover-2025-09-30-product-data-unit-label uses September 2025 Clover inline product unit labels in wiki/sources/source-stripe-payment-line-items.md.
- changelog-clover-2025-09-30-radar-manual-review-enum uses September 2025 Clover Radar Review closure reason enum in wiki/sources/source-stripe-radar-reviews.md.
- changelog-clover-2025-09-30-remove-checkout-session-currency-conversion-field uses September 2025 Clover Checkout currency conversion removal in wiki/sources/source-stripe-adaptive-pricing.md.
- changelog-clover-2025-09-30-remove-iterations uses September 2025 Clover schedule iterations removal in wiki/sources/source-stripe-subscriptions-schedules.md.
- changelog-clover-2025-09-30-remove-redirect-to-checkout uses September 2025 Clover Stripe.js Checkout redirect removal in wiki/sources/source-stripe-checkout-quickstart.md.
- changelog-clover-2025-09-30-restructure-smart-disputes-recommended-evidence uses September 2025 preview Smart Disputes recommended evidence restructuring in wiki/sources/source-stripe-smart-disputes-setup.md.
- changelog-clover-2025-09-30-risk-levels-issuing-authorizations uses September 2025 Clover Issuing authorization risk levels in wiki/sources/source-stripe-api-issuing-authorizations-object.md.
- changelog-clover-2025-09-30-stripejs-deprecated-elements-removal uses September 2025 Clover Stripe.js deprecated Element removal in wiki/sources/source-stripe-payment-element.md.
- changelog-clover-2025-09-30-tax-calculation-provider uses September 2025 Clover default Tax calculation provider in wiki/sources/source-stripe-api-tax-settings-object.md.
- changelog-clover-2025-09-30-update-meter-usage-fields uses September 2025 preview Meter Usage result fields in wiki/sources/source-stripe-billing-subscriptions-usage-based-analytics.md.
- changelog-clover-2025-10-29-accounts-verification-data-error uses October 2025 preview Account verification data error in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-clover-2025-10-29-balance-settings-updated-webhook uses October 2025 Clover Balance Settings update event in wiki/sources/source-stripe-api-events-types.md.
- changelog-clover-2025-10-29-credit-grant-optional-category uses October 2025 Clover Credit Grant optional category in wiki/sources/source-stripe-usage-based-billing-credits-setup.md.
- changelog-clover-2025-10-29-crypto-network-solana uses October 2025 Clover Solana Charge network in wiki/sources/source-stripe-api-charges-object.md.
