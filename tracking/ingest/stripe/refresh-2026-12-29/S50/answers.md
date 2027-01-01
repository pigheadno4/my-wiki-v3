# S50 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S0131 · The Billing Meter Event Summary object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-api-billing-meter-event-summary-object.md` → `raw/stripe-api-billing-meter-event-summary-object-2026-12-29.md`.

**Which endpoints of the returned aggregation window count?**

The December 29, 2026 object reference includes events at `start_time` and excludes events at `end_time` from the returned `aggregated_value`. Both timestamps must align with minute boundaries (lines 29–33 and 41–42).

PASS · Q1 — For `billing.meter_event_summary`, `aggregated_value` includes events at `start_time` and excludes events at `end_time`. Both timestamps must align with minute boundaries. The December 29 object reference confirms this at lines 29–33 and 41–42.

**What discrepancy is resolved by this version and what granularity applies?**

On November 7, 2026, `aggregated_value` described `end_time` as inclusive, while the `end_time` attribute described it as exclusive (lines 29–33). On December 29, 2026, both descriptions exclude the end timestamp (lines 29–33). Both captures specify an inclusive start and require both timestamps to align with minute boundaries (lines 32–33 and 41–42 in each capture). Minute alignment does not prescribe a one-minute window duration.

PASS · Q2 — For `billing.meter_event_summary`, the November 7 `aggregated_value` description included `end_time`, while the `end_time` attribute excluded it. The December 29 descriptions agree that the end is exclusive. Lines 29–33 in each capture establish the correction. Lines 32–33 and 41–42 in both captures retain an inclusive start and minute-aligned endpoints. This alignment does not require a one-minute window.

## S0310 · The Feature object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-entitlements.md` → `wiki/sources/source-stripe-billing-entitlements.md` → `raw/stripe-api-entitlements-feature-object-2026-12-29.md`.

**Are inactive features listed by default in this object reference?**

Yes. The 2026-12-29 Feature object reference says the Features list endpoint returns inactive Features by default unless the caller sets `archived=false`. Inactive Features still cannot be attached to new Products (lines 29–30).

PASS · Q1 concerns `entitlements.feature`. Yes, the December 29 Feature object reference says the Features list endpoint returns inactive Features by default unless the caller sets `archived=false`. Inactive Features cannot be attached to new Products. The December capture supports both claims at lines 29–30.

**What does archived=false change and how does that differ from the prior capture?**

Setting `archived=false` excludes inactive Features from the Features list. The 2026-12-29 Feature object reference explicitly says they are otherwise returned (lines 29–30). The 2026-11-07 reference said they were omitted without specifying a filter exception (lines 29–30). Both prohibit attaching inactive Features to new Products. These captures do not establish when or whether runtime behavior changed.

PASS · Q2 concerns `entitlements.feature` visibility on the Features list endpoint. Setting `archived=false` excludes inactive Features, which the December reference otherwise says are returned. The November reference described unconditional omission without a filter exception. Both captures retain the prohibition on attaching inactive Features to new Products. The evidence is at lines 29–30 in each capture and establishes a documentation change without confirming a runtime change.

## S0311 · Updates a feature

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-entitlements.md` → `wiki/sources/source-stripe-billing-entitlements.md` → `raw/stripe-api-entitlements-feature-updates-2026-12-29.md`.

**How does the updated feature endpoint describe listing inactive records?**

The 2026-12-29 Update reference says the Features list returns inactive Features when the caller omits `archived` and excludes them when the caller sets `archived=false` (lines 39–40). The 2026-11-07 Update reference said the list omitted inactive Features (lines 39–40). Both prohibit attaching inactive Features to new Products. The change clarifies default visibility without establishing a runtime rollout date or a general equivalence between inactive and archived Features.

PASS · Q1 covers inactive entitlements.feature records in the Features list. December includes them by default and excludes them when archived=false. November described them as omitted. Both prohibit attachment to new Products. Both Update captures support these findings at lines 39–40. Neither establishes a runtime rollout date or universal equivalence between inactive and archived.

**Which attributes can be updated and what defaults or omissions matter?**

Both the 2026-12-29 and 2026-11-07 Update references require the Feature `id` and list `active`, `metadata` and `name` as optional inputs. Deactivation is permanent. The internal name is limited to 80 characters. Neither reference lists `lookup_key` as editable or specifies defaults for omitted update fields. The December reference describes `archived` as a list filter. The endpoint returns the updated Feature (both captures, lines 7 and 34–52). The December `2026-12-16.endive` and November `2026-10-28.endive` examples update only metadata and return an active, non-live Feature. They establish no default for `active` (both captures, lines 12–32).

PASS · Q2 covers updating an entitlements.feature. Both captures require id and list active, metadata and name as optional. Deactivation is permanent, the internal name has an 80-character maximum, and the endpoint returns the updated Feature. Neither lists lookup_key or archived as update inputs or specifies defaults for omitted fields. December describes archived as a list filter. Both captures support these findings at lines 7 and 34–52. The versioned metadata-only examples at lines 12–32 return active, non-live Features without establishing an active default.

## S0391 · Redact a VerificationSession

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-identity.md` → `wiki/sources/source-stripe-api-identity-verification-sessions-redact.md` → `raw/stripe-api-identity-verification-sessions-redact-2026-12-29.md`.

**Which VerificationSessions can be redacted and when does automatic cancellation occur?**

The December 29, 2026 reference lists `requires_input`, `verified` and `canceled` as eligible for irreversible redaction. Redacting a session in `requires_input` automatically cancels it (lines 9 and 13). The November 7, 2026 reference listed only `requires_input` and `verified` but named `requires_action` for automatic cancellation (line 9). The December wording resolves that inconsistency.

PASS · Q1. The object is the Stripe Identity VerificationSession. The December 29 reference lists `requires_input`, `verified` and `canceled` as eligible for irreversible redaction. Redacting a session in `requires_input` automatically cancels it. December 29 lines 9 and 13 support these claims. November 7 line 9 lists only `requires_input` and `verified` and names `requires_action` for automatic cancellation.

**How can completion be distinguished from request acceptance?**

The November 7 and December 29, 2026 references both say redaction may take up to four days. A returned VerificationSession can still be undergoing redaction. Both non-live examples show session `status` as `canceled` while `redaction.status` is `processing`. Completion occurs when `redaction.status` changes to `redacted`. Both references identify `identity.verification_session.redacted` as the completion event (both captures, lines 11, 42, 49–52 and 63–65). The earlier wiki chapter records an explicit webhook subscription requirement for event generation that these endpoint captures do not independently verify.

