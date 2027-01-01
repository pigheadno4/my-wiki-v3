# S51 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S1135 · How Metronome works with Stripe

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-how-metronome-works-with-stripe.md` → `raw/stripe-billing-how-metronome-works-with-stripe-2026-12-29.md`.

**What does Metronome handle and what does Stripe handle?**

Metronome meters and rates usage, applies contract and credit rules, and can manage all billing. If you keep Stripe Subscriptions, Stripe handles recurring seat-based or flat-rate billing and Metronome bills usage separately. Stripe handles payment collection, tax calculation, Revenue Recognition, reporting and Radar fraud screening. Metronome-specific usage, contract and credit data requires Metronome export (December 29, 2026, lines 7–9, 54–60 and 76–80).

PASS · Q1 covers billing and payment responsibilities. Metronome handles usage metering, rating, contracts and credit rules. It can manage all billing or bill usage separately while Stripe Subscriptions handles recurring seat-based or flat-rate charges. Stripe handles collection, tax calculation, Revenue Recognition, reporting and Radar fraud screening. Metronome-specific data requires Metronome export. December lines 7–9, 54–60 and 76–80 support the answer.

**What must match between the platforms, and how are invoices and payments linked?**

With Stripe Subscriptions, recurring and usage invoices must use the same Stripe Customer. The November 7, 2026 guide instructed you to add the Stripe Customer ID to the Metronome customer and described Metronome checking that invoice totals match within a rounding tolerance in both patterns (lines 65–70 and 97–104). The December 29, 2026 guide retains the shared customer requirement and links to separate setup and lifecycle instructions without specifying the tolerance. Metronome finalizes its invoice first and creates a corresponding Stripe invoice that can remain in draft. Stripe payment status syncs back automatically for Metronome-created invoices. Invoices created directly in Stripe do not sync to Metronome (lines 54–70 and 95–99).

PASS · Q2 covers customer identity, invoice totals and payment status. The subscription pattern uses the same Stripe Customer for separate recurring and usage invoices. November lines 65–70 and 97–104 document customer ID mapping and invoice total validation within a rounding tolerance. December lines 54–70 and 95–99 retain the shared customer arrangement and route readers to separate instructions. Metronome finalizes its invoice before creating the corresponding Stripe invoice, which can remain in draft. Payment status returns automatically for Metronome-created invoices. Invoices created directly in Stripe do not sync to Metronome.

## S1137 · Metronome invoice and payment reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-metronome-invoice-payment-reference.md` → `raw/stripe-billing-metronome-invoice-payment-reference-2026-12-29.md`.

**Which platform owns each invoice and payment state?**

For both integration patterns, Metronome computes and finalizes its own invoice, creates the Stripe line items before the Stripe invoice and checks totals within a rounding tolerance. Metronome controls line items, breakdowns, metadata and service periods. Account settings govern days until due and whether Metronome auto-finalizes the Stripe invoice or leaves it in draft for review. Tax processing can delay finalization. Stripe Tax calculates tax when configured. Collection method is configurable per customer (December 29, 2026, lines 13–38). Stripe controls invoice presentation and payment methods, collects payment and manages retries. Metronome tracks Stripe invoice states through webhooks. For payment-gated commits, Metronome releases credits only when the Stripe invoice reaches `paid`. ACH has a 13-day payment window (lines 20, 35–38, 42–53, 59–63).

PASS · Q1 concerns ownership of Metronome and Stripe invoice records and payment states. Metronome computes and finalizes its own invoice, creates and validates the Stripe invoice, controls billing details and tracks Stripe states through webhooks. Configured settings govern collection and finalization. Stripe controls payment methods, collection and retries. Payment-gated credits require Stripe’s paid status, with a 13-day ACH payment window. Lines 13–38, 42–53 and 59–63 support the answer.

**How should a failed or changed invoice be handled across the two systems?**

For `charge_automatically`, Stripe manages retries. If enabled, Smart Retries allows up to eight attempts within a configurable window. Metronome records `PAYMENT_FAILED` on `invoice.payment_failed` without retrying. An overdue `send_invoice` invoice stays open in Stripe. Enable Stripe dunning and revenue recovery for automated follow-up. If payment-gated auto-recharge fails, Metronome voids the invoice and sets the contract’s `is_enabled` to false. Follow up with the customer and manually re-enable threshold billing to resume auto-recharge. Metronome reports errors sending invoices to Stripe through `invoice.billing_provider_error`. Stripe webhooks report errors wholly within Stripe (December 29, 2026, lines 46, 55–65). For adjustments, issue a credit through the Metronome Credits API, void and regenerate the invoice in Metronome, then resync it to Stripe. When voiding, void the independent records in both systems and any downstream systems. Process refunds through Stripe, your ERP or your CRM. Use Metronome credit memos for future billing credits (lines 69–73).

PASS · Q2 concerns failed payments, invoice delivery errors and changes to independent invoice records. Stripe manages automatic collection retries and overdue invoice follow-up. Metronome records automatic payment failures without retrying. Failed payment-gated auto-recharge triggers voiding and disablement, requiring customer follow-up and manual re-enablement. The answer correctly distinguishes provider delivery errors from Stripe errors, explains credit issuance, regeneration and resynchronization, and preserves cross-system voiding and refund procedures. Lines 46, 55–65 and 69–73 support the answer.

## S1163 · Set up Metronome with Stripe

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-set-up-metronome-with-stripe.md` → `raw/stripe-billing-set-up-metronome-with-stripe-2026-12-29.md`.

**How do new and existing Metronome customers connect Stripe?**

Choose an integration pattern and determine your billing architecture. Create a Metronome account if you don’t have one. If you’ve already used a Stripe API key with Metronome, you have an account and should select **Sign in with Stripe** on the Metronome login page. Set up invoicing with Stripe and Metronome. If you use Stripe Subscriptions for recurring billing, also configure Metronome to invoice usage for the same customers (lines 13, 19–21, 30).

PASS · Q1 concerns Metronome account access and Stripe invoicing setup. Choose an integration pattern and billing architecture, create a Metronome account if needed, and select Sign in with Stripe if a Stripe API key was previously used with Metronome. Set up invoicing with both providers. Stripe Subscriptions users must also configure usage invoicing for the same customers. Lines 13, 19–21 and 30 support the answer.

**What configuration and verification steps establish the required link?**

Set up invoicing with Stripe and Metronome, Stripe Tax, Smart Retries, Metronome data export and Stripe Data Pipeline. Configure webhook listeners for both providers, verify incoming Stripe webhook signatures before processing events and review the Metronome production checklist (lines 21–26). For Stripe Subscriptions, add the Stripe customer ID to the Metronome customer. Creating that customer when the Stripe subscription is created is common, and Stripe subscription webhooks can trigger creation. Then create a pricing contract, add any applicable credits or commits and send usage. Metronome automatically forwards non-zero invoices to Stripe at the end of the billing period (lines 30–35). The guide specifies no separate test to verify the account link (lines 13–37).

PASS · Q2 concerns integration configuration, webhook verification and the Stripe Subscriptions customer link. Configure invoicing, Stripe Tax, Smart Retries, data exports and both webhook listeners. Verify incoming Stripe webhook signatures before processing events and review the production checklist. For Stripe Subscriptions, add the Stripe customer ID to the Metronome customer, create a contract, apply associated credits or commits and send usage. Subscription creation is a common trigger, and subscription webhooks are optional. Metronome automatically forwards non-zero invoices at period end. Lines 21–26 and 30–35 support these steps. Lines 13–37 specify no separate account-link verification test.

## S1275 · Scope your migration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration.md` → `raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration-2026-12-29.md`.

**Which portions of the billing lifecycle should migrate to Metronome?**

Choose the Metronome workstreams after reviewing the existing Stripe integration. The December 29, 2026 guide specifies no mandatory set of lifecycle stages to move. Assess event ingestion and metering, pricing and credits, signup and plan changes, enterprise contracting, dashboards, alerts and entitlement controls, then proceed to migration design (lines 7–37, 39–89 and 91–93).

PASS · Q1 covers the migration scope of an existing Stripe basic usage-based billing integration. The owner assesses ingestion, metering, pricing, credits, customer lifecycle, reporting, alerts, entitlements and dependencies before selecting workstreams and proceeding to design. The guide prescribes no mandatory set of stages to migrate. December 29 lines 7–89 and 91–93 support the answer.

**Which existing customer, pricing and subscription arrangements influence the plan?**

Inventory flat-rate subscriptions alongside usage charges, self-service signup and plan changes, trials and promotions, enterprise discounts and commitments, standard packages, Connect and multi-entity billing. Check pricing models, prepaid or postpaid arrangements including hybrids, billing intervals, currencies, custom units, phased subscription schedules and credit grant scope, priority, issuance and expiration. Stripe’s December 29, 2026 examples illustrate possible arrangements rather than migration requirements (lines 13–17 and 39–73).

PASS · Q2 covers existing customer, pricing, subscription and credit arrangements. The inventory includes flat-rate subscriptions alongside usage billing, self-service and enterprise flows, promotions, standardized packages, Connect, multi-entity billing, pricing models, payment timing, intervals, currencies, custom units, phased schedules and grant rules. The examples are illustrative. December 29 lines 13–17 and 39–73 support the answer, including the contract-level and customer-level credit distinctions at line 65.

## S3809 · Sign up customers for Metronome contracts with Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-checkout-metronome-contracts.md` → `raw/stripe-payments-checkout-metronome-contracts-2026-12-29.md`.

**How does Checkout sign a customer up for a Metronome contract?**

The December 29, 2026 private preview uses Checkout Sessions API version `2026-12-16.preview` and the full hosted page only. Connect one Metronome account per mode to the Stripe account creating Sessions. Checkout validates the package, including matching currency, advance-billed subscriptions, prepaid commits, quantity or spend access for recurring credits and commits, and at most one contract-start invoice. Threshold billing is unsupported at creation (lines 49–69, 77–79). Checkout asks Metronome to preview the contract, displays today’s amount, the next payment and included credits, and collects the initial payment. If nothing is due, Checkout saves a payment method unless `payment_method_collection` is `if_required`. A below-minimum invoice goes to the customer’s balance. After payment succeeds, Checkout creates the linked customer pair if omitted, creates the contract and marks the initial invoice paid in Metronome. Failed payment creates no contract. Stripe refunds a successful payment if contract creation fails (lines 27–37, 71–75, 248, 262–264). Metronome can bill both fixed fees and usage. With a Stripe subscription, Checkout collects both initial invoices in one payment, then the systems bill independently. Charge each fee once. Equal frequencies require matching next UTC invoice dates at Session creation. Fix the subscription date to prevent drift. Different frequencies can have different dates. Clearly disclose omitted material future charges on the Checkout page even when nothing is due today (lines 40–47, 164–187, 291–297, 327–337).

PASS · Q1 covers Metronome contract sign-up through hosted Checkout Sessions. Checkout validates and previews the package, collects the initial payment or handles a zero-due sign-up, and creates the contract after successful payment. The answer preserves the payment failure and refund rules, optional Stripe subscription, invoice alignment and disclosure obligations. Supported by lines 27–79, 164–187, 248, 262–264, 291–297 and 327–337.

**Which identifiers, modes and lifecycle signals must the integration use?**

In the December 29, 2026 private preview, create the Session server-side using `2026-12-16.preview`, set `ui_mode=hosted_page` or omit `ui_mode`, and redirect to `session.url` with HTTP 303. Use one immutable `metronome_contract` item alone or with one `subscription` item. Supply exactly one of `package_details.metronome_package` and `package_details.metronome_package_alias`. Set `starting_at` to a Unix timestamp on a UTC hour boundary, no later than now and at most one billing period back. Pass linked Stripe `customer` and `metronome_customer` IDs together or omit both. Use `metronome_customer_data` only for new customers, with up to five ingest aliases unused by other Metronome customers (lines 51–54, 77–85, 103–137, 213–225, 275). Grant access after Metronome’s `contract.create`, which includes `checkout_session_id`. For combined billing also wait for Stripe’s `customer.subscription.created`. Neither `checkout.session.completed` nor a zero-due `payment_status` of `no_payment_required` confirms contract creation. Match the user through an ingest alias or custom fields. The Session item returns package, customer and contract IDs. If creation fails after payment, Stripe refunds it. Revoke prematurely granted access on `charge.refunded`. On combined cancellation, cancel the subscription and end the contract separately. Refunds and disputes do not automatically end the contract (lines 207–211, 230–248, 263, 288). Sandbox Sessions route to the Metronome sandbox without Billing test clocks. Checkout filters out asynchronous payment methods. Metronome cannot automatically charge Pix for later invoices. Avoid a second Pix mandate on the same payment method and test a renewal and a later Metronome invoice in live mode because sandboxes usually skip mandate schedule checks (lines 256–258, 299–325).

PASS · Q2 covers the Checkout Session, contract item, customer identifiers and access signals. The answer correctly specifies version `2026-12-16.preview`, hosted mode, package ID or alias, contract start constraints, linked customer IDs or neither, and the server-side redirect. Access requires Metronome’s `contract.create` and, for combined billing, Stripe’s `customer.subscription.created`. It correctly distinguishes Session completion from contract creation and preserves cancellation, refund, sandbox and Pix qualifications. Supported by lines 51–54, 77–137, 207–248, 256–264, 275–288 and 299–325.

## S3810 · Sell prepaid usage credits with Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-checkout-metronome-credit-purchases.md` → `raw/stripe-payments-checkout-metronome-credit-purchases-2026-12-29.md`.

**What does a Checkout purchase of prepaid usage credits require?**

The December 29, 2026 private-preview guide calls for requesting early access, using API version `2026-09-30.preview`, creating a Stripe Customer and configuring a Metronome workspace with an existing contract. Direct HTTP requests must set `Stripe-Version` to that version. Product mappings are optional for reusing Stripe products. Otherwise Stripe creates a product per transaction and uses the account’s default tax code (L7–20, L34–40). Create one immutable `metronome_commit` item with all commits on the same contract. Each commit requires exactly one of `commit_options` for selectable amounts or `access_schedule` for fixed payment and scheduled credits. Use `hosted_page` by default or `form` for embedded Checkout (L42–53, L67–69).

PASS · Q1 covers a Checkout Session for prepaid usage credits on an existing Metronome contract. The private preview calls for early access, API version `2026-09-30.preview`, the corresponding direct HTTP header, a Stripe Customer and a configured Metronome workspace. Product mappings are optional for reuse. Without them, Stripe creates a product per transaction and uses the account’s default tax code. One immutable `metronome_commit` item contains commits for the same contract, each using exactly one of `commit_options` or `access_schedule`. The default UI is `hosted_page`, with `form` for embedded Checkout. December 29 L7–20, L34–53 and L67–69 support the answer. November 7 L40 and December 29 L40 support the comparison.

**How are successful payment and credit issuance related and verified?**

In the December 29, 2026 Checkout private preview, Stripe coordinates prepaid commit creation after payment succeeds. For both synchronous and asynchronous payments, wait for Metronome’s `commit.create` before granting credits. `checkout.session.completed` can arrive while an asynchronous payment is pending. Retrieve the current balance through the Metronome API (L25–32, L136–140). In a Stripe sandbox, verify successful payment and tax, compare the Metronome sandbox commit with the selected values, check that pending payments grant no early access and confirm that failed payments create no commit (L170–179).

