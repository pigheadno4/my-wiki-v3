# Stripe S24 source-generation notes

Use only the pinned, individually approved capture and target. Read rules/ingest-roles.md and the trusted invocation. Complete a full numbered read through EOF before drafting and for the first independent review. Use the exact promotion heading and the relevant already approved placement in the target. Preserve prior raw entries, canonical metadata and original nonempty body lines. Include path-qualified exact raw filename in Raw Sources. Date historical claims and keep exact versioned API, release prose, SDK binding and SDK upgrade scopes separate.

The four later Basil family dates contain both GA .basil and dated .preview captures. Copy the exact REST header from the raw. Do not name a preview change .basil solely due to its release URL. Keep current and versioned operation authorities separate. In Markdown tables escape wiki-link alias delimiters to preserve table cell boundaries.

The March hosted invoice payment saving change is an account-level control for one-time payments. The REST table names the child field on Account Update and object, with only the invoices parent on Create. Keep this distinct from Link display, one-time or subscription settings elsewhere, Checkout and actual saving or reuse outcomes.

Keep April Global Payouts and June Money Management enhancement in distinct historical subsections under the API changelog Named release families and preview companions. Both pin a dated preview even though their URLs are under Basil. April distinguishes the launch geographies, third-party Outbound Payments versus self Outbound Transfers, hosted Recipient Onboarding, REST event and error inventories and separate SDK extras. June changes Financial Account, ReceivedCredit and outbound errors on distinct resource paths. Treat November operation guides as separate authorities. No account access, timing, event ordering, settlement, per-operation error cause or coverage inference.

April Accounts v2 Stripe Tax validation sets validate_location on the Customer configuration, without an exact child path or error in that historical note. The November Update error table separately states its initial Customer configuration prohibition and the no-identity-field rule for customer-only Accounts. Keep the version, pathways and limits distinct from Customers v1 validation. June stablecoin API schema is separate from current product eligibility, successful SetupIntent use and actual Subscription execution. Keep archived Klarna preview and GA routes distinct.

March legacy usage-based billing retirement and May billing threshold restoration are separate. March removed legacy usage APIs and reported threshold removal; May restores billing_thresholds, with impact wording naming March and REST rows pinned to May. Preserve each exact scope instead of implying legacy reporting returned. June flexible billing is opt-in at launch with a classic default and one-way migration, separate from a later default change and private preview.

Keep the April flexible billing preview, June Basil flexible billing launch and June preview billing_mode object migration distinct. April gives three example anchor differences; June GA keeps classic as default at that release; June preview removes the string form and relocates the update timestamp with scope-specific requiredness. The later comparison capture remains separately dated. Terminal WeChat Pay/Affirm shows separate Reader Confirm and Process scopes and does not establish URL requirements by method or current access.

The April Tax ID body names eleven countries including the Philippines while the exact title and request/object tables establish ten additions and give no Philippine value. Put a visible warning beside the dated enum mapping and preserve the separate Tax Registration changes. The March Invoice pricing and tax migrations and the May Invoice payment attachment note cover different operations and resource fields. Keep March InvoicePayment relationships and the May attach_payment and mixed Credit Note allocation evidence separate, including the event scope and current operation authority.

Keep March Klarna and April Affirm hosted send_invoice release facts beside the relevant later product evidence. Affirm May subscription-invoice exclusion and November Unsupported cell need visible separate scope. The source does not prove automatic recurring charges. March partial capture and cancellation removed certain Refund objects and changed returned reasons, events and balance rows. Preserve normal explicit Refund scope, distinct request cancellation enums and the November Cancel reference's money-effect wording without equating it to creation of Refund objects.

The June proof of address preview table names Create, Update and object, while its literal Create and Update links lead to the Update page and response anchors. Describe the routing qualification and distinct SDK request rows without inferring new permission, account eligibility, or accepted document format. June flexible payout schedule monthly and weekly fields are distinct even where the weekly prose points to a monthly anchor.

The May Privacy Redaction validation error change uses preview in the precise REST table and upgrade header, while introductory links use Basil. Preserve the typed object and separately dated nullable condition. The Tax Association preview changes object fields and does not change Find input or establish mappings from old states. Keep earlier PaymentIntent tax hooks rename separate from Tax Association result semantics.

July Radar Review closure reasons has a material internal discrepancy. Its prose adds payment_never_settled and acknowledged while REST and SDK change tables mark closed_reason and reason removed. Preserve both evidence statements in a visible warning. Do not infer the preview wire schema or delivery contract from the conflicted note.

June Accounts v1 proof of address uses the named Basil version and explicitly covers Create and Update inputs. June Accounts v2 proof of address uses the preview and names the object as well. Keep those paths, identity scopes and literal links separate. Neither establishes current documents accepted or a successful verification.