PASS · Q2. The object is the VerificationSession returned by the redaction endpoint. A returned session with `status` set to `canceled` can still have `redaction.status` set to `processing`. Completion is established when `redaction.status` changes to `redacted`. Both captures identify `identity.verification_session.redacted` as the completion event and allow up to four days for processing. Both captures support this distinction at lines 11, 42, 49–52 and 63–65. The explicit webhook subscription qualification is correctly attributed to the earlier wiki chapter.

## S1300 · Set up Capital

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-capital-getting-started.md` → `raw/stripe-capital-getting-started-2026-12-29.md`.

**Who sends the relevant Capital communications for embedded components in Canada?**

The December 29, 2026 Stripe Capital setup matrix assigns Canadian embedded-component offer emails to Stripe. The November 7, 2026 matrix assigned them to the platform. The platform still handles embedded marketing with optional Stripe co-branding. The matrix does not establish eligibility to select Stripe-managed email during onboarding or confirm live availability (December 29 and November 7, lines 15–23).

PASS · Q1 concerns Canadian Stripe Capital embedded-component offer emails. The December 29 matrix assigns them to Stripe, while the November 7 matrix assigned them to the platform. Embedded marketing remains the platform’s responsibility with optional Stripe co-branding. Both captures support these distinctions at lines 15–21. The matrix does not establish onboarding selection eligibility or live availability.

**How do product, country and integration model affect the notification responsibility?**

For Capital financing offered to eligible connected accounts, the December 29, 2026 matrix assigns no-code offer emails to Stripe in the US, Australia and Canada. For embedded components, Stripe sends them in those three markets and the platform sends them in the UK, France and Germany. For API integrations, the platform sends them in all six markets. In-product notifications use an optional no-code promo tile, an embedded promo tile or financing promotion component, or a custom API implementation. Compared with November 7, 2026, Canada joins the no-code market list and moves from platform to Stripe for embedded offer emails. These documented choices do not confirm live availability or eligibility to select Stripe-managed email during onboarding (December 29 and November 7, lines 9 and 15–25).

PASS · Q2 concerns Capital financing notifications for eligible connected accounts. December 29 lines 9 and 15–25 assign no-code offer emails to Stripe in the US, Australia and Canada. Embedded offer emails come from Stripe in those countries and from the platform in the UK, France and Germany. The platform sends API offer emails in all six markets. Line 23 distinguishes the optional no-code promo tile, embedded promo tile or financing promotion component, and custom API notifications. November 7 lines 15–23 confirm the addition of Canada to no-code and the Canadian embedded sender change, with the other stated responsibilities and notification options unchanged.

## S2969 · Visa Compelling Evidence 3.0 disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/disputes.md` → `wiki/sources/source-stripe-disputes-visa-ce3.md` → `raw/stripe-disputes-api-visa-ce3-2026-12-29.md`.

**What is the historical transaction window for Visa CE3, and which date anchors it?**

The December 29, 2026 Stripe guide requires each prior undisputed transaction to fall 120–365 days inclusive before dispute creation (`dispute.created`). The November 7 and May 9, 2026 guides used 120–364 days before the disputed transaction. Both the upper bound and the reference date changed. Stripe skips transaction-date validation in sandboxes. See December 29 lines 16–18 and 138–142, November 7 lines 16–18, and May 9 lines 15–17.

PASS · Q1 — The object is each prior undisputed transaction used for Visa CE 3.0 evidence. The December 29 guide requires 120–365 days inclusive before dispute creation (`dispute.created`). November 7 and May 9 specified 120–364 days before the disputed transaction. Sandbox testing skips transaction-date validation. Evidence appears in December 29 lines 16–18 and 138–142, November 7 lines 16–18, and May 9 lines 15–17.

**Which matching transactions qualify and how is that different from the previous guidance?**

For Visa network reason code `10.4`, the December 29, 2026 Stripe guide requires at least two prior paid, undisputed transactions processed by Stripe using the disputed transaction’s payment method. Validation charges are excluded. Each must fall 120–365 days inclusive before dispute creation. The November 7 and May 9, 2026 guides used 120–364 days before the disputed transaction. The other matching requirements remain unchanged. All three transactions must share two main elements or one main and one secondary element. Main elements are purchase IP and either device fingerprint or device ID. The two device identifiers cannot form a valid pair. Secondary elements are shipping address, customer email and customer account ID. Provide product descriptions for all three and classify the disputed transaction as `merchandise` or `services`. In sandboxes, Stripe permits any two test transactions without checking their payment method or date, while still validating evidence matches. See December 29 and November 7 lines 15–31, 109–111 and 138–142, and May 9 lines 14–30, 108–110 and 137–141.

PASS · Q2 — The objects are the disputed Visa transaction with network reason code `10.4` and at least two prior paid, undisputed transactions processed by Stripe using the same payment method. Validation charges are excluded. Each prior transaction must fall 120–365 days before dispute creation, inclusive. Earlier guidance used 120–364 days before the disputed transaction. Matching requirements remain unchanged. All three transactions must share two main elements or one main and one secondary element. Purchase IP and either device fingerprint or device ID are main elements. The two device identifiers cannot form a qualifying pair. Shipping address, customer email and customer account ID are secondary elements. All three need product descriptions, and the disputed transaction must be classified as `merchandise` or `services`. Sandboxes permit any two test transactions without payment-method or date validation while retaining evidence matching checks. Evidence appears in December 29 and November 7 lines 15–31, 109–111 and 138–142, and May 9 lines 14–30, 108–110 and 137–141.

