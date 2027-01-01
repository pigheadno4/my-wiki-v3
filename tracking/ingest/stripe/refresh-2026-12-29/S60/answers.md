# S60 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S0053 · The Account Session object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-api-account-sessions-object.md` → `raw/stripe-api-account-sessions-object-2026-12-29.md`.

**What resource, event or operation does The Account Session object document and what scope or prerequisite matters to a caller?**

The December 29, 2026 Stripe Connect reference documents the `account_session` response. The platform’s frontend uses `client_secret` to establish secure access to the connected account identified by `account`. Avoid storing or logging the secret, expose it only to that account and enable TLS on every page containing it (lines 133–144). Check `expires_at` and read each component’s `enabled` flag alongside its features. The non-live example shows `payment_details` disabled despite several true feature flags. Components without features have an empty `features` object (lines 9–16, 87–95 and 146–153).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, the non-live response example used the string `"disabled"` for `components.balances.features.instant_payouts` and `components.payouts.features.instant_payouts`. On December 29, 2026, both values are Boolean `false`. Both components remain enabled in both examples (lines 15–16, 31–40 and 105–114 in each capture). Check fixtures that assume a string. The example alone establishes no request or runtime type change. Both dates define `livemode=true` for live objects. November 7 describes `false` for test mode, while December 29 specifies `false` for every non-live object, including sandbox objects. Use `false` to identify non-live objects without assuming a particular environment (lines 152–153 in both captures).

Approved in the independent source review.

## S0054 · Accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-api-accounts.md` → `raw/stripe-api-accounts-2026-12-29.md`.

**What resource, event or operation does Accounts document and what scope or prerequisite matters to a caller?**

The December 29, 2026 Accounts v1 overview lists account creation, update, retrieval, listing connected accounts, deletion, rejection and unrejection. `account.updated` occurs when an account status or property changes (lines 7–40). Use `GET /v1/accounts/:id` to check live charge and payout readiness. Connect platforms can retrieve a connected account to check its current requirements (lines 19 and 44). With `controller.requirement_collection=application`, including Custom accounts, the referenced properties are always returned. With `stripe`, including Standard and Express accounts, some properties are returned only until you create an Account Link or Account Session to start Connect Onboarding (lines 46–48).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

On November 7, 2026, line 44 listed current requirements among general Account retrieval examples. On December 29, 2026, line 44 explicitly identifies Connect platforms retrieving connected accounts for this check. Use `GET /v1/accounts/:id` in that context and avoid assuming the same requirements visibility for your own account. Both captures retain live charge and payout readiness checks and the same visibility rules. With `controller.requirement_collection=application`, the referenced properties are always returned. With `stripe`, some are returned only until you create an Account Link or Account Session to start Connect Onboarding (both dates, lines 19 and 44–48). The clarification establishes no new request input or runtime rollout.

Approved in the independent source review.

## S0324 · Expanding Responses

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-operations.md` → `wiki/sources/source-stripe-api-expanding-objects.md` → `raw/stripe-api-expanding-objects-2026-12-29.md`.

**What resource, event or operation does Expanding Responses document and what scope or prerequisite matters to a caller?**

On an API v1 endpoint that returns expandable fields, including list, create and update endpoints, the caller can use `expand` to return a related object inline for an ID marked `expandable` or request a supported field omitted by default. Only that request’s response is affected. Use multiple array entries for separate paths, dots for nesting and a `data` prefix for lists, with a maximum depth of four levels. Deep expansions on numerous list requests may slow processing (December 29, 2026, lines 7–12 and 40–44).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

For a v1 Charge list, use `expand[]=data.customer` to request associated customers, following the December 29, 2026 example (line 44). The November 7, 2026 example used `data.customers` (line 44). Both references retain request-only expansion of supported fields, the `data` list prefix, the four-level maximum and the warning that deep expansions on numerous list requests may slow processing (lines 40–44 in both captures). The revised example establishes no change in runtime validation or rollout.

Approved in the independent source review.

## S1013 · Create an account link

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-account-links-create.md` → `raw/stripe-api-v2-core-account-links-create-2026-12-29.md`.

**What resource, event or operation does Create an account link document and what scope or prerequisite matters to a caller?**

Call `POST /v2/core/account_links` with the target Account ID in `account` and a `use_case` containing `type` and matching options. Stripe returns an AccountLink with a single-use URL for the account to collect or update required information or access its Stripe-hosted Dashboard. The example shows only `account_onboarding`. The Create reference lists HTTP 400 when Accounts v2 is disabled for the merchant, when the account lacks Dashboard access or when onboarding configurations do not match. The HTTP 429 concurrency description concerns Account updates (December 29, 2026, lines 7, 11–24, 51–61 and 63–71).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The November 7, 2026 description covered information collection and updates. The December 29, 2026 description adds Dashboard access, although both captures list HTTP 400 for Account Link creation when the account lacks Dashboard access (November lines 7 and 66, December lines 7 and 67). The onboarding example moves from `2026-10-28.endive` with `configurations` containing `recipient` in the response to `2026-12-16.endive` with `collection_options.fields=currently_due` and `collection_options.future_requirements=omit` in the response. Neither request sends `configurations` or `collection_options` (November lines 14–24 and 37–46, December lines 14–24 and 37–47). Continue supplying `account` and a typed `use_case` with matching options. The unchanged configuration prose and onboarding mismatch error do not instruct callers to add `configurations`, and the examples establish neither defaults nor a rollout date (November lines 50–56 and 68, December lines 51–57 and 69).

Approved in the independent source review.

## S1019 · Accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-api-v2-core-accounts.md` → `raw/stripe-api-v2-core-accounts-2026-12-29.md`.

**What resource, event or operation does Accounts document and what scope or prerequisite matters to a caller?**

Stripe integrations use an Accounts v2 Account to represent a company, individual or other entity. One or more configurations enable related features, such as acting as a merchant or customer. The December 29, 2026 reference describes broad access for Connect platforms, preview access for other users and support for the Global Payouts preview. It lists seven operations but gives no operation-specific eligibility or success criteria (lines 7–37).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

November 7, 2026 listed Create, Update, Retrieve, List and Close (lines 7–27). December 29, 2026 retains those operations and adds `POST /v2/core/accounts/:id/reject` and `POST /v2/core/accounts/:id/unreject` (lines 7–35). The Account definition and preview scope remain unchanged (November line 29, December line 37). Use the separate Reject or Unreject reference for the intended action on the Account. The family listing establishes no changed inputs, validation, results or rollout date.

Approved in the independent source review.

## S1086 · Versioning

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-operations.md` → `wiki/sources/source-stripe-api-versioning.md` → `raw/stripe-api-versioning-2026-12-29.md`.

**What resource, event or operation does Versioning document and what scope or prerequisite matters to a caller?**

The December 29, 2026 reference explains how callers select request versions and configure webhook endpoints. It gives the Workbench account default for curl and Stripe CLI unless callers supply the `Stripe-Version` header or `stripe-version` argument, respectively (lines 11–17). Ruby v9+, Python v6+, PHP v11+ and Node.js v12+ default to the API version current at SDK release. Earlier versions use the account default. All four support overrides, which can make Node.js TypeScript types inaccurate (lines 19–44, 50–55). Java, Go and .NET use release-time versions (lines 46, 59, 63). Webhook events use the version set at endpoint creation or otherwise the account default. Stripe directs callers to match the endpoint to the SDK pin for those newer Ruby, Python and PHP versions and for Java, Go and .NET. The Node.js passage gives only the endpoint default and override rule (lines 26, 35, 44, 48, 57, 61, 65).

Approved in the independent source review.

**Which documented inputs, behavior or results changed versus the earlier capture and what should the caller do? Give both dates and locators without inferring rollout.**

The November 7, 2026 reference called `2026-10-28.endive` current and pointed Go developers to the `stripe.apiversion` property (lines 9, 59–61). The December 29, 2026 reference called `2026-12-16.endive` current and points to the `stripe.APIVersion` constant (lines 9, 59–61). Both say Go requests follow the SDK release-time version and direct developers to create a matching webhook endpoint. Without an explicit endpoint version, events use the account default. Use the documented constant to find the pin and test a target API version before upgrading in Workbench (both dates, lines 61, 67). Neither capture establishes an automatic upgrade or when the Go identifier changed in code.

Approved in the independent source review.

## S0005 · Represent customers using Account objects

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-accounts-v2-use-accounts-as-customers.md` → `raw/stripe-accounts-v2-use-accounts-as-customers-2026-12-29.md`.

**For Represent customers using Account objects, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other users. Preview users must specify a preview API version. The integrator assigns `configuration.customer` to an `Account` and passes its `acct_…` ID as `customer_account` on supported requests such as Subscriptions and SetupIntents. Stripe returns both customer references. The example requests `automatic_indirect_tax`, which is optional for configuration but required to set the tax location (lines 9–13, 45–56, 69–82, 152–154). For the Account’s cash balance, use GET or POST on `/v1/customers/acct_xxxxx/cash_balance`. Restricted keys need `customer_read` for retrieval and `customer_write` for updates (lines 113–119). Preview users enable **Reusable payment methods for Global Payouts** in the Dashboard or request access if the toggle is missing. Opt-in also enables credential reuse and synchronizes existing Customers subject to mapping exceptions. Stripe skips automatic association for Customers with a third-party tax provider. After preview opt-in, creating a customer in the Dashboard generates a customer-configured Account. When Accounts v2 is enabled, Stripe-hosted integrations such as Checkout create customer-configured Accounts. The preview excludes customer cloning, organization sharing of customers and payment methods, and third-party tax integrations. Stripe Tax is supported. Opting out leaves existing associations in place, so users needing unsupported features for those customers must create new Customer objects (lines 45, 123–130, 155, 168–185).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide named Connect users for general availability and listed `cash_balances` and `cash_balances/:id` under Customers v1 without specifying restricted-key permissions (lines 9, 115–120). On December 29, 2026, it also names Global Payouts for general availability and directs integrators to GET or POST `/v1/customers/acct_xxxxx/cash_balance`, requiring `customer_read` for restricted-key retrieval and `customer_write` for restricted-key updates (lines 9, 113–117). Both captures put other users in public preview, require preview users to specify a preview version, and retain `configuration.customer`, optional `automatic_indirect_tax` for setup, and both returned references when using `customer_account` (both lines 9–13, 56, 69–79). Both retain the preview limitations and warn that opting out leaves existing associations intact, requiring new Customers for unsupported functions (November lines 187–197 and December lines 175–185). The Create and Subscription examples move from `2026-10-28.preview` to `2026-12-16.preview`. Create splits `Jenny Rosen` into `given_name` and `surname`, and the Subscription and Customers v1 examples standardize the Account ID placeholder (November lines 18–25, 61–62, 85 and December lines 18–26, 61–62, 85). These example edits establish neither a new minimum version nor a customer-only identity requirement. The captures do not establish a rollout date.

Approved in the independent source review.

## S1136 · Subscription invoices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-subscriptions-invoices.md` → `raw/stripe-billing-invoices-subscription-2026-12-29.md`.

**For Subscription invoices, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

When you schedule cancellation for period end, Stripe includes that subscription’s pending items in the final invoice it generates at period end. If you cancel immediately, you must generate an invoice that includes those items to bill them. Canceling with `invoice_now` is one example. Items without a subscription association go to the next invoice of another active subscription the customer has. Delete pending items to prevent billing for them after cancellation. Subscription changes don’t prorate pending items, and invoice creation alone doesn’t establish successful payment (2026-12-29, lines 44–56 and 245–249).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The 2026-11-07 guide said pending items were always charged at period end for canceled subscriptions and described a billing attempt at the end of the next billing period for remaining items (lines 245–249). The 2026-12-29 guide says Stripe includes subscription-specific items in the final invoice for period-end cancellation. Immediate cancellation requires you to generate an invoice including them for billing, with `invoice_now` given as an example. Unassociated items go to the next invoice of another active subscription the customer has. Delete pending items to prevent later billing. Both dates retain the no-proration rule (lines 245–249). Both previews include the customer credit balance, and December clarifies that this invoice balance is separate from billing credit grants (both dates, line 116). The revised schedule link, curl quoting and webhook definition leave the one-hour schedule draft period, first-invoice `add_invoice_items` instruction and approximately one-hour renewal draft window unchanged (both dates, lines 185, 224–235 and 239–241). These edits establish no rollout date.

Approved in the independent source review.

## S1182 · Build a subscriptions integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents.md` → `raw/stripe-billing-subscriptions-build-subscriptions-variant-57e95012f8-2026-12-29.md`.

**For Build a subscriptions integration, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 web Elements and Payment Intents guide, the customer chooses a plan. The server creates a Subscription with a recurring Price, `customer_account` for a customer-configured Account or `customer` for Customers v1, and `payment_behavior=default_incomplete`. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for others, who must specify a preview version. `2026-04-22.preview` is the Account Create example. Flexible billing requires `2025-06-30.basil` or later (lines 34–44, 83, 242–257, 332–398). Businesses collecting sales tax, VAT or GST must add `automatic_tax[enabled]=true` when creating the Subscription. No active registration in the customer’s jurisdiction means zero calculated tax. Product `tax_code` is required only for Managed Payments (lines 110–126, 318–326). The server returns `subscription.latest_invoice.confirmation_secret.client_secret`. The browser mounts the Payment Element and calls `stripe.confirmPayment`, handling authentication, redirects and immediate errors. The creation instructions and responses use `incomplete` despite the prose saying `inactive`. Successful first payment activates the subscription in this flow. A redirect or `processing` result does not establish success (lines 366–372, 402, 813, 1230, 1282–1316, 1332–1395). The server verifies incoming webhook signatures. The Ruby example has placeholders only for `invoice.paid`, `invoice.payment_failed` and `customer.subscription.deleted`. The two invoice events carry an Invoice. On payment, store the invoice status and check Subscription status and product before provisioning. For delayed methods confirm payment success too. On failure, notify the customer and request new card details. The guide describes `past_due` for failed renewal, while initial collection starts `incomplete`. Deletion carries a Subscription and requires revoking access, skipping work already done for your own API cancellation. For provisioning, the application must also handle `customer.subscription.created` and `customer.subscription.updated` and inspect the Subscription objects. The Ruby example has no branches for those two events (lines 1406–1418, 1441–1470, 1490–1498, 1547–1551, 1561–1567).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

For web Elements with Payment Intents, November 7 and December 29, 2026 both instruct the server to create the Subscription with `default_incomplete`, expand the latest invoice’s `confirmation_secret` and return its client secret for browser confirmation with `stripe.confirmPayment`. Flexible billing still requires `2025-06-30.basil` or later. December removes November’s introductory three-step outline but retains the implementation (November lines 36–40, 547–579, 1463–1497, December lines 34–44, 366–398, 1282–1316). November named Connect alone for Accounts v2 general availability. December also names Global Payouts. Other users remain in public preview with a preview version required. Both Account Create examples use `2026-04-22.preview`. December replaces the stray Checkout Session instruction with saving the ID for later use (November lines 433–448, December lines 242–257). November’s Product examples omitted `tax_code` and its Subscription instructions lacked a tax step. December identifies `tax_code` as required for Managed Payments and optional otherwise. Businesses collecting sales tax, VAT or GST should add `automatic_tax[enabled]=true` to Subscription creation even though the generic requests omit it. Without an active registration in the customer’s jurisdiction the calculation returns zero (November lines 304–318, 509–579, December lines 110–126, 318–326, 377–398). Both require webhook signature verification. December removes the Ruby sample’s unsigned branch, explicitly requires handling `invoice.paid`, `invoice.payment_failed` and `customer.subscription.deleted`, and keeps the business actions for those three events as placeholders. Both guides separately direct applications to monitor subscription creation and updates for provisioning. For deletion, December explains that a set `request.id` indicates your API cancellation, so skip work already completed. A null value indicates automatic cancellation under subscription settings. Local forwarding now uses `--all-snapshot` with Stripe CLI v1.51.0 or later. Production still uses Workbench or the Webhook Endpoints API (November lines 1587–1677, December lines 1406–1496). Changes to postal codes, ID placeholders and the Accounts v2 Ruby invoice preview calls are example edits and establish no new API requirement (November lines 499–505, 560, 610, 1892–1903, December lines 308–314, 379, 429, 1711–1722).

Approved in the independent source review.

## S1191 · Coupons and promotion codes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-coupons.md` → `wiki/sources/source-stripe-subscriptions-coupons.md` → `raw/stripe-billing-subscriptions-coupons-2026-12-29.md`.

**For Coupons and promotion codes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 guide, your team applies a coupon directly through the Dashboard or API, or enables `allow_promotion_codes` in Checkout so customers can enter a code. Stripe creates a `Discount` on redemption. A coupon can cover up to 100 specified products, its codes inherit that list, and no discount applies if the subscription has no eligible product (lines 19–24, 93–107, 111–122, 421–423). Specific-customer, first-order and minimum-spend controls apply to promotion codes. Minimum spend is checked only at redemption for the initial subscription payment, and amount-restricted codes cannot be applied to subscription items, invoice items, subscription updates or future schedule phases (lines 30–32, 227–235, 322–334). With codes enabled in the customer portal, customers can redeem one during a plan change even if payment failure prevents the price upgrade (lines 219–225).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The 2026-11-07 Dashboard listed fixed and percentage discounts and gave no numeric product cap. The 2026-12-29 guide adds script-calculated amounts to that list and states a maximum of 100 eligible products. Both already linked to script instructions, extended product restrictions to associated codes and gave no discount when no subscription product matched (November lines 59–62, 91–107 and December lines 59–60, 89–107). November described Accounts v2 as generally available for Connect users. December names Connect and Global Payouts. Both describe other Stripe users as in public preview and require preview participants to specify a preview version (both dates, lines 126–132). The revised ID placeholders and indexed Checkout curl fields are example edits. Both show `customer_account` for Accounts v2, `customer` for Customers v1 and a coupon in `discounts` for subscription-mode Checkout (November lines 134–170, 403–421 and December lines 134–168, 401–419). These captures establish documentation changes, not a launch date or individual account access.

Approved in the independent source review.

## S1197 · Migrate subscriptions to Stripe Billing using toolkit

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-subscriptions-migration-toolkit.md` → `raw/stripe-billing-subscriptions-import-subscriptions-toolkit-2026-12-29.md`.

**For Migrate subscriptions to Stripe Billing using toolkit, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The business running the migration sets up Stripe Billing, prepares a CSV and reviews Stripe’s validation summary before selecting **Start migration**. Request a payments data import only when changing processors. For third-party or home-grown systems, create the Stripe subscriptions first, schedule close renewals after the last old-system charge and cancel the old subscriptions before they charge again. For Stripe-to-Stripe transfers, use destination Customer, Price and applicable Coupon and Tax IDs (2026-12-29, lines 9–20, 147–179, 454). Set `start_date` at least 24 hours after upload, or 1 hour in a sandbox. A past `backdate_start_date` can preserve history without prorations using `none` (also the blank or omitted default), or mark the start of time to bill using `create_prorations`. Stripe includes those prorations on the initial invoice when the schedule starts and creates the subscription. Other charges can still apply with `none`, and the toolkit doesn’t support `always_invoice` (lines 348–353, 452, 461, 477–480). By default, Stripe blocks `charge_automatically` rows missing a customer default source. Bypassing that check permits import but collection fails without a default by the first billing date. `send_invoice` requires email and `days_until_due` and is exempt from that check. Scheduling or active status alone doesn’t establish payment (lines 155–161, 187–190, 451, 478, 482).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the toolkit’s CSV definitions required `proration_behavior=none` whenever `backdate_start_date` was set, even though the unpaid mid-cycle example already used a backdate with `create_prorations` (lines 60, 92, 130, 377–383, 500). On 2026-12-29, those definitions retain the past-date condition and remove the mandatory `none` instruction. The revised paid mid-cycle guidance says to set the backdate to the beginning of the period to bill and use `create_prorations` for charges on the initial invoice when the schedule starts. Use `none` to avoid rebilling historical service, though other charges can apply. The toolkit doesn’t support `always_invoice` (lines 60, 92, 130, 348–353, 477–480). The paid example’s CSV still uses `none`, and the past-due example still illustrates attempted collection and dunning if unpaid (November lines 360–383, December lines 348–371). Both captures default blank or omitted proration settings to `none` and require `start_date` at least 24 hours after upload, or 1 hour in a sandbox (November lines 469, 481, 497, December lines 452, 461, 477). The revised guidance resolves the earlier inconsistency without establishing a product launch date.

Approved in the independent source review.

## S1262 · Set up usage-based alerts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-alerts-setup.md` → `raw/stripe-billing-subscriptions-usage-based-alerts-2026-12-29.md`.

**For Set up usage-based alerts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Create a meter before configuring a one-time usage alert through the Stripe Dashboard or API. The Dashboard defaults to **Any customer** or lets you choose **Specific customer**. The API example filters for one customer and uses `gte=100` for 100 API calls (December 29, 2026, lines 23–60). Stripe evaluates the alert on usage reported after creation, counting earlier reports too. It must match at least one Stripe customer and fires only once per qualifying customer. Your application must verify the POST signature, then read the customer and alert from `event.data.object` on `billing.alert.triggered` to notify the customer or update access. Billing thresholds separately trigger invoices. The limit is 25 alerts per meter and customer combination, and test clocks are unsupported (lines 23, 35, 65–71, 139–141).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Ruby example parsed unsigned JSON when the signing secret was empty and mentioned the customer-match condition in a comment. Local forwarding used `stripe listen --forward-to` (lines 67–113, 120–128). On December 29, 2026, the Ruby example always verifies the signature and returns HTTP 400 for invalid payloads or signatures. The event table now directs the application to read the customer and alert from `event.data.object` and notify the customer or update access. Development forwarding adds `--all-snapshot` and specifies Stripe CLI v1.51.0 or later (lines 67–71, 90–119, 123–133). Both guides require signature verification and at least one matching Stripe customer. Both retain the meter prerequisite, Dashboard default of **Any customer** with a **Specific customer** option, customer-filtered 100-call example and one-time firing per customer. Evaluation still requires a subsequent usage report and includes earlier usage, with a maximum of 25 alerts per meter and customer combination and no test clock support (November 7, lines 27–60, 67, 110–112, 134–136 and December 29, lines 27–60, 67–71, 139–141).

Approved in the independent source review.

## S1280 · Record usage for billing with the API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-usage-based-billing-recording-usage-api.md` → `raw/stripe-billing-subscriptions-usage-based-recording-usage-api-2026-12-29.md`.

**For Record usage for billing with the API, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Your integration first configures a Stripe Billing meter, then sends its configured event name, customer ID and numeric usage value as usage occurs or in batches. Use idempotency keys to prevent duplicate reporting. An optional timestamp must be within the past 35 calendar days and no more than 5 minutes ahead. Stripe processes events asynchronously, so summaries and upcoming invoices may lag. Report subscription usage before finalization. Stripe may accept late usage into summaries without adding it to either the finalized or next invoice. Threshold invoices require receipt before creation (2026-12-29, lines 9–35).

The live v1 endpoint allows 1,000 calls per second per Stripe account and one concurrent call per customer per meter. Sandbox calls count toward the global limit. Connected-account calls count toward the basic limit, and Connect platforms using `Stripe-Account` are subject to 100 operations per second. Pre-aggregate usage or use live-only API v2 streams, capped in the guide at 10,000 requests per second and 100 events per request. Renew the session when its 15-minute token expires (lines 50–79).

For asynchronous errors, enable Workbench and subscribe a Thin event destination to `v1.billing.meter.error_report_triggered` and `v1.billing.meter.no_meter_found`. Verify webhook signatures, correct invalid events and resend them. The Python example fetches the event and related meter only for the first type. `no_meter` applies only to the second (lines 133–142, 227–251, 273–286 and 305–307).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 Stripe described live-only API v2 streams as supporting up to 10,000 events per second. On 2026-12-29 it documented up to 10,000 requests per second with up to 100 events per request. Both direct readers to sales for up to 200,000 events per second and require a new session when the 15-minute token expires. The session creation link changed. These figures establish no effective event rate or account-specific increase (both dates, lines 67–77).

The Python example changed from `parse_thin_event` followed by retrieval by ID and a class check to `parse_event_notification` followed by a type check. December calls `fetch_event()` and `fetch_related_object()` on the notification only for `v1.billing.meter.error_report_triggered`. Neither example implements a separate missing-meter recovery branch. The CLI instructions changed from `--forward-thin-to` and `--thin-events` to `--forward-to` with `--all-thin` or `--events` for a subset. The example now forwards to `/webhook` instead of `/webhooks`. No SDK version requirement is stated (2026-11-07, lines 253–296 and 2026-12-29, lines 253–295).

Both captures retain the two Thin subscriptions, webhook signature verification and correction and resubmission of invalid events (2026-11-07, lines 241–251 and 306–308 and 2026-12-29, lines 241–251 and 305–307). Meter setup, asynchronous processing, invoice cutoffs and v1 rate limits also stayed the same (both dates, lines 9–11, 31–35 and 52–65).

Approved in the independent source review.

## S1291 · Tokens and pricing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-usage-based-billing.md` → `wiki/sources/source-stripe-billing-token-billing-ai-prices.md` → `raw/stripe-billing-token-billing-ai-prices-2026-12-29.md`.

**For Tokens and pricing, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

When creating a Metronome token billing rate card, you can add any model listed in Stripe’s catalog. Use `author/model` in API requests. The author owns the model, while the serving provider sets billing rates, which can vary for the same model (December 29, 2026, lines 9–17). Providers determine token counts and rates by type. Reporting can vary by model family, and some providers charge more for cache writes than for standard input (lines 19–26). With the integration, Stripe automatically updates tracked prices when providers change published rates, possibly after a delay. The guide gives no effective date for existing customer rates or invoices. Consult the web table for prices per 1M tokens (lines 9, 28–36).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide called the model owner the publisher and gave no API identifier format. On December 29, 2026, it uses author and specifies `author/model` for API requests. `anthropic/claude-opus-5.5` is only an example. The web filter instructions still say publisher (both captures, lines 13–17, 36). November described cached output as counted separately or within cached input. December instead describes cached writes, which some providers price above standard input. Both retain input, output and cached input reads. The edit establishes neither a launch nor removal of cached-output reporting (both captures, lines 21–26). On both dates, you could select any listed model when creating a Metronome token billing rate card. Provider rates could differ for the same model, and Stripe’s automatic catalog updates with the integration could lag published rate changes (both captures, lines 9–11, 28–30).

Approved in the independent source review.

## S1296 · How Stripe Capital works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-capital.md` → `wiki/sources/source-stripe-capital.md` → `raw/stripe-capital-2026-12-29.md`.

**For How Stripe Capital works, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 direct financing guide, Stripe and its financing partners assess businesses processing Stripe payments. Each market requires at least three months of processing and additional local eligibility criteria. Neither meeting the minimums nor seeing a Dashboard banner guarantees an offer. The banner conveys no credit decision or guarantee of terms or timing (lines 9–24, 32–57, 193–208, 284–299, 377–392, 472–487, 568–586, 658–673, 749–764, 840–855, 931–946). The business chooses an available amount in the Dashboard and submits an application for review. Successful disbursement requires approval and a valid bank account set as the primary payout method. In the US, `Approved` can appear before Stripe separately sends funds to the chosen destination (lines 91–101, 115–122, 233, 326, 419, 514, 613, 698, 789, 880, 971). US terms cannot be negotiated and the submitted amount cannot change. If the offer is not a line of credit, choosing less than the maximum prevents later access to the remainder. Additional financing requires a new offer, which Stripe considers automatically. Applicants cannot request a new offer or a higher amount. A line-of-credit applicant cannot change a draw’s amount after applying but can apply for another draw within available credit. Stripe reviews and approves each draw separately (lines 38, 91–99). Active US financing cannot move to another account or platform. Use the receiving account’s Capital tab to view or pay it. If the business also processes payments on another Stripe account, it can ask Stripe support whether those payments can contribute (line 130). For US fixed-payment loans, Stripe stops withholding at the fixed amount and debits any period-end shortfall. Manual payments can be partial, up to the remaining current obligation plus arrears, or a full payoff. Pending payments reduce the maximum, and the Dashboard blocks excessive amounts until corrected. Only full payoff permits paying ahead (lines 142–150).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 covered six direct financing markets. December 29, 2026 adds documented sections for Spain, the Netherlands, Belgium and Ireland without establishing launch dates. These four require local location or incorporation, at least three months of Stripe processing, EUR 5,000 minimum per year, EUR 1,000 average over the last three months and good standing, with 90 days of ineligibility after rejection. The person applying for and guaranteeing the offer must be a representative, controller or director with at least 25% ownership, a local address and age 18 or older. A director who is also a beneficial owner must provide a personal guarantee. YouLend’s application soft check does not affect the score. Receiving approved financing leaves a hard footprint that will affect the score in Spain, the Netherlands and Belgium and may affect it in Ireland (November lines 11–18 and December lines 11–22, 658–673, 698–702, 749–764, 789–793, 840–855, 880–884, 931–946, 971–975). Both dates allow US amount selection up to the offer maximum before review, require a valid primary bank payout method and describe separate review and approval of each line-of-credit draw. December explicitly rules out negotiation and post-submission amount changes. Applicants choosing less than the maximum on any offer other than a line of credit cannot access the remainder later. Stripe automatically considers new offers, and applicants cannot request a new offer or a higher amount. December specifies that applicants cannot change a draw’s amount after applying but can apply for another within available credit. It also distinguishes approval from disbursement and prohibits transferring active financing to another Stripe account or platform. A business also processing payments on another Stripe account can ask support whether those payments can contribute (November lines 34–35, 88–90, 104–111, 119 and December lines 38, 91–101, 115–132). Both dates stop US fixed-payment loan withholding at the fixed amount and debit period-end shortfalls. December specifies a manual payment limit of current dues plus arrears, reduced by pending payments, with full payoff as the exception to the ban on paying ahead. Excess entries must be corrected (November lines 129–131 and December lines 142–150). November’s application and destination estimates differed between one and one to two business days for the UK, France, Germany and Australia. December aligns linked-bank estimates at typically one business day for the first three and one to two business days for Australia. Canada’s estimate changes from one business day to one or two business days. The primary bank requirement remains (November lines 220–233, 313–324, 406–417, 503–512, 608 and December lines 233–246, 326–337, 419–430, 514–523, 613). Australia retains Fundbox for eligibility questions and drops the separate Stripe email instruction (November lines 453, 491–493 and December lines 466, 498–504). The reformatted US and Australian minimum-payment examples still show deductions above the minimum without satisfying the next period. Canada clarifies that higher sales reach the minimum faster and retains the stop at the minimum unless prior amounts are overdue. The example amounts and periods remain illustrative (November lines 139–146, 526–533, 612–629 and December lines 158–159, 537–538, 617–628).