The March Issuing network_fallback reason is a later request_history enum addition. Preserve December's historically qualified reply-by-network reason values and event scope as separate. Issuing expired versus reversed likewise has its own March enum change and November List discrepancy. Vault and Forward's described safe retry is limited to a timeout before an upstream connection; no broader idempotency or retry guarantee.

The March amount-off forever coupon restriction and January 2026 Clover reversal are dated history. Keep coupon creation, fresh use, preexisting discounts, Dashboard versus API operation conditions and the invoice workaround distinct. The April organization Connect webhook requirement to use context with Stripe-Context does not broaden to every event or remove account.

March Basil removes the page token from two v2 List endpoints. The separate later Events and Event Destinations List references document an optional page query and response pagination URLs. Keep the unresolved version boundary visible and limit the historical removal to these two endpoints. July Radar GA-family companion documents narrower prose and a no-impact REST row, distinct from conflicting dated preview tables.

July Money Management v2 financial-address requirement is a third distinct named-release preview subsection. The capture limits the HTTP 400 remediation to missing active FinancialAddress for affected outbound flows. Keep regions, activation timing, retry results, Treasury v1 and the explicit test helper separate. Alongside April launch and June migration, preserve the original API changelog and avoid collapsing their versions or scopes.

## Exact source-section titles