## S3095 · Import payment method data

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-data-migration.md` → `wiki/sources/source-stripe-get-started-data-migrations-payment-method-imports.md` → `raw/stripe-get-started-data-migrations-payment-method-imports-2026-12-29.md`.

**How much total lead time should a payment method import allow?**

Allow at least six weeks overall for a Bacs Direct Debit import. Stripe changed its estimate from approximately six weeks on November 7, 2026, to a minimum of six weeks on December 29, 2026. The guide specifies this duration only for Bacs (line 215 in each capture).

PASS · Q1 concerns the overall duration of a Bacs Direct Debit import into Stripe. Allow at least six weeks. November 7 line 215 described approximately six weeks, while December 29 line 215 specifies at least six weeks. The guide limits this duration to Bacs.

**What separate timing recommendation applies to the signed deed?**

For Bacs Direct Debit, Stripe recommends scheduling the bulk change date at least six weeks after you submit the deed signed by your current processor to Stripe. The interval starts with signed deed submission, which follows the initial migration request. This recommendation was unchanged between November 7 and December 29, 2026 (lines 246, 250 and 273–275 in each capture).

PASS · Q2 concerns scheduling the Bacs bulk change date. Stripe recommends allowing at least six weeks from submission to Stripe of the deed signed by the current Bacs processor. Both captures establish the request sequence and signer at lines 246–250 and the unchanged scheduling recommendation at lines 273–275.

## S3631 · Pay out to people

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-no-code-payout.md` → `raw/stripe-no-code-payout-2026-12-29.md`.

**What determines which balance covers refunds or disputes?**

The platform chooses which balance to fund in the Dashboard. Funds added to the payments balance can cover future refunds and disputes as well as payouts to connected accounts. Both guides refer readers elsewhere for the separate Refunds and disputes balance and leave unspecified which balance Stripe debits first (November 7 and December 29, 2026, lines 58–60 in each).

PASS · Q1 concerns the platform’s payments balance and the separate Refunds and disputes balance. The platform selects which balance to fund. Payments balance funds can cover future refunds and disputes. Neither capture specifies which balance Stripe debits first. Both captures support this distinction at lines 58–60.

**How do method and region affect recovery from a negative balance?**

A platform can repay its negative balance by bank or wire transfer. The November 7, 2026 guide gave 1–2 business days for funds to become available (line 90). The December 29, 2026 guide says timing depends on the transfer method and region without giving a specific interval for either method (line 90). For bank transfers, Stripe creates the top-up only after receiving the funds (both captures, line 78). Separately, US platform ACH debit funding can take 5–6 business days to become available, while verification microdeposits for an unverified bank account appear within 1–2 business days (both captures, lines 64 and 86–88).

PASS · Q2 concerns funding repayment of a platform’s negative balance by bank or wire transfer. November 7 line 90 gives 1–2 business days for availability. December 29 line 90 makes timing dependent on transfer method and region without specifying an interval. Both captures distinguish bank-transfer top-up creation upon receipt at line 78, US ACH debit availability of potentially 5–6 business days at lines 86–88 and verification microdeposit arrival within 1–2 business days at line 64.

## S3873 · eftpos Australia

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/eftpos-australia.md` → `wiki/sources/source-stripe-eftpos-australia.md` → `raw/stripe-payments-eftpos-australia-2026-12-29.md`.

**What is the default capture_method in the eftpos Apple Pay instruction?**

The December 29, 2026 eftpos Apple Pay instruction labels `automatic_async` as the default for PaymentIntent `capture_method` and also allows `automatic`. On November 7, 2026, it labeled `automatic` as the default. Both captures label `automatic` as the default for the optional `payment_method_options.card.capture_method` and also allow `automatic_async` (December 29 and November 7, line 175).

PASS · Q1 covers PaymentIntent `capture_method` for eftpos Apple Pay. December 29 labels `automatic_async` as the default, while November 7 labels `automatic` as the default. Both captures retain `automatic` as the default for the optional `payment_method_options.card.capture_method` and allow both automatic values for both fields. Both captures establish these distinctions at line 175.

**What are the implications for capture and routing?**

Both the November 7 and December 29, 2026 guides allow `automatic` and `automatic_async` for eftpos Apple Pay. When a customer chooses eftpos on a co-branded card in Apple Pay, Stripe routes the token only over eftpos. Manual capture always fails. The general rule that Stripe routes co-branded payments requiring a hold to Visa or Mastercard provides no fallback for this token (both captures, lines 111–114, 153–155 and 173–175). If other card payments need manual capture, set `capture_method` to `manual` in the Payment Element before rendering to hide eftpos Apple Pay. Setting `payment_method_options.card.capture_method` to `manual` after rendering can leave eftpos Apple Pay selectable and cause failure at confirmation (both captures, lines 177–179).

PASS · Q2 covers capture and routing for an eftpos Apple Pay token. Both automatic values remain supported. When the customer selects eftpos on a co-branded card, the token routes exclusively through eftpos and manual capture always fails. The general Visa or Mastercard hold-routing rule supplies no fallback. Configure manual capture in the Payment Element before rendering to hide eftpos Apple Pay when other cards require manual capture. Adding the card-level manual setting after rendering can leave the option selectable and cause confirmation failure. Both captures support these conclusions at lines 111–114, 153–155 and 173–179.

## S4343 · Revenue Recognition with multiple currencies

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-methodology-multi-currency.md` → `raw/stripe-revenue-recognition-methodology-multi-currency-2026-12-29.md`.

**What are the corrected February cash and refund amounts and signs?**

In the USD settlement example for a later refund of a one-time payment, the December 29, 2026 table shows February `Cash` −33 USD and `Refunds` +36 USD. The November 7, 2026 table showed `Cash` −36 USD and `Refunds` +33 USD. Both show `FxLoss` −3 USD, a gain (December 29, 2026 L46–58, November 7, 2026 L46–58).

PASS · Q1 concerns the February journal entries for a later refund of a one-time payment settled in USD. December 29 L53–58 shows Cash −33 USD and Refunds +36 USD. November 7 L53–58 showed Cash −36 USD and Refunds +33 USD. Both tables show FxLoss −3 USD, a gain confirmed at L51.

**How do the example amounts relate to the currency conversion?**

In the USD settlement example, the customer paid 30 EUR on January 1 at 1.20 USD per EUR, yielding 36 USD. The full 30 EUR refund on February 1 at 1.10 USD per EUR cost 33 USD. The corrected February `Cash` −33 USD reflects the outflow, `Refunds` +36 USD matches January revenue, and `FxLoss` −3 USD records the 3 USD gain. The rates and gain were unchanged across captures (December 29, 2026 L46–58, November 7, 2026 L46–58).

PASS · Q2 concerns the conversion of the 30 EUR payment and full refund into USD. Both captures at L46–51 establish that the January 1 payment yielded 36 USD at 1.20 USD per EUR and the February 1 refund cost 33 USD at 1.10 USD per EUR. December 29 L53–58 shows Cash −33 USD for the outflow, Refunds +36 USD matching January revenue and FxLoss −3 USD for the gain. The rates and gain remained unchanged.