Approved in the independent source review.

## S2529 · Full hosted page

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-checkout-quickstart.md` → `raw/stripe-checkout-quickstart-2026-12-29.md`.

**For Full hosted page, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 hosted web guide, the merchant’s server creates a Checkout Session using server-controlled prices and availability. Choose `payment` for one-time payments, `subscription` for recurring payments or `setup` to prepare for future payments (lines 175–193). Give customers a chance to edit the order before redirecting them to the returned Session URL. Changes after redirect require a new Session. Stripe redirects customers who complete Checkout to the merchant’s publicly accessible `success_url` (lines 195–229). The Next.js example displays confirmation for `complete` and redirects `open` Sessions to `/` (lines 881–909). For paid orders, use an event destination and wait for payment success before fulfillment. A return-page message alone does not verify payment (lines 233, 1140–1142).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the optional development listener forwarded to `localhost:3000/api/webhooks` without an explicit CLI minimum (lines 1094–1101). On December 29, 2026, that optional step specifies Stripe CLI v1.51.0 or later and uses `--all-snapshot` to forward all snapshot events to the same local endpoint (lines 1110–1121). December also adds Dashboard API-key directions and updates the future-payment setup link without changing `mode=setup` (November lines 13–157, 177 and December lines 13–173, 193). Sample Node dependencies move from 23.0.0 to 23.4.0 in two manifests, Python from 16.0.0 to 17.2.0 and Go from v87.0.0 to v87.3.0. The Next.js example now reads `customer_details?.email` instead of destructuring the email directly (November lines 345, 358, 461, 575, 873–887 and December lines 361, 374, 477, 591, 889–903). These sample edits establish no general SDK minimum. Both guides keep inventory on the server, require a new Session for order changes after redirect and defer fulfillment until payment succeeds (November lines 173–217, 1123 and December lines 189–233, 1142).

Approved in the independent source review.

## S2616 · Configure the behavior of connected accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-connect-accounts-v2-connected-account-configuration.md` → `raw/stripe-connect-accounts-v2-connected-account-configuration-2026-12-29.md`.

**For Configure the behavior of connected accounts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 Accounts v2 guide says a platform that sets `defaults.responsibilities` or `dashboard` on a Customer-only account gets `unsupported_field_for_configs`. If the platform created it to bill for its subscription, include both properties in the update that adds Merchant or requests Recipient `stripe_transfers`. Generally, define responsibilities when adding Merchant and set `dashboard` if null at either trigger. Responsibilities cannot be changed afterward (lines 9–19 and 51). Platform loss liability requires platform fee collection. For direct charges monetized with application fees, include only the platform fee with `fees_collector=stripe` and both platform and Stripe processing fees with `application` to avoid overcharging or undercharging the connected account (lines 23–29 and 35–47). With `dashboard=none`, the platform must provide all Stripe functionality. It also collects KYC only when `losses_collector=application` and `dashboard=none`, so it must be prepared to verify information and track compliance updates. Read the assignment in `defaults.responsibilities.requirements_collector`, which Stripe calculates (lines 51–65 and 75).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7 and December 29, 2026 both require the platform to define immutable Accounts v2 responsibilities when adding Merchant and set `dashboard` if null when adding Merchant or requesting Recipient `stripe_transfers` (both captures, lines 17 and 51). November moves directly from the Merchant rule to the responsibilities table (lines 17–24). December adds an explicit `unsupported_field_for_configs` error for setting either `defaults.responsibilities` or `dashboard` on a Customer-only account. If the platform created that account to bill for its subscription, it must supply both in the later update that adds Merchant or requests Recipient `stripe_transfers` (December lines 17–24). This is newly documented guidance, with no rollout date established. The table formatting changed, but fee and loss assignments, the application-fee example and the Dashboard and KYC rules stayed the same (November lines 21–29, December lines 23–29, both captures lines 35–47, 51–65 and 75).

Approved in the independent source review.

## S2626 · Understand how charges work in a Connect integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-payments.md` → `wiki/sources/source-stripe-connect-charges.md` → `raw/stripe-connect-charges-2026-12-29.md`.

**For Understand how charges work in a Connect integration, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform creates a charge to accept a customer payment. For a direct charge, the connected account must have active `card_payments`. The payment settles in its country and credits its balance, with an optional application fee for the platform. Stripe advises against direct charges for legacy v1 Express and Custom accounts. A destination charge immediately routes some or all platform charge funds to one connected account. Separate transfers allow multiple or initially unknown recipients and require sufficient available platform funds. Associating a transfer with a charge lets it wait for those funds. Outside supported cross-region flows, both indirect types require the same region except that destination charges allow `on_behalf_of` (December 29, 2026 lines 9–32, 38–45, 54–73, 79–103). On indirect charges, `on_behalf_of` designates the connected business for settlement and statement details and affects country-specific fees, which Stripe still charges to the platform. Indirect charges without it use platform payment method settings. Some methods require owner activation (lines 109–125, 151). Stripe debits direct refunds and disputed amounts from the connected balance and indirect ones from the platform. Direct dispute fees depend on configuration. Indirect dispute fees debit the platform even with `on_behalf_of`. Legacy Express and Custom platforms remain responsible for disputes and fraud (lines 135–147). If the refund balance is insufficient, only card refunds become `pending`. Other methods fail. Stripe automatically processes funded pending refunds to `succeeded`, in creation order for direct charges. Insufficiency persisting 45 days after refund creation causes failure with `failure_reason` of `insufficient_funds`. A destination refund requesting reversal errors instead of becoming pending if the connected balance cannot cover the reversal (lines 135–137).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, destination charges and separate charges and transfers both allowed `on_behalf_of` as an exception to the same-region requirement outside supported cross-region flows. On December 29, 2026, destination charges retain that exception, while separate charges and transfers require the same region elsewhere. The connected account remains the business of record when designated by `on_behalf_of`. The payout setting is now written `delay_days` instead of `delays_days` (November lines 82, 112, 118–124 and December lines 73, 103, 109–115). Both captures debit direct refunds from the connected balance and indirect refunds from the platform. November described insufficient-balance refunds generally as `pending` until funded and then `successful`. December specifies that only card refunds become `pending`, other methods fail, and Stripe automatically processes funded pending refunds to `succeeded`, retaining creation order for direct refunds. If the relevant balance remains insufficient 45 days after refund creation, the refund fails with `failure_reason` of `insufficient_funds`. Both captures say a destination refund requesting reversal errors instead of becoming pending when the connected balance is insufficient for reversal (November lines 144–154 and December lines 135–137). The direct-charge `card_payments` prerequisite and legacy account advice remain unchanged. The platform profile link changed and the use-case examples were reformatted without changing their guidance (November lines 18–41 and December lines 18–32). These captures establish documentation changes without establishing a rollout date.

Approved in the independent source review.

## S2663 · Disputes on Connect platforms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-connect-disputes.md` → `raw/stripe-connect-disputes-2026-12-29.md`.

**For Disputes on Connect platforms, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

For direct charges, respond through the API using the connected account ID in `Stripe-Account`. Stripe first attempts to debit the connected account. If that fails, responsibility falls to Stripe or the platform according to who bears negative balances. For dispute fees, the platform pays when v1 `controller.fees.payer` or v2 `defaults.responsibilities.fees_collector` is `application`. The connected account pays for v1 `account`, v2 `stripe` and either version’s listed `application_custom` and `application_express` values. Stripe doesn’t automatically return the application fee regardless of outcome. The platform must initiate any full or partial refund of that fee from its own account (December 29, 2026, lines 16–35).

For destination charges and separate charges and transfers, use the platform account for API responses. Stripe debits that account for the disputed amount and fees with or without `on_behalf_of`. Listen for `charge.dispute.created`. The usual guidance allows immediate reversal on acceptance and advises waiting when challenging, reversing only on a loss. Stripe attempts an external debit for a negative connected balance if `debit_negative_balances=true`. When Stripe bears negative balances, insufficient connected available funds can block reversal. Retry when funds suffice (lines 37–57).

For destination charges with a transfer, the platform can automate reversal at closure after a loss or instead pair reversal on withdrawal with repayment after a win and reinstatement. Combining these approaches risks reversing the same transfer twice. Inquiries trigger no withdrawal. Insufficient platform funds or cross-border restrictions can prevent repayment (lines 52–64). Connected accounts can also manage disputes through embedded components. The demo differs from live use, and the production example requiring no user authentication covers Custom accounts without Stripe Dashboard access (lines 68–78).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the direct-charge section covered the initial connected-account debit, fallback liability and dispute fees without explaining how to return an application fee (lines 24–41). On December 29, 2026, it explicitly says Stripe doesn’t automatically return that fee on a disputed direct charge, whatever the outcome. A platform wishing to return some or all of it must issue the refund from its platform account (lines 24–28). The captures establish when this guidance appeared but give no rollout date.

November listed the connected account as dispute-fee payer for `application_unified_accounts_beta` in both v2 `defaults.responsibilities.fees_collector` and v1 `controller.fees.payer` and directed platforms to Support about changing the payer (lines 35 and 41). December omits both rows, leaving that beta case unresolved. The other payer assignments, API account contexts and debit rules remain unchanged (November lines 16–45, December lines 16–39).

Both captures advise waiting for the outcome when challenging and reversing only on a loss. For destination charges with a transfer, both allow either the lost-dispute workflow or the withdrawal and reinstatement pair. Combining them risks double reversal, and insufficient platform funds or cross-border restrictions can prevent repayment after a win (November lines 47–70, December lines 41–64). The embedded demo’s production authentication example still concerns Custom accounts without Stripe Dashboard access. The Smart Disputes link destination changed while the guidance allowing platforms using Smart Disputes to enable connected-account auto-responses stayed the same (November lines 84–88, December lines 78–82).

Approved in the independent source review.

## S2671 · Enable W-8 and W-9 collection

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-enable-w8-w9-tax-forms.md` → `raw/stripe-connect-enable-w8-w9-tax-forms-2026-12-29.md`.

**For Enable W-8 and W-9 collection, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A platform Administrator or Super Administrator with at least one eligible connected account configures collection in the Stripe Connect Dashboard separately for live mode and each sandbox. Clicking **Back** on the first step or closing setup before **Enable** discards the choices. Once enabled, collection cannot be disabled. **New accounts only** automatically requests forms from new eligible accounts, while **No accounts** requires manual requests (December 29, 2026, lines 9–41). Existing accounts need a separate request. Selection skips accounts with a form or open request and reports ineligible accounts. For up to 10,000 filtered matches, leave all accounts unselected and click **Request forms** twice to confirm. Stripe skips open requests. For one account, **Send verification request** allows request-specific enforcement and W-8 settings. The **W8/W9 form** option is absent if the account is ineligible or a prior request has not been withdrawn. Share the resulting remediation link with the account so it can submit the hosted form (lines 84–128). The default immediately pauses payouts on request. Only immediate enforcement applies in a sandbox, and changes affect future requests only (lines 42–60 and 92–94). For CSV imports, Stripe validates the entire file before requesting forms from any account in that file. The result report distinguishes completed requests, skips and failures. A completed request does not establish form submission (lines 130–157 and 169–180).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide directed platforms to select existing accounts or import a CSV. On December 29, 2026, it also explains how to request forms from up to 10,000 filtered matches with nothing selected, skipping open requests, or override settings for one eligible account without an unwithdrawn request. Individual time limits are immediate or 7, 30, 60 or 90 days. The guide also points to W-9 requests from a 1099 for a missing or mismatched TIN and adds an optional CSV template (November lines 64–82 and 100, December lines 86–128 and 146). Both captures require at least one income type for a standard W-8 and describe a 30% default rate. December explains that the connected account selects one offered income type and its country of tax residence to claim a reduced treaty rate. Only countries with a US income tax treaty appear. Colombia is an example of a country whose connected accounts cannot claim a reduced rate. No category covers services or other income. Stripe records the claim without applying treaty rates or withholding tax (November lines 26 and 56–58, December lines 26 and 56–82). Both retain the new-account opt-out, immediate default payout pause and CSV checks for a valid `acct_` ID and no more values than header columns (November lines 23–41, 72 and 152–153, December lines 23–41, 94 and 193). The additions do not establish a rollout date.

Approved in the independent source review.

## S2676 · Deliver tax forms with an interface built by Stripe

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-express-dashboard-taxes.md` → `raw/stripe-connect-express-dashboard-taxes-2026-12-29.md`.

**For Deliver tax forms with an interface built by Stripe, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform enables Stripe-built 1099 e-delivery. Existing Stripe Dashboard users can consent and view platform-issued forms. Embedded delivery requires configured components and component links. Stripe skips Express invitations if embedded components are set up or Stripe-built delivery is disabled (December 29, 2026 lines 13–17). With advance collection enabled, Stripe starts outreach the week of November 3, 2026, waiting seven days after activation. Accounts that fail to meet the 2026 threshold of $2,000 for NEC/MISC or $20,000 and 200 transactions for K receive no invitation (lines 21–31, 154). With e-delivery alone, filing initiates postal delivery for accounts without consent. Consent after filing applies only to the next tax year (line 25). An account without an email cannot receive electronic delivery. Stripe then attempts paper delivery only with platform opt-in and a valid address on the form (line 41). Stripe sends form-availability notifications to connected accounts and emails the primary user for existing Express accounts (lines 37–39, 85–87). Consenting owners must enter the last four TIN digits shown on the particular form to download it (lines 113–117).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide limited access to form information for TIN download assistance to Tax Analysts. On December 29, 2026, it also names Administrators and Super Administrators. Both versions let the platform help confirm the form’s TIN, assist with a correction or download and email the form directly (November line 119, December line 117). Both say that when the platform enables paper delivery and the owner requests it, Stripe mails the copy to the address on file. December drops November’s Express-only wording without confirming availability in another interface (November line 146, December line 144). December routes invitation checks, resends and email corrections to the FAQ in place of inline steps and screenshots. November’s `Sent` recorded attempted outreach without confirming receipt (November lines 160–171, December line 158). Express invitation resends remain limited to the address on file, with the platform handling email changes before claim and Stripe able to assist afterward (November lines 47–51, December lines 45–49). The sample email remains unchanged (November line 99, December line 97).

Approved in the independent source review.

## S2678 · File your 1099 tax forms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-file-tax-forms.md` → `raw/stripe-connect-file-tax-forms-2026-12-29.md`.

**For File your 1099 tax forms, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The Stripe Connect platform checks its 1099 forms for completeness and accuracy, confirms payer and form settings and selects **File** in Dashboard Tax reporting. Forms normally need `Ready` status. CSV filing requirements can include incomplete or below-threshold forms as `Ready!` or omit a form. Check eligibility manually above 100 forms sharing a TIN because Stripe aggregates at most 100 and files each separately. A lower participating state threshold can also trigger IRS readiness (December 29, 2026, lines 9, 23–29, 38–52, 56–66). The platform can file in batches but cannot submit federal and applicable state forms separately. Accept the IRS penalty-of-perjury statement and click **File tax forms**. Success confirms queueing. Incorrect payer information filed with the IRS requires a mailed correction letter. Stripe transmits the forms and delivers one copy to the connected account when both authorities require filing. Only when filing no corrections can the platform disregard correction delivery preferences and choose either **Mail** or **None** (lines 62–86). Check filing and delivery statuses separately. For tax year 2026 onward, federal `Accepted with errors` requires follow-up despite acceptance. Verify the payee’s legal name and TIN for a mismatch or add a missing TIN, then file a correction. Contact Stripe support for other errors. Earlier years show `Accepted` even with IRS errors. On applicable CF/SF forms the state warning mirrors the IRS response, so review the form warning for the recommended action (lines 92–120).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide described federal and state `Filed` outcomes as `Accepted` or `Rejected` (lines 97–105). On December 29, 2026, it explains that for tax year 2026 onward an IRS acceptance requiring follow-up displays `Accepted with errors`. Earlier years still show `Accepted` even when the IRS reported an error. The platform should review the warning, verify the payee’s legal name and TIN for a mismatch or add a missing TIN and file a correction in either case. Other errors go to Stripe support. For applicable CF/SF forms the state status can mirror that IRS warning without a separate state error. December also says sandbox federal status usually updates within a few minutes (lines 92–112). Both captures give a typical IRS response within 5 business days and up to 14 days for state results in most cases (November lines 99–103, December lines 94–108). Both require checking completeness and accuracy, normally require `Ready`, allow explicit filing overrides and batches, combine federal and applicable state filing and send the connected account one copy when both filings are required. The new `Grouped` label description and numbered steps replace illustrations without establishing a new filing requirement or rollout (November lines 9, 25–29, 40–49, 61–91, December lines 9, 25–29, 40–48, 60–86).

Approved in the independent source review.

## S2681 · Get started with tax reporting

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-get-started-tax-reporting.md` → `raw/stripe-connect-get-started-tax-reporting-2026-12-29.md`.

**For Get started with tax reporting, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform uses Stripe’s Tax reporting Dashboard for connected accounts’ 1099s. Only Tax Analysts and Administrators have full team tax access. The account owner or a team Administrator configures 2026 defaults even after prior use. Filing through Stripe requires a valid US payer TIN. The guide identifies an EIN or SSN for IRS IRIS filing (December 29, 2026, lines 7–15, 35–41, 69–94). `File` covers `Ready` and `Ready!` forms. Obtain missing payee details or explicitly change the filing requirement to file incomplete forms. For missing or mismatched payee name or TIN details, use `Required even if incomplete` if filing as-is (lines 31, 62–65, 151–161). `Filed` means sent and awaiting acceptance. For tax year 2026 onward, IRS `Accepted with errors` requires reviewing the warning and following correction instructions. State exports require manual submission (lines 141–148). For e-delivery, enable both e-delivery and outreach. Eligible connected accounts using Stripe-built e-delivery can request paper copies when optional postal delivery is enabled. The guide does not identify which interfaces support requests. Separately, Stripe falls back to postal delivery when e-delivery is enabled and the connected account has not consented at filing. Delivery has its own status (lines 41, 90–92, 163–175).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 already required missing payee identity details and described ordinary acceptance and rejection, without a separate payer TIN prerequisite or `Accepted with errors` entry (lines 11–15, 27–34, 112–114, 140–146). December 29, 2026 explicitly requires a valid US payer TIN to file through Stripe, citing an EIN or SSN for IRIS. It adds `Accepted with errors` to overall, federal and state filters, but defines follow-up specifically for IRS acceptance with an issue from tax year 2026 onward. Review the warning and follow the correction instructions (lines 13–15, 31–38, 113–115, 141–148). December adds paper-copy requests for eligible connected accounts using Stripe-built e-delivery when optional postal delivery is enabled, without specifying which interfaces support requests. It also adds US return address confirmation and a postal fee reference. Both captures describe automatic postal fallback when e-delivery is enabled and the connected account has not consented at filing (November lines 90–94, December lines 88–92). Team access, owner or Administrator setup, filing readiness overrides and the partial payee-name filter example remain unchanged. The numbered instructions and revised example wording establish no new filtering requirement or product launch (November lines 11, 59–61, 67, 102–105, December lines 11, 63–65, 71, 98–106).

Approved in the independent source review.

## S2688 · Instant Payouts for Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-connect-instant-payouts.md` → `raw/stripe-connect-instant-payouts-2026-12-29.md`.

**For Instant Payouts for Connect, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide lets a Connect platform or marketplace initiate a payout on a connected account’s instructions and authorization in the Dashboard when it has an Instant Available balance, or offer self-service through the API or embedded components with `instant_payouts` enabled. The production example without user authentication covers Custom accounts without Stripe Dashboard access (lines 138–144, 229–238). Both parties must be in supported countries but may be in different regions. The account needs full terms of service, local payout currency and an eligible bank account or debit card showing `instant` in `available_payout_methods`. US prepaid debit cards are excluded. Platforms responsible for accounts that might not cover negative balances must enable debit card collection in Stripe-hosted interfaces (lines 20–70). The platform needs an active shared daily volume limit. Once reached, it blocks connected-account initiation until midnight US Central Time (lines 22, 240–242). Card charges qualify on completion and bank debits only after settlement. Requests are available 24/7 and settlement typically takes up to 30 minutes, subject to bank delays (lines 11–18, 264–266). For `method=instant`, pass the eligible destination and use its expanded `instant_available.net_available` amount as the maximum with Application Fees. Stripe collects the fee and initiates the payout synchronously. Gross amounts can cause failure. Separate account debits use the gross balance and a subsequent Charge API debit, require the same region and legally binding consent, cost extra and can be delayed after a full payout. Negative balances require reserves and a bank account in the debit currency (lines 114–134, 150–154, 203–220). Stripe charges the platform regardless of monetization. Disclose any platform fees and observe currency-specific transaction bounds. Larger limits require risk review. Loss-liable platforms bear uncovered refund or dispute balances and Dashboard eligibility tools are in private preview (lines 244–258, 264–292).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described external-account eligibility and showed an Accounts v1 update example without recommending APIs by account version (lines 48–68, 95–102). On December 29, 2026, Stripe recommends the External Bank Accounts and External Account Cards APIs for Accounts v1 and v2. Existing v1 integrations managing `external_account` need no update (lines 48–70, 97–104). November quoted a 1% Stripe fee for platforms and marketplaces. December links to pricing without quoting a rate, so the captures establish no actual rate change. Both apply the fee regardless of monetization and retain the same currency-specific transaction bounds and risk review for increases (November lines 266–290, December lines 268–292). The renamed marketing heading leaves fee disclosure and bank-delay guidance intact (November lines 260–264, December lines 262–266). Revised example identifiers do not change the illustrative 2% USD platform pricing, gross 500 and net 490 amounts, or the instruction to pass the selected entry’s `destination`. The payout example still uses a token-named placeholder while the balance example shows an account identifier (November lines 148–154, 175–182, 201–216, December lines 150–156, 177–184, 203–218). Both captures require the destination-specific net amount for Application Fees and retain the same-region, consent and negative-balance restrictions for separate account debits (November lines 121–132, December lines 123–134).

Approved in the independent source review.

## S2689 · Charge SaaS fees to your connected accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-accounts-v2.md` → `wiki/sources/source-stripe-connect-integrate-billing-connect.md` → `raw/stripe-connect-integrate-billing-connect-2026-12-29.md`.

**For Charge SaaS fees to your connected accounts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, the SaaS platform onboards to Connect, creates a v2 Account with Customer to pay the platform and Merchant to accept shopper payments, requests Merchant `card_payments` and sets Dashboard access and fee and loss responsibilities. Trying the integration requires a sandbox other than the test mode sandbox. To include existing v1 connected accounts, recreate them through this flow and then remove their old accounts. Choosing `application` for losses requires it for fees too. Choosing both for destination charges is a recommendation (lines 9–40, 247–261).

Before the connected account accepts payments, onboard it and check required capabilities. After embedded onboarding exits, retrieve the Account and check requested Merchant and Recipient capability statuses. For connected-account requirement changes, select **Your account** and **Thin** on the Dashboard event destination, subscribe to `v2.core.account[requirements].updated` and each used configuration’s `capability_status_updated` event, and collect updated requirements (lines 306–317, 375–387, 401–413, 658–670).

Direct charges, destination charges and separate charges and transfers are documented. Both indirect flows require Recipient and a request for `stripe_balance.stripe_transfers`. Subject to regional rules, set `on_behalf_of` to make the connected account the settlement merchant. Omission makes the platform the settlement merchant. Connect cross-border payouts support both indirect flows only without that parameter and subject to region and other requirements. The guide directs payments to non-connected recipients or unsupported countries to Global Payouts (lines 265–281, 630–632, 1056–1058).

The platform creates a recurring Price and uses the connected Account ID as `customer_account`. Direct balance collection requires both configurations, active Merchant `card_payments`, sufficient available funds for the entire payment and a Price per product per currency used. Attach the balance PaymentMethod through a SetupIntent and explicitly select `stripe_balance` on the subscription. Embedded Checkout offers a separate subscription path without direct balance collection. A return redirect occurs even after failure. The guide’s return page retrieves the Session and displays success for `complete` or offers retry for `open` (lines 686–716, 724–803, 932–941).

For insufficient balance, listen for `invoice.payment_failed`. The PaymentIntent becomes `requires_payment_method`. An unpaid first invoice leaves the subscription `incomplete` until 23 hours elapse, then the subscription becomes `incomplete_expired` and the invoice `void`. A failed renewal stays `open` with the subscription `past_due` during retries. With retries disabled or exhausted, settings determine `past_due`, `unpaid` or `canceled`. An `unpaid` subscription generates draft invoices. Enabled recurring balance retries occur at least 24 hours after failure and, if needed, the next Sunday after the first retry. For manual recovery, switch payouts to `manual`, wait until available funds cover the fee, retry the unpaid invoice with `stripe_balance` and restore normal payouts after success. Another invoice payment method is also possible (lines 983–985, 1010–1039).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, this Connect SaaS preview covered direct and destination charges only, required `on_behalf_of` for destination charges and directed cross-border payouts to Global Payouts. On December 29, 2026, it also documents separate charges and transfers. Both indirect flows require Recipient and `stripe_balance.stripe_transfers`, previously specified for destination charges. Subject to regional rules, `on_behalf_of` makes the connected account the settlement merchant and omission leaves the platform in that role. Connect cross-border payouts now appear for both indirect flows only without `on_behalf_of`, subject to supported regions and other requirements. Global Payouts remains the route for non-connected recipients or unsupported countries (November lines 269–281, 627, 1048–1050, December lines 267–279, 632, 1056–1058).

November’s embedded exit check listed v1 fields. December separates those from v2 Merchant `card_payments.status` and Recipient `stripe_balance.stripe_transfers.status` examples. Both require checking readiness after exit before proceeding. The HTML and JS table changes deprecated `setSkipTermsOfServiceCollection` from string to boolean and shows optional `futureRequirements` and `requirements` in `setCollectionOptions`. The platform still must collect acceptance if it skips collection, and React `collectionOptions` remains fixed after initial render. For connected-account requirement changes the Dashboard source changes from **Connected accounts** to **Your account**. Both specify thin v2 requirements and per-configuration capability status events and collection of updated requirements (November lines 370–409, 655–665, December lines 368–413, 660–670).

Both dates require a non-test-mode sandbox for trials and recreation followed by removal of old v1 accounts to include them. Both retain Customer and Merchant, active Merchant `card_payments` and full available funds for direct balance collection through SetupIntents, which Embedded Checkout excludes (November lines 13–33, 721–776, December lines 13–33, 726–781). December adds that new Connect integrations might need to enable v1 support for the listed v1-only cases (November lines 1035–1046, December lines 1041–1054).

For `invoice.payment_failed` in the balance workflow, November described `requires_action`, an `incomplete` subscription and subsequent draft invoices. December specifies `requires_payment_method`. An unpaid first invoice leaves the subscription `incomplete` for 23 hours before `incomplete_expired` and a `void` invoice. A failed renewal remains `open` with `past_due` during retries. Disabled or exhausted retries leave the outcome to settings, with `past_due`, `unpaid` or `canceled` possible and subsequent drafts specified for `unpaid`. Both dates give enabled recurring insufficient-funds retries at least 24 hours after failure and, if needed, the Sunday following the first retry (November lines 1007–1019, December lines 1012–1024).

The Account Create and Recipient update examples move from `2026-10-28.preview` to `2026-12-16.preview`. The return-page server example changes `/session_status` to `/session-status` to match the client. These are example edits and establish neither a general version requirement nor a product launch (November lines 45, 288, 948, 966, December lines 45, 286, 953, 971).

Approved in the independent source review.

## S2735 · Manage payout accounts for connected accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-connect-payouts-bank-accounts.md` → `raw/stripe-connect-payouts-bank-accounts-2026-12-29.md`.

**For Manage payout accounts for connected accounts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 Stripe Connect guide allows a platform to view any of its connected accounts’ external accounts. Direct creation, updates and deletion require the connected account to lack a Stripe-hosted Dashboard. Stripe recommends dedicated bank account and card APIs for Accounts v1 and v2, with no required change for existing v1 `external_account` integrations. Use the create endpoints to add a destination. The illustrated Account update replaces the same-currency default and deletes its predecessor by default. Before deleting a default in the account’s default currency or when another destination shares that currency, first set another same-currency default (lines 9, 293–304, 2040–2042, 2066, 2095–2116).