PASS · Q2 covers payment success, prepaid commit creation and credit entitlement. Checkout coordinates commit creation after successful payment. Both synchronous and asynchronous payments require waiting for Metronome’s `commit.create` before granting access. An asynchronous `checkout.session.completed` can precede payment success and commit creation. Retrieve the balance through the Metronome API. Sandbox checks cover successful payment, tax, matching commit values, pending payments without early access and failed payments without commit creation. December 29 L25–32, L136–140 and L170–179 support the answer. November 7 L136–140 confirms the unchanged entitlement rule.

## S1130 · Collect contract payments automatically

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-contracts.md` → `wiki/sources/source-stripe-billing-contracts-automatic-collection.md` → `raw/stripe-billing-contracts-automatic-collection-2026-12-29.md`.

**For Collect contract payments automatically, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to charge each Contract invoice automatically and monitor recovery. Attach a payment method to the customer, set a default on the contract or customer and set `billing_settings.collection_method` to `charge_automatically`. The contract default wins, and a card requiring a mandate fails validation as the effective default. The guide describes public preview, warns that the API and Dashboard may change and uses `2026-12-16.preview` in the create example. Activation alone does not confirm payment (lines 9–26 and 54–60).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026 the guide required private preview access and showed `2026-10-28.preview` with nested billing profile and collection settings (lines 13–21 and 24–54). On December 29, 2026 it describes public preview and shows `2026-12-16.preview` with top-level `customer`, `billing_settings.default_payment_method` and `billing_settings.collection_method` (lines 11–21 and 24–50). Match the request shape to the documented version. The new update section explains that existing invoices retain their original method. Before switching to automatic charges, ensure a default exists. An existing `invoice_time_until_due` can remain unused, although explicitly setting it with automatic charges fails validation. Switching to `send_invoice` calls for a valid customer email and a configured payment term (December lines 17 and 108–124, compared with November lines 106–114). The captures establish newly documented guidance without establishing when switching became available.

Approved in the independent source review.

## S1131 · Customers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-billing-customer.md` → `raw/stripe-billing-customer-2026-12-29.md`.

**For Customers, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe Billing guide explains how to configure Customers for subscriptions and one-off invoices. In the v1 subscription flow, create the `Customer` first and use it with one or more prices. A single Customer can’t have two active subscriptions in different currencies, even when using multi-currency billing (lines 17–19, 59–71, 107–113 and 149–166).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe directed businesses to create a separate Customer for each currency (lines 114–116). On December 29, 2026, the guide directs businesses to use multi-currency customers for other currencies, but one Customer can’t have two active subscriptions in different currencies (lines 111–113). Plan around that subscription limit rather than assuming every additional billing currency requires another Customer. Both captures retain the permanent currency lock on assignment or creation of an invoice, invoice item or credit balance, which December identifies as the default currency lock (November 7 lines 167–169, December 29 lines 111 and 178–180).

Approved in the independent source review.

## S1145 · Automate customer emails

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-revenue-recovery.md` → `wiki/sources/source-stripe-billing-revenue-recovery-customer-emails.md` → `raw/stripe-billing-revenue-recovery-customer-emails-2026-12-29.md`.

**For Automate customer emails, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe Billing’s Dashboard to configure emails that help customers correct failed subscription payments or confirm payments requiring their intervention. Choose reminders by collection method. Scheduled unpaid recurring invoice reminders apply to `send_invoice`, while renewal reminders require `charge_automatically`. Sandbox testing excludes payment confirmation emails and reminders even when Stripe sends `invoice.payment_action_required` (December 29, 2026, lines 16–30, 32–42, 50–56, 60–65 and 97).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide listed four sandbox email types but left confirmation emails unaddressed (lines 86–95). The December 29, 2026 guide explicitly says Stripe sends neither confirmation notifications nor reminders from a sandbox, even when it sends `invoice.payment_action_required`. Open the hosted invoice page and confirm payment there instead of waiting for email (lines 86–97). For hosted-link invalidation, the documented subscription status changed from `cancelled` on November 7 to `canceled` on December 29 (line 82 in each capture). Use the December spelling when referencing that status. Neither edit establishes that runtime behavior changed.

Approved in the independent source review.

## S1176 · Set the subscription billing renewal date

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-subscriptions-billing-cycle.md` → `raw/stripe-billing-subscriptions-billing-cycle-2026-12-29.md`.

**For Set the subscription billing renewal date, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s guide to set a subscription’s renewal date at creation or change an existing billing cycle. For a specific-time update, the December 29, 2026 guide requires flexible billing mode and public-preview API version `2026-12-16.preview`. Supply a Unix timestamp in seconds within one price interval of the current time, using the shortest interval for mixed prices, and after the current trial end if applicable (lines 16, 30–35, 151–157, 192–217).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

For specific-time updates to flexible-mode subscriptions, the November 7, 2026 guide specified private preview with an access request and `2026-09-30.preview` (lines 192–224). The December 29, 2026 guide specifies public preview and `2026-12-16.preview` (lines 192–212). Follow the December version header while retaining the typed timestamp fields, shortest applicable interval limit and trial-end restriction (November lines 213–235 and December lines 201–223). The December Checkout instructions also add saving the Session ID and redirecting the customer to its `url` with HTTP 303 after creation (November lines 124–140 and December lines 124–140). These captures do not establish account eligibility or a change in Checkout runtime behavior.

Approved in the independent source review.

## S1194 · Design a subscriptions integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-subscriptions-design-integration.md` → `raw/stripe-billing-subscriptions-design-an-integration-2026-12-29.md`.

**For Design a subscriptions integration, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s 2026-12-29 guide to select subscription pricing, checkout and payment timing, then find the corresponding implementation guide (lines 9–13 and 52–61). Payment links are excluded for usage-based billing. The usage-based row lists hosted, embedded, custom and mobile payment forms (lines 40, 57 and 63).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

For a flat-rate free trial that collects a payment method for later use, the 2026-11-07 guide linked to three interface-specific instructions (line 176). The 2026-12-29 guide sends readers to one Checkout free-trial guide and still lists hosted, embedded and custom forms (line 56). Start with that common guide when choosing an interface. The credit burndown example also changes from applying billing credits to consuming prepaid usage credits, preserving the same calculations and need to buy additional credit in the example (2026-11-07, lines 61–65 and 2026-12-29, line 24). These edits establish no change to the payment flow or credit calculation.

Approved in the independent source review.

## S1196 · Migrate subscriptions to Stripe Billing using Stripe APIs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-subscriptions-migration-api.md` → `raw/stripe-billing-subscriptions-import-subscriptions-2026-12-29.md`.

**For Migrate subscriptions to Stripe Billing using Stripe APIs, what task does the page support and which prerequisite or scope limit matters most?**

The 2026-12-29 guide covers migrating existing subscriptions from a third party, an in-house system or an existing Stripe account into Stripe Billing using Stripe APIs. Import customers and prepare the pricing model first. For customers you want to charge automatically, set a default payment method before creating subscriptions or subscription invoices cannot collect payment. Complete a third-party PAN import before setting defaults. Stripe-to-Stripe migrations do not require a payments data import (lines 9–16, 45–61 and 63–67).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

For legacy subscription prices, the 2026-11-07 table described `recurring` as covering amount and frequency and listed `recurring.unit_amount_decimal` (lines 93–96). The 2026-12-29 table describes `recurring` as frequency information and places `unit_amount_decimal` directly under `price_data` (lines 93–96). Use `items.price_data.unit_amount_decimal` for amounts in cents with up to 12 decimal places, choosing only one of `unit_amount` and `unit_amount_decimal`. Both captures retain the maximum interval of 3 years, 36 months or 156 weeks (lines 95–96) and show `unit_amount` outside `recurring` (lines 39–41). The revision clarifies the documented field path without demonstrating a runtime change.

Approved in the independent source review.

## S1220 · How subscriptions work

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-subscriptions-overview.md` → `raw/stripe-billing-subscriptions-overview-2026-12-29.md`.

**For How subscriptions work, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s 2026-12-29 guide to decide when to provision access and how to recover failed subscription payments. Recurring billing requires storing customer and payment method information for future cycles (lines 9–15). For an immediate automatic first payment that leaves the subscription `incomplete`, your integration must collect payment within 23 hours because retry rules exclude that initial payment. After an initial card failure, listen for `invoice.paid` and confirm the subscription is `active` before provisioning (lines 31–43 and 141–156). Delayed-confirmation methods can enter `active` while payment is still `processing`, so activation alone does not establish payment success (lines 122–137).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

For delayed-confirmation methods such as ACH Direct Debit, the 2026-11-07 guide said a later failure voided the invoice and left the subscription `active` (line 124). The 2026-12-29 guide says the invoice remains `open` and the subscription becomes `past_due` (line 124). Account for that transition in access and recovery logic even after initial activation. The 2026-11-07 nonpayment summary broadly described stopping collection despite allowing `past_due` retries in the status table (lines 61 and 83). The 2026-12-29 guide clarifies that a failed automatic renewal triggers `past_due` with retries governed by settings, while `send_invoice` reaches `past_due` when the due date passes unpaid. Collection stops and subsequent invoices remain drafts in `unpaid` (lines 61–65 and 85–87). Neither capture establishes when runtime behavior changed.

Approved in the independent source review.

## S1234 · Set product or subscription quantities

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-billing-subscriptions-quantities.md` → `raw/stripe-billing-subscriptions-quantities-2026-12-29.md`.

**For Set product or subscription quantities, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s guide to choose between one subscription for several same-currency products, multiple units of a licensed item or separate subscriptions for independent billing. When creating a subscription, specify an explicit item quantity only for a Price with `recurring[usage_type]=licensed`. The guide lists 100 items for flexible billing and 20 for classic billing. The earlier wiki records a separate unqualified 20-item Create request limit, so the single-request maximum for flexible billing remains unresolved (December 29, 2026, lines 13–25, 126–130, 156–170 and 233–257).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 metered email example created a Price without showing a meter (lines 209–228). The December 29, 2026 example tells you to create a `sum` meter first and supply its ID as `recurring[meter]` when creating the Price (lines 211–231). Both examples charge 0.10 USD per full 1,000 emails. The December guide also tells you to replace the sample `trial_end` with a future Unix timestamp and uses a tax rate ID placeholder where November showed a literal ID (both captures, lines 136–144). Update copied examples accordingly. The captures establish no change to API enforcement.

Approved in the independent source review.

## S1243 · Service period coupons

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-coupons.md` → `wiki/sources/source-stripe-billing-subscriptions-service-period-coupons.md` → `raw/stripe-billing-subscriptions-service-period-coupons-2026-12-29.md`.

**For Service period coupons, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe service period coupons to discount the portion of subscription line items that overlaps specified service dates, independent of billing cadence or invoice timing. The December 29, 2026 guide directs readers to request private-preview access and excludes Checkout Sessions (lines 7–15 and 25–31).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide omitted Checkout Sessions from its limitations (lines 25–34). The December 29, 2026 guide explicitly excludes Checkout Sessions (lines 25–35, especially line 29). For a service period coupon, use the documented subscription update flow (December 29, lines 80–102). The earlier omission does not establish prior Checkout support or when the restriction took effect.

Approved in the independent source review.

## S1254 · Usage records

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-subscriptions-usage-based-legacy.md` → `raw/stripe-billing-subscriptions-usage-based-legacy-2026-12-29.md`.

**For Usage records, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to bill for consumption on legacy metered subscriptions. Record the Subscription Item ID when creating the subscription and use it to report usage throughout each billing period (lines 29–45, 153–157 and 421–424). Stripe recommends Metronome for new integrations. If your SDK deprecated UsageRecords and you need to upgrade for unrelated features, the guide describes retaining legacy UsageRecords and metered Price calls through `RawRequest` pinned to a pre-Basil API version (lines 9–13).

PASS · Q1 covers legacy metered subscription billing. Record the Subscription Item ID when creating the subscription and use it to report consumption throughout each billing period. Stripe recommends Metronome for new integrations. When upgrading an SDK that deprecated UsageRecords for unrelated features, legacy UsageRecords and metered Price calls can continue through RawRequest pinned to a pre-Basil API version. December 29 lines 9–13, 29–45, 153–157 and 421–424 support the answer.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe recommended Metronome for new integrations and linked the basic billing migration guide for pay-as-you-go pricing (lines 9 and 23). On December 29, 2026, Stripe recommends migrating Usage Records users who haven’t adopted Billing Meters to Metronome. Existing Billing Meters users can continue. Review product compatibility before choosing the Billing Meters migration route (lines 9, 17 and 25). This changes migration guidance. Both captures retain the option to upgrade the SDK while using `RawRequest` with a pinned pre-Basil API version for legacy UsageRecords and metered Price calls (November lines 13 and 25, December lines 13 and 27).

PASS · Q2 covers migration selection for legacy Usage Records integrations. November 7 lines 9 and 23 recommend Metronome for new integrations and direct pay-as-you-go users to basic billing migration. December 29 lines 9, 17 and 25 extend the Metronome recommendation to Usage Records users who have not adopted Billing Meters, allow existing Billing Meters users to continue and direct readers to review compatibility before choosing Meter migration. The SDK maintenance option remains unchanged at November lines 13 and 25 and December lines 13 and 27.

## S1255 · Migrate to billing meters

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-subscriptions-usage-based-legacy-migration-guide.md` → `raw/stripe-billing-subscriptions-usage-based-legacy-migration-guide-2026-12-29.md`.

**For Migrate to billing meters, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to migrate legacy Usage Records to Billing Meters when choosing basic usage-based billing. Stripe recommends Metronome for Usage Records users who haven’t adopted meters. The meter path excludes `max` aggregation and requires a new Price on the same Product. Continue legacy reporting alongside Meter Events until migration completes and switch Prices at billing period end. Legacy reporting and schedule updates require API version `2025-02-24.acacia` or earlier because `2025-03-31.basil` removes the legacy APIs and requires meters for metered Prices (lines 9–23, 45–55, 62–64, 90–92 and 177–179).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe’s migration guide called Billing Meters its “only solution” for usage-based billing (line 9). On December 29, 2026, it recommends Metronome for new integrations and Usage Records users who haven’t adopted meters, confirms full support for existing meter integrations and presents migration to meters as an option for basic billing (lines 9–13). Evaluate product compatibility before choosing the migration path. For teams choosing meters, parallel reporting and the `2025-02-24.acacia` cutoff for legacy requests and schedule updates remain unchanged (November lines 58–60 and 173–175, December lines 62–64 and 177–179).

Approved in the independent source review.

## S1256 · Model usage-based pricing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-subscriptions-usage-based-legacy-pricing-models.md` → `raw/stripe-billing-subscriptions-usage-based-legacy-pricing-models-2026-12-29.md`.

**For Model usage-based pricing, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 guide to model legacy metered subscriptions, including graduated prices and a base fee plus usage. You must record and report usage and collect payment in arrears. If you use usage records and haven’t adopted Billing Meters, Stripe recommends migrating to Metronome. Existing Billing Meters users can continue using them (lines 9–11, 28–30, 85–113 and 172–220).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 notice linked to updated documentation and migration instructions without naming a preferred destination (lines 9–11). The December 29, 2026 notice recommends Metronome for usage-record users who haven’t adopted Billing Meters and explicitly allows existing Billing Meters users to continue using them (line 9). This clarifies the migration decision. Legacy metered billing still requires usage reporting and collection in arrears (November 7, lines 13 and 32, December 29, lines 11 and 30).