## S4707 · Place hardware orders

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-hardware-orders.md` → `wiki/sources/source-stripe-terminal-order-and-return-readers.md` → `raw/stripe-terminal-fleet-order-and-return-readers-2026-12-29.md`.

**Which order status triggers a refund and what notification follows?**

When a Terminal hardware order becomes Undeliverable because one or more items could not be delivered, Stripe automatically refunds the order and sends a notification to the shipping email address. The November 7, 2026 status row described only the delivery failure. The December 29, 2026 row adds both consequences without specifying refund timing or the policy’s effective date. Both guides identify `shipping.email` as the recipient of API order status updates (November 7 and December 29, lines 38–43 and 333).

PASS · Q1 concerns a Stripe Terminal hardware order with Undeliverable status. When one or more items cannot be delivered, Stripe automatically refunds the order and sends a notification to the shipping email address. December 29 lines 38–43 establish the status, consequences and transition from Shipped. November 7 line 38 describes only the delivery failure. Both captures identify shipping.email for API status updates at line 333. Neither establishes the refund timing or policy effective date.

**How does this differ from returns and cancellation?**

Stripe automatically refunds an Undeliverable Terminal hardware order without requiring the customer to initiate a return. Authorized Dashboard users can cancel a Pending order, which remains Pending for at least 30 minutes. Cancellation ends at Ready to ship. After shipment, authorized users can select **Return items** for Shipped or Delivered orders placed through the Dashboard and both placed and shipped within supported countries. Returns require original packaging and all accessories within 30 days of purchase. Contact Stripe Support for later returns or when self-service is unavailable. Stripe refunds a customer return when its distribution facility receives the package. Credit card funds can take up to 10 days to return. Shipping fees are refunded on the first initiated return (December 29, 2026, lines 33–38, 62–68, 70–107, 119, 138–142 and 205–210).

PASS · Q2 concerns the separate cancellation and customer-return processes for Terminal hardware orders. Authorized Dashboard users can cancel while Pending, which lasts at least 30 minutes. Cancellation ends at Ready to ship. Eligible Dashboard returns require Shipped or Delivered status, supported countries and sufficient permissions. The 30-day purchase window, original packaging, accessories and support exceptions are preserved. Stripe refunds the return upon facility receipt, with up to 10 days for credit card funds and shipping fees refunded on the first initiated return. An Undeliverable order receives an automatic refund without a customer-initiated return. December 29 lines 33–38, 62–68, 70–107, 119, 138–142 and 205–210 support these distinctions.

## S2396 · Removes deposit insurance eligibility from the create parameters for Financial Accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-deposit-insurance-eligibility-financial-accounts-create-removal.md` → `raw/stripe-changelog-endive-2026-10-28-deposit-insurance-eligibility-financial-accounts-create-removal-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

Stripe API `2026-10-28.preview` removes `storage.deposit_insurance_eligibility` from v2 Financial Account create requests. Sending it can cause errors. The release note links to the `2026-09-30.preview` parameter and explains that it was previously accepted without effect. The property remains read-only and can still be included when retrieving a Financial Account (lines 9, 13, 17, 25).

PASS · Q1 covers v2 Financial Account creation. API version `2026-10-28.preview` removes `storage.deposit_insurance_eligibility` from create requests. Sending it can cause errors. The previous parameter was accepted without effect, and the read-only property remains available on retrieval. Lines 9, 13, 17 and 25 establish the version, field path, breaking change and previous behavior.

**What should existing integrations change and how should migration be checked?**

For `2026-10-28.preview`, remove `storage.deposit_insurance_eligibility` from v2 Financial Account create requests if present. Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.preview`. Upgrade webhook endpoint API versions and test the integration against the preview, including Connect if used. The language-specific instructions specify the latest SDK and a Workbench upgrade after testing, with 72 hours to roll back the API version (lines 13–17, 25–67, 73–78, 82–155).

PASS · Q2 covers migration of existing v2 Financial Account create integrations to `2026-10-28.preview`. Remove the parameter if present, check the current version in Workbench, upgrade the corresponding SDK or set the version header without an SDK, upgrade webhook endpoint versions and test the integration, including Connect when used. The language-specific instructions call for the latest SDK and a Workbench upgrade after testing, with 72 hours to roll back the API version. Lines 13–17, 25–67, 73–78 and 82–155 support these instructions and qualifications.

## S2401 · Adds support for EUR currency and SEPA networks to Financial Addresses

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-financial-addresses-eur-currency-sepa-networks-support.md` → `raw/stripe-changelog-endive-2026-10-28-financial-addresses-eur-currency-sepa-networks-support-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

The Money Management API v2 release `2026-10-28.preview` adds `eur` to `bank_account.currency` for Financial Addresses with IBAN credentials to receive euro transfers through SEPA. For Financial Addresses and Received Credits, `sepa` replaces `sepa_credit_transfer`. Requests using the old network value fail, and response comparisons against it no longer match. The release note documents this preview version (L9–15, L19, L27–28, L73).

PASS · Q1 covers Money Management API v2 Financial Addresses and Received Credits in `2026-10-28.preview`. Financial Address creation adds `eur` for `bank_account.currency` to support IBAN credentials for receiving euro transfers through SEPA. The network value `sepa` replaces `sepa_credit_transfer`. Requests using the old value fail and comparisons against it no longer match. L9–15, L19, L27–28 and L73 support the answer.

**What should existing integrations change and how should migration be checked?**

For `2026-10-28.preview`, replace every `sepa_credit_transfer` reference with `sepa`, including Financial Address credit simulation requests using `network` and Received Credit response checks using `bank_transfer.network`. Set `bank_account.currency` to `eur` when creating Financial Addresses to receive euro transfers through SEPA (L9–19, L27–28). Check the current API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK, upgrade webhook endpoint API versions and test against the preview, including Connect if used (L71–76). The change tables list enum additions for Python, Java and Node.js and mark Ruby, PHP, Go and .NET SDKs unaffected (L30–65). The language-specific instructions still recommend upgrading to the latest SDK and performing the Workbench upgrade after testing, with 72 hours to roll back the API version (L80–153).