When the platform collects account information as requirements change, it can collect external account details through direct API calls from a custom form. For those accounts, hosted collection is off by default and embedded collection can be disabled with `external_account_collection=false`. To use Financial Connections in hosted or embedded onboarding, a US platform must allow external-account collection for those accounts and select Financial Connections. Failed instant bank verification falls back to manual entry, and the specified bank account attaches after onboarding (lines 28–32, 38–71, 131–141).

Custom US Financial Connections requires approval for live access and enabling US bank account. When using a customer-configured Accounts v2 object as the customer in a v1 request, send its ID in `customer_account` and omit `customer`. Confirm the SetupIntent when it reaches `requires_confirmation`. After successful confirmation, the server can create a bank account token from the PaymentMethod and attach it as a payout destination. Outbound-only setup cannot process payments. Dual use requires removing `flow_directions` and obtaining a mandate, with microdeposit verification for manual entry (lines 131–172, 266–302, 343–352).

In Express, an authorized platform team member can generate a live-only seven-day update code only when the platform bears responsibility for negative balances, excluding full Dashboard accounts. Before generating the code, verify the requester’s identity, document the request and check that the owner information matches it. Then confirm the owner information and accept sole legal and financial liability for errors from incorrect changes before emailing the code to the owner. The owner enters it in place of the usual verification. Without platform liability, standard verification or Stripe Support applies. Neither setup nor code issuance demonstrates a completed payout (lines 2118–2151).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, platforms could view destinations for accounts lacking full Dashboard access or with platform controls enabled. Direct changes required absence of both full and Express Dashboard access plus platform liability for negative balances (lines 2033–2035). On December 29, 2026, viewing covers every connected account and the direct-change rule names only absence of a Stripe-hosted Dashboard (lines 2040–2042). The separate live-only Express update code still requires platform liability, excludes full Dashboard accounts and lasts seven days (November lines 2125–2133 and December lines 2122–2130).

November described adding `external_account` on Account creation or update and illustrated `/v1/accounts/{id}/external_accounts`. December recommends dedicated bank and card APIs for both account versions and permits existing v1 `external_account` integrations to continue. Its `/v1/external_accounts` example sets `Stripe-Account` to the connected account ID and `Stripe-Version` to `2025-04-30.preview`. This preview example establishes no general migration requirement. Both guides retain default replacement on Account update. Before deleting the existing default external account for a currency, both require designating another default for that currency if it matches the account’s default currency or another destination shares it. December adds v2 `defaults.currency` alongside v1 `account.default_currency` (November lines 2070, 2099–2119 and December lines 9, 2066, 2095–2116).

November’s custom US SetupIntent instructions used `customer`. December retains that Customer example but explicitly requires `customer_account` and omission of `customer` for a customer-configured v2 Account used as the customer in a v1 request (November lines 139–161 and December lines 141–167). React Native instructions change from `confirmSetup` and `SetupIntents.Status` to `confirmSetupIntent` and `SetupIntent.Status`, retaining successful confirmation before server token creation. Android’s dependency example moves from `23.25.1` to `24.2.0` without establishing a new minimum (November lines 607, 859–861 and December lines 614, 866–868). The mandate link changes from Elements to direct API, while dual use still requires removing `flow_directions`, obtaining a mandate and verifying manual entries by microdeposit (November lines 339–346 and December lines 345–352).

Approved in the independent source review.

## S2850 · Set up an Embedded onramp integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-crypto-onramp.md` → `wiki/sources/source-stripe-crypto-onramp-embedded-setup.md` → `raw/stripe-crypto-onramp-embedded-2026-12-29.md`.

**For Set up an Embedded onramp integration, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 embedded widget guide, the platform must apply for the public-preview Onramp API before sandbox development and obtain Dashboard keys after access. The guide limits the widget to the EU and US excluding Hawaii. Load scripts directly from `js.stripe.com` and `crypto-js.stripe.com` without bundling or self-hosting (lines 19–29, 51). The platform server uses `POST /v1/crypto/onramp_sessions` to mint one session per customer. The mobile setup calls for a new session on every customer visit. Separately, optional persistence lets a returning customer resume an existing session by initializing the UI with its previous client secret (lines 87, 506, 977–979). Only private-preview server SDK releases support creation, and the guide also shows curl. Stripe recommends rendering after HTTP 200 and providing a fallback on failure. The client uses the publishable key and returned client secret to mount the widget (lines 83–94, 140, 375–407). Optional `kyc_details` prefill excludes SSN and requires all three birth-date components if supplied (lines 273, 336–349). With `customer_ip_address`, unsupported geography produces HTTP 400 `crypto_onramp_unsupported_country` and other support failures produce HTTP 400 `crypto_onramp_unsupportable_customer`. Stripe can temporarily restrict creation during fraud attacks (lines 903–905, 929–945). Stripe sends `crypto.onramp_session.updated` with the session resource for post-creation status changes only. A failed payment leaves the customer in `requires_payment`. A mobile return at `fulfillment_processing` can precede delivery, so continue checking status. Only `fulfillment_complete` confirms successful payment and delivery (lines 148–152, 563–566, 830–847). The mobile URL example conflicts with the prohibition on putting client secrets in URLs. Keep the secret out of URLs and logs, disclose it only to the customer and use TLS on every page containing it (lines 510–538, 983).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The November 7, 2026 guide said official libraries lacked built-in endpoint support and used `customer_information` for customer prefill. The December 29, 2026 guide identifies private-preview server SDK releases for `OnrampSession` creation and specifies `kyc_details`. Both retain curl, optional prefill, the SSN exclusion and the complete birth-date requirement. December’s example adds `kyc_details_provided` while the session remains `initialized` (November lines 83, 274–304, 336–349, December lines 83, 273–304, 336–349). November paired `GET /v1/crypto/onramp/quotes` with `source_amount` or `destination_amount`. December uses `GET /v1/crypto/onramp_quotes` with those names. Accounts that joined the pilot before general availability and omit an onramp beta version must use the slash route and v1 `source_exchange_amount` or `destination_exchange_amount` names in requests and responses. The underscore route then returns HTTP 400 `crypto_onramp_quote_incorrect_route`. Both describe estimates, mutually exclusive amounts, a single currency and network for a fixed destination amount and fees added to the source amount by default (November lines 569–587, 640–642, 794–798, December lines 570–588). November’s IP-check prose used `crypto_onramp_unsupportable_customer` for unsupported geography, although its table listed both codes. December assigns `crypto_onramp_unsupported_country` to geography and reserves the former code for other support failures. A malformed IP now appears as an `invalid_request_error` with `customer_ip_address` as the parameter and no error code. The table also revises the codes for nonpositive amounts and unsupported currency/network combinations (November lines 916, 967–976, December lines 905, 955–964). December removes the modal-only event examples and changes the fraud-shutdown sample type from `api_error` to `invalid_request_error` while retaining `crypto_onramp_disabled`. These example edits do not establish event removal or a runtime rollout (November lines 895–906, 951–958, December lines 882–895, 940–947). Both guides retain one server session per customer in general setup and call for a new session on every mobile visit. Both separately describe optional resumption of an existing session with its previous client secret (November lines 87, 506, 989–991, December lines 87, 506, 977–979). Both retain the EU and US scope excluding Hawaii, application before sandbox development, direct Stripe script loading, post-creation status webhooks and confirmed delivery only at `fulfillment_complete` (November lines 19–29, 152–153, 833, December lines 19–29, 151–152, 832).

Approved in the independent source review.

## S2874 · Integrate the KYC tier system for the Embedded Components onramp

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-crypto-onramp.md` → `wiki/sources/source-stripe-crypto-onramp-kyc-integration.md` → `raw/stripe-crypto-onramp-kyc-integration-guide-2026-12-29.md`.

**For Integrate the KYC tier system for the Embedded Components onramp, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide assumes an existing Embedded Components onramp integration. Customers must pass sufficient KYC before buying crypto. EU customers have additional identifier and attestation requirements. On iOS, Android and React Native, the app may collect Apple Pay or Google Pay before Link authentication or KYC. Complete registration or authentication and submit minimum identity information before `createCryptoPaymentToken`. Use wallet email and phone for Link registration and first name, last name and address for L0 KYC. Collection alone completes no purchase. The backend must wait for pending verification to finish before creating a session or receive HTTP 400 (lines 9–15, 21–40, 52–54, 199).

For live US customers only, the integration can offer L2 after the first failed L1 person check with valid data and passed address validation. Retrieve CryptoCustomer by `customerId`. Look for rejected L1 with `person_verification_failed` and no `address_validation_failed`. Neither rejection nor a session error alone establishes eligibility. Correct missing or invalid data first. Sandboxes cannot use fallback. Three failed L1 attempts stop SSN retries, but exhausting retries is unnecessary. Full unchanged resubmission after a completed failure consumes an attempt. Polling does not (lines 111–125, 148, 200–201).

Wait for pending checks, then present `verifyIdentity` (`verifyDocuments` on web) for the customer’s ID and selfie if needed. Retry `id_document_verification_failed` unless L2 reports `user_has_reached_max_verification_attempts`. SDK completion submits documents. The backend must confirm `verification_status` is `verified` on the L2 `kyc_tiers` entry. With nothing pending, refresh limits and retry the intended session even if L1 remains rejected. The requested amount may still be disallowed (lines 44–46, 177–183).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Embedded Components guide already described asynchronous L2 and a per-tier `verified` check, but its L2 instructions named `id_document_verified` and it listed deprecated `verifications` fields. For an L1-required session error at current L1, it requested full L1 information. For an L2-required error at current L1 or L2, it directed the app to `verifyIdentity` (lines 44–46, 97–115, 132–144).

On December 29, 2026, the guide names `verifyDocuments` on web and directs the backend to confirm L2 `verification_status` is `verified` in CryptoCustomer `kyc_tiers` after SDK submission. It replaces the deprecated table with explicit recovery instructions. Before another rejected L1 submission, check for a live US customer with valid data, passed address validation, `person_verification_failed` and no `address_validation_failed`. Fallback can start after the first failure, never in a sandbox. Rejection or a document-required session error alone is insufficient. Correct invalid data and allow L1 corrections only while attempts remain. Three failed L1 attempts stop SSN retries. Full unchanged resubmission after completed failure counts, polling does not (lines 44–48, 99–125, 148, 200–201).

The JavaScript example selects unstarted L2 or a retryable document failure. The accompanying instructions also cover pending and already verified L2. Wait for pending checks, stop document retries at the L2 attempt limit, and after verified L2 with nothing pending refresh limits and retry the session even if L1 remains rejected. Amount approval is still uncertain. These are newly documented instructions, with no rollout date established (December lines 150–183). Both captures retain mobile Platform Pay collection before authentication with minimum submission before token creation, HTTP 400 for pending session verification, partial L1 submission from L0 using only `dob`, `id_number`, `id_type`, and possible risk-based L2 challenges within the current limit (November lines 38–40, 50–52, 136–144 and December lines 38–40, 52–54, 200–201).

Approved in the independent source review.

## S2967 · Use the API to respond to disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-api.md` → `raw/stripe-disputes-api-2026-12-29.md`.

**For Use the API to respond to disputes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, you retrieve or update a `Dispute` by ID. If a payment has multiple disputes, filter by `payment_intent` or `charge` and select the intended dispute’s unique ID. Retrieval shows existing responses or evidence. Updates take structured `evidence`, with a combined limit of 150,000 characters for text. For a single file or large plaintext submission, the guide offers `uncategorized_file` or `uncategorized_text` and recommends filling as many relevant fields as possible (lines 13–22, 44–65, 77–99).

An agent with command-line access following the optional workflow uses Stripe CLI 1.55.1 or later to upload each file with `--purpose=dispute_evidence`, then Stripe MCP `stripe_api_write` to attach each returned ID to the most specific applicable field or `uncategorized_file` if none applies. Check the user’s intent. `submit=false` stages evidence without sending. Use `submit=true` only if the user explicitly requests final submission. Submission does not establish a win (lines 67–75). Stripe sends `charge.dispute.created` on creation. The `Dispute` exposes `charge` and nullable `payment_intent`, with no direct invoice or subscription reference. Follow the linked subscription webhook procedure if you need to identify an associated subscription (lines 9–11, 101–103).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide already described uploading documents with purpose `dispute_evidence` and using file IDs, but gave no agent-specific submission procedure (lines 44–67). On December 29, 2026, it added an optional workflow for agents with command-line access. Use Stripe CLI 1.55.1 or later for each upload and Stripe MCP `stripe_api_write` to attach each ID to the most specific applicable field, using `uncategorized_file` if none applies. Check whether the user wants staging without sending (`submit=false`) or explicitly requests final submission (`submit=true`). These are newly documented instructions for that workflow, with no established API launch or general CLI requirement (lines 59–75).

The November 7 prose example `customer_email` became `customer_email_address` on December 29, matching the curl example on both dates. The combined 150,000-character text limit and catch-all guidance stayed the same (both captures, lines 51–65). Quoting the curl filter arguments changed only the examples. Both guides still select a dispute by unique ID after filtering by PaymentIntent or Charge and describe `charge.dispute.created`, nullable `payment_intent` and no direct invoice or subscription reference (November 7, lines 67–93, December 29, lines 77–103). The prevention link changed destination only (November 7, line 99, December 29, line 109).

Approved in the independent source review.

## S2982 · Respond to disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-responding.md` → `raw/stripe-disputes-responding-2026-12-29.md`.

**For Respond to disputes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, the business checks the dispute’s exact Dashboard deadline, usually 7–21 days depending on the card network. **Accept dispute** refunds the customer and permanently ends the option to send evidence. To recover funds, send evidence by the deadline even if the customer reports withdrawing the dispute. No response means automatic loss. An escalated inquiry needs a new response if challenged (lines 11–25, 51–57). Choose manual submission or Smart Disputes when offered. Smart Disputes requires the evidence level shown in the form and remains selectable with auto-respond off. If **Combined evidence** appears for a manual response, verify the single PNG, PDF or JPG yourself because Stripe doesn’t check completeness (lines 71–85). Stripe doesn’t automatically respond to Visa or Mastercard compliance disputes. If the Dashboard offers a form, explain compliance, add evidence, select both acknowledgments and confirm. Contesting adds a network fee refunded only if you win (lines 29–31, 87–99). The initial submission cannot be amended. **Under review** confirms dispatch to the issuer, whose decision can take up to three months. Stripe updates the Dashboard and emails the decision (lines 71, 83, 105).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

Both November 7 and December 29, 2026 describe a typical network-dependent 7–21-day window, automatic loss for missing it, one unamendable initial response and issuer review lasting up to three months (November lines 9, 99, 107, December lines 11, 71–83, 105). November’s **Counter dispute** form allowed at most one file per evidence type and specified a combined 4.5 MB limit for evidence files and a combined 19-page limit for Mastercard evidence. December’s **Respond to dispute** or **Resume dispute response** instructions distinguish manual submission from available Smart Disputes, which requires enough evidence to meet the form’s threshold even when selected with auto-respond off. Manual **Combined evidence**, when offered, takes one PNG, PDF or JPG without a completeness check (November lines 97–115, 130–134, December lines 55–59, 71–85). December explicitly makes acceptance irreversible and tells businesses seeking recovery to submit even after reported withdrawal (November lines 83–95, December lines 51–55). Both describe an extra compliance network fee refunded on a win. December adds the manual Dashboard acknowledgments for available compliance forms and omits November’s 500 USD or local-equivalent amount, detailed fee exceptions and file limits, without establishing that prices or limits changed (November lines 49–59, 99–103, 132–134, December lines 29–31, 61, 85–99). December’s Workflows example accepts newly created `needs_response` disputes below 15 USD. The business can adjust the amount and currency before publishing the workflow (November lines 22–29, December lines 63–67).

Approved in the independent source review.

## S2995 · Express Checkout Element

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-express-checkout-element.md` → `wiki/sources/source-stripe-express-checkout-element.md` → `raw/stripe-elements-express-checkout-element-2026-12-29.md`.

**For Express Checkout Element, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The web integrator registers the domain in sandbox and live mode, activates methods where required and checks `availablepaymentmethodschange` to determine which buttons the Express Checkout Element can display for the customer. Browser, currency and applicable customer setup requirements apply. Apple Pay and Google Pay `always` can allow display without prior wallet setup but cannot override an unsupported platform or currency (2026-12-29, lines 46–53 and 303–311). In an otherwise eligible webview, Link must be able to complete without a pop-up or the app must support Link pop-ups. Google Pay requires a pop-up-free flow and, on Android, host support for the Payment Request API. Apple Pay requires an eligible iOS webview. PayPal, Klarna and Amazon Pay are unsupported there. Provide another payment option if no wallets are available. The event reports display availability, without confirming payment (lines 85–96 and 316–377).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, the Express Checkout Element table marked Link unsupported in webviews. On 2026-12-29, it lists Link as supported when it can complete without a pop-up or the host app supports Link pop-ups. Both dates retain standard browser and method eligibility, the other five webview entries and the instruction to check `availablepaymentmethodschange` and offer another way to pay if no wallets are available (both lines 85–96 and 316–318). The December Checkout Sessions link moves from `/elements/express-checkout-element/accept-a-payment.md` to `/payments/checkout/express-checkout-element.md`, while Payment Intents moves from the former path with `?payment-ui=elements` to that path without the query (both lines 38–40). Both recommend Checkout Sessions with the Payment Element for most integrations. December removes a duplicate `createPaymentElement()` call from the HTML example and changes coding-agent CLI installation from global npm to an operating-system script followed by a new terminal (both lines 9–11). These navigation and example edits establish no new Express Checkout API requirement, and the webview table gives no rollout date.

Approved in the independent source review.

## S3118 · Test payouts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-global-payouts.md` → `wiki/sources/source-stripe-global-payouts-testing.md` → `raw/stripe-global-payouts-testing-2026-12-29.md`.

**For Test payouts, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The integrator enables Global Payouts separately in each sandbox, funds its financial account, creates a recipient and payout method with test credentials, then sends a simulated payout. Use the same sandbox’s secret key and objects. No real money moves or live account changes. The default unverified linked test bank account is sandbox-only, and pulling funds is US-only. The credit helper’s `accepted` response confirms acceptance only (December 29, 2026, lines 9–11, 29–45, 97–141). Only non-prepaid debit cards are supported. For UK Confirmation of Payee failure accounts such as `22222227` and `33333335`, acknowledge the unavailable result before sending. Australian failure account numbers do not affect the check. Both countries use exact test names and business types (lines 1412–1452). The crypto wallet public preview covers US businesses outside New York. API integrators check recipient capability and payout method eligibility, then use the specified network and wallet pair (lines 1656–1683). For risk tests, use an enabled method, complete required recipient verification and inspect the OutboundPayment directly or through `latest_payout.outbound_payment`. Pre-creation rejection creates no OutboundPayment. A review hold shows `processing` with `under_review`, approval resumes processing and rejection produces `failed` with `review_rejected`. Immediate reviews can finish before retrieval. Approximately 24-hour scenarios let you inspect the hold. Simulations do not predict live decisions (lines 1685–1711). Email on posting requires both communication preference and per-payout opt-in. Only sandbox users receive it, and other addresses do not prevent payout completion (lines 2058–2062).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026 Stripe specified a restricted live key. On December 29, 2026 it describes a limited-permission secret key and directs integrators to select **Money movement** → **Send payouts to recipients** or build a custom key, adding any missing permissions before creation. Both exclude full-access live keys and list Financial Accounts Read plus Recipient Configuration, Payout Methods, Outbound Payments and Payout Intents Write (November lines 15–21, December lines 15–23). Both require sandbox-scoped keys and objects, separate activation and funding before test payouts. Linked bank pulls remain US-only (November lines 9–11, 29–43, 120–139, December lines 9–11, 31–45, 122–141). The funding examples move from `2026-10-28.preview` to `2026-12-16.preview` and revise ID placeholders. Neither capture establishes a mandatory version upgrade. Both specify `ach` for USD and `fps` for GBP and confirm credit acceptance (November lines 64–118, December lines 66–120). December adds 12 country bank tables and US Visa debit tests for failure and return after sending. The existing Visa ending `5572` still requires test secret keys, and card support remains limited to non-prepaid debit cards (November lines 153–1267, December lines 155–1410, 1450–1465). For US account `000666666662`, December documents `processing` for OutboundPayments and OutboundTransfers where November said `pending`. PayoutIntents remain `processing` (November line 1229, December line 1374). December also adds simulated UK and Australian Confirmation of Payee checks, including acknowledgment before paying affected UK accounts with unavailable results, and network-specific crypto wallet tests for the US public preview excluding New York businesses. Wallet review examples use USDC on Base. The existing review outcomes and Brazilian recipient BRL Pix conditions remain unchanged (November lines 1252–1256, 1456–1484, 1803–1816, December lines 1412–1448, 1656–1711, 2032–2056). These additions document sandbox scenarios without establishing a live rollout.

Approved in the independent source review.

## S3167 · Status transitions and finalization

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-integration-workflow-transitions.md` → `raw/stripe-invoicing-integration-workflow-transitions-2026-12-29.md`.

**For Status transitions and finalization, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

You can finalize a draft invoice in the Dashboard or through the Finalize API. Stripe finalizes it automatically when you enable automatic collection. Finalization makes the invoice payable and `open`, and configured webhook endpoints receive `invoice.finalized`. Successful payment emits `invoice.paid` and moves the fully paid invoice to `paid`. A failed payment leaves an `open` or `uncollectible` invoice in its starting state (December 29, 2026, lines 20–35 and 48–56). With automatic collection, Stripe waits 1 hour after all listening webhooks successfully acknowledge `invoice.created` before attempting payment. Without a successful response within 72 hours, Stripe attempts to finalize and send the invoice, subject to a configurable longer grace period (lines 33–44). Stripe emails `send_invoice` invoices by default. Automatic charging, disabled automatic collection or turning off **Send finalized invoices to customers** suppresses email. The last setting applies to both manual and automatic finalization (lines 82–88). For asynchronous payments, retrieve the invoice and expand `payments.data.payment.payment_intent` to inspect the PaymentIntent’s `status`. In the guide’s 3DS flow, `requires_action` means the customer must authenticate to complete payment. You can enable Stripe reminders linking to the hosted invoice page (lines 94–100). To correct finalized customer details by voiding, duplicating and updating the replacement, first check that the invoice is `open` or `uncollectible`, has no `open` or `paid` payments and has had no payment applied. Partial payment can leave an invoice `open` while preventing edits and voiding. Use a credit note to reduce the remaining balance (December 29, 2026, Status transitions and finalization, lines 64–78, How invoicing works, lines 27 and 121, and Accept partial payments for invoices, lines 118–121 and 134).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide told integrations to use the invoice’s `payment_intent` and described `success` or `requires_action`. On December 29, 2026, it tells integrations to retrieve the invoice, expand `payments.data.payment.payment_intent` and check the PaymentIntent’s `status` for `succeeded` or `requires_action`. Both retain customer authentication for `requires_action` in the 3DS flow and optional Stripe reminders linking to the hosted invoice page (November 7 and December 29, lines 94–100). The Dashboard option changed in the text from **Email finalized invoices to customers** to **Send finalized invoices to customers**. Both captures retain default email for `send_invoice`, the exceptions for automatic charging and disabled automatic collection, and suppression on both manual and automatic finalization when the option is off (both dates, lines 82–88). The endpoint transitions, automatic collection timing and manual finalization example are unchanged (both dates, lines 18–44). The payment lookup change is an instruction in the guide. Neither capture specifies an API version or rollout date.

Approved in the independent source review.

## S3172 · Multi-currency customers

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-multi-currency-customers.md` → `raw/stripe-invoicing-multi-currency-customers-2026-12-29.md`.

**For Multi-currency customers, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Using Stripe’s Invoicing API, you can bill an existing customer in a currency different from their default. Create invoice items for one customer at a time with their ID, `amount` and `currency`, then explicitly set the invoice’s `currency`. The examples use `customer_account` for Accounts v2 or `customer` for Customers v1 and set `pending_invoice_items_behavior=include`. Only matching items are selected, up to 250 per invoice, with the remainder going to the next invoice (December 29, 2026, lines 9–11, 19–21 and 25–68). A CAD invoice ignores non-CAD invoice balance adjustments and amount-off coupons. Billing credit grants are separate. If you direct a CAD credit note to the customer’s balance, the next CAD invoice draws down that credit, while other currencies leave it untouched. Only Customers v1 balance retrieval is illustrated (lines 23 and 73–94). For subscriptions, changing prices cannot change currency. Cancel existing subscriptions before creating one in another currency because the customer cannot have active subscriptions in different currencies (line 13).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the customer definition mentioned Customer objects, and the CAD warning excluded credit balances in other currencies. On December 29, 2026, the definition also mentioned some v2 Account objects, and the warning identified customer credit balance as invoice balance adjustments distinct from billing credit grants. Both dates exclude non-CAD amount-off coupons from CAD invoices (both captures, lines 11 and 23). Both already showed Accounts v2 and Customers v1. The revised Accounts v2 ID placeholder and quotation marks around the credit note’s `invoice` argument are example edits, with no documented change to the API fields (both, lines 25–42, 47–68 and 75–82). Both guides direct you to create items for one customer at a time, require explicit invoice `currency` to select matching items and carry pending items beyond 250 to the next invoice. Both require cancellation before creating a subscription in another currency because changing prices cannot switch currency and active subscriptions cannot span currencies for that customer (both, lines 13, 19–21 and 45).

Approved in the independent source review.

## S3174 · How invoicing works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-overview.md` → `raw/stripe-invoicing-overview-2026-12-29.md`.

**For How invoicing works, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

You can manage one-off and subscription-generated invoices through the Dashboard or Invoices API. Stripe finalizes a `draft` invoice as `open`, then waits for customer payment or attempts to charge the customer’s default payment method. Full payment moves it to `paid`. Failed or partial payment leaves it `open`. You can return a paid invoice to `open` by unapplying payments (How invoicing works, December 29, 2026, lines 9–15, 23–29, 82). An open invoice with `open` or `paid` payments cannot be edited or voided. After applying a payment, use a credit note to reduce the remaining balance (Accept partial payments for invoices, December 29, 2026, lines 118–121, 134). With webhooks configured, `invoice.paid` reports the status transition. Only `invoice.payment_succeeded` requires a successful invoice-related PaymentIntent. Trial or free subscriptions, customer credit, below-minimum amounts and payments recorded out of band can produce `invoice.paid` alone (How invoicing works, December 29, 2026, lines 90–103).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the lifecycle and table allowed you to reopen a paid invoice by unapplying payments, but Paid invoices said its status could never change (lines 29, 46–47, 88). On December 29, 2026, Paid invoices explicitly allows that same exception (lines 29, 41, 82). The clarification resolves the earlier conflict without establishing a new capability or requirement. Both captures say the invoice remains `open` if payment fails or the invoice is only partially paid. They show the same Pay API example (November 7, lines 25–27, 96–101 and December 29, lines 25–27, 90–95).

Approved in the independent source review.

## S3175 · Accept partial payments for invoices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-partial-payments.md` → `raw/stripe-invoicing-partial-payments-2026-12-29.md`.

**For Accept partial payments for invoices, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, you can charge a customer with a saved payment method on an `open` Dashboard invoice up to the remaining balance. Your API integration can create a separate PaymentIntent up to `amount_remaining`, matching the invoice’s `currency` and `customer_account` for Accounts v2 or `customer` for Customers v1. You can update only certain properties of the default PaymentIntent and can’t change its amount or other monetary values. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview version in their code (lines 15–31, 39–56). Return the separate intent’s `client_secret` to the frontend, attach the intent and confirm it. Attachment creates an `InvoicePayment`. Stripe updates `amount_paid` and `amount_remaining` on success, immediately if the attached intent already succeeded (lines 41, 56, 67–90). For active subscriptions, partial payments are supported on invoices Stripe sends after finalization with `send_invoice`. Partial payments on `charge_automatically` subscription invoices are unsupported outside a private preview for which you can request access. Partial payment leaves invoice and subscription status unchanged despite the portal’s `partially paid` display. A fully paid subscription invoice has `amount_remaining=0` and `status=paid` (lines 94–110, 121, 129). An `open` or `paid` payment blocks editing and voiding. An `open` payment also blocks marking the invoice uncollectible. After payment, reduce the balance with a credit note and allocate excess to refunds, customer balance credit, credit outside Stripe, or a combination (lines 118–119, 134–135, 159–161). To prevent overpayment when multiple payments are `open`, cancel unnecessary non-default payments by canceling their associated PaymentIntents. This changes those payments to `canceled`. Stripe credits any overpayment to the customer’s balance (lines 123, 143–145). Hosted Invoice Page partial payments require enabling the option in Dashboard Invoice settings. The Stripe Connector for NetSuite doesn’t support partial payments (lines 175–176).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide said the default PaymentIntent couldn’t be edited directly. On December 29, 2026, it permits updates to certain properties but prohibits changing the amount or other monetary values. Both describe a separate PaymentIntent for partial payments (both dates, lines 25–27). December adds Global Payouts to Connect in the Accounts v2 general availability wording. Other Stripe users remain in public preview and participants must specify a preview version. Customer-configured Accounts remain a recommendation for most use cases. Only example identifiers changed at lines 48 and 74. Both captures require matching `currency` and either `customer_account` for Accounts v2 or `customer` for Customers v1, cap the amount at `amount_remaining` and credit the payment on success or immediately if it already succeeded when attached (both dates, lines 31–39, 48–54, 74, 83–90). Both retain partial-payment eligibility for active subscriptions with `send_invoice` after finalization. Partial payments on `charge_automatically` subscription invoices remain unsupported outside a private preview for which readers can request access. Both retain the full-payment test of `amount_remaining=0` and `status=paid` (both dates, lines 94–110). November said subscription invoice status wouldn’t change after a payment, despite its full-payment rule. December clarifies that partial payment leaves invoice and subscription status unchanged and full payment moves the invoice to `paid` (both dates, lines 87–88, 110, 121). November suggested limited edits or replacing and voiding a partially paid invoice. December directs readers to issue a credit note and prohibits editing or voiding after payment. Both block editing and voiding with `open` or `paid` payments and marking an invoice uncollectible with `open` payments (both dates, lines 118–119, 134–135). November required refunding credit above the remaining balance. December requires allocating that `post_payment_amount` to refunds, customer balance credit (`credit_amount`), credit outside Stripe (`out_of_band_amount`), or a combination. `pre_payment_amount` still reduces the outstanding balance (both dates, lines 159–161). The captures establish documentation changes without establishing rollout dates.