Approved in the independent source review.

## S1257 · Record usage for billing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-subscriptions-usage-based-legacy-recording-usage.md` → `raw/stripe-billing-subscriptions-usage-based-legacy-recording-usage-2026-12-29.md`.

**For Record usage for billing, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to report customer consumption for legacy metered subscriptions. Supply the subscription item ID, quantity and timestamp to `POST /v1/subscription_items/{id}/usage_records` and use idempotency keys to prevent duplicate reports (lines 11–30). Timestamps must fall within the current billing period, except for an unguaranteed clock-drift allowance limited to `aggregate_usage=sum` across the few minutes around a period boundary (lines 35–41).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe linked to updated billing documentation and a migration guide without specifying a preferred destination (lines 9–11). On December 29, 2026, Stripe recommends migrating to Metronome if you use legacy usage records and haven’t adopted Billing Meters. Existing Billing Meters users can continue using them (line 9). This clarifies the migration decision. The reporting rules and invoice preview procedure remain unchanged apart from example values and quoting (November 7 lines 13–53, December 29 lines 11–51).

Approved in the independent source review.

## S1258 · Upgrade your SDK without migrating from usage records

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade.md` → `raw/stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade-2026-12-29.md`.

**For Upgrade your SDK without migrating from usage records, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide helps developers upgrade an SDK for unrelated features while temporarily keeping legacy `UsageRecords` in classic billing mode. The SDK must support `RawRequest`, and Prices must have `recurring.usage_type=metered` without `recurring.meter`. Pin affected requests to a pre-Basil API version. The examples use `2025-02-24.acacia` (lines 9–18, 30–40, 123–131, 200–221 and 306–325).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe directed readers seeking to migrate to Billing Meters to its migration guide (line 11). On December 29, 2026, Stripe recommends Metronome for usage records users who haven’t adopted Billing Meters, advises reviewing product compatibility and retains the Billing Meters migration route. Existing Billing Meters integrations remain fully supported according to the guide (lines 11–13). This changes the migration decision guidance. The temporary classic-mode workaround still uses `RawRequest` with a pre-Basil version, and the subscription examples retain `2025-02-24.acacia` despite revised ID placeholders (November 7, lines 9–16, 206–219 and 312–323, December 29, lines 9–18, 208–221 and 314–325).

Approved in the independent source review.

## S1260 · Set up a flat fee and overages pricing model

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-flat-fee-overages.md` → `raw/stripe-billing-subscriptions-usage-based-v1-use-cases-flat-fee-and-overages-2026-12-29.md`.

**For Set up a flat fee and overages pricing model, what task does the page support and which prerequisite or scope limit matters most?**

Use the 2026-12-29 guide to combine a $100 monthly license with usage billed in arrears. Create a sum meter, attach it through `recurring.meter` to a graduated price with 1,000 included units, and add both prices to the customer’s subscription (lines 24–30, 49–57, 77–83, 99–114, 147–155 and 240–257). Confirm the overage unit before implementation. Line 64 says $0.04 per hundred units, but line 79 says $0.04 per unit above 1,000 and line 112 sets `unit_amount_decimal` to `4` for that USD tier. For Accounts v2, the guide lists Connect and Global Payouts as generally available and other Stripe users as in public preview. Preview participants must specify a preview version (lines 174–176).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The 2026-11-07 guide listed Connect users for Accounts v2 general availability and showed `2026-10-28.preview` for Account creation (lines 174 and 191). The 2026-12-29 guide adds Global Payouts to that description and shows `2026-12-16.preview` (lines 174 and 191). Both require other Stripe users in public preview to specify a preview version. Check which scope applies before copying the example. The captures establish neither individual eligibility nor a mandatory version upgrade. At line 245 in both captures, the example variable changed from `CUSTOMERACCOUNT_ID` to `CUSTOMER_ACCOUNT_ID`, while the subscription parameter remains `customer_account`. The overage unit conflict remains unresolved in both captures (lines 64, 79 and 112).

Approved in the independent source review.

## S1264 · Billing credits

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-credits-overview.md` → `raw/stripe-billing-subscriptions-usage-based-billing-credits-2026-12-29.md`.

**For Billing credits, what task does the page support and which prerequisite or scope limit matters most?**

The 2026-12-29 Stripe guide explains how merchants can issue prepaid or promotional Credit Grants to customers for usage-based offerings. Only subscription items with metered prices reporting through Meters qualify. Legacy Usage Records, licensed prices, one-off invoices outside subscriptions and one-time setup items are excluded. The invoice `period_end` must fall on or after `effective_at` and before any `expires_at`, currencies must match and balance must be available at finalization (lines 7–14, 55–71, 97–99).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The 2026-11-07 Stripe guide named `invoice_credit_balance` in the application order and described grant restoration after invoice voids and Credit Notes (lines 73, 112–119). The 2026-12-29 guide explicitly distinguishes grant-funded usage credits from the customer invoice balance for adjustments and the cash balance for bank transfers (lines 14, 75). It also directs readers to track grant-funded and monetary amounts separately when reconciling voids and Credit Notes (lines 114–121). The grant rules remain unchanged. Voiding reinstates applied credits, which expire immediately if the grant is past expiry. Restoring credits after a Credit Note requires a new grant.

Approved in the independent source review.

## S1267 · Configure an invoice finalization grace period

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-configure-grace-period.md` → `raw/stripe-billing-subscriptions-usage-based-configure-grace-period-2026-12-29.md`.

**For Configure an invoice finalization grace period, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s Dashboard to change the 1-hour account default or configure rules delaying finalization of automatically collected invoices by up to 72 hours. Avoid delays longer than the service period and keep daily service delays below 24 hours (December 29, 2026, lines 9–15 and 19–46). Only subscription-cycle invoices and invoices generated by subscription-schedule phase transitions that modify metered items qualify for prior-period usage reported during grace. The invoice must still be in `draft` and the usage timestamp must fall within its service period. Threshold invoices exclude reports after creation even while in `draft`. The first invoice of a `charge_automatically` subscription finalizes immediately regardless of the rules (December 29, 2026, lines 36, 48–55 and 63–70).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

November 7, 2026, lines 72–76 warned that after a mid-cycle subscription-item price change, Stripe skipped recomputation and omitted grace-period usage from current and subsequent invoices for `classic` and `flexible` subscriptions using billing meters. December 29, 2026, lines 59–70 end the limitations section without that warning. The omission does not establish a fix, so do not assume late usage will be billed after a price change. December 29 line 52 explicitly includes still-draft threshold invoices in the exclusion for usage reported after creation. The cutoff was already documented on November 7, lines 52 and 63–70, and remains unchanged on December 29, lines 63–70.

Approved in the independent source review.

## S1268 · How usage-based billing works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-how-it-works.md` → `raw/stripe-billing-subscriptions-usage-based-how-it-works-2026-12-29.md`.

**For How usage-based billing works, what task does the page support and which prerequisite or scope limit matters most?**

The 2026-12-29 guide explains how to bill customers for consumption using the basic `Billing Meters API`, from reporting usage through subscription invoicing and monitoring. Stripe recommends Metronome for any new integration, including adding usage pricing to a flat-rate subscription, unless you’re maintaining an existing Billing Meters integration (lines 11–13, 28–33 and 42–48).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The 2026-11-07 and 2026-12-29 captures give the same Metronome recommendation, maintenance exception and invoice-time reconciliation rules (both, lines 11–20). December rewords the architecture and meter descriptions and reformats the concepts table. Meter event identifiers, optional fields and asynchronous summaries remain unchanged (2026-11-07 lines 57–70, 2026-12-29 lines 57–62). The edits call for no change to integration selection or event reporting.

Approved in the independent source review.

## S1281 · Record usage for billing using Amazon S3

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-recording-usage-s3.md` → `raw/stripe-billing-subscriptions-usage-based-recording-usage-in-bulk-2026-12-29.md`.

**For Record usage for billing using Amazon S3, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide explains how to import Amazon S3 usage files into Stripe as meter events for subscription invoices. Setup requires Stripe Dashboard admin access and AWS console and bucket access (lines 7–18). Use CSV, JSON or JSON Lines files up to 1 GB each. Stripe skips zero-byte objects and folder markers and fetches only the specified folder when one is configured (lines 20–22, 119–131). The initial sync covers data modified in the last 90 days. Five-minute polling can defer eligible files when the poll reaches 50 files or 10 GB (lines 123–133, 151).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Update local webhook tests to match the December 29, 2026 example. On November 7, 2026, Python used `parse_thin_event` and retrieved the event by ID. The CLI used `--forward-thin-to` and `--thin-events` and forwarded to `/webhooks` despite Flask listening on `/webhook` (lines 312–324, 337–340). December uses `parse_event_notification` and fetches the event and related meter only for `v1.billing.meter.error_report_triggered`. Use `--forward-to` with `/webhook` and `--all-thin` for all thin events or `--events` for selected types (lines 304–316, 329–332). The example selects both meter errors but shows no dedicated `v1.billing.meter.no_meter_found` branch (lines 282–286, 309–321). No SDK or CLI version or removal of prior methods is documented. The customer ID example changed to a placeholder without changing accepted customer mappings (November lines 47, 55, 64–65, 77–78, December lines 47, 55, 64–65, 75). File and polling limits remain unchanged (November lines 126–136, 142–154, December lines 123–133, 139–151).

Approved in the independent source review.

## S1284 · Set up a credit-based pricing model

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-credits.md` → `raw/stripe-billing-subscriptions-usage-based-use-cases-credits-based-pricing-model-2026-12-29.md`.

**For Set up a credit-based pricing model, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide shows how to set up prepaid or promotional credit grants for a metered subscription. Only subscription line items linked to meter prices qualify, and the `Usage Records API` is unsupported. A grant can restrict eligibility to selected usage-based prices. Customers can exceed their balance before invoice-time reconciliation, so this flow cannot enforce a real-time spending cap (lines 17–18, 26–28, 224–239 and 373–375).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe listed Accounts v2 as generally available for Connect users and illustrated Account creation with `2026-10-28.preview` (lines 179–196). On December 29, 2026, it also listed Global Payouts under general availability and used `2026-12-16.preview` in the example (lines 179–196). Other Stripe users remained in public preview. Preview participants need a preview API version, but the example alone establishes no required upgrade or individual access. December also explicitly identifies prepaid and promotional grants where November described a monetary allowance (line 26 in each). Both captures still show `category=paid` in the grant examples and retain invoice-time reconciliation (lines 18, 252, 266 and 375 in each).

Approved in the independent source review.

## S1289 · API and advanced usage

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-test-clocks.md` → `wiki/sources/source-stripe-billing-test-clocks-api-advanced-usage.md` → `raw/stripe-billing-testing-test-clocks-api-advanced-usage-2026-12-29.md`.

**For API and advanced usage, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s Dashboard or API to create a sandbox test clock, associate customers and subscriptions, advance simulated time and verify Billing lifecycle events. The December 29, 2026 guide limits subscription advances to two of the shortest recurring service periods. The six-year allowance from current frozen time requires no subscriptions, subscription schedules or other recurring billing objects. Confirm advancement by polling the clock or receiving `test_helpers.test_clock.ready`. Bank debit collection occurs afterward (lines 7–22, 26–30, 159, 185, 211–222, 260 and 490–504).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe documented a two-year ceiling from initial frozen time without subscriptions or schedules. On December 29, 2026, it documented six years (72 months) from current frozen time only when subscriptions, schedules and all other recurring billing objects are absent. Check those objects and calculate the target from the current clock value. Both captures retain the two-period subscription limit (both line 185). The December Accounts v2 note also adds Global Payouts to Connect’s general availability scope. Other Stripe users remain in public preview and preview participants must specify a preview version. Both Account update examples use `2026-04-22.preview` (both lines 87 and 129). These are documentation findings, not confirmation of account eligibility or rollout.

Approved in the independent source review.

## S3146 · Bank transfer

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bank-transfers.md` → `wiki/sources/source-stripe-invoicing-bank-transfer.md` → `raw/stripe-invoicing-bank-transfer-2026-12-29.md`.

**For Bank transfer, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide supports accepting and reconciling bank transfers on invoices. Dashboard defaults are limited to USD and GBP invoices. Add bank transfers individually for other eligible currencies or include `customer_balance` in `payment_settings[payment_method_types]` when creating an invoice through the API (lines 7–28 and 47–49). For Connect invoices, the customer’s available cash balance must cover the full remaining amount even when automatic partial reconciliation is enabled (lines 323–329).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide referred readers to manual payment application and described memo-based partial reconciliation without specifying a Connect exception (lines 278–288 and 310–316). The December 29, 2026 guide says to check eligibility and integration support before unapplying a misapplied payment. Reapply it whole to another open invoice for the same customer only if it fits the remaining balance. For multiple invoices, switch to manual reconciliation before refunding to customer cash balance, charge each bank-transfer-enabled invoice from cash balance in its currency, then restore automatic reconciliation (lines 282–299). The December guide also rules out partial cash balance payments on Connect invoices, so implementations must wait for full remaining coverage (lines 323–329). The API wording clarifies the existing creation example without establishing a new API contract (both dates, lines 47 and 55–64).

Approved in the independent source review.

## S3162 · Integrate with the Invoicing API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-invoicing-integration.md` → `raw/stripe-invoicing-integration-2026-12-29.md`.

**For Integrate with the Invoicing API, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide shows how to create and send a manual invoice by API. Identify the buyer with `customer_account` for a customer-configured Account or `customer` for a Customer. Set `collection_method=send_invoice` and supply `days_until_due` or `due_date` for past-due marking. The guide limits invoices to 250 items and says sending finalizes the invoice, after which monetary values and `collection_method` cannot be edited (lines 57–59, 105–151 and 164–179).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe specified `days_until_due` for past-due marking. On December 29, 2026, it also documents `due_date`, so an integration can specify a fixed deadline instead of a number of days (both captures, lines 107–126). The December text adds Global Payouts to Connect in the Accounts v2 general availability statement. Other Stripe users remain in public preview in the guide, and preview participants must specify a preview version. The examples move from `2026-10-28.preview` to `2026-12-16.preview` without stating a mandatory upgrade (both captures, lines 63, 76 and 618). The December Card Element sample also replaces the unmatched button selector and `cardElement` reference with a form submit listener and the mounted `card`, and adds the name input read by the handler (both captures, lines 480–499 and 529–540).

Approved in the independent source review.

## S3176 · Payment methods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-invoicing-payment-methods.md` → `raw/stripe-invoicing-payment-methods-2026-12-29.md`.

**For Payment methods, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 Invoicing guide to choose invoice payment methods, configure defaults and override individual invoices. Activate Dashboard defaults in the invoice payment method configuration. Stripe skips restricted methods during automatic selection. Bank transfer, BLIK and WeChat Pay all require `send_invoice`, even where bank transfer can be a default (lines 9, 23, 26, 48 and 56–58). An API override must include the type of any default payment method configured on the associated customer-configured Account, Customer or Subscription or payment fails (lines 78–87).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe’s Invoicing table restricted bank transfer to individual invoices, omitted Hong Kong and Japan from BLIK business locations and listed no WeChat Pay limitation (lines 23, 26 and 48). On December 29, 2026, the table allows bank transfer defaults for USD and GBP while retaining individual selection for other supported currencies. It adds Hong Kong and Japan as business locations for PLN BLIK payments and specifies `send_invoice` for WeChat Pay. Keep `send_invoice` for bank transfer and BLIK as before, and exclude WeChat Pay from automatic-charge configurations under the December guidance (lines 23, 26 and 48). These captures establish documented eligibility criteria, not a rollout date or account approval.