PASS · Q2 covers Financial Address creation, credit simulation requests and Received Credit responses. Replace all references to the old network value with `sepa`, including request `network` and response `bank_transfer.network`. Set `bank_account.currency` to `eur` for euro receipts through SEPA (L9–19, L27–28). Check the current version in Workbench, upgrade the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK, upgrade webhook endpoint API versions and test the integration, including Connect if used (L71–76). The answer correctly distinguishes the SDK change tables (L30–65) from the language-specific upgrade instructions, including the Workbench upgrade after testing and the 72-hour API version rollback window (L80–153).

## S2402 · Updates the settlement currency property on Financial Addresses

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-financial-addresses-settlement-currency.md` → `raw/stripe-changelog-endive-2026-10-28-financial-addresses-settlement-currency-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

The Financial Addresses v2 API change targets `2026-10-28.preview`. Previously, create requests accepted `settlement_currency` and responses could omit it. The preview removes the create parameter and requires the response property, which defaults to the associated bank account’s currency (L9–16, L28–32, L98).

PASS · Q1 covers Financial Addresses v2 in `2026-10-28.preview`. The release removes `settlement_currency` from create requests and changes the response property from optional to required. Its default is the associated bank account’s currency. L9–16 and L28–32 establish the changes, and L98 confirms the exact preview version.

**What should existing integrations change and how should migration be checked?**

Before upgrading Financial Addresses v2 to `2026-10-28.preview`, remove `settlement_currency` from create requests if your integration sends it. Responses on this preview no longer need missing-field handling (L16–20). Check your current API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK, and upgrade webhook endpoint API versions. Test against the preview and test your Connect integration if applicable (L94–101). The language-specific instructions call for the latest SDK, followed by a Workbench upgrade after testing. They specify a 72-hour rollback window (L105–178).

PASS · Q2 covers migration of Financial Addresses v2 integrations to `2026-10-28.preview`. Remove `settlement_currency` from create requests before upgrading if currently supplied. Responses on this preview no longer require missing-field handling. Check the current version in Workbench, upgrade to the corresponding SDK or specify the preview header without an SDK, upgrade webhook endpoint versions and test the integration, including Connect when applicable. The language-specific instructions specify the latest SDK, a Workbench upgrade after testing and a 72-hour rollback window. L16–20, L94–101 and L105–178 support these instructions and qualifications.

## S2404 · Updates the Financial Addresses v2 API shape

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-shape-updates.md` → `raw/stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-shape-updates-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

The Financial Addresses v2 release targets `2026-10-28.preview`. It removes `last4` from ABA, IBAN and sort code details, renames ABA `account_holder_address` to `address` and moves `bank_account.iban.country` to `bank_account.country`. ABA and sort code `account_number` and IBAN `iban` change from optional to required on their respective detail objects (L9–15, L38–45, L132).

PASS · Q1 covers the Financial Addresses v2 bank_account object in `2026-10-28.preview`. ABA, IBAN and sort code details lose `last4`. ABA `account_holder_address` becomes `address`, and `bank_account.iban.country` moves to `bank_account.country`. ABA and sort code `account_number` and IBAN `iban` become required on their respective detail objects. L9–15, L38–45 and L132 support the answer.

**What should existing integrations change and how should migration be checked?**