Approved in the independent source review.

## S3181 · Send customer emails

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-send-email.md` → `raw/stripe-invoicing-send-email-2026-12-29.md`.

**For Send customer emails, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

You configure Stripe’s customer notifications in the Dashboard. For a one-off reminder, select **Send invoice** on the customer’s invoice or call `POST /v1/invoices/{id}/send`. The API reminder requires `collection_method=send_invoice` and that collection method requires `days_until_due` or `due_date`. Stripe emails the customer so they can initiate payment. API invoice creation defaults to `charge_automatically`, which charges the payment method on file and prevents use of Send. An email does not establish payment completion (December 29, 2026, lines 48–51, 69–76 and 86–97).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide recommended Send for one-off API reminders without specifying which invoices qualified. It described `charge_automatically` as the API default (lines 86–95). On December 29, 2026, it ties that default to invoice creation and explicitly limits Send to `send_invoice` invoices, excluding automatic charges (lines 86–95). Both captures use the same curl example and require `days_until_due` or `due_date` for `send_invoice` so the customer can initiate payment (lines 88–95 in both). The revised instructions establish a documentation clarification, with no evidence of when enforcement began.

Approved in the independent source review.

## S3183 · Account tax IDs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-taxes-account-tax-ids.md` → `raw/stripe-invoicing-taxes-account-tax-ids-2026-12-29.md`.

**For Account tax IDs, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

You can store up to 100 tax IDs on your Stripe account through the Dashboard or API. To replace a saved ID, delete it and create another because its country and ID are immutable. Account and customer IDs appear in invoice and credit note PDF headers (December 29, 2026, lines 11–40). Before finalization, you can select IDs manually in the Invoice Editor or through the API. Explicit `account_tax_ids` on an invoice, subscription, Payment Link or Checkout Session take priority over automatic display and account defaults. Automatic display requires the taxable-location setting and `automatic_tax[enabled]=true` on the invoice. It is unavailable in the Invoice Editor. At finalization Stripe uses matching taxable-location IDs or, if none match, head office IDs. You can no longer change the invoice’s account IDs afterward (lines 19, 68–96). For Accounts v2 and Customers v1, the API accepts a list of up to 100 saved Tax ID object IDs when creating invoices, subscriptions or subscription schedules. The invoice creation examples use `customer_account` and `customer` respectively (lines 100–148).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe directed Dashboard users to **Tax** and **Set as default**. On December 29, 2026, it directs them to **General** → **Invoice tax information** and **Add to defaults**, then **Save**. The row shows a **Default** badge (November lines 31–34, 60–68, December lines 31–34, 60–64). Uzbekistan `uz_tin` changed from **No** to **Yes** for calculation impact, while `uz_vat` remained **Yes**. Both captures say Stripe Tax won’t apply tax when an applicable ID is provided, in line with relevant laws. The captures establish no rollout date (November lines 319–327, December lines 311–319). Both retain saved-ID immutability, the finalization cutoff, manual priority, the automatic-tax prerequisite, the Invoice Editor exception and the head office fallback (November lines 19–23, 72–101, December lines 19–23, 68–96). Changes to the deletion and Accounts v2 example placeholders leave the API parameters and the requirement to pass up to 100 Tax ID object IDs as a list unchanged for Accounts v2 and Customers v1 creation requests that specify IDs (November lines 54, 110–156, December lines 54, 102–148).

Approved in the independent source review.

## S3184 · Use tax amounts from unsupported systems with Stripe Billing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-taxes-manual-tax-amounts.md` → `raw/stripe-invoicing-taxes-manual-tax-amounts-2026-12-29.md`.

**For Use tax amounts from unsupported systems with Stripe Billing, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

If your third-party tax engine lacks a supported Stripe App Marketplace app, use the Stripe Billing API to create an invoice for a customer, attach an invoice item and update the resulting invoice line item with `tax_amounts` and `tax_rate_data`. Finalize after updating all applicable lines. Tax amounts then become fixed (December 29, 2026, lines 9–40, 58, 86–93). Stripe uses the supplied tax `amount`, returns tax amounts in `taxes` and does not check the displayed taxable amount or rate against the tax. You cannot mix manual amounts with a default invoice rate or a rate on any line. Review manual amounts after amount, discount or price changes because they persist until edited (lines 58–84, 169–181). Stripe creates or reuses display rates. Credit Note Create is the exception allowing their direct use on invoice or payment-related endpoints, and a credit note line for a manually taxed invoice line requires `tax_amounts` (lines 97–99, 141–160, 185).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026 the guide said to read `tax_amounts` from the invoice line item. Its examples showed different rate IDs despite the reuse claim and returned tax and taxable amounts of 10 and 100 for a second request specifying 50 and 500 (lines 58–77, 97–104, 117–137). On December 29, 2026 the guide says to read `taxes`, with the rate ID at `taxes[].tax_rate_details.tax_rate`. Both examples now show the same ID and the second response matches 50 and 500 (lines 58–79, 99–105, 119–141). Both captures require `tax_amounts` with `tax_rate_data` on invoice lines before finalization, use the supplied tax amount without checking rendering data for consistency, prohibit mixing manual amounts with invoice or line rates, and require `tax_amounts` when crediting a manually taxed line. Credit Note Create remains the generated-rate exception (November lines 27–40, 58, 82–97, 137–145, 169–181 and December lines 27–40, 58, 84–99, 141–149, 173–185). The corrected examples and revised response guidance establish no rollout date or API version change.

Approved in the independent source review.

## S3185 · Tax rates and IDs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-taxes-tax-rates.md` → `raw/stripe-invoicing-taxes-tax-rates-2026-12-29.md`.

**For Tax rates and IDs, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

When creating a draft invoice in the Dashboard or creating or modifying its items through the API, you can assign previously created tax rates for tax calculation. Stripe recommends assigning tax rates to individual invoice items. Each line item can have up to ten tax rates. You can set up to ten defaults per invoice, which apply to all lines unless overridden by item-level rates. In the Dashboard, add an item before assigning a default. The API uses `tax_rates` on items and `default_tax_rates` on invoices. The curl examples show updates to existing IDs (December 29, 2026, lines 7–35 and 41–58). Use the `InvoiceLineItem` ID or, when `parent.type` is `invoice_item_details`, its `parent.invoice_item_details.invoice_item` value. For API version `2018-05-21` and earlier, the guide requires `unique_line_item_id` instead of the line’s `id` and also directs you to pass an `id` starting with `sli_`, without explaining how the two instructions fit together (lines 37–39).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The API guidance for identifying a draft invoice line changed. On November 7, 2026, line 37 directed API users to the line `id` for `type=subscription` or `type=invoiceitem`, with `invoice_item` also allowed for `type=invoiceitem`. On December 29, 2026, line 37 specifies the `InvoiceLineItem` ID and allows `parent.invoice_item_details.invoice_item` when `parent.type` is `invoice_item_details`. This is a change to the written instructions. Neither capture dates an API rollout. Both retain the direction for API version `2018-05-21` and earlier to pass `unique_line_item_id` instead of the line’s `id` and an `id` starting with `sli_`, without clarifying how to combine them (both line 39). Both allow up to ten rates per line and ten defaults per invoice, with item rates overriding defaults. The `tax_rates` and `default_tax_rates` curl examples are unchanged (both captures, lines 20, 28–35, 43 and 51–58).

Approved in the independent source review.

## S3190 · Issuing for agents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-agents.md` → `raw/stripe-issuing-agents-2026-12-29.md`.

**For Issuing for agents, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, businesses and platforms request preview access by email. A business can give its agent a virtual card with per-agent controls. On a platform, cardholders configure controls for agents spending on behalf of businesses or consumers, and the platform retains transaction visibility. An agent can use a Visa or Mastercard agentic network token or single-use card details in a browser, or a card-derived Shared Payment Token for protocols such as MPP or UCP. Single-use cards invalidate after use. Asking an agent to create cardholders or cards through Stripe MCP requires account access to Issuing create methods (lines 11–38, 46–61).

You own the authorization integration. Set card or cardholder limits per authorization or over fixed intervals. Date-based periods begin at midnight UTC, weekly on Sundays and monthly on the first. Airlines and hotels are an example for travel bookings. Advanced fraud signals require Dashboard opt-in. Respond to `issuing_authorization.request` within 2 seconds or Stripe approves or declines using Dashboard Issuing timeout settings or configured Autopilot (lines 53–57, 65–95). For budgets, subscribe to `issuing_authorization.created` and count only `approved=true`, even though the sample omits that field. Use `issuing_transaction.created` and order metadata to reconcile settled charges. Settlement usually takes 1–2 days after authorization (lines 203–222, 233–255). An agent can flag a difference exceeding your threshold and initiate a dispute. You must submit it for network delivery within 110 days of clearing or it expires. Track submitted disputes through `issuing_dispute.updated` and notify the cardholder when resolved and funds recovered. The illustrated win is no guarantee (lines 266–322).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, own-business applicants used the Dashboard and platforms contacted Stripe. On December 29, 2026, both are directed to request preview access by email. Both captures describe card-backed credentials, single-use cards, programmatic Shared Payment Tokens and account-dependent MCP creation. December explicitly places Visa and Mastercard agentic network tokens alongside single-use card details under browser checkout. This documents the route without establishing a launch (November lines 17–32, 40–41, 47, 57–58. December lines 11–38, 46–47, 53, 61).

November described per-transaction or rolling limits. December specifies per-authorization or fixed daily, weekly, monthly, yearly or all-time limits, with date-based boundaries at midnight UTC, Sundays for weeks and the first for months. Both examples already used `monthly` and `per_authorization`, and the travel merchant categories remain illustrative. The 2-second response window remains, but December replaces November’s card-default fallback with Dashboard Issuing timeout settings or configured Autopilot (November lines 64–85, 92. December lines 67–88, 95).

November described `issuing_authorization.created` as capturing approvals. December explicitly includes declines and directs you to count only `approved=true` despite the unchanged sample omitting the field. Both use `issuing_transaction.created` for settlement reconciliation (November lines 200–219, 230–252. December lines 203–222, 233–255). Both illustrate a 1,700-unit difference. December replaces the mixed `canceled` and `incorrect_amount` example with `amount=1700` and `no_valid_authorization` for a USD 17 overcharge. That example does not prescribe a universal reason. Where November went straight to monitoring, December explicitly requires submission for network delivery within 110 days of clearing or the dispute expires. Both illustrate a won update, without guaranteeing recovery (November lines 272–312. December lines 275–322).

Approved in the independent source review.

## S3191 · Create Issuing cards with Stripe MCP

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-agents-mcp.md` → `raw/stripe-issuing-agents-mcp-2026-12-29.md`.

**For Create Issuing cards with Stripe MCP, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

With an eligible Stripe account and access to Issuing and its MCP create methods, you can ask an agent to create a physical or virtual card for an existing cardholder using `stripe_api_write` with `Issuing Cards: Write`. If a new cardholder is needed, first grant `Issuing Cardholders: Write` and supply required information, including genuine terms acceptance where applicable. Enable tool approval to review writes before execution, configure task-specific spend controls and review the card request before activation. After issuance, choose a supported payment path and configure spend controls. Issuance neither automatically approves purchases nor replaces your real-time authorization integration. Read methods have separate access requirements (December 29, 2026 lines 9–11, 191–212).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe directed readers to choose a payment path and configure spend controls before allowing agent purchases. On December 29, 2026, it explicitly directs readers to do both after issuance (both captures line 11). November described OAuth consent without stating a lifetime. December specifies that refreshing cannot extend a session beyond 14 days from initial authorization and instructs users to reconnect and reauthorize at expiry (November lines 135–140, December lines 151–160). December adds `codex mcp login stripe` for OAuth without an API key and clarifies that the agent key alternative uses `bearer_token_env_var` in `~/.codex/config.toml` with the shell variable set before startup and no OAuth login. The TOML example is unchanged. Muse setup is newly documented, which does not establish a launch date (November lines 71–90, 116–120, December lines 71–95, 122–136). Both captures require Issuing eligibility and the corresponding Cardholder or Card write permission, retain applicable terms acceptance and request review, and leave purchase approval to the separate authorization flow (November lines 169–192, December lines 189–212).

Approved in the independent source review.

## S3195 · Holds for reserves and fees

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-bridge-stablecoin-cards-hold-details.md` → `raw/stripe-issuing-bridge-stablecoin-cards-hold-details-2026-12-29.md`.

**For Holds for reserves and fees, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe withdraws the network amount, applicable reserves and estimated program fees from the stablecoin-backed cardholder’s wallet at authorization. Issuing merchants can contact Stripe support to configure fees. Use any preview API version to inspect `hold_amount` and `hold_amount_details` in `pending_request` on `issuing_authorization.request` or in `request_history` on the Authorization and its created and updated events (December 29, 2026, lines 9–25 and 90–100). The 20% eating-place, restaurant and drinking-place reserve is US-cardholder-only. Taxis, limousines and car and truck rentals have separate 20% reserves. For MCC 5542, Stripe may top up the fuel status check to the network-required amount. The 100 USD fuel hold is an example (lines 58–86). Partial reversals return the percentage on the reversed amount, while full reversals also refund the fixed fee. At settlement, reconcile immutable `FeeEntry` records based on the captured amount, one per applied rule unless that fee rounds down to 0.00 USD. Filter `incurred_by` by Issuing Transaction ID and set `Stripe-Context` to the account holding the cardholder (lines 102 and 115–134).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described one immutable `FeeEntry` per applied fee rule per settled stablecoin-backed card transaction, calculated from the captured amount, without specifying what happens when a fee rounds to zero (lines 115–122). On December 29, 2026, Stripe retained that basis and explicitly said it creates no entry for a fee that rounds down to 0.00 USD (lines 115–124). Both dates require a preview API version for hold details and retain the US-cardholder restriction on the 20% restaurant reserve and the conditional fuel status-check top-up (both captures, lines 18 and 58–86). The FeeEntry link changed from `2026-08-26.preview` to `preview`, and the example changed `ISSUING_TRANSACTION_IPI_ID` to `TRANSACTION_ID`. Both still use the Issuing Transaction ID for `incurred_by`, the account holding the cardholder for `Stripe-Context` and `2026-08-26.preview` in the sample request (November lines 115 and 124–132, December lines 115 and 126–134). These edits establish no migration requirement or rollout date.

Approved in the independent source review.

## S3208 · PIN management

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-cards-pin-management.md` → `raw/stripe-issuing-cards-pin-management-2026-12-29.md`.

**For PIN management, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Use the Stripe Issuing Cards API to optionally preset or change a card’s PIN through `pin.encrypted_number`. Neither response returns the PIN. Stripe otherwise generates a random initial PIN for physical and virtual cards. Replacements do not inherit the old PIN, and sandbox PINs remain `0000` regardless of change requests (December 29, 2026, lines 11–30, 66–74). Stripe recommends encrypting on the client and fetching its public key for every PIN operation. All Issuing users can display the PIN through Stripe.js Issuing Elements in a Stripe-hosted iframe (lines 34–59, 94–105). Outside sandboxes, API changes apply immediately online. When the cardholder uses the physical card in an offline PIN region after an API PIN change, they must first complete a successful transaction with the previous PIN to update the chip. A cardholder who knows the current PIN can update both PINs immediately at a supported ATM. France and Spain require API changes. Contact Issuing support for unlisted countries (lines 78–80, 160–173).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the generally online country group included `NE` (lines 180–195). On December 29, 2026, it included `NL` instead (line 171). Both rows say API changes apply immediately online and ATMs generally support immediate changes for both verification methods, without guaranteeing individual ATM support. The captures establish no rollout or withdrawal. Both guides keep sandbox PINs at `0000` regardless of change requests, require cardholders to know the current PIN for ATM changes and list France and Spain as API-only. In both guides, when a cardholder uses the physical card in an offline PIN region after an API PIN change, they must first complete a successful transaction with the previous PIN to update the chip (November 7, lines 11, 78, 160–179, December 29, lines 11, 78, 160–170). The virtual USD Create Card example changed quoting and formatting, and `Encrypting PINs` became `Encrypt PINs`. Both captures retain optional initial PIN selection, the encrypted `pin.encrypted_number` field and the same client-side encryption and fresh-key recommendations (both dates, lines 15–25, 70–74, 92–105).

Approved in the independent source review.

## S3210 · Virtual cards with Issuing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-cards-virtual.md` → `raw/stripe-issuing-cards-virtual-2026-12-29.md`.

**For Virtual cards with Issuing, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide tells you to create a virtual card in the Dashboard or call Issuing Cards Create with `type=virtual`. It describes immediate generation and availability for use after creation and separately links to cardholder setup and activation (lines 11–15). To show details to cardholders without routing them through your servers, use Issuing Elements. For API access, explicitly expand `number` and `cvc` on `Retrieve a card` only. Live access is limited to virtual cards, with physical-card retrieval allowed only in sandboxes. Encrypt API results and Dashboard exports or use a password manager (lines 17–31). Own-use generation does not require PCI-DSS compliance for Issuing activity. Generating cards for users may make you a Service Provider, who must comply. Stripe payment acceptance adds separate obligations (lines 34–38).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 directed developers to the Cardholders API for virtual card creation (line 13). December 29, 2026 directs them to Issuing Cards Create and explicitly says to set `type` to `virtual` (line 13). Both describe Dashboard creation, separate activation guidance and immediate generation and availability after creation (lines 13–15). Only the retrieval example’s ID placeholder changed from `ISSUINGCARD_ID` to `CARD_ID`. Both require explicit expansion of `number` and `cvc` on `Retrieve a card`, limit live access to virtual cards and allow physical-card retrieval only in sandboxes (lines 25–31). Both distinguish own-use Issuing activity from possible Service Provider status when generating cards for users. Service Providers must comply with PCI-DSS, and Stripe payment acceptance adds obligations (lines 36–38). The edits establish revised documentation, not a product rollout.

Approved in the independent source review.

## S3217 · Set up an Issuing and Connect integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-connect-v2.md` → `raw/stripe-issuing-connect-v2-2026-12-29.md`.

**For Set up an Issuing and Connect integration, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 Accounts v2 Connect guide, the platform calls Stripe on behalf of each business’s connected account. It must collect requirements, bear loss liability and use accounts without a Stripe-hosted Dashboard. Replace incompatible accounts. Use `card_creator` and request `recipient` with `stripe_balance.stripe_transfers`. GB `commercial.stripe.charge_card` activation is limited to `private_corporation`, `public_corporation` and `incorporated_non_profit`, excluding partnerships. The example GB individual has restricted capabilities. Sandbox accounts cannot transact with real money or be used live (lines 9–13, 23–46, 59–61, 105–160, 183). Create a program in connected-account context using the appropriate `platform_program`. Stripe automatically requests the necessary capability. Requesting it directly does not create the required program. The user supplies the required information, the platform collects it and Stripe activates the capability when it verifies fulfillment. Account creation or a status-change webhook alone does not establish activation (lines 166–187, 224, 325–339, 477–495). If identity remains unverified and the capability still isn’t `active` 29 days after the account supplies all required information and accepts Issuing terms, the platform must email the account. Stripe separately generates a notice and clears acceptance after 29 days live or 1 hour in a sandbox. Reapplication requires updated business information and renewed acceptance (lines 450–461).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7 and December 29, 2026 both require a connected account per business without a Stripe-hosted Dashboard, platform responsibility for collection and losses, and `recipient` with `stripe_balance.stripe_transfers` alongside Issuing’s `card_creator`. Both require replacing incompatible accounts and limit GB charge card activation to `private_corporation`, `public_corporation` or `incorporated_non_profit`, excluding partnerships. The UK prepaid table changed from `configuration.card_creator.capabilities.commercial.prepaid_card.stripe` to `configuration.card_creator.capabilities.commercial.stripe.prepaid_card` (both dates, lines 23–46, 183). November’s Create prose claimed `storer` confirmation. December explains that the applied `merchant` configuration returns null because `include` selects only `card_creator` and `recipient`. Both non-live examples show restricted capabilities. Accounts examples retain `2025-09-30.preview`. The v1 Programs example changes from `2026-10-28.preview` to `2026-12-16.preview`, retaining `issuing_program_beta=v2`. Identifier and ordering edits establish no new requirement. Program creation still requests the capability automatically, while a direct request still creates no program (both dates, lines 48–61, 105–160, 168–179, 187–204). Both say Stripe activates capabilities after verification and overdue requirements cause restriction. For an already active capability missing a new deadline, November separately said `inactive`. December now consistently says `restricted` with `requirements_past_due` until satisfied (both dates, lines 325–337, 442). For failed initial identity verification, November described an `inactive` capability and tested account inactivity for the platform’s email. December requires that email if the capability still isn’t `active` 29 days after all required information and Issuing terms acceptance complete the application. Stripe’s separate notice and acceptance reset remain at 29 days live or 1 hour in a sandbox. For terms violations, December replaces November’s `inactive` status with disabling `card_creator`, retaining card deactivation and account notification (both dates, lines 450–465).

Approved in the independent source review.

## S3218 · Connected accounts, cardholders, and cards

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-connect-cardholders-and-cards.md` → `raw/stripe-issuing-connect-cardholders-and-cards-2026-12-29.md`.

**For Connected accounts, cardholders, and cards, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs the Connect platform to pass the connected account’s ID in `Stripe-Account`, create a Cardholder, then issue a physical or virtual Card using the Cardholder ID, supported currency and type. Digital wallets require a valid phone number or email, even though the example supplies both. This guide makes both optional for physical cards, which require a shipping address. P.O. boxes, highway contract boxes and private mailboxes are permitted for shipping only, not Cardholder billing (lines 23–40 and 67–84). Stripe returns each created object and sends `issuing_cardholder.created` or `issuing_card.created` respectively (lines 55 and 87). An `active` Cardholder is enabled by default, but Stripe screening can still block authorizations. Setting the Cardholder to `inactive` declines all attached-card authorizations with `cardholder_inactive` (lines 59–63). A Card defaults to `inactive` if status is omitted and must be activated for new approvals. Deactivation is reversible and cancellation is permanent. Either blocks new approvals, though the platform can still approve authorizations opened before the change (lines 91–119).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe’s Connect guide required both `phone_number` and `email` for digital wallets. On December 29, 2026, it required a valid phone number or email, with each required if the other is missing. Both dates made the contacts optional for physical cards and showed both in the creation example (both captures, lines 23–32 and 39–40). December fixed the Cardholder list link to point to Cardholders instead of Cards. The platform still passes the connected account’s ID in `Stripe-Account` and calls `/v1/issuing/cardholders`. Renamed ID placeholders changed only the examples (both captures, lines 25, 81–82, 130–135 and 396–402). Both dates retained the Cardholder’s `active` default subject to screening, the Card’s `inactive` default when status is omitted, and the distinction between blocked new approvals and possible approval of previously opened authorizations after reversible deactivation or permanent cancellation (both captures, lines 59–63, 91–93, 106 and 119).

Approved in the independent source review.

## S3219 · Cardholder controls

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-connect-cardholders-controls.md` → `raw/stripe-issuing-connect-cardholders-controls-2026-12-29.md`.

**For Cardholder controls, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe screens Cardholders. Your Issuing and Connect integration must handle errors for first name, last name, date of birth and billing address. Street address and expanded name rules apply to Cardholders created or updated after October 31, 2024 (December 29, 2026, lines 9–15). If a name or date-of-birth error says Stripe will decide and update `disabled_reason`, take no immediate action and wait for `issuing_cardholder.updated` with the decision and next steps before retrying. If the error instead requests information, check `requirements.past_due`, collect the details from the cardholder and submit them through Update Cardholder before the Cardholder can approve authorizations (lines 17–33). Verify rejected names with the customer and contact Stripe if correct. Use the individual’s name unless an exception applies, checking with Stripe for sole proprietors or special use cases. Verify a physical billing address with the cardholder. A PO box is allowed for shipping only, and `issuing_cardholder.updated` can report later address invalidation (lines 35–60). Default `active` means the platform enabled the Cardholder, but screening can still block authorizations. Setting `inactive` declines all attached-card authorizations with `cardholder_inactive` (lines 68–74).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

For Issuing and Connect, the November 7, 2026 guide directed readers to `cardholder.updated` linked to `requirements.past_due` for both Stripe’s review decision and a billing address found invalid after initial validation (lines 24, 60). The December 29, 2026 guide directs readers to `issuing_cardholder.updated` linked to Event Types in both cases (lines 24, 60). This corrects the documented webhook reference without establishing a runtime change. Both captures require handling screening errors and retain the October 31, 2024 cutoff for expanded name and street address rules (lines 9–15). Both tell you to wait for the decision event before retrying a name or date-of-birth update pending Stripe’s decision, but to collect and submit the Cardholder’s `requirements.past_due` details through Update Cardholder when requested (lines 21–33). The sandbox test also stayed the same. `123 Fake Street` in `billing[address][line1]` triggers undeliverable and other values yield deliverable in sandboxes (both captures, lines 62–66).

Approved in the independent source review.

## S3221 · Fund Issuing balances with Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-connect-funding.md` → `raw/stripe-issuing-connect-funding-2026-12-29.md`.

**For Fund Issuing balances with Connect, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The 2026-12-29 guide directs the Connect platform to fund the connected account’s separate Issuing balance before card use. US pull funding is the default and is unavailable in the EU and UK. Verify the user’s bank account, obtain ACH debit authorization, retain offline acceptance evidence locally with a contact email for Stripe, and store the connected account’s `Source` tokens locally because they cannot be retrieved or listed programmatically. The microdeposit example verifies two amounts before the platform submits `source` and `destination_balance=issuing`. Transfers can take up to five business days (lines 9–46, 78–105). For push funding, the platform obtains reusable instructions for the connected account and the sender initiates a bank transfer. US push is in beta with private-preview instructions and wires from US banks only. Euro and UK API access requires an activated Euro-area or UK account. Funds become available in the Issuing balance in the specified currency when the designated bank account receives them. SEPA takes about a day and lists a maximum of 999,999,999.99 EUR (lines 108–132, 209–235, 310–336). Each sandbox `Fund` call adds a new simulated transfer to the test balance using a positive minor-unit integer and currency. The US preview test section says client libraries are unsupported (lines 164–177, 267–278, 366–377). Issuing customers need private-beta access to transfer up to the connected account’s available Stripe balance from Payments. The guide gives instant 24×7 US transfers and one business day in the UK and euro area. Pending funds remain unavailable. Retrieve `issuing.available` with the connected account ID or request payout to its external bank using `source_balance=issuing` (lines 409–472).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, all three push sections described immediate credit to the Stripe Account balance on bank receipt and listed a SEPA maximum of 999,999,999.99 GBP for EUR transfers. On 2026-12-29, they explicitly identify the Issuing balance as the destination for the top-up and specified currency, and correct the maximum to 999,999,999.99 EUR. The receipt trigger, reusable instructions per currency and SEPA estimate of about a day remain unchanged (both captures, lines 110–116, 211–217, 312–318). Both dates retain the US pull default, EU and UK pull exclusion, US push beta and private-preview instructions, US-bank-only wire restriction and activated Euro-area or UK account condition for the regional API (lines 15–20, 114–120, 223, 324). Both still require local `Source` token storage because programmatic retrieval and listing are unavailable (line 46). Revised curl quoting and account ID placeholders do not change the connected-account requirement, Payments-to-Issuing direction, private-beta restriction, available-balance cap or pending-funds exclusion (2026-11-07 lines 409–433 and 2026-12-29 lines 409–431). The captures establish documentation changes without establishing a product rollout.

Approved in the independent source review.