Approved in the independent source review.

## S3182 · Taxes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-invoicing-taxes.md` → `raw/stripe-invoicing-taxes-2026-12-29.md`.

**For Taxes, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide explains how to calculate sales tax, VAT and GST on one-off and subscription-generated invoices. Stripe uses the customer’s location and applies the published rate at finalization. Without an active registration in the customer’s jurisdiction, automatic tax returns zero. For address-based setup, US customers need a five-digit postal code and Canadian customers need a province or postal code (lines 9–23, 183–185).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, the invoice API examples used only Customer v1 `customer` (lines 204–232). On December 29, 2026, the added Accounts v2 examples use `customer_account` on `/v1/invoiceitems` and `/v1/invoices`, while Customer v1 retains `customer`. Both set `automatic_tax[enabled]=true` on invoice creation or update by invoice ID (lines 206–260). Choose the identifier that matches the customer object. The Accounts v2 location examples also moved from `2026-10-28.preview` to `2026-12-16.preview` (lines 40 and 76 in each capture). The guide does not establish a mandatory version upgrade for invoice calls.

Approved in the independent source review.

## S4316 · Revenue Recognition API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition-reports.md` → `wiki/sources/source-stripe-revenue-recognition-api.md` → `raw/stripe-revenue-recognition-api-2026-12-29.md`.

**For Revenue Recognition API, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to automate accrual accounting by generating and downloading six types of Revenue Recognition debit and credit reports. All six `.1` report types require `interval_start` and `interval_end`. Download the CSV using `result.id` once the report run reaches `succeeded`. The feature is documented as public preview, and data fields might change (L7–20, L38–55, L58–67).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Stripe changed the Revenue Recognition API label from beta on November 7, 2026 (L20) to public preview on December 29, 2026 (L20). Both captures warn that fields might change, so CSV consumers should still allow for schema changes. The example renamed `REPORT_RUN_OBJECT_ID` to `REPORT_RUN_ID` without changing the `frr_` run ID, success check or `file_` download ID (both captures L38–55). The parameter table was reformatted without changing the documented inputs (November 7 L58–81, December 29 L58–67). These edits document no API migration or account-specific access change.

Approved in the independent source review.

## S4317 · Map to your chart of accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-chart-of-accounts.md` → `raw/stripe-revenue-recognition-chart-of-accounts-2026-12-29.md`.

**For Map to your chart of accounts, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to map default Revenue Recognition accounts to GL accounts for CSV reports and revenue audits. Select the Stripe account, GL account and applicable period. A new GL account needs at least a name or number. Each rule can use only one condition attribute for a default Stripe account. Omitting the condition maps all transactions involving that account within the period. Mapped reports are available after rule processing completes. (L7–18, L71–74, L87, L131)

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe associated transfer underpayments with the customer credit balance payment method and described Customer balance as accrued credits (L44–47, L65). On December 29, 2026, Stripe explicitly says bank transfers use customer cash balances and Customer balance represents invoice credits. Neither represents billing credit grants. The revised overpayment and adjustment rows also identify the invoice balance (L38–41, L51, L59–61). When selecting GL mappings, distinguish bank transfer underpayments from invoice credit adjustments. The captures establish a documentation correction without establishing a change in payment processing.

Approved in the independent source review.

## S4318 · Bulk account mapping

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-chart-of-accounts-bulk-account-mappings.md` → `raw/stripe-revenue-recognition-chart-of-accounts-bulk-account-mappings-2026-12-29.md`.

**For Bulk account mapping, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe Revenue Recognition guide describes uploading hundreds of rules in one CSV to map default Stripe accounts to general ledger accounts (L7–9). Each row requires a default Stripe account in camel case, a general ledger account name and both effective dates in `YYYY-MM-DD` format (L32–38). An unconditional rule covers all transactions involving the configured Stripe account (L48).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 introduction said Stripe provided error tools when it “can process a mapping” (L65). The December 29, 2026 introduction corrects that trigger to “can’t process a mapping” (L65). Both captures already directed users to review errors after partial or failed uploads, download the failed-row report, correct the CSV and reupload it (L76–91 in each). The correction clarifies when to use the tools and requires no change to that recovery procedure.

Approved in the independent source review.

## S4324 · Revenue Recognition data import

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition-data-import.md` → `wiki/sources/source-stripe-revenue-recognition-data-import.md` → `raw/stripe-revenue-recognition-data-import-2026-12-29.md`.

**For Revenue Recognition data import, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide covers importing external sales, adjusting recognition schedules, excluding transactions and adding journal entries to Revenue Recognition reports. These imports cannot change payments or invoices, collect or refund money, create Billing subscriptions or bring external sales into Stripe Tax (L9–24). For a general import, every row needs a transaction ID. External sales also need a booked date, recognition start and end dates, amount and currency supported by the Stripe account (L60–78, L84–89).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

November 7, 2026 estimated approximately 3–4 hours for report updates after upload and did not explain connector timing or duplicate exclusions (L9–13, L91–101). December 29, 2026 clarifies the reporting-only scope and retains the 3–4 hour estimate for manual uploads, including exclusions. Mobile app store connector data is processed approximately 24 hours after connector import. Check the import result, then verify `Active` status and inclusion in reports. `Processing` means the reports do not yet reflect the record (L9–13). Stripe ignores previously imported exclusion IDs, so a successful duplicate-only upload does not establish that any exclusion changed (L95).

Approved in the independent source review.

## S4325 · Stripe Connector for the Apple App Store

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition-data-import.md` → `wiki/sources/source-stripe-revenue-recognition-data-import-apple-app-store.md` → `raw/stripe-revenue-recognition-data-import-apple-app-store-2026-12-29.md`.

**For Stripe Connector for the Apple App Store, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide supports importing Apple App Store auto-renewable subscription purchases into Stripe Revenue Recognition and verifying the accounting output. Set up the connector first. Report availability requires at least one auto-renewable subscription sale, including an introductory-price sale. One-time in-app purchases are excluded. The import neither collects another payment nor creates a Stripe Billing subscription (L9–13, L20–29, L98).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe described daily imports and up to 24 hours for reports to reflect data without identifying when the clock started (L13, L20). On December 29, 2026, Stripe specified approximately 24 hours after connector import, an estimate measured from import rather than purchase. Check sync details, report freshness and subscriber balances before treating a sale as missing. Avoid uploading a duplicate during processing and use the correction path for the specific issue (L13, L20–39). The December 29 refund example also corrected the table months from December and January to January and February without changing the amounts or refund treatment (November 7 L52–69, December 29 L71–88).

Approved in the independent source review.

## S4332 · Contra examples

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-examples-contra.md` → `raw/stripe-revenue-recognition-examples-contra-2026-12-29.md`.

**For Contra examples, what task does the page support and which prerequisite or scope limit matters most?**

Stripe’s December 29, 2026 guide helps reconcile recognized and deferred revenue with contra entries for refunds, voids, uncollectible invoices, disputes, losses and cancellations (L51–166, L214–393). For customer credit, use the invoice balance that records invoice adjustments. Billing credit grants and customer cash balances are outside the examples’ scope. The examples assume whole-day recognition unless stated otherwise (L9–13, L168–212).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, the customer credit example showed Stripe applying −11 USD to a 31 USD invoice and the customer paying 20 USD, without expressly identifying the balance type (L11–29). On December 29, 2026, Stripe defined that balance as the customer invoice balance and excluded billing credit grants and customer cash balances (L11–31). Use invoice adjustments when matching the example to ledger entries. The amounts and accounting entries are unchanged, so the clarification provides no evidence of a processing change.

Approved in the independent source review.

## S4333 · Credit note examples

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-examples-credit-notes.md` → `raw/stripe-revenue-recognition-examples-credit-notes-2026-12-29.md`.

**For Credit note examples, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 examples to reconcile credit note effects on receivables, recognized revenue, contra revenue and deferred revenue. Select the example by payment status and whether the credit specifies invoice lines. The May 3 void reversal assumes a finalized, unpaid invoice and a credit without line items (L13–28, L40–80, L82–88). Unless stated otherwise, the examples use whole-day recognition, with second or month granularity available in settings (L9).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

For the same 45 USD post-payment credit, November 7, 2026 (L26–36) showed February/March Revenue of +14.00/+15.50 USD and DeferredRevenue of −43.50/−15.50 USD, with February Refunds of +5.10 USD and CreditNotes of +10.40 USD. December 29, 2026 (L26–36) shows +13.99/+15.49 USD, −43.51/−15.49 USD, +5.16 USD and +10.32 USD respectively. The example without line items also corrects March ending DeferredRevenue from 0.00 to 45.50 USD and June ending CreditNotes from 15.50 to 0.00 USD (November 7 and December 29, L61 and L78). Use the revised figures when reconciling these examples. The captures establish no change to the allocation or voiding instructions (both dates, L49–53, L64–69 and L80–88).

Approved in the independent source review.

## S4341 · How Revenue Recognition works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-methodology.md` → `raw/stripe-revenue-recognition-methodology-2026-12-29.md`.

**For How Revenue Recognition works, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide helps you determine when to recognize or defer revenue and trace billing events through the double-entry ledger (L33–35, L150–158). For invoice recognition, check each line’s service period. Subscription items supply their periods automatically. By default, Stripe amortizes each line’s recognizable amount evenly over its period and recognizes a line without a period in full at invoice finalization (L91–95).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe’s Underpayments row linked bank transfers to customer credit balance (L53). On December 29, 2026, it explicitly identified customer cash balance as the balance used for bank transfers (L53, L76–77). For reconciliation, map invoice credits and their adjustments separately from bank transfer cash and billing credit grants (November 7, L51 and L74, December 29, L51 and L74). Deferred tax liability support was labeled private beta on November 7 and private preview on December 29 (L79 in both captures). The wording alone establishes no change in account eligibility or transaction processing.

Approved in the independent source review.

## S4348 · Revenue Recognition reports

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition-reports.md` → `wiki/sources/source-stripe-revenue-recognition-reports.md` → `raw/stripe-revenue-recognition-reports-2026-12-29.md`.

**For Revenue Recognition reports, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide supports analyzing recognized, deferred and booked revenue, auditing transactions and exporting CSV files for financial statements. It requires modeling subscriptions with products, prices and customers, setting taxes through `default_tax_rates` rather than line items, and applying discounts through the `discount` object rather than invoice items. Allow four hours for Stripe-processed transaction data to appear in the Dashboard. (L9–21, L35–37, L137)

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide said exports included all currencies by default (L111). The December 29, 2026 guide says **Download to system** preselects the viewed currency for trial balance, period summary, income statement, balance sheet, accounts receivable aging, debits and credits, and revenue waterfall reports (L113). Remove **Currency** for an all-currency export. Other selected filters still apply together with **AND**, so check them before comparing totals. Summary, custom and metadata CSV files include the selected filter fields (L117–129).

Approved in the independent source review.

## S4358 · Revenue waterfall

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition-reports.md` → `wiki/sources/source-stripe-revenue-recognition-reports-waterfall.md` → `raw/stripe-revenue-recognition-reports-waterfall-2026-12-29.md`.

**For Revenue waterfall, what task does the page support and which prerequisite or scope limit matters most?**

Stripe’s December 29, 2026 Revenue waterfall guide helps readers reconcile revenue and deferred revenue by booking month against recognition through a selected cutoff month and identify the remaining balance (L9–22). For replication in Stripe Sigma, the example covers bookings from November 2022 through November 2023 and recognition through November 2024. Adjust the dates for other periods. Chart of accounts preview users must update `unbilled_ar_accounts` to match their general ledger because the query uses that mapping to separate `future_billings` from `deferred` for accounting periods beginning December 1, 2024 or later (L139–165, L233–241).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

For the invoice voided September 12, 2025, the November 7, 2026 capture showed zero recognized as of September on both the July and September booking rows (L44–55). The December 29, 2026 capture shows USD 31 and −USD 31 respectively (L44–55). When checking this example, preserve each row’s sign and expect zero across the two rows, with zero remaining on each. The USD 62 line’s service start changed from June 21 to June 20, 2025, while recognition stayed at USD 22 in June and USD 40 in July (both captures L107–120). The chart of accounts wording changed from beta to preview, but the ledger mapping instruction and example SQL stayed equivalent (both captures L139–244). The edits establish no change to Stripe’s calculation rules.

Approved in the independent source review.

## S4359 · Revenue Recognition settings

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-revenue-settings.md` → `raw/stripe-revenue-recognition-revenue-settings-2026-12-29.md`.

**For Revenue Recognition settings, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide explains how to configure Stripe Revenue Recognition in the Dashboard. When choosing a functional currency, apply the start date to transactions on or after that date. Stripe does not translate during amortization or translate manual journal entries, which override existing entries. To avoid corrections after the start date, open any closed accounting periods occurring after it (L7–11, L48–58).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe described functional currency translation without discussing manual entries (L48–54) and excluded usage-based billing credits generally from long-term deferred revenue classification (L92–96). On December 29, 2026, Stripe explicitly says manual entries override existing entries and remain untranslated, so account for their currency separately (L52–54). The exclusion now names usage-based billing credits allocated through credit grants (L96–100). The guide leaves the treatment of other usage-based credits unresolved. These edits document scope without establishing a rollout date.

Approved in the independent source review.

## S4361 · Revenue Recognition settings examples

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-revenue-settings-examples.md` → `raw/stripe-revenue-recognition-revenue-settings-examples-2026-12-29.md`.

**For Revenue Recognition settings examples, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 examples to compare how Revenue Recognition settings affect journal entries and balances. For separate refund reporting, the example assumes a paid 300 USD subscription covering January 1 to April 1, 2025 and a full refund on February 15. Enabling the setting recognizes revenue through the end of February, including the full 93.33 USD scheduled for that month. The default leaves February revenue at zero. The example does not establish the outcome for a partial refund (L202–232).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide ended with the discount example (L176–200). The December 29, 2026 guide retains it (L176–200) and adds a full-refund comparison (L202–232). For the February 15 refund of 300 USD, the default shows no February revenue and 103.33 USD in Refunds (L208–221). Enabling Record refunds separately shows 93.33 USD in February revenue and 196.66 USD in Refunds (L223–230). Choose between these presentations based on whether the refund period’s revenue should appear separately. Monthly revenue minus refunds is identical in this example (L232). The documentation addition does not establish when the setting became available.

Approved in the independent source review.

## S4363 · Create a rule

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-rules-create-a-rule.md` → `raw/stripe-revenue-recognition-rules-create-a-rule-2026-12-29.md`.

**For Create a rule, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to create a Revenue Recognition rule from the Dashboard Rules page using Add rule, select transactions and allocate amounts across treatments. A transaction must satisfy every condition and fall within the effective period. Invoice lines use invoice finalization time, while charges use the corresponding balance transaction’s creation time (L9–32). Even a 100% revenue exclusion cannot remove cash from a paid transaction (L87–99).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe’s test customer example showed 100% revenue exclusion for matching standalone payments and described the report result (L87–99). On December 29, 2026, Stripe retained that configuration and clarified that a paid transaction remains in Cash with an offset in Exclusion (L87–99, especially L99). When reconciling accounts, keep the cash receipt and look for the offset in Exclusion. The added explanation does not establish that Stripe changed its accounting behavior.

Approved in the independent source review.

## S4364 · Standalone selling prices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-revenue-recognition.md` → `wiki/sources/source-stripe-revenue-recognition-standalone-selling-price.md` → `raw/stripe-revenue-recognition-standalone-selling-price-2026-12-29.md`.