Before upgrading Financial Addresses v2 to `2026-10-28.preview`, remove `last4` reads from ABA, IBAN and sort code details, replace ABA `account_holder_address` with `address`, read `bank_account.country` instead of `bank_account.iban.country` and treat ABA and sort code `account_number` and IBAN `iban` as required (L19–28, L45). Check the current API version in Workbench. Upgrade to the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.preview`. Upgrade webhook endpoint API versions, test against the preview and test Connect separately if used (L128–135). The language-specific instructions call for the latest SDK and a Workbench upgrade after testing, with 72 hours to roll back the API version. The REST checklist omits that final step and rollback window (L128–137, L139–214).

PASS · Q2 covers existing Financial Addresses v2 integrations upgrading to `2026-10-28.preview`. Remove obsolete `last4` reads, update the ABA address and IBAN country paths, and handle the newly required fields. Check the current version in Workbench, upgrade the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK, upgrade webhook endpoint API versions, test against the preview and test Connect if used. The language-specific checklists specify the latest SDK and a final Workbench upgrade with a 72-hour API version rollback window. The REST checklist omits that final step and window. L19–28, L45, L128–137 and L139–214 support the answer.

## S2412 · Adds APIs and capabilities for outbound payments and transfers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-outbound-flows-api-updates.md` → `raw/stripe-changelog-endive-2026-10-28-outbound-flows-api-updates-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

Stripe’s `2026-10-28.preview` removes `created_gt`, `created_gte`, `created_lt` and `created_lte` from the v2 Outbound Payments list operation and changes `created` from a DateTime to a comparison object. ACH payouts with no submission timing specified switch from same-day to next-day submission (L23–25, L48, L64, L249). The REST tables also remove `wire` from recipient bank account capabilities, remove `becs`, `eft`, `npp` and `sepa_instant` from the Outbound Payment Quote fee network enum, and remove `outbound_flow_from_closed_financial_account_unsupported`. The Outbound Payment object’s `to.payout_method` becomes optional (L49–54, L58–69). The release note documents a preview and establishes no general availability.

PASS · Q1 covers the v2 Outbound Payments list operation and ACH payout submission in `2026-10-28.preview`. The four flat creation-date filters are removed, `created` changes from DateTime to a comparison object, and omitted ACH submission timing changes from same-day to next-day (L23–25, L48, L64, L249). The additional recipient capability, quote fee network enum, error code and Outbound Payment object changes match the REST tables (L49–54, L58–69).

**What should existing integrations change and how should migration be checked?**

For `2026-10-28.preview`, replace flat Outbound Payment list date filters with nested `created` comparisons using REST bracket notation such as `created[gte]=2026-10-01T00:00:00Z` or the corresponding SDK field. If the integration relies on same-day ACH submission, explicitly set `to.payout_method_options.bank_account.preferred_network_options.ach.submission` to `same_day`. Check capability, quote and error handling against the REST and SDK change tables (L31–37, L48–69, L71–241). Check the current version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK, upgrade webhook endpoint versions and test the integration against the preview, including Connect if used (L245–252). The language-specific instructions call for the latest SDK and a Workbench upgrade after testing, with 72 hours to roll back the API version (L256–329).

PASS · Q2 correctly directs existing integrations to use nested `created` comparisons and explicitly set `to.payout_method_options.bank_account.preferred_network_options.ach.submission` to `same_day` when preserving same-day ACH submission (L31–33). The REST and SDK tables support checking affected capabilities, quotes and error handling (L48–241). The upgrade instructions cover checking Workbench, updating the SDK or request header, upgrading webhook endpoint versions and testing the integration, including Connect when used (L245–252). The language-specific instructions additionally specify the latest SDK, a Workbench upgrade after testing and a 72-hour API-version rollback window (L256–329).

## S2414 · Updates the Received Credits v2 API shape

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-received-credits-v2-api-shape-updates.md` → `raw/stripe-changelog-endive-2026-10-28-received-credits-v2-api-shape-updates-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

Received Credits v2 `2026-10-28.preview` removes `bank_transfer.us_bank_account`, `bank_transfer.gb_bank_account`, and `bank_transfer.sepa_bank_account`. The note links these former fields to `2026-09-30.preview`. Code reading them must switch to `bank_transfer.originating_bank_account`, which uses `aba`, `iban`, and `sort_code` credential subtypes. `bank_transfer.network` adds `sepa_instant` for SEPA Instant Credit Transfer and retains `sepa` for standard SEPA credit transfers (L9–17, L21, L81).

PASS · Q1 covers Received Credits v2 `bank_transfer` in `2026-10-28.preview`. It removes `us_bank_account`, `gb_bank_account` and `sepa_bank_account`, whose links reference `2026-09-30.preview`. Their replacement is `bank_transfer.originating_bank_account` with `aba`, `iban` and `sort_code` credential subtypes. The network adds `sepa_instant` while retaining `sepa` for standard SEPA credit transfers. Evidence appears at L9–17, L21, L31 and L81.

**What should existing integrations change and how should migration be checked?**

Before upgrading Received Credits v2 to `2026-10-28.preview`, replace reads of `bank_transfer.us_bank_account`, `bank_transfer.gb_bank_account`, and `bank_transfer.sepa_bank_account` with reads of `bank_transfer.originating_bank_account`. If you handle specific `bank_transfer.network` values, support `sepa_instant` and provide a safe fallback for unknown values (L11–23). Check your current API version in Workbench. Use the corresponding SDK version or, without an SDK, send `Stripe-Version: 2026-10-28.preview`. Upgrade webhook endpoint API versions, test against the new version and test Connect if used (L77–84). The language-specific instructions call for the latest SDK and a Workbench upgrade after testing, with a 72-hour rollback window (L88–163).

PASS · Q2 correctly directs integrations to replace reads of the removed Received Credits v2 fields before upgrading. Integrations handling specific network values must support `sepa_instant` and safely handle unknown values. The migration checks cover Workbench version inspection, the corresponding SDK or explicit preview header, webhook endpoint upgrades, integration testing and Connect testing when applicable. The language-specific instructions separately specify the latest SDK, a Workbench upgrade after testing and a 72-hour rollback window. Evidence appears at L11–23, L77–84 and L88–163.

## S2435 · Updates the Vaulted bank account credentials and Payout Methods v2 APIs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-apis.md` → `raw/stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-apis-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

Stripe’s `2026-10-28.preview` release affects the Vaulted bank account credentials and Payout Methods v2 APIs (L5–9, L170). For US bank account listing, `verification_status` changes from a string to an enum. REST still sends strings, but invalid values return `invalid_fields` instead of `invalid_verification_status`. Removing `futsu` and `toza` from GB bank account types requires no integration changes because creation never accepted them (L19–23, L41–46). `OutboundSetupIntent.payout_method` becomes optional. The new US and GB vault `unarchive` endpoints support native v2 credentials with `archive` set to `true`. Attempts to unarchive projected credentials return `controlled_by_alternate_resource` (L11–15, L27–29, L45).

PASS · Q1. The affected objects belong to the Vaulted bank account credentials and Payout Methods v2 APIs in `2026-10-28.preview` (L5–9, L170). US bank account listing changes `verification_status` from a string to an enum. REST serialization remains unchanged, while invalid values return `invalid_fields` instead of `invalid_verification_status`. The removed GB types were never accepted during creation and require no integration changes (L19–23, L41–46). The answer correctly identifies the optional Outbound Setup Intent field and the native v2 credential restriction and projected credential error for vault unarchiving (L11–15, L27–29, L45).

**What should existing integrations change and how should migration be checked?**

For `2026-10-28.preview`, check US bank account list filters against `awaiting_verification`, `unverified`, `verification_failed` and `verified`. Update handlers expecting `invalid_verification_status` to recognize `invalid_fields`. REST serialization stays unchanged, and the GB type removals require no changes (L21–23, L46). Review the applicable REST or SDK error-code changes (L48–54, L81–87, L132–138, L150–156). Check the current version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-10-28.preview` without an SDK, upgrade webhook endpoint versions and test against the preview, including Connect if used (L166–173). The language-specific instructions specify the latest SDK and a Workbench upgrade after testing, with 72 hours to roll back (L177–250). If adopting the new features, check that an empty Outbound Setup Intent starts in `requires_payout_method` and test vault unarchiving separately for archived native v2 credentials and projected credentials, which return `controlled_by_alternate_resource` (L11, L29).

PASS · Q2. Existing integrations should check the four US bank account listing enum values, update affected error handlers and review applicable error-code changes (L21–23, L46–54, L81–87, L132–138, L150–156). The answer correctly distinguishes SDK upgrades from the direct REST version header, includes webhook upgrades and testing with Connect when applicable, and confines the Workbench upgrade and 72-hour rollback instructions to the language-specific guidance (L166–250). The proposed feature checks correctly distinguish archived native v2 credentials from projected credentials and verify that an empty Outbound Setup Intent starts in `requires_payout_method` (L11, L29).

## S2463 · Makes microdeposit arrival dates nullable

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-changelog-endive-2026-11-18-makes-microdeposit-arrival-dates-nullable.md` → `raw/stripe-changelog-endive-2026-11-18-makes-microdeposit-arrival-dates-nullable-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

Stripe API `2026-11-18.preview` changes `next_action.verify_with_microdeposits.arrival_date` on PaymentIntents and SetupIntents from a non-null timestamp to a nullable timestamp. Integrations that assume a timestamp can break. Stripe lists field type changes for Ruby, Python, PHP, Node.js and .NET and says the Java and Go SDKs are unaffected by this change. The documented version is a preview (lines 9–13, 25–63, 71).