## S3222 · Inactive connected accounts offboarding

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-connect-inactive-accounts-management.md` → `raw/stripe-issuing-connect-inactive-accounts-management-2026-12-29.md`.

**For Inactive connected accounts offboarding, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe disables Issuing globally at the connected-account level only when all cards and cardholders are inactive and no card transactions have been authorized for 395 days. Accounts with additional capabilities must also have no payments or Treasury for platforms transactions in that period and a financial account balance of 9.99 or less in the applicable currency. There is no individual card or cardholder inactivity process (December 29, 2026, lines 9, 15 and 36). Platforms can alert users after receiving `capability.updated` or `account.updated` with `card_issuing.activity` in the requirements hash, 30 days before loss of access in the US or 60 days in the UK and Europe. Qualifying Issuing activity can prevent closure. Otherwise Stripe marks `card_issuing` as `inactive`, declines all associated card authorizations and leaves other capabilities unaffected. To reactivate Issuing, the platform must collect the account’s acceptance of the Issuing terms again and submit the new acceptance date and IP address in Accounts API `settings.card_issuing.tos_acceptance`. Previously created cards become active again upon reactivation (lines 19–25).

PASS · Q1 concerns the connected account’s Issuing capability. Stripe disables it globally when all cards and cardholders are inactive and no card transactions have been authorized for 395 days. Accounts with additional capabilities must also have no payments or Treasury for platforms transactions during that period and a financial account balance of 9.99 or less in the applicable currency. There is no individual inactivity process. Platforms can use either documented webhook to warn users 30 days in advance in the US or 60 days in the UK and Europe. Qualifying Issuing activity can prevent closure. When Stripe marks `card_issuing` as `inactive`, all associated card authorizations decline and other capabilities remain unaffected. The platform collects renewed Issuing terms acceptance from the account and submits the new date and IP address through `settings.card_issuing.tos_acceptance`. Existing cards become active again upon reactivation. December 29, 2026, lines 9, 15, 19–25 and 36 support these findings.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The November 7, 2026 guide directed platforms to collect the connected account’s Terms of Service acceptance again and submit the new date and IP address in Accounts API `tos_acceptance` (line 25). The December 29, 2026 guide specifically calls for renewed acceptance of the Issuing terms and submission through `settings.card_issuing.tos_acceptance` (line 25). This changes the reactivation instruction itself, not an example. Both captures retain the account-wide requirement that all cards and cardholders be inactive, the 395-day absence of authorized card transactions and, for accounts with additional capabilities, no payments or Treasury for platforms transactions during that period and a financial account balance of 9.99 or less in the applicable currency. Both retain the 30-day US and 60-day UK and Europe warning periods, prevention through qualifying Issuing activity, declines on all associated cards while Issuing is inactive, unaffected other capabilities and restoration of existing cards upon reactivation (both dates, lines 15–25 and 36).

PASS · Q2 concerns the Accounts API instruction for reactivating Issuing. November 7, 2026, line 25 directs the platform to collect fresh Terms of Service acceptance and submit the date and IP address through `tos_acceptance`. December 29, 2026, line 25 specifies the Issuing terms of service and changes the field to `settings.card_issuing.tos_acceptance`. This is a substantive instruction change. Neither capture presents it as an example. Both captures retain the same inactivity criteria, regional warning periods, prevention options, capability status, authorization declines, unaffected other capabilities and restoration of existing cards upon reactivation, as documented in lines 15–25 and 36 of each capture.

## S3229 · Integrate Consumer Credit Issuing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-consumer-issuing-integrate.md` → `raw/stripe-issuing-consumer-issuing-integrate-2026-12-29.md`.

**For Integrate Consumer Credit Issuing, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, the platform tests Connect with Accounts v1 before production, shares sandbox and live account IDs with Stripe, sets program terms and creates a Custom account and default child program for each consumer. The US example requests `transfers`. Stripe requires a government ID upload if programmatic verification is impossible, and monthly housing payment is required only for renters (lines 11–31, 97–165). With bring-your-own underwriting, the platform reports its decision and negative decisions require Adverse Action Notices. With hosted underwriting, check `issuing.credit_underwriting_record.updated` for `application.state` equal to `pre_approval` and non-null `decision.credit_limit_approved` before collecting acceptance. Stripe performs the hard pull after acceptance and reports the result through the same event. Pre-approval can still end in rejection. Activate the policy with the approved limit and billing cycle (lines 167–277). Status changes require supporting underwriting records. Reactivation requires removal of the last platform suspension reason with no other platform or Stripe reasons remaining, so delinquency can prevent it (lines 324–378). Stripe applies a USD 500 daily limit if no spend limits are configured at card creation. It draws on the platform reserve only for overdue platform obligations, affecting credit limits and possibly authorizations (lines 489–499). For Stripe-collected ACH repayments, obtain authorization and prepare the saved payment method. For both one-off and scheduled repayments, `issuing.credit_repayment.processing` indicates initiation, `issuing.credit_repayment.succeeded` indicates settlement and `issuing.credit_repayment.failed` calls for checking the repayment’s `payment_record` through Payment Records (lines 427–475, 722–770).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide told platforms to create an unauthenticated statement PDF link using the statement object’s `file` ID. On December 29, 2026, it specifies the `File` ID (`file_...`) inside the `statement_pdf` URL. Both use file-link creation (line 662 on both dates). The schedule’s supported `amount_details` list replaces `remaining_minimum_balance` with `remaining_minimum_payment`. Both retain `fixed_amount`, `current_balance`, `remaining_statement_balance` and `next_repayment.scheduled_on` for the next initiation date (line 768 on both dates). The one-off and recurring ACH examples replace the `Stripe-Account` header with the `account` body parameter. The monthly fixed payment on the 15th remains an example. Both flows still distinguish initiation, settlement and failure through the same repayment events (lines 726–770 on both dates). Preview examples advance from `2026-10-28.preview` to `2026-12-16.preview`, and the hosted underwriting test advances from `2025-01-27.acacia` to `2026-12-16.preview`. Statement tests retain `2025-03-31.basil` and still require backdating before any statement finalizes for that credit line (lines 38, 250, 290, 666–688, 697 and 747 on both dates). The example edits establish neither a required version migration nor rejection of the earlier request format.

Approved in the independent source review.

## S3233 · Consumer prepaid debit cards

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-consumer-prepaid-debit-cards.md` → `raw/stripe-issuing-consumer-prepaid-debit-cards-2026-12-29.md`.

**For Consumer prepaid debit cards, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

For platforms with consumer prepaid access, Stripe automatically creates a v2 FinancialAccount separate from the payments balance. The platform requests `money_manager`, `card_creator`, and `recipient` for each individual’s connected account, records terms acceptance, attaches the Issuing Program and creates the consumer FinancialAccount with `funds_usage_type=consumer` and the connected account’s `Stripe-Context` (December 29, 2026, lines 48–52, 136–138, 242, 299–338). Stripe performs KYC asynchronously. Use onboarding webhooks to resolve unmet requirements and the `v2.core.account[configuration.card_creator].capability_status_updated` event to check for activation before creating the v1 Cardholder and Card. Early calls can fail. After activation, retry a failed call with a new idempotency key because v1 caches errors for at least 24 hours (lines 357–375). The platform specifies currency, attaches the consumer FinancialAccount through `financial_account_v2` and activates the initially inactive Card separately. The `2026-12-16.preview` example uses a virtual USD card. The platform can fund the consumer account through v2 Outbound Payments even before issuance. Insufficient consumer funds cause authorization declines (lines 377–429, 458–483).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe told platforms to request `storage`, `card_creator` and `recipient`, but the Accounts v2 example used `storer.capabilities.consumer.holds_currencies.usd`. On December 29, 2026, the guide requests `money_manager` in place of `storage`, retaining the other two configurations. Its example requests USD in both directions under `money_manager.capabilities.consumer_storage` (November lines 132–181, December lines 136–190). Both retain the consumer FinancialAccount’s `storage` type in examples and instruct platforms to set `funds_usage_type=consumer` and pass the connected account’s `Stripe-Context`. Closing still removes access and requires all configurations. December adds `money_manager` to the previously two-entry Close example (November lines 310–344, December lines 320–355). December’s `2026-12-16.preview` examples replace `us_bank_account` with `bank_account` plus US country and USD currency, query funding credentials by `financial_account` instead of an account-number include, and correct `/v2/money_management/inbound_transfer` to `/v2/money_management/inbound_transfers` with valid JSON. These are example edits, with no stated rollout or migration deadline (November lines 68–89, 424–446, December lines 68–93, 435–456). Both dates retain asynchronous KYC, the capability activation check, a new retry key after activation because v1 caches errors for at least 24 hours, separate Card activation and authorization declines for insufficient consumer funds (November lines 358–364, 409–418, 448–452, December lines 369–375, 419–429, 458–462).

Approved in the independent source review.

## S3234 · Issuing authorization rules

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-controls-authorization-rules.md` → `raw/stripe-issuing-controls-authorization-rules-2026-12-29.md`.

**For Issuing authorization rules, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

After enabling Radar, an Issuing Dashboard user configures authorization rules in the Rules tab. A Connect platform can select connected accounts, with all its connected accounts included by default. Enabling a production rule deploys it immediately (December 29, 2026, lines 9–47). Stripe evaluates **Block** first. **Block and challenge** declines and attempts to challenge the cardholder even if fraud challenges are disabled in card settings. Successful verification allows a retry without another challenge-rule block, including recognition of a prior Stripe challenge on a similar authorization. A matching **Block** rule can still decline the retry, so approval is not guaranteed. Rule declines suppress `issuing_authorization.request` for subscribed webhooks (lines 29–31, 125–146).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described `risk_assessment.fraud_risk.fraud_score` above 25 as high risk and listed `high`, `normal`, and `unknown` for `risk_assessment.fraud_risk.risk_level` (lines 213–214). On December 29, 2026, Stripe advises using Authorization risk level for calibrated decisions instead of a fixed cutoff and lists `low`, `normal`, `elevated`, `highest`, and `unknown` (lines 210–211). The example changed from `high` to `highest`, but the revised supported list is substantive. Neither capture establishes an automatic mapping for existing rules. Both retain the same field paths, the example score of 11 and separate card-testing and merchant risk levels that still include `high` (November 7, lines 213–219, December 29, lines 210–216). The rule creation and immediate production deployment instructions remain unchanged (both captures, lines 21–49).

Approved in the independent source review.

## S3236 · Fraud challenges

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-controls-fraud-challenges.md` → `raw/stripe-issuing-controls-fraud-challenges-2026-12-29.md`.

**For Fraud challenges, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Enable automatic fraud challenges under **Settings** > **Issuing** and collect valid contact details. For Connect, this enables challenges across all connected accounts. SMS requires a GB or US number and physical presence in a supported country. Other territories sharing `+1` or `+44` are excluded, and a challenge created for an unsupported number is `undeliverable`. Private-preview email requires a valid address and is available worldwide only to Direct Treasury and Stablecoin Issuing cardholders. Stripe attempts both eligible channels when both contacts are present. Answering one expires the other outstanding challenges (December 29, 2026 lines 17–33, 68–75, 93–98, 118–135).

Stripe records the original high-risk decline as `suspected_fraud` in `request_history.reason` without emitting `issuing_authorization.request`. A challenged decline has `fraud_challenges`. The cardholder confirms by SMS or through the emailed link and must retry the purchase. A verified genuine subsequent authorization has `verified_by_fraud_challenge=true` and triggers `issuing_authorization.request`. The SMS retry avoids the same high-risk block, but confirmation does not guarantee approval. Keep webhook decline logic compatible with challenges. A live `NO` reply triggers a network fraud report. Reporting an unfamiliar charge by email immediately deactivates Direct Treasury cards and schedules cancellation. Stripe recommends cancellation for Stablecoin Issuing cards (lines 29–35, 64–69, 79–100, 195–197).

In a sandbox Stripe sends no challenge SMS. The high-risk test override creates a challenge only with the setting enabled. Alternatively, omit the override and issue a challenge in the webhook response without enabling the setting. Pass the test authorization ID and `confirmed` to the response helper. SMS is the default. Email simulation requires `channel=email` and `2026-12-16.preview`. A false response generates no network report. A confirmed similar retry avoids `suspected_fraud` but can still fail for insufficient test balance or another reason (lines 137–197).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 described challenges through an associated phone number, with delivery restricted to GB/US numbers and cardholders physically in those countries. December 29 retains those SMS limits, explicitly excludes other countries and territories sharing `+1` or `+44`, and identifies an unsupported number as grounds for `undeliverable`. December adds private-preview email worldwide only for Direct Treasury and Stablecoin Issuing cardholders with valid email addresses. When both channels qualify and both contacts are present, Stripe attempts both and one response expires the remaining challenges. An unfamiliar charge reported by email causes immediate Direct Treasury card deactivation and scheduled cancellation. For Stablecoin Issuing, Stripe recommends cancellation (November lines 15–20, 70–86, 110–115, December lines 17–25, 75–100, 124–135).

Both captures describe automatic challenges enabled in Issuing settings across all connected accounts for Connect, suppression of the original high-risk request webhook, and a separate verified retry that triggers `issuing_authorization.request`. December aligns the original decline paragraph’s earlier `issuing.authorization_request` spelling with that event name. The example object value changes from `issuing_authorization` to `issuing.authorization`, without establishing an API migration (November lines 24–59, 80, 104–106, December lines 29–64, 87, 118–120).

Both retain the setting-dependent high-risk sandbox challenge and the alternative webhook response without an override or enabled setting. Neither submits a sandbox network report for `confirmed=false`, and a confirmed similar retry can still decline for other reasons. December documents SMS as the helper default and requires `channel=email` with `2026-12-16.preview` for email simulation. The revised helper reference link and example ID names do not change the illustrated endpoint or required authorization ID and `confirmed` inputs (November lines 117–167, December lines 137–197).

Approved in the independent source review.

## S3239 · Radar

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-controls-radar.md` → `raw/stripe-issuing-controls-radar-2026-12-29.md`.

**For Radar, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide says US account admins can enable Radar in Issuing Dashboard settings. Other accounts must request access through Stripe Support. Stripe charges per authorization evaluated (lines 22–26). With Radar enabled, you can configure rules that run before your webhook, if any. If you have little history, Stripe recommends starting by blocking or challenging Issuing authorizations with fraud `risk_level` of `highest` (lines 30–32, 265–275). A challenge declines the initial authorization and attempts SMS verification. With fraud challenges enabled, Stripe automatically triggers verification for authorizations it considers high risk. If the cardholder successfully verifies within 60 minutes, they can retry, and that business is allow-listed on that card for 7 days against fraud-related declines only (lines 56–59, 81–89). Disabling Radar saves rules as disabled, removes Rules tab access and stops authorization fraud signals (line 275).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe suggested blocking Issuing authorizations with fraud scores above 75 to favor approvals, above 50 for balance or above 25 to favor fraud prevention. It described a score of 50 as carrying the same risk a year later (lines 30–42, 120–123). On December 29, 2026, Stripe recommends using `risk_level`, starting with blocking or challenging `highest` when history is limited. Stripe recalibrates that level to portfolio fraud rates on each retrain. Numerical scores remain available for custom models, preferably combined with other signals. Stripe aims for aggregate score stability but warns that action rates for particular traffic can shift (lines 30–32, 110–113). Both guides recommend backtesting against fraudulent disputes using the last 6 months excluding the last 60 days. The 90-day example changed from `high` to `highest` without imposing a required threshold or sampling period (November lines 46–52, December lines 36–42).

Approved in the independent source review.

## S3241 · Issuing real-time authentications

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-controls-real-time-authentications.md` → `raw/stripe-issuing-controls-real-time-authentications-2026-12-29.md`.

**For Issuing real-time authentications, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs eligible, supported Issuing integrators to confirm eligibility and request access through their Stripe account manager or Support, then configure an authentication-only synchronous endpoint in Issuing Dashboard settings. Other notifications use the regular endpoint. When 3DS is requested, filter the request body's Event object for `issuing_authentication.decision`. The incoming authentication has null `challenge` and status `pending_challenge_decision` (lines 9–17, 66–76). Respond directly with HTTP 200, required `Stripe-Version` in `YYYY-MM-DD` format and a JSON object containing `challenge.decision`. The table marks `Content-Type` optional, but the decision-body instructions require `application/json`. The Ruby example's `2022-08-01` is illustrative (lines 39–57, 74, 119–126). Stripe sends `issuing_authentication.updated` after processing. `approve_without_challenge`, `decline_without_challenge` and `challenge_cardholder` yield authentication statuses `approved`, `failed` and `requires_api_approval` respectively, with reason `webhook_response` (lines 76–78). If Stripe receives no response within three seconds or cannot process it successfully, it selects `challenge_cardholder` with reason `webhook_timeout` or `stripe_error` respectively. An invalid response yields `webhook_error` and `challenge.decision_reason_message` without a specified fallback decision (lines 136–144).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

Both November 7 and December 29, 2026 restrict synchronous 3DS decisions to eligible, supported Issuing integrations, direct readers to confirm access and separate authentication requests from regular notifications. Both retain HTTP 200 JSON responses, the same three decisions and resulting authentication statuses, and the discrepancy between optional `Content-Type` in the table and required `application/json` for a decision body (both captures, lines 9–17, 43–57 and 70–78). November printed `YYYY-dd-mm` for required `Stripe-Version`, called required `challenge` Boolean and listed required `decision` separately. December specifies `YYYY-MM-DD` and a required `challenge` object containing required `challenge.decision`. Its added JSON example illustrates the nesting already shown in both Ruby examples, which use `2022-08-01` (both, lines 49–57 and 119–126). November's update prose used `pending_challenge_decisions` despite the singular request example. December explicitly places null `challenge` and `pending_challenge_decision` on the incoming request and sends `issuing_authentication.updated` after processing (both, lines 29–32 and 76–78). For no response within three seconds or a Stripe processing failure, December clarifies November's `cardholder_challenge` wording as `challenge.decision=challenge_cardholder` with `challenge.decision_reason` set to `webhook_timeout` or `stripe_error` respectively. Both give invalid responses `webhook_error` and an explanatory message without specifying a fallback decision (both, lines 136–144). These documentation corrections do not establish a runtime rollout.

Approved in the independent source review.

## S3242 · Issuing real-time authorizations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-controls-real-time-authorizations.md` → `raw/stripe-issuing-controls-real-time-authorizations-2026-12-29.md`.

**For Issuing real-time authorizations, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Your Issuing integration receives `issuing_authorization.request` at its configured synchronous endpoint. Other notifications go to the regular endpoint. Insufficient Issuing funds cause Stripe to deny the authorization without sending the request. Respond within two seconds with HTTP `200`, JSON, a supported `Stripe-Version` and `approved` set to `true` or `false`. Include `Content-Type: application/json` when returning the decision in the response body. The December 29, 2026 Issuing real-time authorizations table marks that header optional and accepts only `application/json` (line 36), but the same day's Set up and manage real-time authorizations quickstart explicitly requires it for a body decision (line 275). If `pending_request.is_amount_controllable` is true, an optional positive integer `amount` can approve less than `pending_request.amount`. For higher submissions Stripe approves the requested amount except for fuel dispenser status checks, whose outcome this guide does not specify. Without a timely decision, timeout settings or configured public-preview Autopilot determine approval or decline. After a response, top-level `amount` and `approved` reflect the decision and `pending_request` becomes null (December 29, 2026 authorization guide lines 9–45 and 103–129). Check `request_history.reason` on `issuing_authorization.created` and `issuing_authorization.updated` because Autopilot can approve despite a webhook error. Separate public-preview Stripe Autopilot covers dedicated BIN users when the card network cannot reach Stripe. A network approval after an undelivered Stripe decline can lead to capture without a Stripe hold (lines 152–175).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 described optional `amount` as controlling the hold. December 29, 2026 specifies that it can approve less than `pending_request.amount` and that Stripe approves the requested amount if you submit more, except for fuel dispenser status checks. Both require a positive integer when supplied and condition amount control on `pending_request.is_amount_controllable` being true (both lines 40–45). Both retain direct JSON decisions with HTTP `200`, required `Stripe-Version` and boolean `approved`, the two-second fallback to timeout settings or configured public-preview Autopilot, and denial without delivery for insufficient Issuing funds (November lines 9–42, 97–99 and 148–157, December lines 9–42, 103–105 and 156–165). Both Issuing real-time authorizations tables mark `Content-Type` optional and accept only `application/json` (both line 36). The December 29, 2026 Set up and manage real-time authorizations quickstart requires `Content-Type: application/json` for decisions returned in the response body (line 275). Include it for that operation. December specifies Stripe CLI v1.51.0 or later for local forwarding and adds `--all-snapshot` to the example (November lines 125–139, December lines 131–147). The revised Ruby handler still illustrates `2025-03-31.basil`, and the sample object changes from `issuing_authorization` to `issuing.authorization`. These example edits establish no new required API version or event migration (November lines 47–95 and 108, December lines 47–101 and 114).

Approved in the independent source review.

## S3243 · Migrate to direct webhook response

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-controls-real-time-authorizations-direct-webhook-migration.md` → `raw/stripe-issuing-controls-real-time-authorizations-direct-webhook-migration-2026-12-29.md`.

**For Migrate to direct webhook response, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs developers maintaining Stripe Issuing integrations that call `/approve` or `/decline` during real-time authorization to return the decision directly to `issuing_authorization.request`. New integrations should use direct responses from the start (lines 9–17). Return HTTP `200`, a specific `Stripe-Version` and version-compatible JSON with Boolean `approved`. Partial approvals for controllable amounts may include `amount`. If both methods are used for the same request, the API decision wins (lines 48–50, 63). Stripe sends `issuing_authorization.created` or `issuing_authorization.updated` after the decision. Response validation failures appear as `webhook_error` in `request_history.reason` with details in `request_history.reason_message` (lines 34, 56–57). The Ruby example illustrates approval using `2023-08-16` and reads history only on `issuing_authorization.created` (lines 109–143).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, both Ruby/Sinatra handlers read the payload and used `event` without showing how to construct it (lines 68–74, 91–97). On December 29, 2026, both read `HTTP_STRIPE_SIGNATURE`, call `Stripe::Webhook.construct_event` with the payload, signature and webhook secret, and halt with HTTP `400` on JSON parsing or signature verification errors (lines 68–80, 97–109). This edits the examples without introducing a new documented migration requirement. Both captures retain HTTP `200`, a specific `Stripe-Version`, matching JSON with Boolean `approved`, optional `amount` for controllable-amount partial approvals, API decision precedence when both methods are used, and a subsequent `issuing_authorization.created` or `issuing_authorization.updated` event (both dates, lines 34, 48–50, 63). `2023-08-16` remains the example version (November 7, line 111 and December 29, line 123).

Approved in the independent source review.

## S3244 · Set up and manage real-time authorizations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-controls-real-time-authorizations-quickstart.md` → `raw/stripe-issuing-controls-real-time-authorizations-quickstart-2026-12-29.md`.

**For Set up and manage real-time authorizations, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 quickstart, you configure a synchronous webhook in Issuing settings. Stripe sends a purchase authorization request as an Event with the related resource under `data`. Your server filters for `issuing_authorization.request` and applies your approval logic. To return the decision in the response body, specify `Content-Type` as `application/json`. The examples send Boolean `approved` and use `pending_request.amount <= 1000` as an illustrative rule. If Stripe receives no decision within 2 seconds, it automatically approves or declines the Authorization according to your timeout settings (lines 257–277, 461–468, 511–518). For local sandbox testing, Stripe CLI v1.51.0 or later forwards events with `--all-snapshot`. The trigger sends a mocked Event. For signature verification, use the raw body, `Stripe-Signature` and the matching endpoint secret from `stripe listen` locally or Workbench for the configured endpoint (lines 281–283, 349–381, 387–413).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the sandbox forwarding commands used `stripe listen --forward-to` without a stated minimum version. On December 29, 2026, the guide requires Stripe CLI v1.51.0 or later for that workflow and adds `--all-snapshot` for both `/webhook` and `/webhook.php`. The trigger still sends a mocked Event (November lines 333–363, December lines 349–381). Both captures tell your server to filter for `issuing_authorization.request` and set `Content-Type` to `application/json` for a decision in the synchronous response body. Stripe still applies your timeout settings to approve or decline if it receives no decision within 2 seconds (November lines 241–261, December lines 257–277). In November, Ruby and Python tested top-level `amount <= 1000`, PHP, .NET and Java used `amount < 1000`, and Go used `amount < 10000`. December switches these examples to `pending_request.amount <= 1000`, matching Node on both dates. The .NET, Go and Java examples also check that the pending request exists. These are example decisions, not a required approval threshold (November lines 255, 444, 494, 599, 646, 689, 743, 801, December lines 271, 463, 513, 618, 665, 708, 761, 819).

Approved in the independent source review.

## S3249 · Manage account obligations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-credit-manage-account-obligations.md` → `raw/stripe-issuing-credit-manage-account-obligations-2026-12-29.md`.

**For Manage account obligations, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The platform manages the connected account’s `CreditPolicy`. Stripe documents `issuing_credit_policy.created` when the capability becomes `active`. After the platform activates the policy, Stripe creates a `FundingObligation` for cleared transactions only, finalizes the total at period end and opens the next period’s obligation (December 29, 2026, lines 9–11, 28–31, 44–47, 173–176). The platform collects repayment and then records it separately through `/pay`, even when using Stripe Payments APIs. Recording `amount` increases `amount_paid` and reduces `amount_outstanding`. When `amount_paid=amount_total`, Stripe changes `unpaid`, `past_due` or `charged_off` to `paid` and emits `issuing_funding_obligation.updated`. If the platform closes the credit line and reports the reason before full collection, later recoveries cannot reduce the remaining charged-off amount (lines 180–201, 218–224).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described `issuing_credit_policy.created` as occurring when the connected account’s capability was requested (line 175). On December 29, 2026, it ties that creation event to the capability becoming `active` (line 173). Both captures describe a separate step in which the platform activates the policy, after which Stripe creates an obligation tracking cleared spend only. Both require the platform to record successful collections separately, even with Stripe Payments APIs. If the platform closes the credit line and reports the reason before collecting in full, later recoveries cannot reduce the remaining charged-off `amount_outstanding` (November lines 9–11, 188–196, December lines 9–11, 186–194). The request examples change from `2026-10-28.preview` to `2026-12-16.preview`, keep `issuing_credit_beta=v1` and revise account, obligation and repayment identifiers (November lines 92–94, 137–139, 199–205, 257–261, December lines 90–92, 135–137, 197–203, 255–259). These edits establish neither a required upgrade nor a rollout date.

Approved in the independent source review.

## S3252 · Obligation amounts, transactions, and adjustments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-credit-obligation-adjustments.md` → `raw/stripe-issuing-credit-manage-account-obligations-obligations-transactions-adjustments-2026-12-29.md`.

**For Obligation amounts, transactions, and adjustments, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 Issuing Credit guide, Stripe automatically creates a ledger for users onboarded to Charge Card. The platform records an off-card adjustment against the connected account’s `FundingObligation` using `credit_ledger_adjustments`. The examples use `2026-12-16.preview` with `issuing_credit_beta=v1` and `Stripe-Account` (lines 79–91). A credit reduces debt and increases available credit, while a debit does the reverse. The illustrated entries move no real funds (lines 62–75). Confirm the credit reduction in `amount_outstanding` by retrieving the obligation or monitoring `issuing_funding_obligation.updated` (line 143). For combined activity use `credit_ledger_entries` with `funding_obligation`. The transaction-list alternative using `funding_obligation_for_account` applies when the platform makes no ledger adjustments (lines 147–156, 198–207).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the platform’s 20 USD debit correction showed the connected account’s available credit rising from 950 USD to 970 USD, despite the stated rule that a debit decreases it (lines 62–68, 80–81). On December 29, 2026, the example instead shows a decrease to 930 USD (lines 62, 74–75). Both captures show the obligation increasing from 50 USD to 70 USD and describe book transfers with no real funds moved (November lines 72, 80–81 and December lines 66, 74–75). The request examples changed from `2026-10-28.preview` to `2026-12-16.preview` and revised identifier placeholders, retaining `issuing_credit_beta=v1`, the connected-account header and the same adjustment fields (November lines 90–97, 110 and December lines 84–91, 104). These edits resolve the example discrepancy without documenting a new debit rule or a mandatory version migration.

Approved in the independent source review.

## S3253 · Manage credit terms

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-credit-manage-credit-terms.md` → `raw/stripe-issuing-credit-manage-credit-terms-2026-12-29.md`.

**For Manage credit terms, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide places connected-account `CreditPolicy` creation and `issuing_credit_policy.created` at capability activation. The platform can change `credit_limit_amount` immediately, risking instant declines if existing spend exceeds a reduced limit. For a period change, the platform must set `upcoming_attributes[effective_at]` to 00:00 UTC. Notification is recommended and may be required by its Collections and Servicing Policy. At activation Stripe applies the terms, finalizes the previous `FundingObligation` and creates another. Limit changes, effective period changes and deactivation trigger `issuing_credit_policy.updated` (lines 13–20, 45–51, 66, 97–120, 157, 177–178). The platform can temporarily set `status=inactive` and later reactivate the policy. Deactivation must precede `funding_credit` revocation, and each step requires a nonnegative connected-account balance. After deactivation Stripe declines authorizations if funds are insufficient and continues obligation updates for 31 days for captures of earlier authorizations. The same account need not reaccept terms on a new capability request. If `card_issuing` stays active, the platform can still issue cards but must fund the connected account’s Issuing balance for card use (lines 124–131, 157–171). The CreditPolicy requests illustrate `2026-12-16.preview` with `issuing_credit_beta=v1` (lines 18, 58, 129).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 line 177 said Stripe creates the connected account’s `CreditPolicy` when the capability is requested. December 29, 2026 line 177 says creation occurs when the capability becomes `active`. Both captures tie `issuing_credit_policy.created` to creation and `issuing_credit_policy.updated` to updates (lines 177–178). A request alone therefore does not establish creation under the December wording. The captures do not establish a rollout date. CreditPolicy examples changed from `2026-10-28.preview` to `2026-12-16.preview`, retained `issuing_credit_beta=v1`, standardized the connected-account placeholder and replaced the request’s timestamp placeholder with `12345678`. The example does not override the required 00:00 UTC activation time (both dates, lines 18–19, 58–66, 129–130, 166–168). Both guides retain immediate limit changes and possible declines below existing spend, scheduled period changes with recommended or policy-required notice and obligation rollover, and a nonnegative balance for both deactivation and subsequent revocation. Both retain insufficient-funds declines, 31 days of post-deactivation obligation updates for earlier authorizations, the same-account terms exception and continued card issuance with active `card_issuing` and funding required for card use (both dates, lines 45–51, 97–120, 124, 157–171).

Approved in the independent source review.

## S3254 · Report other credit decisions and manage adverse action notices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-credit-report-credit-decisions-and-manage-aans.md` → `raw/stripe-issuing-credit-report-credit-decisions-and-manage-aans-2026-12-29.md`.