**For Standalone selling prices, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe Revenue Recognition guide explains how to create an SSP in the Dashboard, allocate bundle revenue and audit each component. For an invoice line item to qualify, it must use the exact price ID specified by the bundle and the invoice must finalize within the SSP’s effective period. Another price ID for the same product does not qualify. Products with rules cannot be bundles, and bundles cannot be used alongside data imports. (L7–13, L22–34, L109–111, L121–125)

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 desktop example called a three-month warranty a one-year warranty and showed February invoice receivables of −USD 45 against component changes of −USD 360 and −USD 90 (L63–67, L75, L84, L93). The December 29, 2026 example specifies a three-month warranty with USD 90 recognized through March and shows February invoice receivables of −USD 450, matching the components (L63–67, L75, L84, L93). Use those corrected figures when reconciling the example. Both captures retain the same SSP eligibility, allocation and default recognition guidance (L22–44, L127–129).

Approved in the independent source review.

## S2527 · Build an integration with an embedded form

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-checkout-form-quickstart.md` → `raw/stripe-checkout-form-quickstart-2026-12-29.md`.

**For Build an integration with an embedded form, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe quickstart shows how to embed a Checkout form in React or JavaScript. Create a Checkout Session on the server with `ui_mode=form` and pass its client secret to the client. The example uses `mode=payment` (lines 35–50 and 73–170). The form excludes `consent_collection`, but you remain responsible for disclosing Stripe’s use of customer interaction data and obtaining all necessary rights and consents (lines 69–71 and 483–485). The multi-step `compact` layout is described as a private preview requiring an access request (lines 352–363).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe’s embedded form guide pointed to `payment_method_types` for manual Checkout Session selection (line 33). On December 29, 2026, it directs developers to `allowed_payment_method_types` to offer only listed types or `excluded_payment_method_types` to remove specific types (line 33). Both retain Dashboard settings as the default. Choose the field that matches the intended restriction and check the integration’s REST API version separately. Neither server example pins a version (both dates, lines 39–48). The Endive script identifies the browser loader (both dates, line 119).

Approved in the independent source review.

## S3658 · Authenticate without cardholder present (3RI)

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-3d-secure.md` → `wiki/sources/source-stripe-payments-3d-secure-standalone-3d-secure-3ri.md` → `raw/stripe-payments-3d-secure-standalone-3d-secure-3ri-2026-12-29.md`.

**For Authenticate without cardholder present (3RI), what task does the page support and which prerequisite or scope limit matters most?**

Stripe’s December 29, 2026 standalone 3RI guide explains how to obtain new cryptograms for subsequent authorizations without the cardholder present. Reference a previous authentication token in `channel[three_r_i][previous_authentication]`. The sum of all 3RI request amounts cannot exceed the initial authentication amount (Authenticate without cardholder present (3RI), L9–13 and L36).

PASS · Q1 concerns standalone 3RI authentication without the cardholder present. Reference a previous authentication token in `channel[three_r_i][previous_authentication]` to obtain new cryptograms for subsequent authorizations. The cumulative amount of all 3RI requests cannot exceed the initial authentication amount. The December 29 capture supports these claims at L9–13 and L36.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Stripe’s Visa sandbox example changed the documented completion state from `success` on November 7, 2026 (Testing, L48 and L51) to `succeeded` on December 29, 2026 (Testing, L48 and L51) for both the initial cardholder-present challenge and the subsequent 3RI authentication. Check sandbox assertions for both stages. The example still reports an authenticated outcome and a cryptogram for subsequent authorization. It does not establish a runtime API change (both captures, Testing, L44–51).

PASS · Q2 concerns the completion states in the two-stage Visa sandbox example. November 7 uses `success` and December 29 uses `succeeded` for both the initial cardholder-present authentication and the subsequent 3RI authentication (Testing, L48 and L51 in each capture). Review sandbox assertions for both stages. The authenticated outcome and cryptogram remain unchanged (Testing, L51 in both captures). The evidence establishes no runtime API transition.

## S3701 · Affirm payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-affirm.md` → `raw/stripe-payments-affirm-2026-12-29.md`.

**For Affirm payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 Affirm guide to decide whether to offer single-use financing at checkout. The business and customer must be in the same country, and B2B transactions are excluded. US and Canada are listed, while GB and GBP are private preview. Check the business country’s MCC table and provide a public website showing customer-local prices. Activation remains subject to review (lines 10–14, 18–48, 157–284, 298–307). With explicit `payment_method_types`, present Affirm only to eligible customers or use dynamic payment methods. Dynamic filtering on Payment Element or Checkout Session uses shipping country first, then client IP geolocation (lines 307, 359–366).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe listed one MCC table and package-based financing ranges, excluding platforms from Pay in 30 and monthly 0% APR plans (lines 42–163, 218–260). On December 29, 2026, it separates US/Canada and UK preview MCCs and lists Pay in 4 or UK Pay in 3 at 50–249.99 for Standard platforms versus 50–499.99 for both direct packages, in USD, CAD or GBP by market. The general country tables still show 50–500, so use the business-specific table when assessing an offer and avoid guaranteeing eligibility (lines 41–48, 157–284, 309–357). For dispute handling, replace the November guide’s `evidence_due_by` lookup with December’s `evidence_details.due_by` and pass uploaded file IDs in `evidence` on dispute update. The evidence deadline remains 15 calendar days from dispute creation (November lines 330–344, December lines 432–449). The captures establish revised guidance, not a versioned API change.

Approved in the independent source review.

## S3704 · Afterpay and Clearpay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-afterpay-clearpay.md` → `raw/stripe-payments-afterpay-clearpay-2026-12-29.md`.

**For Afterpay and Clearpay payments, what task does the page support and which prerequisite or scope limit matters most?**

Stripe’s December 29, 2026 guide helps businesses decide when to offer single-use Afterpay or UK Clearpay at checkout. It lists B2C businesses in AU, CA, GB, NZ and US, with activation subject to review (lines 7–22 and 34–39). General availability requires the customer and business to be in the same country. Cross-border payments are in private preview. Integrations listing `payment_method_types` must filter for eligible customers or use dynamic payment methods (lines 110–117 and 152–159).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Stripe raised the documented Australian Pay in 4 ceiling from AUD 4,000 on November 7, 2026 (lines 115–126) to AUD 20,000 on December 29, 2026 (lines 114–125). Review Australian checkout limits only. The other market ranges are unchanged (November 7 lines 128–151 and December 29 lines 127–150). Off-session payments changed from an unsupported mark alone (November 7 line 265) to the same mark with a private-preview label (December 29 line 255). That wording does not establish eligibility for off-session use.

Approved in the independent source review.

## S3707 · Alipay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-alipay.md` → `raw/stripe-payments-alipay-2026-12-29.md`.

**For Alipay payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 Alipay guide to assess eligibility and enable one-time wallet payments for customers in China. Activation is immediate subject to review. The business must meet Stripe and Alipay restrictions and provide an accessible business URL with a functional purchase path. Check the listed business locations, bank-account currency and country mapping before selecting a payment currency (lines 9–20, 22–63, 85–96 and 111–147). For connected accounts without standard Dashboard access, the platform must request `alipay_payments`. API requests for that capability are in private preview. Contact Stripe Support to request access before direct charges or `on_behalf_of` (lines 268–276).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe listed public access without login or redirect, pricing, delivery terms and drop-shipping disclosure (lines 23–34). On December 29, 2026, Stripe explains when a working quote, consultation or invoice path can replace traditional checkout and when a social channel can qualify (lines 22–91). Assess the actual ordering and payment path. The omitted checklist items do not establish that separate activation obligations ended. November 7 explicitly excluded PaymentSheet and allowed custom iOS, Android and React Native integrations (lines 147 and 164). December 29 checks in-app payments without naming an SDK (lines 201–216), so verify PaymentSheet support for the intended integration before switching. Recurring and saved-method use still requires the invite-only preview and individual Alipay approval (November 7, lines 168–170 and December 29, lines 230–232).

Approved in the independent source review.

## S3716 · Acceptance analytics

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payments-analytics.md` → `wiki/sources/source-stripe-payments-analytics-acceptance.md` → `raw/stripe-payments-analytics-acceptance-2026-12-29.md`.

**For Acceptance analytics, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s Acceptance Dashboard to compare payment success and network authorization and identify why card or local payment method attempts fail. The December 29, 2026 guide includes failed 3DS authentication and blocks in payment success but limits network authorization to attempts reaching the card network. You cannot select authorization rate with a non-Stripe processor filter (lines 9, 15 and 54–79). Connect platforms must enable Platform controls to see Standard account data (line 45).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The December 29, 2026 guide updates Sigma’s displayed name to Stripe Sigma and moves card testing and CVC verification links from `disputes/prevention` to `risk/fraud` (November 7, 2026 lines 151, 159, 187, 217 and 272 compared with December 29 lines 151, 159, 187, 194 and 245). Update documentation references as needed. Both captures retain the active subscription requirement for Explore (line 151), the same rate definitions and processor restriction (lines 54–79), and the same retry grouping (lines 103–119). Neither resolves how post-authorization Radar blocks enter the authorization calculation (November 7 lines 69, 236 and 269–270 and December 29 lines 69, 209 and 242–243).

Approved in the independent source review.

## S3719 · Payments optimization

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-authorization-boost.md` → `wiki/sources/source-stripe-payments-optimization.md` → `raw/stripe-payments-analytics-optimization-2026-12-29.md`.

**For Payments optimization, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s Optimization Dashboard to assess estimated recovery and success-rate gains for card-not-present payments. The chart counts all attempts, including retries. Network cost savings concern IC+ businesses, and the Dashboard displays estimates only for domestic US and Canadian payments when combined savings from Adaptive Acceptance and network tokens reach at least 100 USD equivalent over the last 12 months. Stripe does not guarantee results or reconcile estimates directly with account fees (December 29, 2026, lines 10–12, 63–65, 83–85, 99–115 and 121–126).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe described excessive retry prevention, decline prevention and Data Only 3DS as Adaptive Acceptance cost-saving mechanisms (lines 31–35 and 75–81). On December 29, 2026, Stripe explicitly described them as examples for eligible payments and explained that Stripe optimizes payment data and prevents attempts likely to fail or incur network penalties (lines 27 and 67–75). IC+ businesses should assess savings conditionally. Both captures retain the prior decline or advice code and likely-failure criteria for excessive retry prevention (November line 77 and December line 71). No integration change is documented.

Approved in the independent source review.

## S3720 · Set up an A/B test for Authorization Boost

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-authorization-boost.md` → `wiki/sources/source-stripe-authorization-boost-ab-test.md` → `raw/stripe-payments-analytics-optimization-a-b-testing-2026-12-29.md`.

**For Set up an A/B test for Authorization Boost, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to start a 30-day Dashboard test before buying Authorization Boost. Use the Test Authorization Boost recommendation on Optimization. Stripe splits eligible volume equally, but Card account updater runs on 100% of card-not-present volume across both groups, so its recovery requires a separate estimate if previously disabled. Network cost savings are limited to IC+ pricing. Final results arrive after 37 days. Cancellation by an Admin or Developer restores prior settings and blocks retesting for 12 months (L9–39, L43–50, L56–58, L68–69, L127–129).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe documented payment success and Card account updater recovery estimates (L43–51, L61–93). On December 29, 2026, it also documented IC+ network cost savings, calculated as twice the treatment-minus-control savings difference. These estimates exclude some network token fees and do not reconcile directly to account fees (L50–52, L94–105). For independent analysis, export **Authorization Boost variant** from Dashboard Optimization or query Stripe Sigma’s `experiment_exposures` for `authboost_user_level_experiment`. Account for retries before comparing charge rows with deduplicated payment counts (December L107–125). The example still yields 2,500 USD on 100,000 USD of attempted volume. December clarifies that the rate difference is 2.5 percentage points (November L76–80, December L77–81). Removal of November’s early-access request does not establish account eligibility or general availability (November L99–111, December L127–129).

Approved in the independent source review.

## S3723 · Australia BECS Direct Debit payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-au-becs-debit.md` → `wiki/sources/source-stripe-au-becs-debit.md` → `raw/stripe-payments-au-becs-debit-2026-12-29.md`.

**For Australia BECS Direct Debit payments, what task does the page support and which prerequisite or scope limit matters most?**

Stripe’s December 29, 2026 guide explains how Australian businesses accept one-time and recurring domestic AUD debits from customers with Australian bank accounts. Request approval and complete additional identity verification. Before debiting, collect the account holder’s name, BSB and account number and obtain the customer’s acceptance of the DDR and Service Agreement. Checkout and the Payment Element collect these by default. Show processing after submission and use webhooks for the final outcome, which can take up to two business days. See lines 9–18, 22–44, 136–148 and 262–272.

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe described a refund created during processing as waiting for `Charge` success and recommended waiting for payment success before refunding (lines 81–85, 99–107). On December 29, 2026, Stripe recommends waiting for full settlement and refunding through Stripe to reduce double credits. You cannot cancel the refund yourself. Stripe still cancels a pending refund if the charge fails. The December guide conditions the balance return and alternative refund obligation after refund failure on the customer having been debited (November line 91 and December lines 84–108). Both captures give a 90-day submission window and typically five business days for processing. December also adds a private-preview label to the unsupported off-session entry while separately listing subscriptions and setup APIs as supported. Do not infer general off-session eligibility from those entries (November lines 169–183 and December lines 176–192).

Approved in the independent source review.

## S3727 · Bacs Direct Debit payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bacs-direct-debit.md` → `wiki/sources/source-stripe-bacs-direct-debit.md` → `raw/stripe-payments-bacs-debit-2026-12-29.md`.

**For Bacs Direct Debit payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s 2026-12-29 guide to accept one-time or recurring GBP debits from customers with UK bank accounts. A business in a listed location needs approval, additional identity verification and a customer mandate. Prohibited MCCs cannot use Bacs, and restricted MCCs require additional information at account creation. The default transaction limit is 10,000 GBP, separate from the initial 10,000 GBP weekly limit for new users (lines 9–16, 22–37, 63–83, 160–174). For Checkout, show processing after submission and wait for `checkout.session.async_payment_succeeded` or `checkout.session.async_payment_failed`. Confirmation typically takes four business days with an existing mandate or up to seven with a new one (lines 292–302, 340–348).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Compared with 2026-11-07 (lines 23, 65–80, 210–234), the 2026-12-29 guide adds CH, HK and JP to business locations while retaining GB customers and GBP presentment. It now marks in-app payments supported and labels the crossed-out off-session entry private preview. Verify the intended integration separately because the browser flow establishes no native SDK support or account access (lines 23–32, 63–78, 214–240, 340–346). November described new-mandate branding without mapping charge types (lines 336–342). December specifies connected-account branding for direct charges and destination charges with `on_behalf_of`, and platform branding for destination charges without it. Existing mandates keep their original branding (lines 350–362). November warned about double credits and Stripe cancellation if the charge fails (lines 114–134). December explicitly says users cannot cancel refunds, so check settlement and coordinate with the customer before issuing one. If a refund fails after the customer was debited, Stripe returns the amount to your balance and you must refund another way (lines 112–138).