PASS · Q1 covers PaymentIntent and SetupIntent. Stripe API 2026-11-18.preview changes next_action.verify_with_microdeposits.arrival_date from a non-null timestamp to a nullable timestamp. Integrations assuming a timestamp can break. Ruby, Python, PHP, Node.js and .NET have documented field type changes. Java and Go are unaffected by this field change. Raw lines 9–13, 25–63 and 71 support the answer.

**What should existing integrations change and how should migration be checked?**

For Stripe API `2026-11-18.preview`, update PaymentIntent and SetupIntent readers to handle `null` in `next_action.verify_with_microdeposits.arrival_date`. It indicates an instant payment rail with no scheduled arrival date to display (lines 9, 17, 25). Check the current API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-11-18.preview` without an SDK, and upgrade webhook endpoint API versions. Test against the preview and test Connect if used (lines 67–74). The SDK instructions include Java and Go despite their unaffected field types. They direct users to perform the upgrade in Workbench after testing and allow rollback for 72 hours (lines 47, 57, 78–151).

PASS · Q2 covers readers of next_action.verify_with_microdeposits.arrival_date on both PaymentIntent and SetupIntent. Handle null as an instant-rail microdeposit with no scheduled arrival date to display. Check the current version in Workbench, upgrade the corresponding SDK or specify Stripe-Version: 2026-11-18.preview without an SDK, upgrade webhook endpoint versions and test the integration against the preview, including Connect when used. The SDK instructions include Java and Go and specify a Workbench upgrade after testing with a 72-hour rollback window. Raw lines 9, 17, 25, 47, 57, 67–74 and 78–151 support the answer.

## S2471 · Adds device health information to Terminal readers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-2026-12-16-updates-terminal-reader-device-health-preview.md` → `raw/stripe-changelog-endive-2026-12-16-2026-12-16-updates-terminal-reader-device-health-preview-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

For Terminal Reader API integrations upgrading from private preview to `2026-12-16.preview`, `device_health` replaces `healthy` with `no_issues_detected` and `unhealthy` with `needs_attention`. List Readers no longer accepts `device_health=unhealthy`. Both `device_health` and `device_health_details` are always present and non-null. Without an assessment, they return `unavailable` and an empty array respectively. Assessments are available only for smart readers by default. The December 29, 2026 capture documents a preview and establishes no general availability (lines 2, 9–17).

PASS · Q1 covers Terminal Reader API device health responses and the List Readers filter. For integrations upgrading from private preview to `2026-12-16.preview`, `healthy` becomes `no_issues_detected` and `unhealthy` becomes `needs_attention`. List Readers rejects `device_health=unhealthy`. Both response properties are always present and non-null, with `unavailable` and an empty details array when no assessment exists. Assessments are limited to smart readers by default. Lines 2, 9–17 and 25–29 support the date, object, preview scope and changes.

**What should existing integrations change and how should migration be checked?**

If you used Terminal device health in private preview and upgrade to `2026-12-16.preview`, replace response checks for `healthy` and `unhealthy` with `no_issues_detected` and `needs_attention` respectively. Replace the List Readers filter `device_health=unhealthy` with `device_health=needs_attention`. These changes are unnecessary if you retain your existing API version (December 29, 2026 capture, lines 15–21). Check your version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, and upgrade webhook endpoint API versions. Test the revised response checks, the `unavailable` and empty-array fallback, and the new filter against the preview. Test Connect if applicable (lines 11–21, 75–82). The language-specific instructions list the corresponding SDK versions and direct you to perform the upgrade in Workbench after testing, with a 72-hour rollback window (lines 86–159).

PASS · Q2 covers migration of existing private-preview device health integrations. Update both response checks and use `device_health=needs_attention` when listing readers. Integrations retaining their existing API version need no such changes. Check Workbench, upgrade the corresponding SDK or specify the preview request header without an SDK, upgrade webhook endpoint versions and test the integration, including Connect when applicable. Testing the changed values, fallback and filter directly addresses the documented behavior. The language-specific instructions place the Workbench upgrade after testing and describe a 72-hour rollback window. Lines 11–21, 75–82 and 86–159 support these instructions and qualifications.

## S2487 · Adds the Currency Conversions API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-adds-the-currency-conversions-api.md` → `raw/stripe-changelog-endive-2026-12-16-adds-the-currency-conversions-api-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

Stripe’s December 16, 2026 release adds the `Currency Conversions API` in `2026-12-16.preview` and can break integrations built during its private preview. Payments-balance creation now requires `balance_type=payments`. The response moves the exchange rate to `base_rate`, which still excludes fees. Returned `from.amount` now represents the total source-currency debit, including fees collected from that balance and excluding fees collected elsewhere. When creating a currency conversion in a financial account, supplied `from.amount` now specifies the total source-balance debit, including fees collected from that balance, matching payments-balance conversions. Fees billed to another balance, such as a Connect platform’s, remain additional. Some error codes changed, and conversion FX quotes now require `usage.type=currency_conversion` in requests and return that value in responses. The release documents a preview, with no general availability claim (L17–24, L38–54, L208).

PASS · Q1. The affected object is V2.MoneyManagement.CurrencyConversion in `2026-12-16.preview`. Private-preview integrations can break because of the required payments-balance selector, the fee-exclusive `base_rate`, revised returned and financial-account input `from.amount` semantics, changed error codes and the conversion-specific FX quote usage type. Fees collected from another balance remain additional. L17–24 establish the breaking changes, L38–54 identify the resource and REST additions, and L208 confirms the exact version.

**What should existing integrations change and how should migration be checked?**

For private-preview integrations migrating to `2026-12-16.preview`, send `balance_type=payments` for payments-balance conversions, read the fee-exclusive rate from `base_rate`, and reconcile returned `from.amount` and the `from.amount` supplied when creating a currency conversion in a financial account against the total source-balance debit, including fees collected from that balance. Account separately for fees collected elsewhere. Check create and retrieve error handling against the linked code lists. Send and expect `usage.type=currency_conversion` for conversion FX quotes. For a rate lock, set `lock_duration=five_minutes` and pass the quote ID as `fx_quote` when creating the conversion. Five minutes is the maximum (L11, L19–24, L54). Check the current API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, upgrade webhook endpoint API versions, and test against the new version, including Connect if used (L206–211). The language-specific instructions list the corresponding SDK releases and direct users to perform the upgrade in Workbench after testing, with a 72-hour rollback window (L215–288).

PASS · Q2. Existing private-preview Currency Conversions integrations should update request fields, response parsing, fee reconciliation, error handling and FX quote usage. Optional rate locks require `five_minutes` and the quote ID in `fx_quote`. Check the API version in Workbench, upgrade the corresponding SDK or specify the preview request header without an SDK, upgrade webhook endpoint versions and test the integration, including Connect when used. The language-specific instructions additionally prescribe the Workbench upgrade after testing and document a 72-hour rollback window. L11, L19–24, L54, L206–211 and L215–288 support these distinctions.

## S2506 · Updates the Signals API preview

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-signals.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-makes-the-signals-api-generally-available.md` → `raw/stripe-changelog-endive-2026-12-16-makes-the-signals-api-generally-available-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

The December 16, 2026 Signals API update targets `2026-12-16.preview` and aligns it with the generally available `2026-12-16.endive` version (lines 9, 159). Previously optional `account_details` becomes required when listing Account Signals. Requests without `account_details.account` or `account_details.customer` fail. Results default to the latest signal per requested type and always exclude signals older than 180 days (lines 11, 20, 56). For fraudulent website signals, `additional_details.explanation` replaces `details` under `fraudulent_website` on Account Signals and `evaluated_signals.fraudulent_website` on Account Evaluations. Account Activities lose `account_details.data.identity`. Creating Account Evaluations rejects `login_decision` and `registration_decision` in `account_activity_details.data.type`, while creating Account Activities still accepts both values (lines 12–14, 21–23).

PASS · Q1 covers the Signals API `2026-12-16.preview` update aligned with `2026-12-16.endive` (lines 9 and 159). Account Signals listing requires an account or customer identifier, defaults to the latest signal per requested type and excludes signals older than 180 days (lines 11, 20 and 56). Fraudulent website explanation paths change on Account Signals and Account Evaluations. Account Activities lose `account_details.data.identity`. Account Evaluation creation rejects inline `login_decision` and `registration_decision`, while separate Account Activity creation still accepts both (lines 12–14 and 21–23).

**What should existing integrations change and how should migration be checked?**

Before upgrading from an earlier Signals preview to `2026-12-16.preview`, supply a v2 Account ID in `account_details.account` or a Customer ID in `account_details.customer` on every list request. Set `latest_per_type` to `false` for historical signals, which remain subject to the 180-day limit (lines 11, 20, 27–31). Read `fraudulent_website.additional_details.explanation` on Account Signals and `evaluated_signals.fraudulent_website.additional_details.explanation` on Account Evaluations. Remove `account_details.data.identity` from Account Activity requests and readers. Remove inline `login_decision` and `registration_decision` activities from Account Evaluation creation requests. Separate Account Activity creation still accepts them (lines 12–14, 21–23, 32–37). Check the current API version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, upgrade webhook endpoint API versions and test against the new version. Test Connect if used (lines 157–162). The language-specific instructions identify the SDK releases and direct users to perform the upgrade in Workbench after testing, with a 72-hour API version rollback window (lines 166–239).

PASS · Q2 covers integrations upgrading from an earlier Signals preview. Supply the required identifier, set `latest_per_type` to `false` when history is needed, update both fraudulent website explanation paths, remove identity from Account Activity requests and readers, and remove the two unsupported inline activity types from Account Evaluation creation (lines 11–14 and 20–37). Check the current version in Workbench, upgrade the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, upgrade webhook endpoint versions and test the integration, including Connect if used (lines 157–162). The language-specific instructions additionally specify SDK releases, the Workbench upgrade after testing and a 72-hour API version rollback window (lines 166–239).

## S2507 · Moves hosted regulatory receipt URL to Transactions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-money-management-v2.md` → `wiki/sources/source-stripe-changelog-endive-2026-12-16-moves-hosted-regulatory-receipt-url-to-transactions.md` → `raw/stripe-changelog-endive-2026-12-16-moves-hosted-regulatory-receipt-url-to-transactions-2026-12-29.md`.