**For Report other credit decisions and manage adverse action notices, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs Issuing platforms to record completed customer credit applications with `create_from_application` and report decisions within 30 days using `report_decision`. Approval also requires setting CreditPolicy `credit_limit_amount`. For a rejected new line or requested increase, report `application_rejected` with one to four principal reasons consistent with bank-approved policy, explain `other`, and include the reasons in an AAN (lines 22–24, 70–87). After `additional_information_requested`, the platform has 30 days to report a completed application on a new record for the same connected account or reject the original with `incomplete_application` and send an AAN. A completed application starts a new 30-day decision period. Inaction may prompt a compliance notification (lines 101–130). Proactive reviews use one `create_from_proactive_review` call without a deadline. Update CreditPolicy separately for a changed limit or set `status` to `inactive` for closure. Reductions and closures require AANs (lines 134–152). Consult Stripe Compliance before rare exceptions, record the policy decision and rationale, and settle an application exception before reporting the final decision. Use `/correct` for an existing reporting error and align CreditPolicy if necessary (lines 166–176, 192–210). When configured to send notices, Stripe sends immediately after the platform reports a trigger. Platforms sending their own can submit templates for approval and must retain legal disclosures and critical information (lines 214–226). The example deadline spans 28.5 days despite the stated 30-day rule (lines 22, 63–66).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the incomplete-application rejection example used `debt_to_cash_balance_ratio_too_high` and the warning said `rejected`. On December 29, 2026, the example uses `incomplete_application` and the warning specifies `application_rejected`. Both captures already instructed the platform to reject the original record with that reason and send an AAN if the application remained incomplete after 30 days, or create a new record for the same connected account if completed within that period and decide within 30 days of completion (both dates, lines 113–130). December’s proactive exception prose replaces November’s `no action` with `no_changes`, matching both dates’ requests for an override that leaves the limit unchanged. Prior Stripe Compliance consultation and recording the original policy decision and rationale remain applicable (both dates, lines 152–166, 192–203). The correction link now points to the correction section, and example identifiers and timestamps changed without altering the reporting requirements (both dates, lines 16, 22–24, 43–80, 176–182, 206–210). Both retain the 28.5-day example interval despite the stated 30 days, and the same Charge Card notice triggers and sender options (both dates, lines 22, 63–66, 87, 143–144, 214–226).

Approved in the independent source review.

## S3261 · Issuing for your business

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-for-your-business.md` → `raw/stripe-issuing-for-your-business-2026-12-29.md`.

**For Issuing for your business, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide covers a business issuing cards for purchases on its own behalf, including by AI agents. Issuing for other businesses or platform customers has a separate guide. Standard reseller cards must be virtual and single-use, cover only supplier purchases and leave resale to a separate transaction outside Stripe. On-demand and fulfillment cards must also be single-use and cover purchases needed to deliver a customer service, without resale. Standard defaults are 25 cards created per week, USD 5,000 spent per week and USD 500 per card per day. Contact Stripe for limit changes and Sales for other use cases through Custom (lines 9–64). The business funds its associated Financial Account before spending, from an external bank or one-time or recurring Payments balance transfers. Availability can take one business day depending on the rail (lines 66–70, 108–112). Create a Cardholder first, supply first and last names for individuals and use the ID to issue one or more cards. The program may require recording Authorized User Terms acceptance before card activation (lines 149–192). Dashboard sandbox access is immediate and transactions move no real funds. After testing, apply in the Dashboard for live eligibility review. Sandbox access does not establish live approval (lines 221–228).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

November 7, 2026 included employee and contractor corporate expenses. December 29, 2026 omits that use case, explicitly identifies reseller procurement and on-demand services and fulfillment as Standard cases and directs other use cases to Sales for Custom. The omission does not establish a ban. Both captures separate supplier procurement from resale outside Stripe and distinguish service-related purchases from resale (November lines 9–59, December 9–50). Standard defaults remain 25 cards created per week, USD 5,000 spent per week and USD 500 per card per day. Both listed cases still require single-use cards and resellers remain limited to virtual cards (November 211–223, December 52–64). Both require creating a Cardholder before issuance. December explicitly requires first and last names for individuals and says the program may require recording Authorized User Terms acceptance before activation. Date of birth is an example addition, not an explicit requirement here (November 144–182, December 149–192). Financial Account List and Retrieve and Financial Address List examples move from `2026-01-28.preview` to `2026-12-16.preview`. The address example replaces `include[0]=credentials.us_bank_account.account_number` with a `financial_account` filter. These example edits do not establish a mandatory API migration (November 67–113, December 72–118). Immediate simulated sandbox access and separate application for live eligibility review after testing remain unchanged (November 225–232, December 221–228).

Approved in the independent source review.

## S3262 · Issuing balance

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-funding-balance.md` → `raw/stripe-issuing-funding-balance-2026-12-29.md`.

**For Issuing balance, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

For a fiat-funded program, you fund your account’s separate Issuing balance for card spend. Push funds from your external bank using reusable currency-specific details. Funds become available when received. US preview wires must come from US banks, and returning an international wire can take up to three business days. Only users with activated Euro area or UK accounts can create funding instructions through the API for their merchant account or individual Connect accounts. The UK Dashboard includes CHAPS, while the non-live API example lists only Bacs and FPS (December 29, 2026, lines 11–49, 53–67, 148–165, 187–200). The test-only Fund endpoint requires a positive integer in the smallest currency unit and a currency. Each call adds a new simulated transfer to the test balance (lines 106–110, 202–206). You can transfer up to your available Stripe balance instantly 24×7 in the US or in one business day in the UK and Euro area. US-only pull top-ups debit your bank and can take up to five business days. Neither route makes pending funds spendable. Check `issuing` on Retrieve Balance for available funds and List Top-ups with `status=pending` for pending top-ups. Pay out available funds with `source_balance=issuing` (lines 244–250, 262–288, 290–340).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide said Retrieve Balance’s `issuing` object included available and pending funds (line 307). On December 29, 2026, it mentions only available Issuing funds (line 294). Both non-live examples put `pending` at the top level and show only `available` inside `issuing`. Both direct you to List Top-ups with `status=pending` for pending Issuing funds (November lines 328–349, December lines 315–336). The wording change does not establish an API field removal. December explicitly tells you to enter the amount and use Dashboard instructions to initiate Euro area SEPA or UK FPS, CHAPS or Bacs payments from your external bank. November already described those rails and external-bank push funding (November lines 19–32, 53–66, 157–170, December lines 19–32, 53–59, 150–157). The activated Euro area or UK account restriction on Create Funding Instructions remains (November lines 70, 174, December lines 63, 161). The US pull example’s `description` date changes from November 6 to December 29, 2026. Both examples use `destination_balance=issuing`, and both guides say the bank debit can take up to five business days to become available, with no credit while pending (November lines 275–301, December lines 262–288).

Approved in the independent source review.

## S3263 · Postfund your integration with Stripe

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-funding-post-fund.md` → `raw/stripe-issuing-funding-post-fund-2026-12-29.md`.

**For Postfund your integration with Stripe, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide describes Connect platforms and Direct users postfunding captured card spend within Stripe’s aggregate exposure limit beyond prefunded balances. They must be able to send bank wires and first post `required_reserve_amount` with Stripe. Connected-account relationships stay unchanged (lines 9–32, 256–260). Stripe posts obligations every day, including weekends and holidays. Sum `amount_outstanding` for `unpaid` and `past_due` obligations. Pay by each `due_at`, usually 20:00 UTC. Weekday obligations are due that day, with weekend and holiday obligations due the next business day (lines 9, 109–120). Use a same-day wire to the Issuing balance or funds Stripe carries forward. In the US, transfer money from the Stripe payments balance to the Issuing balance through the Dashboard or through the API once access is granted. Contact Stripe to request API access. The request alone does not transfer funds (lines 124–128). Stripe reports full receipt through `issuing_funding_obligation.updated` with `paid` status and zero outstanding. Partial payment updates the amounts but leaves an unpaid obligation `unpaid`. Missing the deadline triggers `past_due`, another update and the contractual late fee (lines 100–105, 130–166). Stripe draws on the reserve and any uncovered balance remains past due. A draw can reduce exposure or increase the reserve requirement. Stripe creates a separate reserve obligation and sends `issuing_funding_obligation.created`. Restore `required_reserve_amount` using the same reserve `FundingInstruction` by that obligation’s `due_at` (lines 256, 367–388, 452). For general obligations, Stripe declines authorizations when `past_due` persists beyond `grace_period_ends_at`. For reserves, the guide describes declines both when the reserve obligation becomes `past_due` and when spending continues without replenishment after the usually 24-hour grace period following a draw. It does not reconcile those reserve timings (lines 500, 518, 536, 558).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, replenishment used `reserve_amount`, although setup and decline guidance already used `required_reserve_amount`. On December 29, 2026, replenishment also names `required_reserve_amount`. Both captures require Connect platforms and Direct users to restore the policy minimum after a Stripe draw using the same reserve `FundingInstruction` by the separate obligation’s `due_at`. The wording resolves the field-name discrepancy without documenting a new minimum or deadline (both dates, lines 9, 31, 260, 452, 558). Both describe daily posting, same-day weekday deadlines and next-business-day deadlines for weekend and holiday obligations. Both allow US payments-to-Issuing balance transfers through the Dashboard or API and direct readers to contact Stripe for API access (both dates, lines 109–128). Neither reconciles the reserve `past_due` decline trigger with continued spending after the usually 24-hour replenishment grace period. General overdue obligations retain the separate `grace_period_ends_at` condition (both dates, lines 500, 518, 558). Direct and Connect transaction examples moved from `2026-10-28.preview` to `2026-12-16.preview` and revised ID placeholders, retaining `issuing_credit_beta=v1`, the obligation filters and Connect’s connected-account `Stripe-Account` header requirement (both dates, lines 168–246). Both decline examples changed `object` from `issuing_authorization` to `issuing.authorization`. The `issuing_authorization.created` event and reasons `past_due_funding_obligation_to_stripe` and `insufficient_reserve_balance` stayed the same (both dates, lines 536–572). These example edits establish no mandatory version migration or rollout.

Approved in the independent source review.

## S3264 · Post-fund your integration with Dynamic Reserves

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-funding-post-fund-with-dynamic-reserves.md` → `raw/stripe-issuing-funding-post-fund-with-dynamic-reserves-2026-12-29.md`.

**For Post-fund your integration with Dynamic Reserves, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Under the December 29, 2026 guide, a Connect platform posts collateral and pays Stripe for aggregate connected-account spend after network capture. A Direct user does so for its own account. Connect relationships stay unchanged. The guide lists bank wires as a prerequisite and directs Dynamic Reserves API callers to use `issuing_credit_beta=v2`, although transaction lookup examples show `v1` (lines 15–36, 98–100, 224, 264, 300). Sum `amount_outstanding` across all `unpaid` and `past_due` obligations daily. Pay by each `due_at`, typically 20:00 UTC, on the same weekday or the next business day for weekends and holidays. US programs can also transfer funds from their payments balance through the Dashboard or API, with API access requested from Stripe, or carry forward excess Issuing funds. EMEA charge-card users cannot prefund Issuing and positive balances move to reserve (lines 17, 151–172). Full receipt produces `paid` and an `issuing_funding_obligation.updated` event. Partial payment leaves `unpaid`. After a missed deadline Stripe draws collateral. A sufficient draw pays the obligation. Otherwise it remains `past_due`, with late-fee exposure and a grace deadline of 20:00 UTC the next business day. Stripe declines authorizations after that deadline if the obligation remains past due. After a draw, keep the current exposure limit strictly greater than the magnitude of the negative Issuing balance and top up if necessary. Stripe immediately begins declining authorizations when spend meets or exceeds the maximum exposure limit (lines 140–149, 174–210, 302, 409–425, 599–617, 639–641). To withdraw reserve funds, use `/v1/payouts` with `source_balance=issuing_credit_reserved`. The immediate notification confirms the reserve balance reflects the payout. The example describes separate wire disbursement timing, including extra time on Mondays or after holiday weekends (lines 497–509, 532, 581).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe’s reserve payout instructions used `source_type=issuing_credit_reserved` and named `v1/payout` in prose while the request called `/v1/payouts`. On December 29, 2026, prose and request agree on `/v1/payouts` with `source_balance=issuing_credit_reserved` (both captures, lines 497–506). Both describe an immediate reserve balance notification, separate exposure updates and the same illustrative wire schedule, including extra time on Mondays or after holiday weekends (November lines 510–533, 582 and December lines 509–532, 581). The Direct and Connect transaction examples moved from `2026-10-28.preview` to `2026-12-16.preview` and retained `issuing_credit_beta=v1` despite the general `v2` instruction. Connect still requires `Stripe-Account` with a connected account ID. Use `funding_obligation_for_platform` for the platform obligation or `funding_obligation_for_account` for a known connected-account obligation. The account placeholder spelling changed (both captures, lines 15, 212–225, 257–266). Both decline examples changed the object label from `issuing_authorization` to `issuing.authorization`, retaining `issuing_authorization.created` and the same decline reasons. Both dates explicitly say declines begin when spend meets or exceeds the maximum exposure limit (November lines 618–659 and December lines 617–658). These example edits establish no new eligibility or runtime requirement. Both dates retain the reserve prerequisite, daily payment rules, next-business-day grace deadline of 20:00 UTC for insufficient collateral and requirement to keep the current exposure limit strictly greater than the magnitude of the negative Issuing balance after a draw (lines 29–32, 140–172, 300).

Approved in the independent source review.

## S3265 · Use Stripe Issuing in different countries

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-global.md` → `raw/stripe-issuing-global-2026-12-29.md`.

**For Use Stripe Issuing in different countries, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs platforms to contact Stripe for local commercial issuing in 24 countries when the issuer, platform, connected account and cardholder share a region. The European business issuing to EEA residents is an example. Local cards work wherever their Visa or Mastercard network is accepted (lines 13, 20–51). Platforms can apply for early access to cross-border issuing. For enterprise issuers serving large multinationals, platforms can issue to subsidiaries in over 40 countries where the US multinational is already an account holder. For public-preview stablecoin-backed prepaid or debit cards in more than 60 countries across Africa, Asia, the Caribbean, Latin America and the US, platforms should check program-specific assets and networks and contact Stripe sales for access. One integration can cover additional markets without separate local programs. The guide does not establish approval for a particular platform (lines 14–16, 70–80).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, line 76 directed platforms to `availability.md#issuing` to check supported stablecoins and networks. On December 29, 2026, line 76 changed that destination to `availability.md?product=issuing`, reordered the same five regions and rephrased the single-integration guidance. Both captures retain 24 local commercial markets, the same-region condition and EEA example, cross-border early access, and the US multinational’s existing-account requirement for subsidiary issuing in over 40 countries. Both describe public-preview stablecoin-backed prepaid or debit cards in more than 60 countries, expansion without separate local programs and access through Stripe sales (both dates, lines 13–16, 22–51, 70–80). The link change establishes no change in supported assets, networks or eligibility.

Approved in the independent source review.

## S3277 · Integrate processor-only Issuing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-processor-only-integration-guide.md` → `raw/stripe-issuing-processor-only-integration-guide-2026-12-29.md`.

**For Integrate processor-only Issuing, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 Stripe guide requires the processor-only integrator to conduct cardholder KYC, create a `Cardholder` for each authorized individual or business, and issue the card using the returned ID, currency and `physical` or `virtual` type. The USD physical card with US shipping is an example (lines 9–46). Cards default to inactive. Shipment updates require carrier tracking support. When `issuing_card.updated` reports `shipping.status=delivered`, the integrator activates the card with a separate status update. Only the activation example shows a connected-account header (lines 48–61). The integrator can approve or decline through `issuing_authorization.request`, then use `issuing_authorization.created` to track the outcome, handle network declines after approval and place a hold on the cardholder’s balance. When Stripe receives clearing, use `issuing_transaction.created` to update balances for finalized spend. The clearing record cannot be declined, though the transaction can be disputed. Force captures may have no linked authorization, and partial captures or over-captures may differ from the authorized amount (lines 63–75).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe’s processor-only guide named `issuing_authorization.create` and `issuing_transaction.create` for webhook subscriptions (lines 69, 73). On December 29, 2026, it names `issuing_authorization.created` and `issuing_transaction.created` instead (lines 69, 73). Both guides use `issuing_authorization.request` for real-time approval or decline, the authorization outcome for holds and possible network declines after approval, and clearing for finalized balance updates. Clearing cannot be declined, though the transaction can be disputed. Force captures can lack an authorization, and partial captures or over-captures can differ in amount (both dates, lines 65–75). The examples rename `ISSUINGCARDHOLDER_ID` to `CARDHOLDER_ID`, `ISSUINGCARD_ID` to `CARD_ID` and `CONNECTEDACCOUNT_ID` to `CONNECTED_ACCOUNT_ID` (both dates, lines 39, 57, 59). These edits leave cardholder KYC, the required Cardholder ID, currency and card type, carrier tracking support for shipment updates, and separate activation after delivery unchanged (both dates, lines 9–32, 48–61). The captures establish a documentation correction, not a runtime rollout.

Approved in the independent source review.

## S3278 · Processor-only Issuing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-processor-only-issuing.md` → `raw/stripe-issuing-processor-only-issuing-2026-12-29.md`.

**For Processor-only Issuing, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 processor-only Issuing guide, the operator establishes a real-time authorization endpoint, integrates with the Transaction APIs and uses the synchronous webhook to approve or decline authorizations against the available balance in its external cardholder ledger. Stripe processes network messages using the operator’s responses or preconfigured spend controls or fraud tools. Stripe calculates settlement from network clearing files, and the operator sends daily top-ups to the issuer’s settlement account. ATM withdrawals are disabled by default and require a request for approval (lines 13–19, 73–81, 137–139).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the guide said transaction handling had four parts but listed real-time authorizations, transactions, disputes, ATM withdrawals and PIN management (lines 73–83). On December 29, 2026, it said five and retained the same list (lines 73–83). Both require synchronous authorization decisions against the available cardholder ledger balance and a request for approval for ATM withdrawals, which are disabled by default. The count correction adds no requirement or example.

Approved in the independent source review.

## S3281 · Issuing authorizations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-purchases-authorizations.md` → `raw/stripe-issuing-purchases-authorizations-2026-12-29.md`.

**For Issuing authorizations, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, Stripe checks the Issuing balance, card activity and spending controls. Stripe declines requests it cannot approve and approves eligible requests without a configured real-time webhook. If your server receives `issuing_authorization.request`, respond directly within 2 seconds or Stripe applies your timeout settings. `issuing_authorization.created` reports the decision. Card verification visibility requires contacting support (lines 11–21, 35–42 and 214–222). For ordinary partial approval with `is_amount_controllable=true`, set `amount` in the response. Stripe caps it at `pending_request.amount`, and you must cover all of `cashback_amount` for cashback (lines 95–97). At MCC `5542`, a controllable 1 USD status check permits approval below or above the default 100 USD hold, with possible loss of dispute rights for a higher amount. A controllable estimate permits at most the requested amount. Without partial authorization, approve the network default or decline in full. Stripe ignores a supplied amount on approval. After pumping, `issuing_authorization.updated` reflects the purchase amount (lines 226–230). Ordinary approval reserves funds, while decline closes the Authorization without a hold. Uncaptured expiry releases the hold but allows possible late capture. The update reports `expired` on `2025-03-31.basil` and later, `reversed` earlier (lines 50–56).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe’s uncaptured expiry prose assigned both `expired` and `reversed` to `2025-03-31.basil`. On December 29, 2026, it assigns `expired` to Basil and later and `reversed` only to earlier versions, matching the unchanged Basil-and-newer table. Both describe release of the hold and possible late capture (both dates, lines 56–69). November allowed setting `amount` for controllable partial approvals without stating the ceiling. December says Stripe approves only `pending_request.amount` if you submit more. Both require full cashback coverage (both dates, lines 95–97). November allowed lower or higher approvals for controllable fuel requests generally. December limits that guidance to status checks and permits the requested amount or less for controllable estimates, with 175 USD only an example. Both retain the 1 USD status check, default 100 USD hold, potential loss of dispute rights for higher approval and the requirement to approve the network default or decline in full when partial authorization is unavailable. Stripe ignores a custom amount in that case (both dates, lines 226–228). The changed card and authorization ID placeholders affect only test-helper examples (both dates, lines 119, 193 and 209).

Approved in the independent source review.

## S3283 · Dispute reasons

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-purchases-disputes-dispute-reasons.md` → `raw/stripe-issuing-purchases-disputes-dispute-reasons-2026-12-29.md`.

**For Dispute reasons, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The filer selects the Stripe Issuing dispute reason and supplies its evidence. Before a consumer dispute, the cardholder must try to resolve the issue with the business. Exclude partial refunds, review evidence before submission and follow the file limits. Submission locks dispute information and withdrawal is limited to the first 24 hours afterward (December 29, 2026, lines 180–186 and 192–195). For **Not received** or **Other**, classify digital products as services. Stripe manually recategorizes **Other**, and the situation must qualify under network rules (lines 136–166). Use **Not received** if the business canceled the purchase. Also use **Not received** if the cardholder canceled, never received the merchandise and received no refund. For **Canceled**, the cardholder must have canceled without a refund, complied with any provided policy and proved a return or attempted return for merchandise received despite cancellation. Supply the merchandise return date and status. Networks automatically reject **Canceled** disputes filed within 15 days of cancellation (lines 13–34).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, **Not received** and **Other** listed digital product separately. On December 29, 2026, both still require product type but direct filers to select service for digital products (both captures, lines 142 and 158). November described Stripe checking that **Canceled** merchandise returns followed receipt. December omits that check without establishing that runtime validation changed. Both dates require the merchandise return date and status, proof of return or attempted return for goods received despite cancellation, and a 15-day wait after cancellation. Both direct filers to **Not received** when the business canceled or when the cardholder canceled and received neither the merchandise nor a refund. Both still explicitly describe the date check for **Merchandise not as described** (both captures, lines 15, 19–26, 32 and 104–106). The flight and rental examples drop ordinal suffixes and the success-rate heading changes wording. The detailed purchase description guidance stays the same (both captures, lines 168–178 and 188–195).

Approved in the independent source review.

## S3285 · How to submit Issuing disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-purchases-disputes-how-to-submit.md` → `raw/stripe-issuing-purchases-disputes-how-to-submit-2026-12-29.md`.

**For How to submit Issuing disputes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, you can dispute an eligible transaction in the Dashboard, adjusting the default full amount for refunds or a partial dispute. The first Save creates a draft. Submit creates it first if unsaved. For API creation, specify the Issuing Transaction or, with Treasury for platforms, the ReceivedDebit and supply `evidence.reason`. Supporting fields can be incomplete at creation, but updating evidence without `reason` returns an error (lines 13–25, 38–44, 57, 65–71, 92). Include all evidence in PDF or JPEG files no larger than 5 MB, legible on a black-and-white fax, without external links. The Dashboard enables Submit when required evidence is present, and the API validates it for the selected reason. You cannot resubmit or change evidence afterward. Only API metadata remains editable (lines 21, 71, 97–113). Stripe updates status after the network responds. A win credits your Issuing balance, with foreign-currency transactions refunded in their original currency. A loss brings no credit. The `issuing_dispute.closed` event covers `won`, `lost` and `expired` (lines 124–140, 162–171). Contact Stripe Support immediately to request withdrawal. Stripe can withdraw only within 24 hours of submission to the card network. Issuing platforms must send regulated notices to connected accounts at submission and again on a win or loss. For a ReceivedDebit on a FinancialAccount, Stripe creates a corresponding DebitReversal after submission (lines 175–183).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the example removed `evidence.not_received.product_description` by sending an empty string and showed an empty string in the result (lines 90–113). On December 29, 2026, it sends the same value and shows `null` in the result (line 90). This is an example revision with no stated runtime change. The Transaction, ReceivedDebit and dispute ID examples changed placeholders or replaced sample IDs, while the API still uses a Transaction for Issuing alone and a ReceivedDebit for Treasury for platforms (November 7, lines 25–49, 174 and December 29, lines 25–49, 116). Both guides tell you to account for refunds and partial amounts, require `reason` for evidence updates, allow incomplete supporting fields at creation and validate reason-specific evidence at submission. Files remain limited to PDF or JPEG up to 5 MB, legible on a black-and-white fax, with evidence included directly and no external links. Submission still bars resubmission and leaves only API metadata editable (November 7, lines 13–25, 38, 57, 71, 128–134, 155–171 and December 29, lines 13–25, 38, 57, 71, 92, 97–113). The withdrawal heading changed from “Withdrawing” to “Request a dispute withdrawal”. Both captures direct you to contact Stripe Support immediately. Stripe can withdraw only within 24 hours of submission to the card network (November 7, lines 231–233 and December 29, lines 173–175).

Approved in the independent source review.

## S3290 · Settlements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-settlements.md` → `raw/stripe-issuing-settlements-2026-12-29.md`.

**For Settlements, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe normally reconciles transactions and settles on the issuer’s behalf unless the network requires direct settlement, for example when the issuer uses its own BIN. Eligible Issuing platforms can request access through their Stripe account manager or Stripe Support. The network moves funds each business day for transactions cleared since the previous cycle, and Stripe provides daily settlement reports and component details (December 29, 2026, lines 9–26). Stripe creates a `pending` Settlement on receipt of the network report and sends `issuing_settlement.created`. Linking its ID to transactions triggers `issuing_transaction.updated`. Once Stripe reconciles all transactions in the clearing file, it changes the Settlement to `complete` and sends `issuing_settlement.updated`. That event identifies reconciliation completion without proving funds moved (lines 55–63). Use the `settlement` filter on both list APIs to reconcile transaction and dispute amounts. The Visa example mixes a test-mode Settlement with live-mode components, so it illustrates the calculation without demonstrating a single-mode ledger (lines 96, 113–118, 137, 153, 163–168, 185 and 195–197).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

Both November 7 and December 29, 2026 retain eligible-platform access, Stripe’s default settlement role, the network-required direct settlement exception and daily reporting (both captures, lines 9–26). November 7 described Stripe setting `transactions_reconciled=true` after reconciling every transaction. December 29 explicitly identifies the `pending` to `complete` status change as that step. Both already documented `issuing_settlement.updated` for this transition (both captures, lines 55–61). The examples replace `settlement_date` with `clearing_date` and change the dispute ID prefix from `idsd_` to `idpsd_`, the object from `issuing.dispute_financial` to `issuing.dispute_settlement_detail` and `event_type` from `arbitration` to `win` (both captures, lines 47, 105, 178–179 and 187). The first transaction amount changes from −347,647,577 to −347,649,577. With the unchanged −1,000 transaction and +1,000 dispute, the displayed sum now matches `transaction_amount` of −347,649,577. The calculation rules and mixed `livemode` values remain unchanged (both captures, lines 96, 109, 130–153, 180–185 and 195–197). The guide establishes neither a required schema migration nor removal of the earlier flag.

Approved in the independent source review.

## S3297 · Onboard and launch a stablecoin-backed card program

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-stablecoin-cards-onboarding.md` → `raw/stripe-issuing-stablecoin-cards-onboarding-2026-12-29.md`.

**For Onboard and launch a stablecoin-backed card program, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs the program operator to contact Stripe sales and sign the addendum. Stripe schedules kickoff and sets up the sandbox and Bridge developer account. Choose Managed for Stripe-managed products and preapproved user flows or Bespoke to customize the program and maintain core card activities yourself. After kickoff, submit required documents through the project board for review by Stripe and its partners (lines 9–22, 34). Test customer, cardholder and card creation and authorization and webhook handling in the sandbox and with up to 10 internal employees in production under 50 USD lifetime limits. Production testing typically begins about 2 weeks after contract signature (lines 28–31, 38–40). Before external launch, present the issuing bank’s terms and record each cardholder’s acceptance, provide statements at least monthly, meet network support rules or use Managed Support, and maintain a monthly complaint intake, resolution and reporting process. Follow both marketing guidelines and obtain Stripe and bank partner approval before publishing materials (lines 41–45). External launch requires Stripe, sponsor bank and card network approval. The table lists no external cardholder limit and gives typical launch times of 4 weeks for Managed and 8–12 weeks for Bespoke after contract signature, without guaranteeing approval by those dates (lines 9, 28–34).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe estimated production testing about 2 weeks after kickoff and external launch 6–8 weeks after kickoff, with no lifetime amount stated for internal testers (lines 15–25). On December 29, 2026, the guide adds Managed onboarding using Stripe-managed products and preapproved user flows and Bespoke onboarding with operator-managed core card activities. It measures production testing at about 2 weeks and external launch at 4 weeks for Managed or 8–12 weeks for Bespoke from contract signature. It also specifies 50 USD lifetime limits for internal testers (lines 15–34). These are revised planning estimates and a newly documented testing limit, not example edits or evidence of a rollout. Both captures retain the signed addendum before kickoff, sandbox testing, a maximum of 10 internal production testers, no external-stage cardholder cap, project-board review and approval by Stripe, the sponsor bank and the card network. Neither guarantees a launch date. The integration, terms acceptance, statements, support or Managed Support, complaints and prepublication marketing approval requirements are unchanged (November 7 lines 9–13, 19–36 and December 29 lines 9–13, 28–45).

Approved in the independent source review.

## S3299 · Test stablecoin-backed cards

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-issuing-stablecoin-cards-testing.md` → `raw/stripe-issuing-stablecoin-cards-testing-2026-12-29.md`.