Approved in the independent source review.

## S3733 · Balances and settlement time

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-payments-balances.md` → `raw/stripe-payments-balances-2026-12-29.md`.

**For Balances and settlement time, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 guide to estimate when payment or funding proceeds become usable for payouts, refunds or transfers. Each balance transaction moves from `pending` to `available` at `available_on`. Timing depends on country and payment method. New accounts start on initial timing, and Stripe switches them automatically only when a default is listed and the account qualifies. Risk criteria can prevent the switch (lines 31–53, 67–71 and 73–135).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide tied initial timing to the first payout and default timing to later payouts, with a risk exception (lines 67–71). The December 29, 2026 guide says Stripe automatically moves qualifying accounts to a listed default without user action. Risk criteria can still prevent the switch. The first payout is scheduled separately and typically completes within 7–14 days after the first live payment, depending on industry, country and risk level (lines 67–71). Keep first payout estimates separate from settlement calculations and avoid switching to default timing solely because the first payout completed.

Approved in the independent source review.

## S3742 · Bizum payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-real-time-payments.md` → `wiki/sources/source-stripe-bizum.md` → `raw/stripe-payments-bizum-2026-12-29.md`.

**For Bizum payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 Bizum guide to assess eligibility and enable single-use EUR payments from buyers in Spain. It lists B2C businesses in 28 supported countries, excludes B2B and permits cross-border payments of 0.50–5,000 EUR. Before requesting access, set `business_type` and supply the required business or personal ID. The website must display the business registration number. A `pending` capability means onboarding verification is outstanding, and acceptance requires approval (lines 9–14, 18–89, 223–227).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Screen for B2C eligibility and website compliance before enabling Bizum. The November 7, 2026 guide required identity details and verification but did not specify the B2B exclusion or website registration-number rule (lines 53–84, 118–154). The December 29, 2026 guide makes both explicit (lines 18–41). It also clarifies the November dispute deadlines of 40 and 90 calendar days (November lines 156–178). Handle repeated disputes independently, submit evidence only once per dispute within 40 calendar days of creation and count the 90-calendar-day decision window from evidence submission (December lines 133–154, 164–172). These are documented differences between captures, with no rollout date established.

Approved in the independent source review.

## S3746 · BLIK recurring payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-blik.md` → `wiki/sources/source-stripe-payments-blik-recurring-payments.md` → `raw/stripe-payments-blik-recurring-payments-2026-12-29.md`.

**For BLIK recurring payments, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to save BLIK with or without an initial payment and charge it later without a fresh code. The customer must authorize the mandate in their banking app and the mandate must be active before reuse (lines 7–17). Verify both `blik_payments` and `blik_recurring_payments` are `active` before creating a recurring payment, subscription or invoice. Connect platforms must request recurring access for themselves and each participating connected account (lines 42–54 and 150). Recurring charges are off-session only, in `pln`, up to 2,000 PLN each. Check business exclusions and customer bank support (lines 124–140 and 207–221).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Review restricted API keys, invoice creation and custom subscription labels. On November 7, 2026, the Accounts v2 instructions for restricted API keys specified `v2_account_storer_write` for capability requests and `v2_account_storer_read` for status checks. On December 29, 2026, they specify `v2_account_merchant_write` for both operations or `v2_account_merchant_read` for read-only access. The examples move from `2026-10-28.preview` to `2026-12-16.preview` (both captures, lines 74, 81 and 104). November omitted pending-item selection and a specific custom subscription label (lines 183–202 and 229–240). December directs merchants to set `pending_invoice_items_behavior=include` at invoice creation to include the customer’s pending items (lines 183–205). Fully custom subscription checkouts must display **BLIK Recurring Payments** or **Płatności Powtarzalne BLIK** in Polish. **BLIK** alone is reserved for one-time payments (lines 232–240). The examples do not establish a change in API defaults or a mandatory version upgrade.

Approved in the independent source review.

## S3749 · Boleto payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vouchers.md` → `wiki/sources/source-stripe-boleto.md` → `raw/stripe-payments-boleto-2026-12-29.md`.

**For Boleto payments, what task does the page support and which prerequisite or scope limit matters most?**

The 2026-12-29 Stripe guide helps businesses assess and enable Boleto for domestic Brazilian payments. Both business and customer must be in Brazil, and the amount must be BRL 5.00–49,999.99. Activation is immediate subject to review. For Stripe front-end products, enable Boleto in payment method settings. Integrations that list methods manually follow the configuration guide. Wait for asynchronous confirmation after the customer pays the voucher (lines 9–14, 18–39, 111–127, 139–143).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The 2026-11-07 Stripe Boleto matrix excluded in-app and off-session payments (lines 68–76, 87–92). The 2026-12-29 matrix includes in-app payments and still marks off-session payments unsupported, now with a private preview label (lines 67–82). An integration team can therefore consider in-app Boleto for domestic Brazilian BRL payments without assuming off-session access or automatic collection. Recurring support and the customer’s obligation to pay the voucher remain unchanged (2026-11-07 lines 34–42, 120–126 and 2026-12-29 lines 33–41, 121–127).

Approved in the independent source review.

## S3751 · Use Boleto with invoices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vouchers.md` → `wiki/sources/source-stripe-boleto-invoices.md` → `raw/stripe-payments-boleto-set-up-invoices-2026-12-29.md`.

**For Use Boleto with invoices, what task does the page support and which prerequisite or scope limit matters most?**

The 2026-12-29 guide covers one-off and subscription-period Boleto invoices. Enable Boleto for your integration. In Subscriptions and emails settings, enable the Stripe-hosted confirmation link. Use `send_invoice` to collect missing details from the customer each period. For `charge_automatically`, the customer must have chosen Boleto, their full name, address and tax ID must be available, and the Boleto PaymentMethod must be attached and set as their default. The customer still has to pay the voucher after invoice finalization (lines 9–23, 27, 73, 150–215, 294–306).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On 2026-11-07, Stripe described automatic item inclusion and estimated a few hours for automatic finalization. Only the `charge_automatically` requests explicitly set `auto_advance=true` (lines 316–322, 335–361, 384–406). On 2026-12-29, both collection methods for Accounts v2 and Customers v1 explicitly set `pending_invoice_items_behavior=include` and `auto_advance=true`. Use `include` to add up to 250 pending items, with any remainder going to the next invoice. Allow about one hour for automatic finalization in this example. The revision establishes neither a new API default nor a guaranteed delay (lines 312–318, 331–361, 384–408). The Accounts v2 note now lists Global Payouts alongside Connect as generally available. Other users remain in public preview and must specify a preview version. The illustrated header changed from `2026-10-28.preview` to `2026-12-16.preview` (2026-11-07 lines 81, 100, 131, 201 and 2026-12-29 lines 77, 96, 127, 197).

Approved in the independent source review.

## S3752 · Use Boleto with subscriptions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vouchers.md` → `wiki/sources/source-stripe-boleto-subscription.md` → `raw/stripe-payments-boleto-set-up-subscription-2026-12-29.md`.

**For Use Boleto with subscriptions, what task does the page support and which prerequisite or scope limit matters most?**

Stripe’s 2026-12-29 guide supports recurring Boleto billing in Brazil. Enable Boleto and the Stripe-hosted confirmation link first. Choose `send_invoice` when customer details are missing or the customer has no preferred method. The customer supplies their full name, address and tax ID each period. Choose `charge_automatically` when the customer has already chosen Boleto and your business has their full name, address and tax ID. Attach the Boleto PaymentMethod and set it as the customer’s billing default. Stripe emails a voucher each cycle, and the customer must still pay it. Voucher expiration defaults to three days, independently of any invoice due date (lines 9–25, especially 23–24, 71–75, 152–217, 384–386).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The 2026-11-07 guide listed Connect users under Accounts v2 general availability and showed `2026-10-28.preview` in account requests (lines 81–85, 102, 133, 203). The 2026-12-29 guide adds Global Payouts to the general availability statement and shows `2026-12-16.preview` (lines 77–81, 98, 129, 199). Check which access category applies before following the preview enrollment instructions. Other Stripe users remain in public preview and must specify a preview version. The sample header change establishes no mandatory migration. Both captures retain the same Boleto collection choices and subscription parameters (2026-11-07 lines 17–29, 326–386 and 2026-12-29 lines 17–25, 322–382).

Approved in the independent source review.

## S3754 · Build two-step confirmation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payments-build-a-two-step-confirmation-legacy.md` → `raw/stripe-payments-build-a-two-step-confirmation-legacy-2026-12-29.md`.

**For Build two-step confirmation, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide explains how to add order review or server validation between Payment Element collection and client-side PaymentIntent confirmation. Stripe marks this `createPaymentMethod` integration unsupported and recommends migration to Confirmation Tokens (lines 7–15, 405–409 and 591–611). Creating a PaymentIntent requires at least one enabled payment method. The legacy path excludes BLIK and ACSS pre-authorized debits (lines 35–41).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe excluded BLIK and described Accounts v2 as generally available for Connect users, with other users in public preview (lines 37 and 261). On December 29, 2026, BLIK remained excluded, but Stripe explicitly directed developers to confirm BLIK payments on the server using `ConfirmationToken` objects. The guide also included Global Payouts in Accounts v2 general availability and retained the preview-version requirement for preview participants (lines 37 and 263). The updated JSON review example fixes the Express handler, `expand` syntax and request header and returns the payment method type (November 7, lines 549–588, December 29, lines 546–587). Developers still need to supply the PaymentIntent client secret separately for client confirmation (December 29, lines 561–570 and 606–611).

Approved in the independent source review.

## S3755 · Buy now, pay later

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-bnpl-overview.md` → `raw/stripe-payments-buy-now-pay-later-2026-12-29.md`.

**For Buy now, pay later, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 overview to select BNPL methods by checkout integration, customer market and transaction terms. Stripe dynamically displays eligible methods by default, and merchants building a custom form can list methods manually (lines 19–28). For SeQura subscriptions, use `send_invoice` only. Checkout subscription and setup modes are excluded, and the API table marks SetupIntents and `setup_future_usage` unsupported (lines 41, 51, 55, 59 and 68). A customer’s return after accepting or declining terms does not confirm payment success (lines 30–37).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

From November 7 to December 29, 2026, SeQura Subscriptions changed from unsupported to `send_invoice` only. Checkout subscription and setup modes remain excluded (both captures, lines 41, 51 and 55). For Klarna, December adds Romania and replaces November’s 10 USD minimum or local equivalent and financing guidance with country- and option-specific limits. Check the applicable option before setting thresholds (November lines 82–85, December line 80). For Zip Australia, use the revised documented minimum of 0.50 AUD instead of 0.01 AUD. The Australian maximum remains 50,000 AUD and the US range remains 35–1,500 USD (November lines 87–91, December lines 82–84). These are changes to the captured guidance and do not establish rollout or account eligibility.

Approved in the independent source review.

## S3757 · Cards

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-cards.md` → `raw/stripe-payments-cards-2026-12-29.md`.

**For Cards, what task does the page support and which prerequisite or scope limit matters most?**

Stripe’s 2026-12-29 Cards guide helps businesses assess online card acceptance by Stripe account country, customer country, 3DS and wallet support. Cards are enabled by default, but Stripe returns eligible methods based on factors including amount, currency and payment flow. Cartes Bancaires and Interac require additional configuration. The Jaywan row is private preview, lists the UAE in both country columns and supports 3DS without wallets (lines 9, 20–34 and 36–54).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On 2026-11-07, Stripe’s online card table omitted Jaywan and the UnionPay Apple Pay footnote named the web (lines 44–53 and 61). On 2026-12-29, Stripe lists Jaywan in private preview with the UAE in both country columns, 3DS supported and wallets unsupported (lines 44–54). The UnionPay Apple Pay footnote now explicitly covers the web and iOS (lines 50 and 62). Include iOS when evaluating that wallet integration and treat Jaywan as a preview option. Neither capture establishes a rollout date or eligibility for a particular account. The eftpos Apple Pay conditions remain AUD without manual capture (2026-11-07 line 59 and 2026-12-29 line 60).

Approved in the independent source review.

## S3769 · The Checkout Sessions API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-checkout-sessions.md` → `raw/stripe-payments-checkout-sessions-2026-12-29.md`.

**For The Checkout Sessions API, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s `Checkout Sessions API` to build a payment integration with managed checkout features. Choose the UI first because the lifecycle varies by UI. For Elements, create the Session on the server and use its `client_secret` on the client. The December 29, 2026 overview limits its native iOS and Android route to Mobile Checkout Elements in private preview (lines 9–19 and 35–37).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, the embedded form link led to `checkout/embedded/quickstart.md` (lines 11–17). On December 29, 2026, that destination covers an embedded full page. Choose `checkout/form/quickstart.md` for the separate embedded form. December also lists native iOS and Android checkout through Mobile Checkout Elements in private preview (lines 11–19). The Elements server/client instructions remain the same (November line 17 and December line 19). The revised route list does not establish a rollout or API contract change.

Approved in the independent source review.

## S3780 · [Deprecated] One-time payments with Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-checkout-client.md` → `raw/stripe-payments-checkout-client-2026-12-29.md`.

**For [Deprecated] One-time payments with Checkout, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide describes redirecting customers from a website to Stripe Checkout for one-time card payments using a browser-side Price ID. The historical setup required enabling client-only Checkout in the Dashboard and creating a Product and one-time Price. Stripe says this integration is deprecated and no longer actively maintained. It directs readers to client-and-server Checkout and recommends Payment Links for a no-code workflow (lines 5–24, 27–43, 103–113).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe’s local webhook example used `stripe listen --forward-to localhost:4242/webhook` without a stated minimum version, and its Ruby `checkout.session.completed` branch extracted the Session from `event.data.object` (lines 194–199, 243–253). On December 29, 2026, the example requires Stripe CLI v1.51.0 or later and uses `stripe listen --all-snapshot --forward-to localhost:4242/webhook`. The Ruby branch now leaves a TODO to define and call the handler (lines 194–201, 245–254). Developers following the revised example need the specified CLI version and must supply completion handling. Neither sample checks payment status or fulfills orders. These example changes do not establish a change in Checkout behavior or availability. Both captures retain the deprecation warning (lines 9–16).

Approved in the independent source review.

## S3800 · Let donors help cover processing fees

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-checkout-fee-coverage.md` → `raw/stripe-payments-checkout-fee-coverage-2026-12-29.md`.

**For Let donors help cover processing fees, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to offer donors an optional contribution toward card processing fees on one-time donations through hosted or embedded Checkout or Payment Links. Private-preview access requires an eligible US nonprofit Stripe account with MCC 8398. Sessions must be card-only, and API creation requires `2026-08-26.preview` or later. Connect platform integrations and subscriptions are excluded (L7–9, L23, L35–43).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide said fee coverage could not be enabled in the Stripe Dashboard and showed API creation for Payment Links (L43, L80–92). The December 29, 2026 guide lets eligible US nonprofits with private-preview access enable coverage when creating a Payment Link in the Dashboard. Decide before creating the link because the Dashboard setting is read-only afterward (L37–45). The API route still uses `/v1/payment_links` with `fee_coverage[enabled]=true` and card-only payment methods on `2026-08-26.preview` or later (December 29, L39–40, L82–94).

Approved in the independent source review.

## S3812 · Checkout migration guide

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-checkout-migration.md` → `raw/stripe-payments-checkout-migration-2026-12-29.md`.