**What exact API version or preview does this release affect and what breaks?**

The breaking-change section names API version `2026-12-16`, while the Money Management v2 references and REST upgrade instructions specify `2026-12-16.preview`. The December 29, 2026 capture does not establish general availability. Integrations that previously read `receipt_url` on `OutboundPayment`, `OutboundTransfer`, `InboundTransfer`, `ReceivedCredit`, `ReceivedDebit` or `Adjustment` lose that field and must retrieve hosted regulatory receipts through the corresponding Transaction’s `regulatory_receipt.url` (L9–15, L31, L81).

PASS · Q1. Money Management v2 removes `receipt_url` from `OutboundPayment`, `OutboundTransfer`, `InboundTransfer`, `ReceivedCredit`, `ReceivedDebit` and `Adjustment`. Integrations must use `Transaction.regulatory_receipt.url`. The breaking-change text names `2026-12-16`, while the API references and REST upgrade header specify `2026-12-16.preview`. The capture does not establish general availability. Evidence at L9–15, L31 and L81.

**What should existing integrations change and how should migration be checked?**

For `2026-12-16.preview`, replace reads of the removed `receipt_url` by listing Transactions with `flow` set to the flow object’s ID. Check `regulatory_receipt.status` before reading `regulatory_receipt.url`. Only `available` supplies a URL. Verify that `pending`, `not_applicable` and `url_expired` yield null. Multiple Transactions for one flow have separate URLs with the same receipt information. Respect `regulatory_receipt.url_expires_at` and call `refresh_regulatory_receipt` for a new URL instead of storing it long term (L11, L19–23). Check the current version in Workbench, upgrade to the corresponding SDK or send `Stripe-Version: 2026-12-16.preview` without an SDK, upgrade webhook endpoint versions and test against the new version, including Connect if used (L79–84). The language-specific instructions also direct users to perform the upgrade in Workbench and specify a 72-hour rollback window (L88–161).

PASS · Q2. List Transactions with `flow` set to the flow object’s ID. Check `regulatory_receipt.status` before reading `url`. Only `available` supplies a URL. The other three documented statuses yield null. Multiple Transactions have distinct URLs with identical receipt information. Respect `url_expires_at` and call `refresh_regulatory_receipt` for a replacement. Check Workbench, upgrade the corresponding SDK or specify the preview header without an SDK, upgrade webhook endpoint versions and test the integration, including Connect when used. The language-specific instructions include the Workbench upgrade and 72-hour rollback window. Evidence at L11, L19–23, L79–84 and L88–161.