**For Test stablecoin-backed cards, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

For a Bridge integration, connect one Stripe sandbox to one Bridge sandbox, install the Bridge Cards app and call `POST /v0/cards/enable` with a Bridge sandbox API key, the Stripe sandbox account ID and the `consumer` or `commercial` program type. Enable Connect for commercial programs. Stripe then enables stablecoin-backed Issuing in that sandbox. Stripe financial account funding requires only a Stripe sandbox (December 29, 2026, lines 7–30). Request the Bridge customer’s `cards` endorsement, create commercial cardholders on the connected account Bridge creates and link the card through `crypto_wallet`. Simulate a Bridge wallet deposit or obtain non-custodial test tokens. On EVM testnets, approve the spender contract. On Solana devnet, derive the delegate using merchant ID `1` and the devnet USDC mint, then submit the delegation. Program-specific issuer contracts are required only on mainnet (lines 34–82). Simulate purchases through Stripe’s Dashboard or API. Bridge processes each authorization against the wallet. For non-custodial wallets, check `crypto_transactions` and match the transaction hash in the testnet explorer. The confirmed transaction shown is an example (lines 86–110). Optional local webhook forwarding requires Stripe CLI v1.51.0 or later (lines 114–120).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the optional local webhook example used `stripe listen --forward-to localhost:3000/webhooks/stripe` without stating a minimum CLI version (lines 112–118). On December 29, 2026, the guide explicitly requires Stripe CLI v1.51.0 or later for local forwarding and adds `--all-snapshot` to that example (lines 112–120). The example does not establish a new subscription requirement or rollout date. Both captures retain the linked Stripe and Bridge sandbox setup, commercial Connect requirement and Stripe-only exception for financial account funding (lines 7–30). Both require non-custodial testers to submit an approval to the EVM spender contract or derive the Solana devnet delegate using merchant ID `1` and the devnet USDC mint and submit the delegation. Program-specific issuer contracts remain required only on mainnet (lines 44–82). Both direct testers to verify non-custodial authorizations against real testnet transactions using `crypto_transactions` and a block explorer (lines 9 and 86–110).

Approved in the independent source review.

## S3848 · Enable currency conversion using the FX Quotes API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-fx-quotes-api.md` → `wiki/sources/source-stripe-fx-quotes-api.md` → `raw/stripe-payments-custom-localize-prices-fx-quotes-api-2026-12-29.md`.

**For Enable currency conversion using the FX Quotes API, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A merchant with preview access can request a quote for a supported currency pair, region and usage to price commercial sales on Stripe. Certain MCCs are excluded and merchants cannot selectively use favorable extended quotes. The SDK instructions pair a beta SDK with a preview API version. Ruby shows `14.0.0-beta.1` with `2025-07-30.preview`, while direct curl uses `2025-03-31.preview` (2026-12-29 L22–61, L187–192, L196–223). Account for the displayed amount, rates and fees, balance credit and price refresh timing. Divide the home price by `exchange_rate` to pass the FX fee to the customer or `base_rate` to absorb it. International payment method fees can also apply (L15–20, L63–71, L105–110). For a supported payment lock, send the localized amount in minor units and the `fx_quote` ID on the `PaymentIntent`. The UK example uses 12500 for 125 USD. The quoted rate applies while valid, subject to withdrawal or early invalidation. `none` is informational. Instant currency conversion separately allows only five minutes at the standard conversion fee with no extra lock fee (L28–32, L117–167, L181–194). Expiry or significant drift triggers `fx_quote.expired`. Attaching an expired quote to a `PaymentIntent` or `Transfer` returns HTTP 400. Refresh the quote and prices. Only some non-card methods taking more than 24 hours use the mid-market fallback if the quote expires or significant market changes make it unusable. Disputes and refunds convert to the presentment currency at the current rate (L169–179).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The 2026-11-07 custom guide’s UK merchant example sent `lock_duration=day` and `amount=125` in USD. On 2026-12-29 it sends `lock_duration=hour` and `amount=12500`. Both versions specify an hour, calculate 125 USD from 100 GBP at 0.8, attach `fx_quote` and require minor units. These are example corrections under `2025-03-31.preview`. The separate EUR-to-GBP request still uses `day` (both L52–61, L137–167). December newly documents that instant currency conversion permits only a five-minute lock and charges the standard conversion fee with no additional lock fee. November contains no corresponding note. This establishes a documentation change without dating a rollout (November L181–194, December L181–196). Both retain the same preview access and commercial-use restrictions, prohibition on selective use, pricing considerations, current-rate treatment of disputes and refunds, supported currency groups and ordinary lock premiums (both L15–36, L169–192). Payment and transfer durations and informational quote eligibility are unchanged (November L196–217, December L198–219).

Approved in the independent source review.

## S3851 · Customer balance

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-customer-balance.md` → `raw/stripe-payments-customer-balance-2026-12-29.md`.

**For Customer balance, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 guide, Stripe credits overpayments and unreconciled bank transfers to the customer’s cash balance by currency. You can use available funds only for that customer’s future payments or return up to the available amount to their bank. Direct top-ups are prohibited. Invoice credit offsets future invoices and cannot fund a direct payment. Billing credit grants separately cover eligible usage-based charges (lines 9–21). To inspect cash, expand `cash_balance` on the Customers endpoint, using the Account ID for a customer-configured Accounts v2 Account. The guide describes Accounts v2 as generally available for Connect and Global Payouts and in public preview for others, with a preview API version required for participants (lines 25–36). You can pay through the Dashboard or API. Enable bank transfers in Dashboard before creating a `customer_balance` PaymentIntent. The examples use `customer_account` for Accounts v2 and `customer` for Customers v1. Payment succeeds with sufficient cash and fails otherwise. Use bank-transfer funding to collect a shortfall. The example’s `confirm=true` alone does not establish success (lines 124–162).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The 2026-11-07 guide described customer balances as cash and credit and identified Accounts v2 as generally available for Connect users. The 2026-12-29 guide explicitly identifies invoice balance as customer credit balance, distinguishes separate Billing credit grants for eligible usage-based charges and also names Global Payouts for Accounts v2 general availability. Both describe public preview for other users and require preview participants to specify a preview API version. These are documented scope changes, with no launch date established (both captures, lines 9, 29). Both retain same-customer cash payments and bank returns up to available funds, prohibit direct top-ups and limit invoice balance to future invoice offsets rather than direct payment (both, lines 13–21). The revised curl quoting, `-G` retrieval syntax and sample Customer ID leave `cash_balance` expansion, the customer-configured Account ID route and the `customer_account` versus `customer` payment examples unchanged. Both instruct you to enable bank transfers in Dashboard before creating the intent and describe success with sufficient cash, failure otherwise and bank-transfer funding for a shortfall (2026-11-07 lines 25–44, 125–167 and 2026-12-29 lines 25–43, 124–162).

Approved in the independent source review.

## S3862 · Reconciliation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-customer-balance-reconciliation.md` → `raw/stripe-payments-customer-balance-reconciliation-2026-12-29.md`.

**For Reconciliation, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe automatically applies available same-currency cash, including earlier transfers, to incomplete PaymentIntents and open invoices that are current or became overdue within 365 days. You can change the account default or override a customer. In manual mode you apply funds through the Dashboard or API to incomplete or partially funded PaymentIntents or open invoices, including overdue ones (December 29, 2026, lines 11–20, 56–89). Stripe can partially fund an incomplete PaymentIntent on arrival. Automatic partial payment of a non-Connect invoice requires you to enable automatic partial reconciliation and the customer to put the invoice number in the transfer memo. At finalization, existing funds stay unapplied unless sufficient after the configured underpayment threshold. Connect invoices require the full remaining amount. Dashboard **Cash Balance** requires bank-transfer acceptance and a customer cash balance in the invoice currency. Only non-Connect invoices support partial Dashboard funding (lines 50–52, 102–106). The Ruby example verifies `customer_cash_balance_transaction.created` and processes a single `funded` transaction for eligible same-currency `customer_balance` PaymentIntents. Its oldest-first order is optional. Receipt establishes incoming funds, not payment completion. For a customer-configured Accounts v2 Account, expand the event Customer and use `customer_account` for balance retrieval (lines 123–193). You remain responsible for reconciliation. Stripe attempts a bank return at 75 days for each aged portion, which can fail. At 90 days it transfers any remaining aged portion to your Stripe balance. Coordinate directly with the customer to ensure receipt (lines 205–211).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described partial invoice funding without a Connect distinction or explicit Dashboard visibility conditions (lines 50–52, 102–104). On December 29, 2026, Stripe explicitly requires full remaining coverage for Connect invoices. Dashboard **Cash Balance** requires an invoice accepting bank transfers and a customer cash balance in its currency. Partial Dashboard funding is limited to non-Connect invoices (lines 50–52, 102–106). Both dates retain automatic reconciliation by default, the 365-day overdue window for open invoices, the same currency-specific matching priorities, automatic partial-payment setting and invoice-number memo requirement for eligible invoices, and the finalization threshold check (both lines 11–52). December adds Global Payouts alongside Connect to the Accounts v2 general-availability description. Other users remain in public preview and preview participants must specify a preview version. Customer-configured Accounts still use the Account ID through the Customers API (both lines 71–81). The Ruby example changes `client.v1.customers.retrieve_cash_balance(customer_id)` to `client.v1.customers.cash_balance.retrieve(customer_id)` before and after funding. The transaction-level `funded` check and balance recheck remain unchanged. No SDK migration requirement is stated (November lines 121–195, December lines 123–197). December adds a Dashboard access request for misdirected transfers and identifies credit balance and invoice balance as the same invoice-offset ledger, separate from payment cash balance and billing credit grants. November described invoice credits at finalization (November lines 195–199, 216–218, December lines 199–203, 220–222). These documentation changes establish no rollout date.

Approved in the independent source review.

## S4064 · The Off-Session Payments API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-off-session-payments.md` → `wiki/sources/source-stripe-off-session-payments-api.md` → `raw/stripe-payments-off-session-payments-2026-12-29.md`.

**For The Off-Session Payments API, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs the merchant to obtain the customer’s explicit consent to save a payment method and charge it off-session, use it only for agreed purposes and retain the written agreement. The merchant is responsible for applicable laws, regulations and network rules. Terms must cover the specified payment or series, timing, frequency, amount calculation and a cancellation policy for subscriptions. A checkbox is one example (L49–62). Checkout Sessions requires line items and can save a method with or without payment. Payment Intents accepts the final amount calculated by the merchant’s checkout. Setup Intents saves details without an initial charge (L39–47). The merchant can initiate recurring or unscheduled payments with one `POST /v2/payments/off_session_payments`. The `2026-12-16.preview` example shows a recurring card payment with `retries.enabled=true`. Stripe can handle retries, and configured Smart Retries uses AI to select retry times. Initiation and retry scheduling do not establish payment success or account access (L5–37).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe identified a private preview, offered an access request and illustrated `2026-04-22.preview` with `amount`, `cadence=recurring` and `retry_details.retry_strategy=best_available` (L9–32, L61–73). On December 29, 2026, the notice and form are absent. The `2026-12-16.preview` example nests the same value of `1000` and currency `usd` under `raw_amount.amount`, shows `retries.enabled=true` and places `recurring` under `payment_method_options.card.stored_credential_usage` (L5–37, L62). Neither a mandatory migration nor broader access follows from those edits. Both guides describe initiating recurring or unscheduled payments and configuring Smart Retries to improve the chance of success without guaranteeing it (November L7–16, December L7–14). December explicitly names Stripe Checkout and clarifies that consent must cover both saving and off-session charging. Both retain Checkout Sessions’ line item requirement, Payment Intents’ final-amount approach, Setup Intents’ no-initial-payment option, use limited to agreed terms and retention of the written agreement, including cancellation terms for subscriptions (November L36–59, December L39–62).

Approved in the independent source review.

## S4086 · Pay with Stripe balance

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-balance-pay.md` → `wiki/sources/source-stripe-balance-pay.md` → `raw/stripe-payments-pay-with-balance-2026-12-29.md`.

**For Pay with Stripe balance, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 Accounts V2 preview guide, a Connect platform providing payments functionality can collect subscription fees only from an active account it controls that has accepted a `full` service agreement. Obtain the account’s approval first, use Billing for recurring payments and explicitly select Stripe balance payments. Dynamic Payment Methods are unavailable. Only processing earnings qualify, excluding top-ups and charges for other goods or services (L11–26, L50–52, L119–123). The account’s country determines supported currencies. Australian and Singaporean platforms may collect only domestically. For a nondefault currency, the account must include that currency. Create a Price per product and currency for multicurrency collection. Stripe converts to the platform’s default currency (L129–148, L177–178). Successful payments confirm immediately and funds settle to the platform the same day domestically or the next day across eligible borders (L125–127). Insufficient available funds in the presentment currency cause `insufficient_funds` regardless of other balances. Listen for `invoice.payment_failed`. The PaymentIntent becomes `requires_payment_method`. A first invoice leaves the subscription `incomplete` and, if unpaid within 23 hours, becomes `void` as the subscription becomes `incomplete_expired`. A failed renewal stays `open` with the subscription `past_due` during retries. If retries are disabled or exhausted, failed payment settings determine `past_due`, `unpaid` or `canceled`. An `unpaid` subscription generates `draft` invoices each billing period (L186, L213–220).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

For Connect platforms collecting subscription fees from connected accounts in the Accounts V2 preview, November 7, 2026 described a failed PaymentIntent as `requires_action`, the subscription as `incomplete` for the current invoice and subsequent invoices as `draft` (L11–26, L215–219). December 29, 2026 specifies `requires_payment_method`. For a failed first invoice the subscription remains `incomplete` until payment or expiry. If unpaid within 23 hours, the subscription becomes `incomplete_expired` and the invoice becomes `void`. A failed renewal remains `open` and the subscription is `past_due` during retries. With retries disabled or exhausted, failed payment settings determine whether it stays `past_due`, becomes `unpaid` or becomes `canceled`. Continuing `draft` invoices are specified for `unpaid` subscriptions (L11–26, L215–220). Both guides direct platforms to listen for `invoice.payment_failed`. Both retain the presentment-currency funds requirement and, when enabled for recurring invoice shortfalls, a first retry at least 24 hours after failure and a second if needed on the Sunday following the first retry (November L186, L215, L221–230 and December L186, L215, L222–231). The revised failure instructions are substantive, with no example change or evidence of when runtime behavior changed.

Approved in the independent source review.

## S4104 · Payment status updates

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payment-intents.md` → `raw/stripe-payments-payment-intents-verifying-status-2026-12-29.md`.

**For Payment status updates, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, your integration reads the PaymentIntent’s `status` through the API. A Dashboard user can open the payment and inspect its JSON in Workbench Inspector. **Failed** can describe several Intent states, while a failed payment attempt returns the Intent to `requires_payment_method` for retry (lines 9, 15–31). Stripe.js normally handles required actions automatically. Advanced integrations can inspect `next_action` for method-specific steps. Required authentication delays `confirmPayment` resolution until completion or timeout. When `confirmPayment` resolves successfully and returns a PaymentIntent, its status is `succeeded` or `requires_capture` for later capture. Independent retrieval with `retrievePaymentIntent(clientSecret)` can show other states, including `requires_action` (lines 35–37, 43–69, 73–92). Use client checks for customer feedback. Customers can leave before fulfillment starts, so configure a server route and corresponding Dashboard webhook endpoint. The payload contains the PaymentIntent, and the Ruby example verifies the signature before handling success or failure (lines 98–147). Fulfill asynchronously on `payment_intent.succeeded`. For delayed confirmation, wait through `processing` for success or failure, which can take several days. `amount_capturable_updated` signals authorization to capture available funds. On failure, inspect `last_payment_error`, prompt for another payment method and reuse the Intent (lines 28–30, 100, 149–160).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe showed local webhook forwarding with `stripe listen --forward-to` and stated no minimum CLI version (lines 166–170). On December 29, 2026, it specifies Stripe CLI v1.51.0 or later for that local step and shows `--all-snapshot` (lines 162–168). The example establishes no new production subscription requirement. The webhook glossary changed from an HTTPS JSON notification to a configurable endpoint. Both captures direct you to configure a server route and Dashboard endpoint, receive the PaymentIntent in the payload, wait for delayed payments to succeed or fail, and fulfill asynchronously on `payment_intent.succeeded`. Polling remains less reliable and can trigger rate limits (November lines 102–110, 161–164, December lines 98–106, 157–160). Both distinguish a Dashboard **Failed** label that can represent several states from a failed payment attempt that returns the Intent to `requires_payment_method` for retry (November lines 25–35, December lines 25–31). The Charge listing example changed `PAYMENTINTENT_ID` to `PAYMENT_INTENT_ID`, leaving the `payment_intent` query parameter unchanged (November lines 191–196, December lines 189–194).

Approved in the independent source review.

## S4107 · Payment method configurations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-method-configurations.md` → `wiki/sources/source-stripe-payment-method-configurations.md` → `raw/stripe-payments-payment-method-configurations-2026-12-29.md`.

**For Payment method configurations, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

A merchant or Connect platform using dynamic payment methods with Payment Element or Checkout selects a configuration for the checkout scenario. Start with **Default Config** or create another configuration in the Dashboard or API. A new Dashboard configuration starts with all methods disabled. Set it to **Active**, save and enable the desired methods. Stripe ranks enabled methods and customers see only those compatible with the payment location, currency and applicable restrictions (December 29, 2026, lines 13–24, 28–68 and 127–129). For deferred creation, pass the ID through Web `paymentMethodConfiguration` or iOS and Android PaymentSheet `paymentMethodConfigurationId`. On the server, pass `payment_method_configuration` when creating a PaymentIntent or, without a Payment Element, a Checkout Session. The PaymentIntent example explicitly enables `automatic_payment_methods`, which the guide says is optional and enabled by default on the latest API version it describes (lines 74–122 and 133–146). For individual transactions, `excluded_payment_method_types` can supplement the configuration on PaymentIntents, SetupIntents, Checkout and Payment Element. Apple Pay, Google Pay and Link require integration-specific `wallets` controls for per-transaction visibility (lines 148–163).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the deferred PaymentSheet examples omitted `captureMethod` and Android supplied `paymentMethodConfigurationId` in the constructor (lines 89–111). On December 29, 2026, iOS shows `.automaticAsync`, Android shows `PaymentSheet.IntentConfiguration.CaptureMethod.AutomaticAsync` and Android sets the same ID through `.paymentMethodConfigurationId("pmc_234")` (lines 89–110). Neither capture establishes a required capture mode or SDK version. December corrects the combined-use spelling from `excluded_payment_methods_types` to `excluded_payment_method_types`. Both guides allow configurations alongside transaction-level exclusions and direct readers to integration-specific `wallets` controls for Apple Pay, Google Pay and Link (November lines 151–164, December lines 150–163). Both retain the dynamic Payment Element or Checkout prerequisites, separate Dashboard activation and method enablement, and filtering and ranking of enabled methods. Both describe `automatic_payment_methods` as optional and enabled by default on the latest API version described, without naming that version (both lines 17–24 and 28–68, November lines 128–147, December lines 127–146).

Approved in the independent source review.

## S4120 · The Payment Records API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-records.md` → `wiki/sources/source-stripe-payment-records.md` → `raw/stripe-payments-payment-records-2026-12-29.md`.

**For The Payment Records API, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

With Orchestration enabled, Stripe automatically creates a `PaymentRecord` for each on-Stripe `PaymentIntent`. For an off-Stripe payment, your integration reports the amount, payment method, processor and relevant timestamps. Stripe creates an associated attempt and returns its ID in `latest_payment_attempt_record` (December 29, 2026, lines 21–24 and 137–148). Report failures and retries against the same record, and report full or partial refunds after the processor has handled them. The guide allows a different processor on retry, but its example shows only the initiation time and payment method. Reporting records the outcome without establishing settlement (lines 153–187). Only preview users can inspect the append-only event entries for each attempt (lines 41 and 251–267).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the attempt-list example used integers for `amount_requested`, `amount_guaranteed` and `amount_failed`. On December 29, 2026, it used `currency` and `value` objects with `usd` and the same numeric values (both captures, lines 232–247). The curl edits renamed ID placeholders and quoted list filters without changing the parameter names (both captures, lines 31, 147, 169, 229 and 272). Both guides retain automatic on-Stripe record creation with Orchestration enabled, manual off-Stripe reporting and preview-only access to attempt entries (lines 21–24, 137 and 253). The example edits do not establish a versioned API change or a new integration requirement.

Approved in the independent source review.

## S4150 · Build an advanced integration with the Payment Intents API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-payment-intents-quickstart.md` → `raw/stripe-payments-quickstart-payment-intents-2026-12-29.md`.

**For Build an advanced integration with the Payment Intents API, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In Stripe’s December 29, 2026 web quickstart, the merchant’s server calculates the catalog total and currency before displaying Elements, including tax if enabled. The browser initializes Elements in payment mode and adds `setupFutureUsage: "off_session"` when saving details. After the customer submits, `elements.submit()` validates the form and collects wallet details. On error, let the customer retry before creating an Intent. On success, the server creates a `PaymentIntent` with matching values and returns its client secret. The browser calls `stripe.confirmPayment` with Elements, the secret and a `return_url`. Authentication may require a 3D Secure modal or redirect. Show immediate errors for retry (L2347–2357, L2425–2437, L2497–2517). The return page displays status. For fulfillment, the merchant verifies Stripe’s webhook signature and waits for `payment_intent.succeeded`, handling `payment_intent.processing` and `payment_intent.payment_failed` separately. Client callbacks can be missed or manipulated (L2519–2533, L2759).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The November 7, 2026 development example used `stripe listen --forward-to localhost:3000/api/webhooks` without a stated CLI minimum. The December 29, 2026 example requires Stripe CLI v1.51.0 or later and adds `--all-snapshot` for that local listener. Production instructions change `npm build` to `npm run build` (November L2158–2175, December L2156–2176). Sample dependencies move from Stripe Node `^23.0.0`, `23.0.0` and `^16.12.0` to `^23.4.0`, `23.4.0` and `^23.4.0` respectively, Go from `v87.0.0` to `v87.3.0` and Python from `16.0.0` to `17.2.0`. These are sample edits, with no universal SDK minimum established (November L1821–1890, December L1819–1888). Both captures recommend Checkout Sessions with the Payment Element for most integrations. Both describe `automatic_payment_methods` as optional on the latest API version because Stripe enables the functionality by default. Both retain server-calculated totals, creation after successful validation, browser confirmation and signature-verified webhook handling with fulfillment after success (November L7, L154, L2330–2340, L2480–2516, L2742, December L7, L152, L2347–2357, L2497–2533, L2759).

Approved in the independent source review.

## S4211 · Receive payouts from Stripe

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payouts.md` → `wiki/sources/source-stripe-payouts.md` → `raw/stripe-payouts-2026-12-29.md`.

**For Receive payouts from Stripe, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 guide, you add or edit your bank account in Dashboard Payout settings using the details required for its location and matching its currency to the configured currency. Connect platforms follow separate guidance, and some destinations are restricted to Connect cross-border payout accounts (lines 7–30). Funds below the applicable payout minimum remain in Stripe until your balance increases. Stripe sends available funds according to your schedule. If you disable automatic payouts, you must initiate payouts through the Dashboard or API. Brazil and India require daily automatic payouts, Japan defaults to manual and offers weekly or monthly but no daily payouts, and Thailand defaults to daily automatic payouts. Restrictions may differ for Connect cross-border payouts or Global Payouts (lines 1046–1088 and 1214–1220). Settlement determines availability. New accounts start with initial timing and Stripe automatically applies a listed default when the account qualifies. Risk criteria can prevent the switch. The separately scheduled first payout typically completes within 7–14 days after the first successful live payment, depending on industry, country and risk. Dashboard dates are estimates and banks can take longer (lines 9–13, 1097–1103 and 1130–1134). Your bank must accept credits and debits. If further payments do not cover a deficit, Stripe debits the bank through a negative payout. Handle negative `amount` values in `payout.*` events and a positive `amount` on the corresponding balance transaction, whose `type` and `reporting_category` are both `payout` (lines 1283–1289). A `paid` payout can become `failed` within five business days. Re-enter correct details for retry at the next scheduled interval. If details are correct and another issue caused the failure, contact your bank and resolve it before selecting **Resume Payouts**. Contact Stripe if you still receive neither the payout nor a failure notification within a reasonable time. You bear fees or losses from incorrect details, and Stripe might be unable to recover misdirected funds (lines 2975–2983).

PASS · Q1 covers receiving bank payouts from the available Stripe balance. The account holder configures the bank destination and initiates manual payouts where permitted. Stripe schedules payouts separately from settlement availability and applies a listed default settlement timing automatically upon qualification. The answer preserves country restrictions, payout minimums, first-payout estimates, bank delays, negative payout handling, failure recovery and responsibility for incorrect details. December 29, 2026 lines 7–30, 1046–1088, 1097–1103, 1130–1134, 1214–1220, 1283–1289 and 2975–2983 support these claims.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the country table introduction linked initial settlement timing to the first payout and default timing to subsequent payouts. On December 29, 2026, it says new accounts start on initial timing and Stripe automatically moves qualifying accounts to a listed default without user action. Risk criteria can still prevent the change. December explicitly separates first-payout scheduling from settlement. Both guides give a typical 7–14 days after the first successful live payment, depending on industry, country and risk, with possible additional bank delay (both lines 9–13 and 1130–1134). The country schedules and manual payout limits remain unchanged. December adds Global Payouts alongside Connect cross-border payouts as a possible exception to country restrictions (both lines 1068–1088). Both describe debiting a bank account when further payments do not cover a negative balance and require credit and debit support. December adds instructions to handle negative Payout `amount` values in events such as `payout.created`, `payout.paid` and `payout.failed`. The balance transaction has a positive `amount`, with `type` and `reporting_category` both `payout` (November lines 1286–1290, December lines 1283–1289). Belgium’s IBAN example changes from `BE12345678912345` to `BE62510007547061` with a 16-character annotation. Qatar’s SWIFT/BIC example changes from `AAAAMK2XXXX` labeled 11 digits to `AAAAQAQAXXX` labeled 11 characters. Qatar remains restricted to Connect cross-border payout accounts (both lines 127–131 and 773–780). The UAE `tok_visa_credit_ae` test number changes from `4000007840000006` to `4000007840000001`, retaining the unsupported credit-card outcome and test-key restriction (November lines 2654–2656 and 2703, December lines 2653–2655 and 2702). These example edits do not establish new live eligibility or validation rules. Brazil and India retain the same settlement periods in reformatted rows (November lines 1144–1146 and 1160–1161, December lines 1144 and 1158).

PASS · Q2 correctly compares the November 7 and December 29, 2026 payout guides. December clarifies qualification for automatic settlement timing changes and separate first-payout scheduling, adds Global Payouts as a possible country restriction exception and documents negative payout event amounts with positive balance transaction amounts. The first-payout estimate, risk qualification, manual limits and bank debit rule remain consistent. Both captures support these findings at lines 9–13, 1068–1088 and 1130–1134, with November lines 1286–1290 and December lines 1283–1289 covering negative payouts. The Belgium and Qatar examples, UAE test fixture and Brazil and India formatting changes are accurately distinguished from requirements at the cited dated locations.

## S4274 · Risk setting and risk controls

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-risk-settings.md` → `raw/stripe-radar-risk-settings-2026-12-29.md`.

**For Risk setting and risk controls, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

On a supporting Radar plan, choose a preset on the Dashboard’s Risk controls page or use **Edit configuration** to backtest and set a Fraudulent dispute threshold. A threshold outside the presets displays Manual mode. If the default classic high-risk rule is enabled, the risk score threshold option is hidden. First enabling a risk setting permanently disables that rule, while custom rules remain effective (2026-12-29, lines 9–43, 167–176). For a supported control, select **Adjust traffic allocation**, choose a percentage and click **Apply**. At 100% the control acts on every match. At 0% it only reports matches, other rules and controls can still act, and retries stay in the same transaction bucket (lines 47–57). For private-preview bank rerouting, use `:fraudulent_dispute_score:` for customer-initiated returns or `:bank_initiated_return_score:` for funding failures that can surface days later. The latter covers only ACH Direct Debit through `us_bank_account` and SEPA Direct Debit, with SEPA limited to merchants processing bank payments on Stripe. Legacy `ach_debit` is unsupported (lines 135–159).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

Both 2026-11-07 and 2026-12-29 retain plan-dependent presets, custom Fraudulent dispute backtesting, Manual mode outside the presets and independent custom rules (both lines 9–43). First enabling a setting still permanently disables the default classic high-risk rule (November lines 147–156, December lines 167–176). December adds traffic allocation for supported controls, including 0% reporting without enforcement by that control, 100% enforcement on every match and stable retry buckets. The approximate 5% blocking example is illustrative, not a required starting allocation (November lines 43–49, December lines 43–59). November listed cards, ACH Direct Debit and SEPA Direct Debit for the 0–99 fraudulent dispute score and described custom blocking. December retains those methods and blocking, clarifies that the score predicts card disputes or customer-initiated bank returns, and identifies bank scoring and rerouting as private preview. It adds a separate private-preview 0–99 bank-initiated return score for rerouting only on ACH Direct Debit through `us_bank_account` and SEPA Direct Debit, with SEPA restricted to merchants processing bank payments on Stripe and legacy `ach_debit` excluded (November lines 125–141, December lines 135–161). The early fraud warning text now uses the existing preset name **Balance risk and revenue** in place of **Balanced** and retains **Maximize protection** (November lines 17–19, 67, December lines 17–19, 79). These edits establish documented guidance, not a launch date or account eligibility.