- changelog-basil-2025-03-31-deprecate-legacy-usage-based-billing uses March 2025 Basil legacy usage billing retirement in wiki/sources/source-stripe-billing-subscriptions-usage-based-legacy.md.
- changelog-basil-2025-03-31-deprecate-singular-coupon-promotion-code uses March 2025 Basil stackable discount migration in wiki/sources/source-stripe-subscriptions-coupons.md.
- changelog-basil-2025-03-31-deprecate-subscription-current-period-start-and-end uses March 2025 Basil subscription item periods in wiki/sources/source-stripe-api-subscriptions-object.md.
- changelog-basil-2025-03-31-deprecate-total-count-expansion uses March 2025 Basil List total_count expansion removal in wiki/sources/source-stripe-api-pagination.md.
- changelog-basil-2025-03-31-hosted-payment-method-save uses March 2025 Basil Hosted Invoice Page payment method saving in wiki/sources/source-stripe-api-accounts-update.md.
- changelog-basil-2025-03-31-invoice-manual-tax-amount-fields uses March 2025 Basil manual invoice line tax fields in wiki/sources/source-stripe-subscriptions-invoices.md.
- changelog-basil-2025-03-31-invoice-preview-api-deprecations uses March 2025 Basil migration from Upcoming Invoice in wiki/sources/source-stripe-api-invoices-create-preview.md.
- changelog-basil-2025-03-31-invoice-pricing-configurations uses March 2025 Basil invoice item pricing migration in wiki/sources/source-stripe-api-invoiceitems-object.md.
- changelog-basil-2025-03-31-invoice-tax-configurations uses March 2025 Basil invoice and credit note tax migration in wiki/sources/source-stripe-api-invoices-object.md.
- changelog-basil-2025-03-31-issuing-authorizations-expired uses March 2025 Basil Issuing authorization expiry status in wiki/sources/source-stripe-api-issuing-authorizations-object.md.
- changelog-basil-2025-03-31-issuing-json-webhook uses March 2025 Basil Issuing authorization JSON response in wiki/sources/source-stripe-api-issuing-authorizations-object.md.
- changelog-basil-2025-03-31-klarna-send-invoice uses March 2025 Basil Klarna on the Hosted Invoice Page in wiki/sources/source-stripe-klarna.md.
- changelog-basil-2025-03-31-lient-param-optional-wechatpay-before-confirmation uses March 2025 Basil WeChat Pay client timing in wiki/sources/source-stripe-wechat-pay-accept-payment.md.
- changelog-basil-2025-03-31-meters-last-agg-formula uses March 2025 Basil last meter aggregation in wiki/sources/source-stripe-usage-based-billing-meters-configure.md.
- changelog-basil-2025-03-31-naver-pay-payment-method uses March 2025 Basil Naver Pay PaymentMethod update restriction in wiki/sources/source-stripe-payment-methods.md.
- changelog-basil-2025-03-31-naver-pay-recurring uses March 2025 Basil Naver Pay saving and reuse in wiki/sources/source-stripe-naver-pay-set-up-future-payments.md.
- changelog-basil-2025-03-31-new-customer-transaction-types uses March 2025 Basil Checkout subscription balance transactions in wiki/sources/source-stripe-customer-balance.md.
- changelog-basil-2025-03-31-new-network-fallback-issuing-authorization-reason-code uses March 2025 Basil Issuing network fallback reason in wiki/sources/source-stripe-api-issuing-authorizations-object.md.
- changelog-basil-2025-03-31-nz-bank-account uses March 2025 Basil New Zealand BECS Debit API support in wiki/sources/source-stripe-nz-becs-debit.md.
- changelog-basil-2025-03-31-political-exposure-persons-api uses March 2025 Basil Person political exposure enum in wiki/sources/source-stripe-api-persons-object.md.
- changelog-basil-2025-03-31-remove-page-event-destinations uses March 2025 Basil v2 Events and Event Destinations pagination in wiki/sources/source-stripe-api-v2-overview.md.
- changelog-basil-2025-03-31-remove-refund-from-partial-capture-and-payment-cancellation-flow uses March 2025 Basil partial capture and cancellation refund changes in wiki/sources/source-stripe-refunds.md.
- changelog-basil-2025-03-31-restrict-coupon-duration uses March 2025 Basil coupon duration restriction and reversal in wiki/sources/source-stripe-subscriptions-coupons.md.
- changelog-basil-2025-03-31-terminal-mobile-wallets-setup-intents-error-code uses March 2025 Basil Terminal mobile wallet setup error in wiki/sources/source-stripe-terminal-save-directly.md.
- changelog-basil-2025-03-31-vault-forward-api-returns-402 uses March 2025 Basil Vault and Forward preconnection timeouts in wiki/sources/source-stripe-vault-and-forward.md.
- changelog-basil-2025-04-30-accounts-v2-3p-api-ref uses April 2025 Accounts v2 third-party tax preview in wiki/sources/source-stripe-api-v2-core-accounts.md.
- changelog-basil-2025-04-30-add-minority-owned-business-designation-to-business-profile uses April 2025 Basil Account business ownership designations in wiki/sources/source-stripe-api-accounts-object.md.
- changelog-basil-2025-04-30-add-tax-id-to-billing-details uses April 2025 Basil PaymentMethod billing tax ID in wiki/sources/source-stripe-api-payment-methods-object.md.
- changelog-basil-2025-04-30-add-tax-ids uses April 2025 Basil tax ID enum additions in wiki/sources/source-stripe-billing-customer-tax-ids.md.
- changelog-basil-2025-04-30-add-us-cfpb-data-to-person uses April 2025 Basil Person US CFPB data in wiki/sources/source-stripe-api-persons-object.md.
- changelog-basil-2025-04-30-additional-context-organization-events uses April 2025 Basil organization Connect event context in wiki/sources/source-stripe-api-events-object.md.
- changelog-basil-2025-04-30-adds-support-for-global-payouts uses April 2025 Global Payouts preview launch in wiki/sources/source-stripe-api-changelog.md.
- changelog-basil-2025-04-30-affirm-send-invoice uses April 2025 Basil Affirm on the Hosted Invoice Page in wiki/sources/source-stripe-affirm.md.
- changelog-basil-2025-04-30-checkout-link-wallet-options uses April 2025 Basil Checkout Link wallet option in wiki/sources/source-stripe-api-checkout-sessions-create.md.
- changelog-basil-2025-04-30-ct-pmo-card-installments uses April 2025 Basil ConfirmationToken card installments in wiki/sources/source-stripe-two-step-confirmation.md.
- changelog-basil-2025-04-30-fx-quote-api uses April 2025 FX Quote API preview in wiki/sources/source-stripe-fx-quotes-api.md.
- changelog-basil-2025-04-30-payment-line-items uses April 2025 PaymentIntent line items preview in wiki/sources/source-stripe-payment-line-items.md.
- changelog-basil-2025-04-30-payouts-are-now-a-capability uses April 2025 preview Accounts v2 payouts capability in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-basil-2025-04-30-pix-cross-border-in-public-preview uses April 2025 Pix cross-border preview in wiki/sources/source-stripe-pix.md.
- changelog-basil-2025-04-30-script-coupons uses April 2025 preview script coupon configuration in wiki/sources/source-stripe-billing-subscriptions-script-coupons.md.
- changelog-basil-2025-04-30-subscriptions-billing-mode uses April 2025 flexible billing preview in wiki/sources/source-stripe-subscriptions-billing-mode.md.
- changelog-basil-2025-04-30-taxprovider uses April 2025 preview automatic tax providers in wiki/sources/source-stripe-billing-taxes-collect.md.
- changelog-basil-2025-04-30-updated-address-validations-for-tax uses April 2025 preview Stripe Tax identity address validation in wiki/sources/source-stripe-api-v2-core-accounts-update.md.
- changelog-basil-2025-05-28-cancel-at-enums uses May 2025 preview flexible billing cancel date enums in wiki/sources/source-stripe-subscriptions-cancel.md.
- changelog-basil-2025-05-28-disputes-embedded-components uses May 2025 Basil Connect embedded disputes components in wiki/sources/source-stripe-api-account-sessions-object.md.
- changelog-basil-2025-05-28-extract-sex-and-place-of-birth uses May 2025 Basil Identity document output fields in wiki/sources/source-stripe-api-identity-verification-reports-object.md.
- changelog-basil-2025-05-28-flatten-tax-association uses May 2025 preview Tax Association transaction attempts in wiki/sources/source-stripe-api-tax-associations-object.md.
- changelog-basil-2025-05-28-migrate-subscription uses May 2025 preview flexible subscription migration in wiki/sources/source-stripe-subscriptions-billing-mode.md.
- changelog-basil-2025-05-28-naver-pay-update uses May 2025 Basil Naver Pay Checkout saving and buyer ID in wiki/sources/source-stripe-naver-pay-set-up-future-payments.md.
- changelog-basil-2025-05-28-partial-payments uses May 2025 Basil attachment of invoice payments in wiki/sources/source-stripe-api-invoices-object.md.
- changelog-basil-2025-05-28-paypal-refund-network-decline-code uses May 2025 Basil PayPal refund network decline code in wiki/sources/source-stripe-refunds.md.
- changelog-basil-2025-05-28-redaction-jobs-validation-error-erroring-object uses May 2025 redaction validation error object preview in wiki/sources/source-stripe-api-privacy-redaction-job-validation-error-object.md.
- changelog-basil-2025-05-28-reintroduce-billing-thresholds uses May 2025 Basil billing thresholds restoration in wiki/sources/source-stripe-usage-based-billing-thresholds-setup.md.
- changelog-basil-2025-05-28-rename-async-workflows uses May 2025 PaymentIntent tax linking preview migration in wiki/sources/source-stripe-checkout-collect-taxes.md.
- changelog-basil-2025-05-28-setup-intents-wechat-pay uses May 2025 Basil WeChat Pay SetupIntent support in wiki/sources/source-stripe-wechat-pay.md.
- changelog-basil-2025-05-28-terminal-wechat-pay-and-affirm uses May 2025 Terminal WeChat Pay and Affirm preview in wiki/sources/source-stripe-terminal-additional-payment-methods.md.
- changelog-basil-2025-06-30-accounts-api-v2-proof-of-address uses June 2025 Accounts v2 proof of address preview in wiki/sources/source-stripe-api-v2-core-accounts-object.md.
- changelog-basil-2025-06-30-accounts-proof-of-address uses June 2025 Basil Accounts v1 proof of address in wiki/sources/source-stripe-api-accounts-update.md.
- changelog-basil-2025-06-30-add-jp-installments-plan-types uses June 2025 Basil Japan installment plan types in wiki/sources/source-stripe-jp-installments.md.
- changelog-basil-2025-06-30-adds-unsupported-capability-status uses June 2025 preview unsupported capability status in wiki/sources/source-stripe-api-v2-core-accounts-update.md.
- changelog-basil-2025-06-30-billing-mode uses June 2025 Basil flexible billing launch and migration in wiki/sources/source-stripe-subscriptions-billing-mode.md.
- changelog-basil-2025-06-30-billing-mode-hash uses June 2025 preview billing mode object migration in wiki/sources/source-stripe-subscriptions-billing-mode.md.
- changelog-basil-2025-06-30-crypto-payment-method uses June 2025 Basil crypto payment method API support in wiki/sources/source-stripe-stablecoin-payments.md.
- changelog-basil-2025-06-30-enhance-money-management-apis uses June 2025 Money Management v2 preview migration in wiki/sources/source-stripe-api-changelog.md.
- changelog-basil-2025-06-30-flexible-schedules-payouts uses June 2025 Basil flexible payout schedules in wiki/sources/source-stripe-payouts.md.
- changelog-basil-2025-06-30-identity-related-person uses June 2025 Basil Identity verification for related persons in wiki/sources/source-stripe-api-identity-verification-sessions-create.md.
- changelog-basil-2025-06-30-klarna-saved-payment-methods uses June 2025 Basil Klarna saved payments API scope in wiki/sources/source-stripe-klarna-set-up-future-payments.md.
- changelog-basil-2025-06-30-terminal-server-support-cards-payments uses June 2025 Basil Terminal server-driven card payments in wiki/sources/source-stripe-api-terminal-readers-object.md.
- changelog-basil-2025-07-30-add-cashapp-transaction-id-to-charges uses July 2025 Basil Cash App Charge transaction ID in wiki/sources/source-stripe-api-charges-object.md.
- changelog-basil-2025-07-30-add-financial-address-requirement uses July 2025 Money Management v2 financial address requirement preview in wiki/sources/source-stripe-api-changelog.md.
- changelog-basil-2025-07-30-add-new-enum-value-to-review-close-reasons uses July 2025 Radar Review closure reasons preview discrepancy in wiki/sources/source-stripe-radar-reviews.md.
- changelog-basil-2025-07-30-add-schedule-phase-duration uses July 2025 Basil schedule phase duration in wiki/sources/source-stripe-subscriptions-schedules.md.