**For Checkout migration guide, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide helps developers replace legacy Checkout’s card modal and token or source callback. Stripe advises SDK users to upgrade to the latest version without specifying a version number. Dynamic payments and subscriptions use server-created Checkout Sessions and hosted redirects. Fixed-price products and simple subscriptions can use Dashboard Payment Links and buy buttons. For services billed later, `setup` collects payment details without charging the customer immediately (L10–44, L50, L110–123, L188–200, L280–284, L343–353, L394–406, L465–478, L517).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe suggested comparing other integrations if Checkout or Payment Links did not fit (L10). On December 29, 2026, it specifically directs developers who want full checkout control to Elements and the Payment Intents API (L10). This changes which guide to consult. The six migration paths remain the same (both L16–44). The future-payment link now goes directly to the Checkout save-and-reuse guide (November 7 L282, December 29 L282), while both captures retain `mode=setup` and later SetupIntent retrieval (L343–353). The revised direct-charge example standardizes the connected-account placeholder and retains the `Stripe-Account` header and application fee field (both L237, L268–275).

Approved in the independent source review.

## S3825 · Set up future payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-checkout-save-and-reuse.md` → `raw/stripe-payments-checkout-save-and-reuse-variant-51e01a55c8-2026-12-29.md`.

**For Set up future payments, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide covers saving payment details through full embedded Checkout for a later charge. Create a server-side Session with `mode=setup` and `ui_mode=embedded_page`. Supply an existing `customer` for automatic attachment or attach the resulting PaymentMethod to a Customer before attempting the off-session charge. Setup completion alone does not establish payment success. (L9–16, L34–42, L184–196, L236–249, L251–266)

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe described attaching the saved PaymentMethod where needed and creating a `PaymentIntent` with `off_session=true` and `confirm=true` (L245–262). On December 29, 2026, it added a direction to use the `Off-Session Payments API` for an absent customer and retained the same `PaymentIntent` instructions (L245–264). The guide establishes no mandatory migration. Both captures direct customers back to a new Checkout Session after the documented HTTP 402 failure. December omits November’s `requires_source` name for API versions before `2019-02-11`, which does not establish a change in those versions (November L264–276, December L266–278).

Approved in the independent source review.

## S3829 · Update payment details

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-payments-checkout-subscriptions-update-payment-details.md` → `raw/stripe-payments-checkout-subscriptions-update-payment-details-2026-12-29.md`.

**For Update payment details, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to collect a replacement payment method for an existing subscription using `mode=setup` and then update the default for future invoices through the REST API. To limit the change to one subscription, identify that subscription and set its `default_payment_method`. This overrides the Customer’s `invoice_settings.default_payment_method` for that subscription. Checkout completion alone does not establish invoice payment. (L7–11, L31–48, L102–116, L163–188, L195–228)

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe’s setup-mode Session instructions and example left payment method selection unspecified (L31–48). On December 29, 2026, Stripe directs the server to pass `currency`, usually the subscription’s currency, for Checkout to select methods, or to pass `allowed_payment_method_types` and omit `currency` to offer specific methods (L31–49, especially L33). Choose the request fields according to who selects the methods. The example’s `usd` is illustrative. The captures establish a documentation change, not a new API enforcement date.

Approved in the independent source review.

## S3833 · Use Trial Offers with Checkout

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-trial-offers.md` → `wiki/sources/source-stripe-payments-checkout-trial-offers.md` → `raw/stripe-payments-checkout-trial-offers-2026-12-29.md`.

**For Use Trial Offers with Checkout, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide explains how to offer a free or paid introductory price for a configured number of recurring intervals before an individual subscription item switches to its regular price. Confirm that the private preview invitation covers Checkout, use `2026-09-30.preview` and the invited server SDK, and enable flexible billing. Only hosted Checkout is covered. Elements, embedded Checkout, Payment Links and Pricing Table are excluded (lines 7–11, 27, 31–34 and 143–146).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 hosted Checkout private preview described paid offers and disagreed on whether restricted keys needed `subscription_write` or `trial_offer_write` for offer creation (lines 7–9, 31–34 and 56). On December 29, 2026, the same `2026-09-30.preview` guide covers free and paid offers, specifies `subscription_write` consistently and retains `checkout_session_write` for Sessions. It also documents combining `one_time_price` items with subscriptions and letting customers adjust nested quantities (lines 7–9, 31–34 and 56–58). Recheck payment configuration against December lines 145–159. Compared with November lines 145–170, December adds manual Tax Rates, excludes `discounts` and `allow_promotion_codes` explicitly, narrows both filtering lists and omits the immutability and minimum initial charge statements. Those omissions do not establish that arbitrary item edits or below-minimum charges succeed.

Approved in the independent source review.

## S3846 · Settle in additional currencies

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-currencies.md` → `wiki/sources/source-stripe-payments-currencies-settlement-payouts.md` → `raw/stripe-payments-currencies-settlement-payouts-2026-12-29.md`.

**For Settle in additional currencies, what task does the page support and which prerequisite or scope limit matters most?**

Use the December 29, 2026 guide to choose settlement currencies and determine when Stripe charges the applicable multi-currency settlement fee. Stripe charges it when funds settle in a non-primary currency. To receive payouts in that currency, attach a supported bank account in the same currency. Without one, a manual payout requested against a sufficiently funded balance in that currency converts the funds to the default bank account’s currency. (L19–29, L38)

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

November 7, 2026 (L25) described fees for payouts outside the recipient bank country’s primary currency and certain non-domestic payouts. December 29, 2026 (L25) instead specifies that Stripe charges the applicable multi-currency settlement fee when funds settle in a non-primary currency. Reconcile that fee at settlement and check payout fees separately. The revision does not establish that the earlier payout fees were abolished. The matching bank account and manual conversion rules remain unchanged (both captures, L27–38).

Approved in the independent source review.

## S3871 · Deposit mode stablecoin payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-stablecoin-payments.md` → `wiki/sources/source-stripe-crypto-deposit-mode.md` → `raw/stripe-payments-deposit-mode-stablecoin-payments-2026-12-29.md`.

**For Deposit mode stablecoin payments, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to accept USDC through API-only deposit addresses on Tempo, Base and Solana. Stripe automatically captures the `PaymentIntent` after on-chain settlement. Deposit mode requires access and API version `2026-03-25.preview`. The guide covers businesses in US states except New York and directs them to request **Stablecoins and Crypto** in Dashboard payment method settings (L7–22, L26–30, L133–139).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

November 7, 2026 required exact payment and said Stripe could not automatically match or return any amount mismatch (Failure modes L122–123). December 29, 2026 says a USDC overpayment below 1 USD on Tempo, Base or Solana completes payment for the `PaymentIntent` amount without an automatic refund of the excess. Underpayment or an excess of 1 USD or more does not complete payment (Failure modes L122–123). Account for that threshold when reconciling deposits. Both guides require `2026-03-25.preview` (L30), so the changed instructions establish no API version migration or rollout date.

Approved in the independent source review.

## S3888 · Forward card details to your own token vault

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vault-and-forward.md` → `wiki/sources/source-stripe-forwarding-token-vault.md` → `raw/stripe-payments-forwarding-token-vault-2026-12-29.md`.

**For Forward card details to your own token vault, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide explains how your server submits a `ForwardingRequest` with a `PaymentMethod` ID so Stripe can forward stored card details to your own vault, including one operated by a provider. You must have a dedicated Stripe account team and request access through it. To receive PANs, the vault must be PCI compliant, and you must provide that team with a valid PCI Attestation of Compliance and renew it annually (lines 7–23, 26–41, 43–49, 65–77).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe directed readers to support for access, PCI attestation submission and additional-header checks (lines 11–13, 52–54, 70–72). On December 29, 2026, the guide requires a dedicated Stripe account team and routes those tasks through it (lines 11–13, 69–71, 87–89). It also explicitly covers provider-operated vaults and gives five example destination formats. Configure the full static HTTPS URL with the required path and account-specific values, and contact the account team if Dashboard onboarding is unavailable (December lines 26–41, 73–77, compared with November lines 23–28, 48–60). The examples do not establish a rollout date or account eligibility.

Approved in the independent source review.

## S3893 · Gift card payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-gift-cards.md` → `wiki/sources/source-stripe-payments-gift-cards.md` → `raw/stripe-payments-gift-cards-2026-12-29.md`.

**For Gift card payments, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide explains how to accept closed-loop gift cards through the Direct API and manage stored value. The private preview requires an existing agreement with a supported provider and submission of credentials to Stripe during onboarding. It lists US businesses, US customers, USD, SVS and Fiserv ValueLink. Discuss eligibility with Stripe before planning integration. (L9–19, L21–37, L63–90)

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

November 7, 2026 listed only SVS and already required a provider agreement (L35–37, L74–78). December 29, 2026 emphasizes that prerequisite and adds Fiserv ValueLink, whose cards do not support PINs. Omit PIN collection for that provider (L9, L35–37, L96, L158–160). The Connect example changes from `2026-10-28.preview` to `2026-12-16.preview` and now includes `request_partial_authorization=if_available`. Both captures already instruct integrations to use that setting for SVS, which authorizes the available balance when the requested amount exceeds it. The example alone establishes no Fiserv requirement or mandatory version migration (November 7 L110–122, L147–150, December 29 L110–123, L148–160).

Approved in the independent source review.

## S3895 · Gift card decline codes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-gift-cards.md` → `wiki/sources/source-stripe-payments-gift-cards-decline-codes.md` → `raw/stripe-payments-gift-cards-decline-codes-2026-12-29.md`.

**For Gift card decline codes, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 reference to identify the applicable gift card decline code and decide how to respond to a failed charge or operation. Gift cards use a subset of Stripe decline codes. The private preview integration requires an existing relationship with a supported third-party gift card provider (L7–17, L19–42).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Check that you already have a relationship with a supported third-party gift card provider before planning to use the integration. The November 7, 2026 guide asked readers to name their provider when requesting preview access (L9–15). The December 29, 2026 guide explicitly makes that relationship a prerequisite for use and directs readers to discuss eligibility with Stripe (L9–15). The decline table is identical in both captures (L19–42), so the revision calls for no change to decline handling.

Approved in the independent source review.

## S3896 · Non-payment operations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-gift-cards.md` → `wiki/sources/source-stripe-payments-gift-cards-operations.md` → `raw/stripe-payments-gift-cards-operations-2026-12-29.md`.

**For Non-payment operations, what task does the page support and which prerequisite or scope limit matters most?**

Stripe’s December 29, 2026 private-preview guide explains how to activate, reload, check balances, cash out, reverse eligible gift card operations and retrieve results. You must already have a relationship with a supported third-party gift card provider and need a `GiftCard` object for every operation. Contact your Account Executive or `terminal-gift-cards@stripe.com` to discuss eligibility (L7–23, L113–125).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Check the provider relationship before planning the integration. The November 7, 2026 guide invited private-preview access requests without stating this prerequisite (L9–15). The December 29, 2026 guide explicitly requires an existing relationship with a supported third-party gift card provider and directs readers to discuss eligibility (L9–15). The examples changed from `2026-10-28.preview` to `2026-12-16.preview` and revised ID placeholders (both captures L29–35, L102–107, L117–121, L131–138). Those edits establish no mandatory migration. Both captures retain separate payment recovery for failed customer-initiated reloads and the 24-hour void window for eligible successful operations, subject to provider rejection (L43–58, L88–100).

Approved in the independent source review.

## S3899 · GoPay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-gopay.md` → `wiki/sources/source-stripe-payments-gopay.md` → `raw/stripe-payments-gopay-2026-12-29.md`.

**For GoPay payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 GoPay guide to assess whether a business can accept and save GoPay for customers in Indonesia. Activation requires approval. The guide lists B2B and B2C businesses in Indonesia, Singapore and the United States in preview and excludes Connect. Off-session payments are separately marked private preview, and in-app payments support one-time payments only (L9–30, L113–141).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Confirm access before building around off-session GoPay payments. Stripe’s November 7, 2026 API table listed them as supported without a preview qualifier (L128–133). The December 29, 2026 table explicitly marks them as private preview (L123–128). Both captures describe recurring payments and a reusable mandate for variable-amount off-session charges (November L46–47, L89–95, December L45–46, L93–99). The changed qualification does not establish a rollout date or any particular account’s access.

Approved in the independent source review.

## S3903 · GrabPay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-grabpay.md` → `raw/stripe-payments-grabpay-2026-12-29.md`.

**For GrabPay payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s 2026-12-29 GrabPay guide to assess and enable single-use domestic wallet payments. Both the Stripe account and customer must be in the supported Singapore or Malaysia market, cross-border payments are unsupported, and presentment currencies are MYR and SGD. Activation is immediate subject to review. For Stripe front-end products, enable GrabPay in payment method settings. Manually listed methods use the separate configuration guide (lines 9–14, 18–44, 150–154).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

For Connect destination charges, check `on_behalf_of` before choosing which account’s merchant statement descriptor to expect. On 2026-11-07, Stripe said the platform supplied it by default (lines 126–128). On 2026-12-29, Stripe explicitly says the platform supplies it without `on_behalf_of` and the connected account supplies it with `on_behalf_of`. Direct charges still use the connected account, and GrabPay does not guarantee the displayed text (lines 144–146). December also adds access review and website policy guidance (November lines 12–33, December lines 12–44). The new private preview label on off-session payments retains the unsupported mark and establishes no account eligibility (November lines 100–105, December lines 107–112).

Approved in the independent source review.

## S3923 · Konbini payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vouchers.md` → `wiki/sources/source-stripe-konbini.md` → `raw/stripe-payments-konbini-2026-12-29.md`.

**For Konbini payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 guide to assess eligibility and accept single-use cash vouchers at participating Japanese convenience stores. Activation requires approval, the business and customer must be in Japan, and domestic payments must be 120–300,000 JPY. Financial partners and store chains can reject an otherwise qualifying business (lines 9–18, 25–28, 46–52, 103–117). Wait for `payment_intent.succeeded` or Checkout’s `checkout.session.async_payment_succeeded` before fulfillment. `checkout.session.completed` only establishes voucher issuance (lines 214–222).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

November 7, 2026 listed Connect support and described Japanese platforms settling destination charges or separate charges and transfers on their own account without `on_behalf_of` (lines 174, 188–190). December 29 marks Connect unsupported but separately requires private-preview `konbini_payments` for connected-account direct charges or `on_behalf_of` (lines 19–21, 189–193). Request preview access from Stripe for those charges. December leaves the earlier own-account route unresolved. The recurring label changed from unsupported to supported, but both captures require `send_invoice` and fresh cash payment per subscription invoice (November lines 116, 183–186, December lines 119, 184–198). December also adds explicit fulfillment events, 1–60 day voucher expiry with a 3-calendar-day default, a 730-day refund submission limit and cancellation only in `requires_action` before bank details arrive (November lines 131–151, 198–208, December lines 134–153, 206–222).

Approved in the independent source review.