Approved in the independent source review.

## S4278 · Supported attributes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-rules-supported-attributes.md` → `raw/stripe-radar-rules-supported-attributes-2026-12-29.md`.

**For Supported attributes, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Merchants write Radar rules for screened transactions using payment methods supported for their account. `bacs_debit` is an example, and a rule dependent on a method-specific non-Boolean attribute cannot act on another method’s transactions because Radar treats that input as missing (December 29, 2026 lines 17–29, 172, 258). The private-preview `bank_initiated_return_score` estimates failure from a bank-initiated return on a 0–99 scale for ACH Direct Debit using `us_bank_account` or SEPA Direct Debit for businesses processing bank payments through Stripe. Legacy `ach_debit` is excluded. In private preview, `blocked_transactions_*` includes rerouted payments, while charges-only blocked counters remain unaffected (lines 40, 228, 456–463). Connect platforms can review, block or allow connected-account transactions subject to charge type and Radar tier. Account rules can submit the account itself for review where the tier supports them. Only certain plans have the private preview for reviewing or blocking Treasury inbound transfers and received credits (lines 683–697, 768–777, 845–866).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described Accounts v2 as generally available for Connect. On December 29, 2026, it also named Global Payouts. Both captures place other Stripe users in public preview, require preview participants to specify a preview version and recommend customer-configured Account objects for most use cases (both dates, lines 9–15). November listed only `card`, `sepa_debit` and `us_bank_account` for `payment_method_type`. December gives examples including `bacs_debit` and permits any type Radar supports for the account. This resolves the earlier list discrepancy without establishing universal Bacs access. Method-specific non-Boolean inputs remain missing on other methods (November lines 170, 254, December lines 172, 258). Both dates recommend the same three 0–99 fraud scores and retain classic scoring. December adds a recommended private-preview 0–99 bank return score for ACH Direct Debit using `us_bank_account` and SEPA Direct Debit, with Stripe bank payment processing required for SEPA and legacy `ach_debit` excluded. The card-charge and supported-transaction distinction remains. December explicitly includes rerouted payments in private-preview blocked transaction counters while leaving charges-only blocked counters unaffected (November lines 33–41, 450–455, December lines 33–42, 456–463). December adds invoice `billing_reason`, missing when the invoice or reason is absent, and optional `radar_options.is_free_trial=true` at SetupIntent or PaymentIntent creation alongside Checkout or Billing detection. Radar Pro adds `elevated` to free-trial abuse levels and drops the card-only qualifier without confirming non-card coverage. Name verification now explicitly applies only to cards, as bot and refund abuse attributes already did (November lines 166–182, 213–216, December lines 167–184, 215–218). December also adds Mastercard virtual-card response fields for Plus and Pro. Lack of identification does not prove a physical card (November lines 280–287, December lines 284–293). December corrects `refund_count_on_card_all_time` from billing address to card over the past five years. In both Connect rule tables, daily disputed USD changes from the past week to the past day, and monthly and weekly refunded USD change from the past day to the past month and past week respectively. These description corrections do not establish a runtime change (November lines 408, 706, 726–727, 791, 817–818, December lines 414, 716, 736–737, 801, 827–828).

Approved in the independent source review.

## S4285 · Receipts and paid invoices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-intents.md` → `wiki/sources/source-stripe-receipts.md` → `raw/stripe-receipts-2026-12-29.md`.

**For Receipts and paid invoices, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

Stripe creates receipts for successful payments and refunds. For automatic email, provide the required public business details and a live-mode payment with a receipt address or a Customer email fallback. Enable **Successful payments** or **Refunds** as applicable. An explicit `receipt_email` at PaymentIntent creation sends on live success even with **Successful payments** off. Checkout uses `payment_intent_data.receipt_email`. Stripe waits for confirmed success, including delayed methods. Send test receipts manually from Dashboard **Receipt history** (2026-12-29, lines 9, 23–44, 48–63, 185–192).

For one-time purchases, enable **Create an invoice PDF** on the Payment Link or `invoice_creation[enabled]=true` on the Checkout Session and enable automatic receipts for email. After success, Checkout emails links to both PDFs. Send the receipt to demonstrate payment because the invoice PDF shows the payment date as the due date. Subscriptions generate invoices automatically (lines 73–116).

For direct charges, a platform sending its own receipts must omit the payment’s receipt email and ensure the connected account has **Successful payments** off. Its own platform setting does not apply. For eligible US nonprofits with MCC `8398` or `8661` and a Stripe-verified legal name and EIN, emailed payment receipts include a donation disclosure by default. Eligible accounts can disable it in **Customer emails**. Previously emailed receipts remain unchanged, while Dashboard **View receipt** uses current information and settings (lines 194–209, 226–250).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 and 2026-12-29, automatic payment emails required a recipient, public contact details and live-mode success, including confirmation for delayed methods. An explicit PaymentIntent `receipt_email` bypassed the **Successful payments** switch. Test receipts required manual sending (both captures, lines 23–44, 61–63). Both guides required enabling one-time invoice creation per Payment Link or Checkout Session and automatic receipts for email. December added that the paid invoice PDF shows the payment date as the due date and directs businesses to send the receipt to show payment (November lines 73–114, December lines 73–116).

November went directly from required contact details to localization. December documents a default disclosure on emailed payment receipts for US nonprofits with MCC `8398` or `8661` and a Stripe-verified legal name and EIN. Only eligible accounts can opt out under **Customer emails**. Earlier emails stay unchanged, while Dashboard **View receipt** uses current settings and details. The sample disclosure illustrates the wording (November lines 185–196, December lines 185–213).

Both dates assign direct-charge email settings to the connected account and destination charges and separate charges and transfers to the platform. December explicitly tells platforms sending their own direct-charge receipts to omit the payment receipt address and ensure **Successful payments** is off on the connected account, whose Dashboard users can change it. Either trigger can cause Stripe to email after live success (November lines 209–221, December lines 226–250). These additions establish documented guidance, not rollout dates. The branding edits retain square images of at least 128 × 128 pixels, PNG recommended or JPG, and a 512 KB maximum (November lines 155–174, December lines 157–174).

Approved in the independent source review.

## S4286 · Recurring payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-recurring-payments-overview.md` → `raw/stripe-recurring-payments-2026-12-29.md`.

**For Recurring payments, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The merchant creates a subscription and chooses whether Stripe sends each cycle’s invoice on configured terms or automatically charges the customer’s saved method. Organizations can view subscriptions across accounts but must create and analyze them at account level. For Checkout, the backend creates a Session with `mode=subscription`, omits `quantity` for usage-based prices and preserves `{CHECKOUT_SESSION_ID}` in the illustrated `success_url`. The guide ties activation to successful payment. In the illustrated Elements flow, the backend creates an `incomplete` subscription with `payment_behavior=default_incomplete` and returns `subscription.latest_invoice.confirmation_secret.client_secret` for frontend payment confirmation (2026-12-29 lines 86–104, 118–170 and 1242–1255). Merchants controlling their own schedule can save a payment method with the Setup Intents API outside checkout and use the Off-Session Payments API to charge it later when the customer is absent. The guide also shows saving details during checkout with a PaymentIntent and creating another PaymentIntent for the later charge. Saving details alone does not establish payment success (lines 61–63, 80 and 1062–1139). For a finite Billing plan, setting phase `duration` requires API `2025-06-30.basil` or later. The six-month example uses monthly pricing and `end_behavior=cancel` to cancel the subscription at phase end (lines 1276–1344).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07 the guide described PaymentIntents for saved-method charges and SetupIntents for collecting details outside checkout. On 2026-12-29 it also directs merchants to the Off-Session Payments API when the customer is absent, while retaining the PaymentIntent flow (November lines 91–101, 162 and 1161–1238, December lines 61–63, 80 and 1062–1139). For `send_invoice`, November required `days_until_due` for Stripe to mark an invoice past due. December accepts either `days_until_due` or `due_date`. Both illustrate 30 days (November lines 1286–1306, December lines 1187–1207). The installment examples replace `iterations=6` with `duration.interval=month` and `duration.interval_count=6`. December requires API `2025-06-30.basil` or later to set `duration`. Both illustrate six monthly payments and use `end_behavior=cancel` to cancel the subscription at phase end. The example change does not establish that `iterations` was removed (November lines 1375–1437, December lines 1276–1344). Checkout switches from Ruby to cURL, retains `mode=subscription` and the instruction to omit `quantity` for usage-based prices, and explicitly explains that Checkout replaces `{CHECKOUT_SESSION_ID}` on redirect. December also corrects November’s Elements prose from `inactive` to `incomplete` while awaiting payment, matching both captures’ response examples (November lines 202–241, 269, 680 and 1097, December lines 120–142, 170, 581 and 998).

Approved in the independent source review.

## S4304 · Payout reconciliation report

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-report-types-payout-reconciliation.md` → `raw/stripe-reports-report-types-payout-reconciliation-2026-12-29.md`.

**For Payout reconciliation report, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

You run the report for API use or download the Dashboard CSV to match payouts received in your bank account to underlying transactions. Period reconciliation and failed payout reports require `interval_start` and `interval_end`. Their itemized versions require `interval_start <= payout_balance_transaction.available_on < interval_end` plus other eligibility conditions. Where supported, `timezone` formats the effective time without shifting those bounds. Single-payout reports select by `payout` ID, while ending balance reports require only `interval_end` (December 29, 2026, L9–36, L292, L367–368, L460–461, L538, L573, L611, L663–664, L747, L782, L820, L894–895, L962, L1042–1043). In itemized payout reconciliation version 7, `automatic_payout_id` is set only for automatic schedules. The effective time comes from the payout balance transaction, distinct from the itemized transaction’s funds availability, and cannot establish expected bank arrival or receipt. Ending balance itemized version 4 uses that interpretation when an associated payout exists, while versions 1–3 retain expected-arrival wording (L44–45, L84–85, L157–159, L210–213, L1042–1047).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe described automatic payout effective time as expected bank arrival and balance deduction. On December 29, 2026, the itemized payout, failed payout, single-payout and ending balance version 4 schemas instead tied it to the payout balance transaction’s `available_on` and expressly excluded expected arrival and proof of receipt. Ending balance versions 1–3 kept the earlier wording (both dates L44, L84, L157–158, L210–211, L292, L367–368, L538, L663–664, L1042–1043). Both dates required both interval bounds for period and failed payout reports, `payout` for single payouts and `interval_end` alone for ending balances (L13–36). December clarified that itemized period and failed payout selection includes the start and excludes the end, subject to other eligibility conditions. Supported `timezone` formatting leaves API bounds intact, and single payouts are selected by ID (December L292, L367–368, L663–664, L1042–1043). Version 7 newly lists two nondefault fields, `terminal_location_id` and `terminal_reader_id`, for payments created with a Terminal reader (November L1118–1120, December L1118–1122). The Dashboard link changed labels at the same destination (both L9). These are documented schema and navigation edits, with no evidence of a rollout or changed run inputs.

Approved in the independent source review.

## S4757 · JavaScript API reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-js-sdk-reference.md` → `raw/stripe-terminal-references-api-js-sdk-2026-12-29.md`.

**For JavaScript API reference, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 Stripe Terminal JavaScript SDK reference, the app passes the backend-created PaymentIntent’s `clientSecret` to `collectPaymentMethod()`. It must set `allow_redisplay` if `setup_future_usage` is set and may display `config_override.surcharge_notice` during collection (lines 118–138). After successful collection, the app passes the updated PaymentIntent to `processPayment()`. For an optional `config_override.surcharge`, specify a positive `amount` in the smallest currency unit. Set `consent.collection` to `enabled` to show the customer a reader consent screen or `disabled` to skip it. The optional consent message can contain up to 220 characters. Processing returns a confirmed PaymentIntent on success or an error on failure (lines 148–164).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Stripe Terminal JavaScript SDK collection options omitted `surcharge_notice`, and the processing options described only `return_url` for redirect-based methods (lines 131–167, 209–219). On December 29, 2026, the descriptions and examples add an optional collection notice and optional processing surcharge configuration with a positive amount in the smallest currency unit, an `enabled` or `disabled` reader consent screen and an optional consent message of up to 220 characters (lines 127, 159). Both captures already record consent support and that message limit under October 30, 2025 (November lines 490–492 and December lines 408–410). The added documentation establishes no December launch or new mandatory surcharge step. Both still require successful collection before processing and use `return_url` only for redirect-based methods (November lines 198–224 and December lines 148–164). December also corrects the error row’s `cancelCollectReusableCard` to `cancelReadReusableCard`. Both method headings already used the latter name, and cancellation still requires an active `readReusableCard` operation (November lines 296–298, 460 and December lines 232–234, 378).

Approved in the independent source review.

## S4772 · Testing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-testing.md` → `wiki/sources/source-stripe-testing.md` → `raw/stripe-testing-2026-12-29.md`.

**For Testing, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The December 29, 2026 guide directs developers to simulate card and non-card payments in a sandbox using test values and test API keys for every API call, including interactive tests. These transactions move no funds. Never use real card details, and use separate cards when independent scenarios depend on card state (L7–L34, L838–L840). For delayed payments, register a webhook handler or listen locally with Stripe CLI v1.51.0 or later using `stripe listen --all-snapshot --forward-to localhost:4242/webhook`. Use server-side webhooks to determine fulfillment. Redirect outcomes can already be final depending on the method and configuration. Show a pending state on return when `paymentIntent.status` is `processing` (L1235–L1239, L1260–L1277, L1307–L1319, L1339). Wait for `payment_intent.succeeded` before shipping physical goods. On `payment_intent.payment_failed`, notify the customer, request another payment method and revoke any speculative digital access granted during `processing`. On cancellation, notify the customer and withhold fulfillment. For mobile PaymentSheet, enable `allowsDelayedPaymentMethods` to display delayed methods. Sheet completion leaves payment status unresolved, so fulfill only after `payment_intent.succeeded` arrives (L1268–L1272, L1341–L1345).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Dashboard and Connect embedded component users entered a test value in **Additional information** and selected **Submit evidence**. On December 29, 2026, Dashboard users completed the evidence form, selected **Select test outcome** during review and then chose the outcome to simulate. Connect embedded components kept the earlier procedure, the API kept `uncategorized_text`, and the simulated win, loss and inquiry escalation outcomes stayed the same (November L698–L709, December L607–L619). December specifies Stripe CLI v1.51.0 or later for local listening and adds `--all-snapshot` to November’s `stripe listen --forward-to localhost:4242/webhook`. Both dates allow a registered handler and require webhook-driven fulfillment for delayed payments (November L1329, L1350–L1358, L1416, December L1239, L1260–L1270, L1328). The `invalid_expiry_year` example changed from up to 50 years in the past, such as `95`, to `1970` or earlier. Neither date requires a special card for invalid data (November L638–L645, December L544–L551). December adds three card-number scenarios under default account settings. After payment succeeds, Stripe either creates a Smart Disputes eligible dispute with Smart Disputes status `requires_evidence` shortly afterward or automatically refunds the payment in full before creating a fraudulent dispute or inquiry, depending on the card. The existing partial-refund card still produces an asynchronous dispute for the unrefunded amount after a partial refund and none after a full refund. These examples establish no rollout date (November L665–L666, December L571–L575).

Approved in the independent source review.

## S3307 · The PaymentResponse object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-request.md` → `wiki/sources/source-stripe-js-appendix-payment-response.md` → `raw/stripe-js-appendix-payment-response-2026-12-29.md`.

**For The PaymentResponse object, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The browser integration receives a Stripe.js `PaymentResponse` with `token`, `paymentMethod` or `source` according to the `token`, `paymentmethod` or `source` listener. The handler should call `complete(status)` when it has processed the token data. The call must occur within 30 seconds, with no starting point specified in the appendix (2026-12-29, lines 7–24). It returns `void` and reports the result to the browser without independently confirming payment. `success` permits closure. With `fail`, the browser may reopen the interface or show a message and close. `invalid_payer_name`, `invalid_payer_phone`, `invalid_payer_email` and `invalid_shipping_address` allow more specific failure messages (lines 22–39). Each payer field requires an explicit request at creation. Final shipping details require `requestShipping` set to `true` at creation and at least one supplied `ShippingOption`. The recipient’s phone may differ from the payer’s, and Apple platforms omit `sortingCode` and `dependentLocality` (lines 41–79).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The 2026-11-07 appendix linked `paymentmethod` to `on_payment_method.md` and repeated “must” in the deadline sentence (lines 7, 24). The 2026-12-29 appendix links to `on_paymentmethod.md` and uses “must” once (lines 7, 24). Both instruct the Stripe.js handler to call `complete(status)` when it has processed the token data. Both separately require the call within 30 seconds and leave the starting point unspecified (lines 21–24 in both). The listener fields and browser responses remain unchanged, including optional specific failure messages (lines 9–39 in both). Both require explicit requests for individual payer fields at creation and `requestShipping` set to `true` at creation plus at least one supplied `ShippingOption` for final shipping details. Apple platforms still omit `sortingCode` and `dependentLocality`. `browserCard` remains an example of `walletName` (lines 41–83 in both).

Approved in the independent source review.

## S3312 · The UpdateDetails object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-request.md` → `wiki/sources/source-stripe-js-appendix-update-details.md` → `raw/stripe-js-appendix-update-details-2026-12-29.md`.

**For The UpdateDetails object, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the 2026-12-29 Stripe.js appendix, the integration passes `UpdateDetails` to `updateWith` when `PaymentRequest` fires `shippingaddresschange` or `shippingoptionchange`. Set `status` to `success` to let the customer proceed or `fail` to prevent the change. Only `shippingaddresschange` accepts `invalid_shipping_address`, which prevents the change with a more specific error (lines 8–19). Displayed items need not sum to the new total, and the browser defaults to the first shipping option (lines 21–31). For `applePay.deferredPaymentRequest`, `deferredBilling.amountType` set to `final` makes the Apple Pay sheet show the configured amount. Supply `freeCancellationDate` and `freeCancellationDateTimeZone` together if using either, with a tz database time zone (lines 33–34 and 53–68). These outcomes concern the payment interface and do not confirm payment completion.

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

The 2026-11-07 Stripe.js appendix listed recurring and automatic reload requests under `applePay` (lines 33–60). The 2026-12-29 capture adds `deferredPaymentRequest`. Setting `deferredBilling.amountType` to `final` displays the configured amount on the Apple Pay sheet. Supplying either `freeCancellationDate` or `freeCancellationDateTimeZone` requires the other. The listed tz database zone names are examples (lines 53–68). This establishes newly documented guidance, not a launch date. The recurring and reload wording changed without changing the listed fields (2026-11-07 lines 35–60, 2026-12-29 lines 35–52 and 69–76). Both captures retain `updateWith` for shipping address and option changes, `success` to proceed, `fail` to prevent the change and `invalid_shipping_address` for a more specific failure only on address changes. Line items still need not sum to the total, and the first shipping option remains the default (both dates, lines 8–31).

Approved in the independent source review.

## S3324 · Confirm the Checkout Session

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout-confirm.md` → `raw/stripe-js-custom-checkout-confirm-2026-12-29.md`.

**For Confirm the Checkout Session, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The browser integration calls Stripe.js `actions.confirm()` on the Checkout Session. It must read and display `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` from the checkout object or an error is thrown (December 29, 2026, lines 7–11). Pass `phoneNumber` only with `phone_number_collection.enabled` set to `true` and no mounted Address Element collecting a phone number. It then overrides `updatePhoneNumber`. If the Element collects the number, omit the option and Checkout uses that number automatically (lines 31–36). Supply `returnUrl` if Session creation omitted `return_url`. Successful confirmation redirects by default, while `redirect: "if_required"` redirects only for a redirect-based payment method (lines 15–16 and 25–26).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, Stripe.js documented that a supplied `phoneNumber` overrides an earlier `updatePhoneNumber` value (lines 31–34). On December 29, 2026, it explicitly requires `phone_number_collection.enabled` to be `true` and retains that override only when no mounted Address Element collects a phone number. Otherwise, omit `phoneNumber` and Checkout automatically uses the Element’s number (lines 31–36). Both dates require reading and displaying `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` to avoid an error. Both require `returnUrl` if Session creation omitted `return_url` and redirect after successful confirmation by default, with `redirect: "if_required"` limiting redirects to redirect-based methods (both captures, lines 11, 15–16 and 25–26). The phone guidance changed in the option description. Both examples contain only a title (November lines 80–84 and December lines 82–86), and the captures establish no runtime rollout date.

Approved in the independent source review.

## S3330 · Create a Payment Element

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout-create-payment-element.md` → `raw/stripe-js-custom-checkout-create-payment-element-2026-12-29.md`.

**For Create a Payment Element, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The web developer calls `checkout.createPaymentElement(options?: object)` on the Stripe.js Checkout Elements SDK to create a Payment Element instance. Creation does not establish payment success. The Element collects necessary billing details by default. If you disable a required field with `never`, supply it through the corresponding Checkout update method or at confirmation. With address `if_required`, omitted optional fields need no replacement at confirmation. Disabling address collection can adversely affect authorization rates and network fees on network cost plus pricing (December 29, 2026, lines 7–26, 37–43, 55–78). Choose `'auto'` for Stripe-selected layout or specify `'accordion'` or `'tabs'`. If you override dynamic ordering with `paymentMethodOrder`, unlisted Session methods follow the specified ones and listed types absent from the Session are ignored (lines 90–93, 119–125).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Stripe.js Checkout Payment Element reference listed `'accordion'` and `'tabs'` and said listed types absent from the PaymentIntent were ignored, even though it used the Checkout Session to identify methods appended to `paymentMethodOrder` (lines 90–93, 119–125). On December 29, 2026, it also documents `'auto'` for Stripe-selected layout and resolves the ambiguity by checking ignored types against the Checkout Session (lines 90–93, 119–125). Both dates retain layout-specific defaults when only a type is supplied, dynamic ordering by default and placement of unlisted Session methods after specified ones. The optional factory argument, required-field responsibility for `never`, optional address omission under `if_required` and example title are unchanged (both captures, lines 7–18, 37–43, 73–78, 177–181). These are reference edits, with no documented rollout date or new mandatory layout setting.

Approved in the independent source review.

## S3364 · The Session object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-js-custom-checkout-session-object.md` → `raw/stripe-js-custom-checkout-session-object-2026-12-29.md`.

**For The Session object, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The merchant's browser integration should call `getSession` or listen for `change` to read the customer's current Checkout Session because a stored reference can become stale. `canConfirm` is false when required Checkout or mounted Element data is missing or invalid. Stripe.js `endive` and later also return false during confirmation or a pending asynchronous update. Disabling the pay button is one example of how to indicate readiness. `lastPaymentError.message` describes the last confirmation error (2026-12-29, lines 7–13, 40–41 and 88–91). An `open` Session is in progress and an `expired` Session stops processing. Only `complete` exposes `status.paymentStatus`, and payment may still be processing. `paid` means funds are available in your account, `unpaid` means they are not yet available, and `no_payment_required` covers deferred payment or setup mode with nothing currently due (lines 463–474).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On 2026-11-07, Session and line-item discounts described `durationInMonths` using `duration` and returned `null` in the description for nonrepeating discounts. On 2026-12-29, both descriptions use `recurring.type=repeating` and specify omission otherwise. December adds `amountOff` for a configured fixed amount in active-currency minor units when available, omitted otherwise. `amount` and `minorUnitsAmount` still describe the applied discount. A free trial with zero applied discount is an example, not a requirement (November lines 62–81 and 150–169, December lines 62–83 and 156–177). December also identifies the backing Price or Plan through `priceId`, distinguishes customer removal through `isRemovable` and specifies `adjustableQuantity=null` when quantity cannot be changed (November lines 91–96, 148–150 and 194–200, December lines 93–99, 152–156 and 202–207). The saved-method reference adds `usBankAccount`, `sepaDebit`, `bacsDebit`, `auBecsDebit` and `nzBankAccount` only for their matching method types, plus `cardArt` only for cards with available artwork (November lines 276–315, December lines 283–374). Both dates advise browser integrations to use `getSession` or `change`. Missing or invalid required data prevents readiness, with confirmation in progress and pending asynchronous updates also blocking readiness in Stripe.js `endive` and later (both dates, lines 7–13 and 40–41). Session completion can still precede payment completion (November lines 404–415, December lines 463–474). The captures establish documentation changes only, with no rollout date or new integration requirement established.

Approved in the independent source review.

## S3419 · The Elements object

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-elements-object.md` → `raw/stripe-js-elements-object-2026-12-29.md`.

**For The Elements object, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

The browser integration calls `stripe.elements(options)` to manage individual Elements. With an Intent, supply the PaymentIntent or SetupIntent `clientSecret` for the Payment or Contact Details Element. Without an Intent, supply `mode` and a supported lowercase three-letter currency code for Payment or Express Checkout. `amount` is required for payment and subscription and unsupported for setup. Use an integer of up to eight digits in the smallest currency unit, at least 0.50 USD or equivalent, except that subscriptions allow zero for coupons or trials. Before confirmation in the deferred flow, await `elements.submit()` for validation and wallet data collection before doing anything else (December 29, 2026, lines 9–35, 120–156, 1069–1075). For an existing group, only some options can change. Starting in Stripe.js `dahlia`, inspect the resolved `elements.update()` result for `error` or listen for `update-end`. The event is empty on success and carries `error` on failure. Elements stay mounted after failure, and some changes may already have taken effect. Completion alone does not establish success or confirm payment (lines 630–639, 1047–1061).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Stripe.js `dahlia` group update promise was described as resolving after application to all rendered Elements, with `update-end` as an alternative and a `handler()` callback (lines 638–639, 1071–1078). December 29, 2026 retains both completion paths and documents a resolved result object and `handler(event)`. Check either for `error`. The success event is empty. On failure, Elements remain mounted and some options may already have changed (lines 636–639, 1051–1061). Both dates require `mode` and `currency` for deferred Payment and Express Checkout, with `amount` required for payment and subscription and zero allowed for subscription coupons or trials. December explicitly rules out `amount` in setup mode (both lines 141–156). For group updates, December changes the `captureMethod` matching guidance from PaymentIntent or SetupIntent to PaymentIntent alone (both line 676). Both captures say that updating `customerSessionClientSecret` clears the previous session's saved payment methods from the Payment Element and rerenders it with any saved methods associated with the updated secret. December corrects the receiver from `element.update()` to `elements.update()` (November line 1032, December line 1012). December omits `paymentMethodOptions.paypal.capture_method` from deferred creation and update, the Alma, Billie and NetBanking update entries, and the `elements.fetchUpdates()` section (November lines 434–445, 719–725, 761–767, 878–884, 902–912, 1086–1098, December lines 434–442, 718–719, 754–755, 865–866, 884–892, 1063–1075). These changes concern the reference text. The examples do not establish a change in requirements, and the omissions do not establish runtime removal.

Approved in the independent source review.

## S3426 · Create the Payment Element

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-js-elements-object-create-payment-element.md` → `raw/stripe-js-elements-object-create-payment-element-2026-12-29.md`.

**For Create the Payment Element, who performs the task, what are the key conditions or exceptions, and what outcome can the reader rely on?**

In the December 29, 2026 Stripe.js browser reference, the developer calls `elements.create('payment', options)` on an Elements group. Options are optional and the result is a Payment Element instance. Payment confirmation is a separate step (lines 7–17, 99–101). Set `layout` to `'auto'` for Stripe to choose, or specify `'accordion'` or `'tabs'`. A type alone uses its associated defaults. Accordion-only `radios: 'if_multiple'` shows radios only for multiple available methods, and `visibleAccordionItemsCount` defaults to five before “More” with `0` showing all (lines 17–44). Supply billing data disabled with `never` at `stripe.confirmPayment` or Stripe will reject the payment. Optional address fields omitted by `if_required` are exempt (lines 99–126). For an Apple Pay deferred request, supply both the free cancellation date and its tz database time zone if specifying either (lines 247–263).

PASS · Q1. The developer calls `elements.create('payment', options)` on a browser Elements group. Options are optional and the result is a Payment Element instance. Confirmation is separate. December 29, 2026 lines 7–44 establish creation, layout selection, defaults and accordion-only controls. Lines 99–129 establish the confirmation requirement for disabled billing fields, the `if_required` address exception and the pricing-related warning. Lines 247–263 establish the paired Apple Pay deferred cancellation fields and time zone format.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both, separating example edits from changes to requirements.**

On November 7, 2026, the Stripe.js Payment Element creation reference listed `'accordion'` and `'tabs'`. On December 29, 2026, it also documents `layout: 'auto'` so Stripe can choose the layout. Both retain layout-specific defaults when only a type is supplied, Stripe’s choice when `defaultCollapsed` is undefined, and the accordion-only controls, including the five-method default before “More” and `0` to show all (both lines 17–44). For Apple Pay deferred requests, specifying either `freeCancellationDate` or `freeCancellationDateTimeZone` still requires the other. December identifies tz database time zones and adds examples such as `Europe/Dublin` (November lines 247–261, December lines 247–263). The examples illustrate the format. Neither capture establishes a rollout date or makes automatic layout mandatory.

PASS · Q2. The November 7 and December 29, 2026 Payment Element creation references differ at line 17. December adds explicit documentation of `layout: 'auto'` for Stripe-selected layout. Both retain layout-specific defaults, the undefined `defaultCollapsed` behavior and accordion controls at lines 17–44. November lines 247–261 and December lines 247–263 preserve the same conditional pairing of Apple Pay cancellation fields. December clarifies the tz database format and adds illustrative examples. Neither capture establishes a rollout date or requires automatic layout.