## S3943 · Link in the Payment Element

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-link.md` → `wiki/sources/source-stripe-payment-element-link.md` → `raw/stripe-payments-link-payment-element-link-2026-12-29.md`.

**For Link in the Payment Element, what task does the page support and which prerequisite or scope limit matters most?**

The 2026-12-29 guide explains how to authenticate or enroll customers with Link in Stripe’s browser Payment Element. Stripe recommends passing an available email through `defaultValues.billingDetails.email`. Customers can also enter it in the Element without code changes. An unenrolled customer who chooses a supported payment method is prompted to save details (lines 16–34). Automatic page scanning requires a Link-enabled Element on the same checkout page and applies when `defaultValues` hasn’t already supplied Stripe customer data (lines 64–67 and 79–83).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On 2026-11-07, the automatic prefill description named `defaultValue` (line 85), although both JavaScript examples used `defaultValues` (lines 28–35 and 46–60). On 2026-12-29, the description names `defaultValues` (line 83), matching both examples (lines 26–33 and 44–58). Use the plural option when passing billing details. The documentation resolves the identifier discrepancy and shows no need to change code already following the examples.

Approved in the independent source review.

## S3951 · MPP

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-machine-payments.md` → `wiki/sources/source-stripe-machine-payments-mpp-quickstart.md` → `raw/stripe-payments-machine-mpp-2026-12-29.md`.

**For MPP, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe MPP guide shows how a server challenges an agent with HTTP `402`, verifies payment on retry and returns the paid resource with a receipt (lines 7–20 and 62–97). Create a Stripe profile and use its `profile_` ID as `networkId`. Card SPTs work by default with a 0.50 USD minimum. For Tempo, configure an account deposit address in `depositAddresses.tempo`. The guide lists a 0.01 OUSD stablecoin minimum and identifies USDC.e for Tempo transfers. It refers account availability to separate guidance (lines 23–36 and 99–152).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

Stripe changed the documented stablecoin minimum from 0.01 USDC on November 7, 2026 to 0.01 OUSD on December 29, 2026 (lines 36 and 105 in both). Keep that pricing denomination distinct from the Tempo transfer token, which both captures identify as USDC.e. The 0.50 USD card minimum and shared 0.50 USD example remain unchanged (lines 36 and 152 in both). For hosted Tempo fees, November 7 specified `mppx` 0.9.2 or later and December 29 recommends `mppx@latest` without identifying a new version floor. Both require live mode and a same-account Tempo address and Stripe API key, and exclude Connect (lines 154–172 in both). December’s Business Profiles example uses Bearer authentication where November used curl `-u`. Deposit address examples retain `-u`, and both captures pin the REST examples to `2026-07-29.preview` (lines 30–34, 113–129 and 230–235 in both). These example edits do not establish a required authentication migration.

Approved in the independent source review.

## S3953 · Accept streaming payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-machine-payments.md` → `wiki/sources/source-stripe-payments-machine-mpp-sessions.md` → `raw/stripe-payments-machine-mpp-sessions-2026-12-29.md`.

**For Accept streaming payments, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide shows how to meter streamed output against an agent’s authorized OUSD deposit on Tempo. Meet the MPP prerequisites first. The `2026-07-29.preview` gasless example requires a Tempo deposit address and Stripe API key from the same account, and Connect integrations cannot use `hostedFeePayer` (L9, L24–34, L38–40, L61, L107–128). Usage can accrue in 0.000001 OUSD increments, but a `PaymentIntent` records at least 0.01 USD. Stripe rounds settlement down to whole cents and any remainder is forfeited, so choose a whole-cent threshold divisible by the unit price (L9, L36, L44, L132).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 Stripe guide identified USDC as the Tempo session deposit asset and metering unit (L9, L24, L44). The December 29, 2026 guide identifies OUSD instead (L9, L24, L44). Check the asset before funding a session, especially because the broader Stripe Machine Payments overview still names USDC. Both captures show the same 0.000001 token increment, 0.01 USD minimum for a `PaymentIntent` and `2026-07-29.preview` API version (L9, L44, L61, L107 in each). Neither the unchanged Tempo deposit request nor the revised asset wording establishes a live migration (L58–63 in both captures).

Approved in the independent source review.

## S3956 · Managed Payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-managed-payments.md` → `wiki/sources/source-stripe-managed-payments-overview.md` → `raw/stripe-payments-managed-payments-2026-12-29.md`.

**For Managed Payments, what task does the page support and which prerequisite or scope limit matters most?**

Use the December 29, 2026 overview to assess Stripe as merchant of record for digital products and select an integration. Managed Payments lists Checkout and Payment Links, excludes Connect platforms and marketplaces, and requires subscription creation through Checkout or Payment Links. Check product, country and integration eligibility separately. The figure of more than 80 countries describes indirect tax coverage on transactions (lines 9, 15, 33–42 and 48–52).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Unsupported integrations line 49 used the broad terms “embeddable web components” and “other advanced integrations.” On December 29, 2026, line 49 explicitly excludes Elements with the `Checkout Sessions API` and advanced integrations with the `Payment Intents API`. Check both the payment UI and the API before choosing a flow. Using Checkout Sessions with Elements does not qualify as supported Checkout. Both captures list Checkout and Payment Links for Managed Payments (November 7, line 35 and December 29, line 39). The wording clarifies the decision without documenting a rollout or migration requirement.

Approved in the independent source review.

## S4041 · MobilePay payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-wallets.md` → `wiki/sources/source-stripe-mobilepay.md` → `raw/stripe-payments-mobilepay-2026-12-29.md`.

**For MobilePay payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 overview to assess and enable single-use MobilePay card payments. The customer lists show Denmark and Finland, with an explicit Greenland exception only for DKK presentment. Check business location and category separately and display the approved MobilePay logo at checkout (lines 9, 18–73). For connected accounts without full Dashboard access, request `mobilepay_payments` through the Capabilities API and verify `capabilities.mobilepay_payments` is `active` through the Accounts API or webhooks (line 174). Recurring payments are unsupported and off-session payments are marked unsupported with a private preview label (lines 75–76, 155–165).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 overview listed Denmark and Finland and gave no authorization duration in its customer flow (lines 9, 55–64, 181–201). The December 29, 2026 overview adds Greenland only for DKK presentment, announces the Vipps name from January 12, 2027 and requires the approved checkout logo (lines 9, 30–36, 62–71). Customers have 10 minutes from starting payment to authorize before the attempt expires. Wait for Stripe confirmation before showing order confirmation (lines 216–220). The earlier wiki’s May 7 acceptance guide describes five minutes in `requires_action`, a different starting point. December does not establish a replacement for that integration-specific timer. December also clarifies that `refund.updated` requires checking `status`, that `succeeded` does not establish visible credit and that each dispute needs a separate response by its own deadline (November lines 102–122, December lines 111–143).

Approved in the independent source review.

## S4043 · MoMo payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-momo.md` → `wiki/sources/source-stripe-payments-momo.md` → `raw/stripe-payments-momo-2026-12-29.md`.

**For MoMo payments, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 guide helps US Stripe businesses assess eligibility and configure one-time or recurring MoMo payments in VND for customers in Vietnam. Both markets are marked preview, and Stripe reviews waitlist applications. Prohibited merchant categories cannot use MoMo, while restricted categories require additional information at account creation. Off-session payments are separately marked private preview. See L15–17, L29–88, L152–162, L182–187 and L236–240.

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide specified a 90-day refund window and instructed businesses to collect recurring mandates with a `SetupIntent` using `usage=off_session` (L111–117, L123–125). The December 29, 2026 guide specifies a maximum of 365 days from payment, subject to the business’s return policy. Refunds cannot be canceled, and a failed refund requires another method (L125–142). For recurring payments, it also documents a `PaymentIntent` with `setup_future_usage=off_session`, requires `mandate_data` for server-side confirmation and labels off-session payments private preview (L160–162, L182–187). Handle `invalid_billing_agreement` by asking the customer to set up MoMo again because in-app revocation can leave Stripe’s mandate `active` (L168–170).

Approved in the independent source review.

## S4047 · Mondu payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-bnpl.md` → `wiki/sources/source-stripe-mondu.md` → `raw/stripe-payments-mondu-2026-12-29.md`.

**For Mondu payments, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 Mondu guide to assess whether a merchant can offer single-use, 30-day invoice payments to business buyers. The merchant must have private preview access, sell B2B, display a privacy policy and meet Stripe account activation requirements. Screening may lead to a waitlist. Check the merchant’s location and category separately from the buyer’s country and currency. For example, the GBP business location is the UK, while GBP buyers must be in England or Wales. Buyers have about one hour to authorize on Mondu’s website. Immediate confirmation reports success or failure and payouts follow the standard schedule (lines 7–39, 41–58, 60–198, 322–350).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026 Stripe listed Connect, manual capture, Payment Links, Checkout and Elements as supported, with exclusions for Checkout setup and subscription modes and Express Checkout Element (lines 37–47, 72–80). On December 29, 2026 the guide requires B2B private preview access, marks Connect and manual capture unsupported, and recommends Checkout Sessions (lines 15–25, 210–214, 288–304). It marks Payment Intents and Payment Intents with `setup_future_usage` unsupported (lines 288–293), conflicting with the earlier wiki’s BNPL matrix summary and May 6, 2026 `PaymentIntent` integration guidance. Its checkout UI table also conflicts with its integration links and hosted Checkout example (lines 278–286, 305–320, 336–338). Verify the intended API and UI before choosing or retaining an integration. November’s 19,999.99 EUR or equivalent ceiling becomes an explicit 0.50–19,999.99 range in each of EUR, CHF and GBP (November lines 113–115, December lines 184–198). The unchanged 15-calendar-day dispute evidence period now runs explicitly from opening. Check `evidence_details.due_by` for the deadline (November lines 234–256, December lines 243–248, 260–264). These documentation changes do not establish a runtime change or rollout date.

Approved in the independent source review.

## S4050 · Multibanco payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vouchers.md` → `wiki/sources/source-stripe-multibanco.md` → `raw/stripe-payments-multibanco-2026-12-29.md`.

**For Multibanco payments, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide helps businesses in the listed European and US locations accept single-use EUR vouchers from customers in Portugal for EUR 0.50–99,999. Customers pay outside checkout through online banking or an ATM. Wait for the PaymentIntent to reach `succeeded` before fulfillment (lines 9–16, 20–41 and 123–143). For connected accounts using the Express Dashboard or no Stripe-hosted Dashboard, request `multibanco_payments` and verify that it is `active` before accepting payments (line 157).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe listed Billing and Invoicing with an unassigned `send_invoice` footnote (lines 100–116). On December 29, 2026, the footnote explicitly applies to Subscriptions, while Invoicing has no marker (lines 111–122). Use `send_invoice` for Multibanco subscriptions. The revised table does not establish a change to standalone invoice collection. Recurring payments remain unsupported, and off-session payments remain marked unsupported despite the added private preview label (November lines 44 and 114, December lines 43 and 109).

Approved in the independent source review.

## S4073 · Supported Orchestration features

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-orchestration.md` → `wiki/sources/source-stripe-orchestration-feature-support.md` → `raw/stripe-payments-orchestration-feature-support-2026-12-29.md`.

**For Supported Orchestration features, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe’s December 29, 2026 Orchestration matrix to choose a processor for the required payment features. Orchestration is in private preview and the email form requests access. All five listed processors support live and percentage-based routing, but only Adyen supports dispute notifications and Braintree lacks account overrides. Unsupported requests normally return HTTP 400 `orchestration_unsupported`. Stripe fallback requires opting in through a representative during onboarding and is ignored after failover when Stripe was the original processor (lines 9–29 and 33–50).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

On November 7, 2026, Stripe listed three processors and marked Worldpay WPG network tokens unsupported (lines 35–47). On December 29, 2026, the private-preview matrix adds dLocal and PXP and lists network tokens, live routing and percentage-based routing for all five. Worldpay WPG is therefore a documented option for network-token routing. Choose Adyen if dispute notifications are required and exclude Braintree if account overrides are required (lines 33–50). The new rows document support without establishing a rollout date or account access (both captures, lines 9–23).

Approved in the independent source review.

## S4074 · Cross-processor retries with Orchestration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-orchestration.md` → `wiki/sources/source-stripe-orchestration-retries.md` → `raw/stripe-payments-orchestration-retries-2026-12-29.md`.

**For Cross-processor retries with Orchestration, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to configure automatic retries on a different processor after an eligible failure. Orchestration is described as a private preview with an email access request. Configure the main and retry processors in a Dashboard rule and duplicate existing rules before editing. A retry processor that lacks a required feature is skipped. If 3DS was attempted on the first main-processor attempt and authentication fails or the payment still fails after successful authentication, Stripe sends `payment_intent.payment_failed` instead of retrying across processors (lines 7–9, 15–22, 30–32 and 38–54).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 capture used Stripe Connect `on_behalf_of` as its example of a feature an alternate processor might lack (line 32). The December 29, 2026 capture uses `statement_descriptor_suffix_kanji` (line 32). Keep checking whether the selected retry processor supports the features used by the payment. Both captures skip an incompatible processor after the first failure, and the changed example alone establishes no change in either parameter’s support. The Dashboard edits at lines 15–17 of both captures leave the setup procedure unchanged.

Approved in the independent source review.

## S4075 · Route payments to multiple processors

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-orchestration.md` → `wiki/sources/source-stripe-orchestration-route-payments.md` → `raw/stripe-payments-orchestration-route-payments-2026-12-29.md`.

**For Route payments to multiple processors, what task does the page support and which prerequisite or scope limit matters most?**

Use Stripe Orchestration to configure and test Dashboard rules that select a processor and optionally retry a failed payment once on another processor. The December 29, 2026 guide describes private preview. Contact your Stripe representative to confirm processor and integration support and onboard your account with the destination processor’s API keys. Link transactions always stay on Stripe. See December lines 9–15, 25–37 and 39–48.

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 guide, lines 114–121, explained that only Stripe-processed payments have Stripe Balance Transactions. December 29, 2026, lines 118–125 preserve that rule and document how to reconcile those payments without retrieving a Charge. Use a preview API version to retrieve the Payment Record for the latest attempt or an earlier Payment Attempt Record, then fetch each unordered `processor_details.stripe.derived_balance_transactions` ID through the Balance Transactions API. The guide names no specific preview version. References can appear at bank debit submission or after initial success for asynchronous capture, and historical references may be missing. An empty array cannot rule out a Balance Transaction. Entry webhook subscription is unnecessary, while entry webhooks and multicapture retain separate private-preview requirements.

Approved in the independent source review.

## S4076 · Manage rules

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-orchestration.md` → `wiki/sources/source-stripe-orchestration-rules.md` → `raw/stripe-payments-orchestration-rules-2026-12-29.md`.

**For Manage rules, what task does the page support and which prerequisite or scope limit matters most?**

The December 29, 2026 Stripe guide explains how to create, order, test and activate payment routing rules in **Payments > Orchestration**. Orchestration is in private preview, and the Dashboard user creating or managing rules must have the Super administrator, Administrator, or Developer role (lines 9–19). Test rules in a sandbox before recreating and activating them in live mode (lines 59–67).

Approved in the independent source review.

**What changed from the earlier capture, and how does it affect an implementation or decision? Give exact locators.**

The November 7, 2026 Stripe guide described Dashboard rule creation without naming a required role (lines 25–31). The December 29, 2026 guide adds an explicit requirement for the Super administrator, Administrator, or Developer Dashboard role (lines 13–21). Verify the intended operator’s role before assigning rule management. The captures establish a documentation change, not when Stripe began enforcing the requirement. Sandbox testing and separate live activation remain unchanged (November lines 67–77 and December lines 59–69).

Approved in the independent source review.
