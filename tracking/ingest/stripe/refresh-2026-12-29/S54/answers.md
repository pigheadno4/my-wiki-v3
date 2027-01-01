# S54 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S3119 · Stripe Glossary

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-orchestration.md` → `wiki/sources/source-stripe-glossary.md` → `raw/stripe-glossary-2026-12-29.md`.

**For Stripe Glossary, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the 2026-12-29 Stripe Glossary to identify which cross-border operation applies. An eligible business can accept a payment method from customers abroad without a local legal entity there, subject to business location, customer location and presentment currency. For Connect payouts, platforms in certain regions can transfer funds to a connected account in another region using that account’s local currency (lines 69–70). For processor selection, Orchestration rules can use criteria such as card country, currency and amount (line 171).

PASS · Q1 covers cross-border payment acceptance, Connect payouts and Orchestration processor selection. The answer correctly distinguishes eligible businesses accepting payments abroad from platforms in certain regions transferring funds to connected accounts. It preserves both location conditions, presentment currency and the recipient account’s local currency. The processor-selection examples are supported by 2026-12-29 lines 69–70 and 171. The chapter also correctly distinguishes attempted payment initiation from payment states requiring further action or a valid payment method at lines 137 and 214–215.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe described an event destination as a sending tool and a webhook as an HTTPS JSON push notification (lines 100, 292). On 2026-12-29, the destination receives events and forwards them via webhook to an application or directly to cloud infrastructure. The webhook is the configurable endpoint that runs when it receives certain notifications from the destination (lines 100, 282). Both captures say a snapshot includes the complete `Event` and a potentially stale resource snapshot under the destination’s API version. A thin notification carries the event type and event and resource IDs without being tied to an API version. Retrieve the complete event or latest resource state through the API if more data is needed (2026-11-07 lines 244, 273 and 2026-12-29 lines 241, 264). Neither capture specifies which accounts’ events a destination subscribes to.

PASS · Q2 covers event destinations, webhooks and event payload formats. The answer accurately compares the sending tool and HTTPS JSON notification described on 2026-11-07 lines 100 and 292 with the receiving and forwarding object and configurable endpoint described on 2026-12-29 lines 100 and 282. Snapshot versioning, possible staleness, thin notification contents and conditional API retrieval remain unchanged across 2026-11-07 lines 244 and 273 and 2026-12-29 lines 241 and 264. Neither capture establishes account subscription scope. The chapter also correctly compares the historical status names on 2026-11-07 lines 216–217 with the status meanings on 2026-12-29 lines 214–215.

## S2775 · Sell through agents as a SaaS platform

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents.md` → `raw/stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents-2026-12-29.md`.

**For Sell through agents as a SaaS platform, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide covers US businesses with waitlist approval. The Connect SaaS platform uploads a separate catalog per connected account and chooses direct charges or destination charges with `on_behalf_of`. The connected account remains the seller, reviews terms and enables the agent, which must accept Stripe’s request (lines 9–11, 34–45, 53–57, 327). Use `upsert` for incremental changes because `replace` permanently deletes omitted products. Restricted keys need Product Catalog Imports write permission. Upload a CSV of up to 4 GB within 5 minutes or create a new import (lines 69–73, 88–90, 125–127). If the platform pays Stripe fees, it must add an application fee. A four-second order approval timeout declines payment, while a four-second price and availability timeout continues checkout using feed data (lines 252–258, 529, 1014).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Connect SaaS catalog imports, November 7, 2026 showed `2026-10-28.preview` and `status_details.succeeded_with_errors.error_file.url`. December 29, 2026 shows `2026-12-16.preview` and `status_details.succeeded_with_errors.error_file.download_url.url`. Both give 5 minutes to download rejected rows and direct readers to retrieve the import again after expiry (both captures, lines 93–96, 145–159). The December finalize example changes `line_items_details` to match the schema’s `line_item_details`. The request schema adds `data.checkout_session`, already read by the November example, and changes the card brand spelling from `master_card` to `mastercard` (November 7, lines 283–289, 551–591 and December 29, lines 283–289, 551–593). The Node.js fulfillment example adds `express.raw` before signature verification. The named fulfillment events and charge-specific Session retrieval scopes remain the same (both captures, lines 425–461). Both guides retain US waitlist approval and connected-account opt-in with agent acceptance (lines 9, 327). These documentation changes do not establish a live rollout.

Approved in the independent source review.

## S3666 · Accept a payment

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-accept-a-payment-variant-4a413a7044.md` → `raw/stripe-payments-accept-a-payment-variant-4a413a7044-2026-12-29.md`.

**For Accept a payment, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe web guide shows how to create a Checkout Session with `ui_mode=elements` and `mode=payment`, initialize Checkout with its `client_secret`, mount the Payment Element and confirm on the client. The server walkthrough requires a Stripe account and describes a 24-hour Session lifetime from creation. Before creating a Session, validate configuration and payment-method choices, check customer or guest authorization, limit repeated requests using user or account and network signals, and verify any bot checks server-side. Return the secret only to the intended client (lines 14–18, 30–32, 48–78). The HTML npm loader requires at least 9.2.0. React requires React Stripe.js 6.3.0 or later and loader 9.3.1 or later (lines 84–109). A valid customer email is required for completion and HTTPS is required for live payments. Avoid nesting the Payment Element in another iframe because redirects can be necessary. An enclosing iframe for Apple Pay or Google Pay requires `allow="payment *"` (lines 218–226, 258–266). The examples check `canConfirm` and display confirmation errors. In delayed debit tests, a confirmed PaymentIntent can still move from `processing` to `requires_payment_method` or `succeeded` (lines 339–356, 374–393, 436–443).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Stripe’s web Payment Element with Checkout Sessions, November 7, 2026 listed minimums of 7.0.0 for the HTML npm loader, 5.0.0 for React Stripe.js and 8.0.0 for the React loader, without a dedicated endpoint protection step (lines 50–52, 82, 96). December 29, 2026 raised those minimums to 9.2.0, 6.3.0 and 9.3.1 respectively and explicitly requires server-side configuration validation, access checks including guest order access, repeated-creation limits and server verification of any bot checks before Session creation (lines 50–65, 95, 109). The React address synchronization example now passes `clientSecret` instead of `fetchClientSecret` (November 7, line 760 and December 29, line 773). The main React setup already passed `clientSecret`. Both captures show the same `ui_mode=elements` payment flow and client confirmation through HTML `actions.confirm()` or React `checkoutState.checkout.confirm()` (November 7, lines 54–65, 156–159, 331–343, 361–380 and December 29, lines 67–78, 169–172, 344–356, 374–393).

Approved in the independent source review.

## S4238 · Integrate the Provisioning API into your platform

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-projects.md` → `wiki/sources/source-stripe-provisioning.md` → `raw/stripe-provisioning-2026-12-29.md`.

**For Integrate the Provisioning API into your platform, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the platform backend to connect providers, provision resources and retrieve credentials for authorized connected accounts. The December 29, 2026 guide requires allowlisting, separate Accounts and Provisioning enablement, `Stripe-Version: 2026-12-16.preview` and a verified tenant mapping for `Stripe-Context` (L7–13, L32–43, L71–89). After either onboarding flow, retrieve the account and confirm active `projects` with no blocking requirements, then check eligibility separately (L324–360). Complete free provisioning before paid setup. Create or link only with current user approval, completed prerequisites, exactly one active provider connection, valid configuration and a payment profile for paid services. Linking also requires advertised `resources:link` support. Set `livemode=true` explicitly even for `dev`, which can incur charges. Paid testing requires cohort confirmation, a low limit and fresh approval (L85–89, L471–475, L548–578, L714). Use resources only at `complete` and send unknown write outcomes to review without automatic replay (L595–605, L702).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s `2026-09-30.preview` platform guide described `livemode=false` for test provisioning, required a mode query parameter on every payment-profile read and offered embedded onboarding as an alternative (L11, L87, L258–260, L379–382, L532). On December 29, 2026, `2026-12-16.preview` requires live requests and explicit `livemode=true` for resource creation and linking, with possible real charges. Payment-profile reads inherit request mode when omitted (L11, L85, L419–422, L572–574). December recommends compatible embedded onboarding and clarifies that future or unrelated account requirements need not block Projects readiness (L227–236, L333–344). Both guides require active `projects`, resolved required onboarding, a separate eligibility check and free provisioning before paid setup (November L83–91, L306–324, December L81–89, L333–360).

Approved in the independent source review.

## S3014 · Build a custom action with a script

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-extensions-custom-actions-build-with-script.md` → `raw/stripe-extensions-custom-actions-build-with-script-2026-12-29.md`.

**For Build a custom action with a script, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide builds a TypeScript Workflows action in a Stripe App. Start with a Stripe account, logged-in CLI 1.52.0+, Node.js 22+, pnpm 10+, Apps plugin 1.19.0+ and Generate plugin 0.11.5+. Stripe recommends a sandbox (lines 7–27). Migrate apps created with `stripe apps create` first. Generate the script before granting `workflow_custom_action_run_write` because generation resets permissions. Installers must accept it (lines 107–128, 169–175). Use declared `endpointFetch()` endpoints for external calls. Private uploads must separate sandbox definitions from live or test definitions (lines 269–307). Keep `getFormState` read-only and make `execute` idempotent because retries restart the entire 30-second call, including external waits. Timeout failures including endpoint `504` get up to three sandbox retries. Live retries have no fixed count and can continue for up to 120 days, may stop earlier and are subject to a changing time limit (lines 614–618, 655–684). Install after approval, configure the action and publish the workflow. Sandbox testing approval may exclude production traffic (lines 796–827).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 required pnpm 10, excluded 11 and said the globally unique app ID could no longer change after first upload (lines 25, 73). December 29, 2026 lists pnpm 10 or later and allows ID changes after upload (lines 25, 74). Both say console calls produce no output. December clarifies that linting warns without failing the build and explains when unused workspaces can be deleted and where to restore features (November line 56, December lines 59, 101–105). Both retain the 30-second `execute` timeout, up to three sandbox timeout retries and no fixed live timeout retry count. November tied live retries to the active workflow’s lifetime. December specifies up to 120 days, possibly less, subject to change, and retries stop when the workflow ends (November lines 650, 662, 671, December lines 663, 675, 684). November warned that live uploads or external HTTP calls could lengthen review. December says scripts requiring additional review receive initial review within two business days. Approval can take longer, and sandbox testing approval may exclude production traffic (November line 796, December lines 811–818).

Approved in the independent source review.

## S4916 · Troubleshoot the connector

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-netsuite-reconciliation.md` → `wiki/sources/source-stripe-use-stripe-apps-netsuite-error-resolution.md` → `raw/stripe-use-stripe-apps-netsuite-error-resolution-2026-12-29.md`.

**For Troubleshoot the connector, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the December 29, 2026 Stripe Connector for NetSuite guide, check the sync records window for record or payment page errors and payout details for blocked deposits. Resolve underlying sync and validation errors before the deposit can proceed automatically (L15, L27, L44–L52, L133–L145, L252). Customer payment pages require a balance of at least 50 cents USD and allow one payment per day, with a successful payment through the page in the preceding 24 hours triggering `scn_recent_payment_found` (L271, L289). For bulk retries, submit comma-separated Stripe resource IDs up to the maximum displayed in Support Tooling. Acceptance queues the ID, and View Sync Status shows whether syncing succeeded (L342–L357, L361–L375).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The Stripe Connector for NetSuite guide changed table formatting only. Field-default examples and payment page instructions that spanned multiple lines on November 7, 2026 (L20–L31, L282–L287, L295–L298, L308–L311) appear inline on December 29, 2026 (L20–L21, L272, L280, L290). Both captures specify a 50 cents USD minimum customer balance, one customer-page payment per day with a preceding 24-hour successful-payment check, and a bulk submission maximum shown in the UI (November 7 L281, L307, L367 and December 29 L271, L289, L346).

Approved in the independent source review.

## S4663 · Build and test your app

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-apps-on-devices.md` → `wiki/sources/source-stripe-terminal-apps-on-devices-build.md` → `raw/stripe-terminal-features-apps-on-devices-build-2026-12-29.md`.

**For Build and test your app, what is the concrete task and what limits, prerequisites or decision points affect it?**

Enable Apps on Devices, obtain a sandbox-only SmartPOS DevKit, connect it to a network, register it and install all updates. Stripe specifies a limited number per account and directs additional orders to support. Android requires Terminal SDK `2.22.0` or later, only the `stripeterminal-core` and `stripeterminal-appsondevices` Terminal dependencies, and `compileSdk` 35 or higher for SDK `6.0.0` onward (2026-12-29 lines 11–35, 49–64). Serverless initialization is unavailable for self-service adoption. For Connect, register to the connected account for direct charges or the platform for destination charges (lines 137–150). Direct `adb` installs return to Stripe Reader after a completed transaction. To select a preferred kiosk app, use a deploy group in the same general sandbox and restart the DevKit. Remove any sideloaded copy before redeployment and use a Stripe physical test card, never a real card (lines 638–640, 670–697).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe specified up to five DevKits per user and showed a React Native serverless token provider (lines 13–19, 139–156). On 2026-12-29, it explicitly calls for Apps on Devices enablement, gives an unspecified per-account limit and directs extra orders to support. It omits the Verifone market notice, which establishes no change in availability (lines 13–19). December says serverless initialization replaces only the token endpoint, excludes self-service adoption and offers interest registration without access or a launch timeline. For Connect, the registered connected account owns the token and `PaymentIntent` for direct charges, and the registered platform owns both for destination charges (lines 137–150). The Android example advances from `6.0.0` to `6.2.0` while the `2.22.0` minimum and `compileSdk` 35 minimum for SDK `6.0.0` onward remain unchanged (November lines 51–66 and December lines 49–64). December clarifies that Dashboard registration and deployment use the same general sandbox. Both guides require a deploy group to choose the preferred kiosk app and warn against real cards for DevKit tests (November lines 628–630, 660–669, 681–685 and December lines 638–640, 670–679, 693–697).

Approved in the independent source review.

## S4287 · Refund and cancel payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-refunds.md` → `wiki/sources/source-stripe-refunds.md` → `raw/stripe-refunds-2026-12-29.md`.

**For Refund and cancel payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

Cancel an eligible incomplete payment at no cost. For `requires_capture`, cancel the PaymentIntent because its uncaptured charge cannot be refunded directly. For `processing`, API cancellation requires ACH, ACSS, AU BECS, BACS, NZ BECS or SEPA within the method’s cancellation window. After success, use the Dashboard or Refunds API to refund up to the original charge in total. Fees may apply and original processing fees aren’t returned (2026-12-29, lines 9, 31, 67, 279–287). Insufficient available funds cause non-card refunds to fail and card refunds to remain pending. The introduction says a pending card refund fails if funds remain insufficient 45 days after creation, while the `insufficient_funds` table entry says more than 45 days pending. The exact failure boundary remains unresolved. On failure, reimburse the customer another way (2026-12-29, lines 11, 103, 122). Pending sandbox refunds don’t expire or move real money. Cancel eligible card refunds only in the Dashboard within 30 minutes of creation, before they reach the customer and excluding processed reversals. Refunds don’t restore billing credit grants applied to the invoice (2026-12-29, lines 13–15, 128).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both guides say insufficient available funds cause non-card refunds to fail and card refunds to remain pending (2026-11-07 and 2026-12-29, line 11). The 2026-11-07 guide left the pending refund expiry and short card refund cancellation period unquantified (lines 99, 124). The 2026-12-29 introduction says a pending card refund fails if funds remain insufficient 45 days after creation, while the `insufficient_funds` table entry says more than 45 days pending. The exact failure boundary remains unresolved, and failure requires alternative reimbursement (lines 11, 103, 122). December also specifies that pending sandbox refunds never expire or move real money, that eligible card refunds can be canceled only in the Dashboard within 30 minutes of creation before reaching the customer and excluding processed reversals, and that refunds don’t restore billing credit grants applied to the invoice (lines 13–15, 128). For a `processing` PaymentIntent, API cancellation went from US Bank Account only (2026-11-07, line 281) to ACH, ACSS, AU BECS, BACS, NZ BECS or SEPA within the method’s cancellation window (2026-12-29, line 285). Dashboard payment cancellation remains limited to uncaptured payments or debit payments yet to post to the bank (2026-11-07, line 251 and 2026-12-29, line 255). Both guides cap cumulative refunds at the original charge and require cancellation of a `requires_capture` PaymentIntent because its uncaptured charge cannot be refunded directly (2026-11-07, lines 27, 63 and 2026-12-29, lines 31, 67).

Approved in the independent source review.

## S4114 · Migrate a card payments integration from the legacy Cards or Sources APIs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-payment-methods-migrate-from-legacy-cards-sources.md` → `raw/stripe-payments-payment-methods-migrate-from-legacy-cards-sources-2026-12-29.md`.

**For Migrate a card payments integration from the legacy Cards or Sources APIs, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide directs integrations to replace `Charges` with `PaymentIntents`, then replace card Tokens and Sources with `PaymentMethods`. For an unmigrated Card or Source, pass `source` explicitly even for the default and include `customer` if attached. Neither Intent accepts legacy IDs in `payment_method` (L17–21, L39–54, L86–118). To save a card, specify a Customer and confirm a `SetupIntent` without payment or a `PaymentIntent` with `setup_future_usage` set to `on_session` for customer-present reuse only or `off_session` for reuse with or without the customer (L242–255, L283–296). After stopping legacy creation, block it in Workbench and monitor errors. Saved-object conversion was still in private preview. After conversion, use `metadata.migrated_to` to replace legacy references and update billing defaults (L425–437).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe said creating a `PaymentIntent` created a `Charge` and advised server-only integrations without cardholder interaction to use `error_on_requires_action=true` (L145–162). On December 29, 2026, Stripe placed Charge creation at confirmation and processing, recommended `PaymentIntent` and `Refund` events where available, and distinguished manual authorization (`payment_intent.amount_capturable_updated`) from capture (`charge.captured`). For authentication without direct cardholder interaction, it advised listening for `payment_intent.requires_action` or disabling dynamic methods with `allowed_payment_method_types` before requesting an error. Supplying `payment_method` alone does not disable them (L191–211, L222–236). Both captures require explicit `source` even for a default legacy card and describe existing Card conversion as private preview (November L92, L476–478, December L118, L429–431).

Approved in the independent source review.

## S4166 · SEPA Direct Debit payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-sepa-debit.md` → `wiki/sources/source-stripe-sepa-debit.md` → `raw/stripe-payments-sepa-debit-2026-12-29.md`.

**For SEPA Direct Debit payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

Activating Stripe SEPA Direct Debit requires approval. Request access in payment method settings and complete additional identity verification (2026-12-29 lines 14, 28–30). Check business and customer locations and category restrictions. For a one-time or recurring EUR debit under SEPA Core, collect the customer’s name, IBAN and mandate acceptance before creating the payment, plus billing `city`, `postal_code`, `line1` and `country` for non-EEA IBANs. The limit is €10,000 per payment, with an additional initial €10,000 weekly limit for new users that increases with volume (lines 9–11, 20–26, 32–77, 164–174). Show processing until Stripe reports the outcome by webhook and allow at least six business days from submission for success. Neither a site return nor a debit notice proves success (lines 15, 224–226, 299–307, 343–347). For Connect, enable the method on the platform and request `sepa_debit_payments` for each connected account. Destination charges on a connected account’s behalf require fresh mandate acceptance per account through a new `PaymentIntent` or `SetupIntent` with `on_behalf_of` set to that account. You can’t clone the payment method or mandate for destination charges (lines 367–375).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide labeled customer locations EU and illustrated a checkout completion notice. The 2026-12-29 guide names customer countries including GB and CH and directs businesses to show processing until Stripe reports success or failure by webhook (November lines 21–23, 121–130, December lines 67–74, 339–347). December explicitly requires activation approval alongside the existing access request and additional identity verification (November lines 117–119, December lines 14, 28–30). It also distinguishes prohibited from restricted categories, explains refund cancellation and failure handling and refers readers to pricing where November described refunds as free and original processing fees as nonrefundable (November lines 298–306, 336–351, December lines 32–57, 106–132). Both retain the non-EEA IBAN billing address requirement, €10,000 per transaction, an initial €10,000 weekly limit for new users that increases with volume and standard success and Stripe balance availability at 00:00 UTC six business days after submission (November lines 11–17, 154–162, December lines 11, 77, 299–307).

Approved in the independent source review.

## S4546 · Permissions reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-reference-permissions.md` → `raw/stripe-stripe-apps-reference-permissions-2026-12-29.md`.

**For Permissions reference, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the December 29, 2026 Stripe Apps Permissions reference, developers list permissions in `stripe-app.json` or run `stripe apps grant permission` once per permission with an explanation shown at installation. Installing users must accept the permissions before using the app. Missing access may cause an invalid request error. (L17–39) Request at least one corresponding permission for each object read, written or expanded and each subscribed event. `event_read` permits listing and retrieving all event types. The capture gives no per-event subscription mapping. (L66–68, L103, L156–163) `webhook_write` permits webhook endpoint and event destination creation, updates and deletion, listing and retrieving all `Event` objects and receiving payloads including object snapshots in snapshot events. Destinations can deliver notifications across the account even when the key lacks read access to the triggering resource. (Permissions reference, December 29, 2026, L155) How Stripe Apps work requires the app to have object read permission to listen for that object's webhook events and permission from the relevant API for subsequent calls. The guides leave the interaction unresolved, so `webhook_write` alone cannot be assumed to satisfy every app subscription requirement. (How Stripe Apps work, December 29, 2026, L117–118)

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both November 7 and December 29, 2026 captures of Permissions reference required installer acceptance and corresponding permissions for each object read, written or expanded and each event subscription. (Both L22, L66–68, November L157, December L158) November described account-wide webhook subscriptions, endpoint listing and destination management. December specified destination configuration reads, endpoint and destination creation, updates and deletion, and `webhook_write` access to list and retrieve all `Event` objects and receive notification payloads, including object snapshots in snapshot events. Destinations can deliver payloads when the key lacks read access to the triggering resource. (November L154, December L155) How Stripe Apps work separately requires object read permission for the app to listen for webhook events and API permission for subsequent calls. The guides do not establish that `webhook_write` alone meets every app subscription requirement. (How Stripe Apps work, December 29, 2026, L117–118, Permissions reference, December 29, 2026, L155–158) December also added Global Payouts alongside Connect to the Accounts v2 general availability description, retaining public preview and the preview-version requirement for other participants. (Permissions reference, both L11–13) It expanded the documented access for invoices, Checkout Sessions, customers, payment methods and tokens, added Payment Retry Evaluations with a preview API link, and replaced the provisioning account workflow descriptions with third-party provider, project and service management, including credential viewing and rotation under resource write access. (November L76, L84, L102, L112–114, L119, L139–141, December L76, L84, L102, L112–115, L120, L140–142) Account Links now describes creation only. Financial Reports now explicitly includes generation under read access and says write access is equivalent. Accounts still lists only `connected_account_read` despite adding account rejection and Account W9 Forms write access to its write description. (November L86, L94, L143, December L86, L94, L144)

Approved in the independent source review.

## S3013 · Build a custom action with a remote function

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-extensions-custom-actions-build-with-remote-function.md` → `raw/stripe-extensions-custom-actions-build-with-remote-function-2026-12-29.md`.

**For Build a custom action with a remote function, what is the concrete task and what limits, prerequisites or decision points affect it?**

Build a Stripe Workflows action on your own HTTP servers when you need local processing or another language. The December 29, 2026 guide lists a Stripe account, access if the feature is in private preview, logged-in Stripe CLI 1.52.0+, Node.js 22+, pnpm 10+, Apps plugin 1.19.0+ and Generate plugin 0.11.5+. It recommends starting in a sandbox (lines 7–11 and 29–41). Generate the extension before granting `workflow_custom_action_run_write`, which installers must accept. Private uploads must separate sandbox endpoints from live or legacy test endpoints (lines 135–141 and 222–234). Verify both signatures before processing, keep builder calls to `get_form_state` read-only and deduplicate `execute` by request `id` using durable storage and concurrency protection. Return the stored output on retries. Each execution call has 20 seconds, and an early 200 hides subsequent background failures from Workflows (lines 455–478, 482–503, 545–549 and 572–585).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide required extensions private-preview access, excluded pnpm 11 and prohibited changing the app ID after first upload. The December 29, 2026 guide makes the access request conditional on the feature’s preview status, lists pnpm 10 or later and allows post-upload ID changes. Global ID uniqueness and the other tool minimums stayed the same (both captures, lines 35–41 and 72). December adds guidance on deleting unused `custom-objects/` and `ui/` workspaces and restoring features at fixed paths (December lines 99–103). For `execute` responses without an extension error code, both captures allow up to three sandbox retries and no fixed live retry count for `429`, `504` or request timeouts. November tied live retries to workflow lifetime. December specifies up to 120 days, possibly less, subject to change. Workflow termination still stops retries, and each call still times out after 20 seconds (November lines 539–564, December lines 545–570).

Approved in the independent source review.

## S3682 · Canadian pre-authorized debit payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-acss-debit.md` → `wiki/sources/source-stripe-acss-debit.md` → `raw/stripe-payments-acss-debit-2026-12-29.md`.

**For Canadian pre-authorized debit payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

Businesses in Canada and the US can accept Stripe PADs from customers in Canada with Canadian bank accounts. Activation is subject to review. Before initiating a debit, obtain a mandate defining the debit terms and ensure the customer verifies the account. Financial Connections offers instant verification as an alternative to manual bank-detail collection. If microdeposits are needed, the customer must verify them within 10 days (December 29, 2026, lines 9–31, 35–44, 289–295). Use CAD unless the account accepts USD debits. The minimum is 0.50 in the applicable currency, the default maximum is 999,999.99 and the hard cap with Stripe-enabled increased limits is 9,999,999.99 for two-decimal currencies. Merchant or platform Risk limits can lower the maximum (lines 45–55). Checkout supports payment and setup modes only. A processing PaymentIntent or completed Checkout Session leaves the outcome pending. Wait for `payment_intent.succeeded` or `payment_intent.payment_failed`, or the corresponding `checkout.session.async_payment_succeeded` or `checkout.session.async_payment_failed` event. Confirmation can take up to 5 business days and a late failure can still trigger a dispute and fee (lines 136–138, 243–247, 297–316).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described hosted instant verification and manual bank entry, listed Billing generally and marked off-session payments unsupported (lines 13, 210–224, 286–290). On December 29, 2026, it named Financial Connections as an alternative to manual bank-number collection, explicitly listed Billing Subscriptions and added “Private preview” to the still-crossed-out off-session entry. This does not establish access (lines 22–24, 213–223, 289–295). Both guides document invoice and subscription reuse with `default_for` set to `['invoice', 'subscription']`, restrict Checkout to payment and setup modes and distinguish session completion from asynchronous payment success or failure (November lines 175–177, 238–242, 309–311 and December lines 178–180, 243–247, 314–316).

Approved in the independent source review.

## S3612 · Model Context Protocol (MCP)

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-mcp.md` → `raw/stripe-mcp-2026-12-29.md`.

**For Model Context Protocol (MCP), what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure Stripe MCP through `stripe agent setup` or point a compatible client at `https://mcp.stripe.com` to call Stripe APIs and search Stripe’s knowledge base (December 29, 2026, lines 7–27, 151–155). Interactive users can grant separate permissions for live accounts and sandboxes and must reauthorize after 14 days from initial authorization. Autonomous clients unable to use OAuth should use a minimally scoped agent API key. Replace full-access secret keys and non-agent restricted keys before January 11, 2027, testing replacement keys in a sandbox first (lines 168–179, 208–218). Enable client tool approval and guard against prompt injection when combining servers (line 224). For actions requiring Dashboard confirmation, such as creating a refund, approve within 24 hours and tell the agent to retry. Approval gives the agent a token and the retry needs no further human confirmation (lines 269, 408–423). Connect platforms acting for connected accounts must use their own agent API key with limited connected-account permissions and supply `Stripe-Account`. OAuth is unsupported for these calls (lines 425–447).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 instructed readers to migrate by November 30 ahead of announced December rejection. December 29, 2026 instead directs migration before January 11, 2027, when Stripe says rejection will begin. Both identify full-access secret keys and non-agent restricted keys, offer agent keys or OAuth where supported, and describe a `401` with an OAuth discovery challenge (November lines 184–190, December lines 208–218). December adds reauthorization after 14 days from initial OAuth consent even with refreshes (November lines 146–155, December lines 168–181). It replaces the npm CLI installation example with a macOS or Linux script and PATH setup, retains `stripe agent setup`, spells out `codex mcp login stripe` for OAuth and the separate environment-variable key configuration, and adds Muse instructions (November lines 11–22, 84–104, 110–133, December lines 11–27, 90–116, 122–155). Analytics changes from preview to public preview and adds metric, table and report discovery. Stripe Directory search appears in private preview. The revised method list omits the earlier Metric Query Result and Query Run entries, which alone establishes no withdrawal of support (November lines 206–208, 332–333, December lines 234–236, 253–406). The 24-hour Dashboard approval window, user-directed retry and platform-key requirement with `Stripe-Account` for connected-account calls remain unchanged (November lines 380–419, December lines 408–447).

Approved in the independent source review.

## S4681 · Accept gift card payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-gift-cards.md` → `wiki/sources/source-stripe-terminal-features-gift-cards.md` → `raw/stripe-terminal-features-gift-cards-2026-12-29.md`.

**For Accept gift card payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide describes accepting and managing third-party closed-loop magnetic stripe gift cards on US swipe-capable Terminal readers. The private preview requires an existing SVS or Fiserv ValueLink relationship, onboarding through an Account Executive and `Stripe-Version: 2026-02-25.preview` on every API request (L9–38). ValueLink cards don’t support PINs. For non-payment operations, request a reader action, have the cardholder swipe, poll or await `terminal.reader.action_succeeded`, then expand the completed action’s `gift_card_operation`. Reader cancellation is opt-in. The activation instructions require activation before balance checks, although SVS describes successful zero-balance checks on inactive cards (L61–86). For redemption, allow `gift_card` on the PaymentIntent and match `process_config[gift_card_brand]` to `svs` or `fiserv_valuelink`. For SVS, request partial authorization with `if_available`. The default `never` fails on insufficient funds. Even a `succeeded` PaymentIntent can require a second payment method when the PaymentRecord’s `amount_authorized` is below `amount_requested` (L63, L361–398, L429–460). Redemption moves no funds on Stripe. Refunds require manually reloading the original card or activating a new one (L19, L43).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide listed only SVS and directed onboarding to Sales. Its examples showed balances directly on `gift_card_operation`, including an SVS reload `previous_balance` that conflicted with the cashout-only rule (L9–17, L31–38, L63, L127–130, L188–191, L236–259, L302–325). On December 29, 2026, the guide explicitly requires an existing provider relationship, directs onboarding to an Account Executive, adds PIN-less Fiserv ValueLink cards and specifies `svs` or `fiserv_valuelink` to match the provider. It also documents `enable_customer_cancellation` for non-payment reader operations, disabled by default (L9–17, L31–38, L69–82, L365–366). The revised examples nest balances by operation. The SVS reload text now agrees with the provider rule by showing `reload.previous_balance` as `null`, while `cashout.previous_balance` gives the amount before cashout (L65, L136–141, L199–204, L249–271, L314–339). Both captures retain the US-only magnetic stripe private preview, swipe-capable readers, `Stripe-Version: 2026-02-25.preview` on every API request, off-Stripe settlement and the SVS instruction to request partial authorization with `if_available` (November 7 L9–38, L62, L371, December 29 L9–38, L63, L385).

Approved in the independent source review.

## S4543 · App manifest reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-reference-app-manifest.md` → `raw/stripe-stripe-apps-reference-app-manifest-2026-12-29.md`.

**For App manifest reference, what is the concrete task and what limits, prerequisites or decision points affect it?**

Configure the Stripe app’s project-root `stripe-app.json` (v1) or `stripe-app.yaml` (v2) directly or through the CLI. To migrate, run `stripe apps migrate`. Both schemas specify a globally unique ID. V2 requires `id`, `name`, `version` and `extensions`, permits an empty extension array and requires the ID to start and end with an alphanumeric character. After the first upload, change the registered `public_id` in the Dashboard or with `stripe apps update-public-id`. Editing the manifest alone leaves it unchanged, and later uploads must submit the current ID (December 29, 2026, L9–19, L78, L142, L186–196).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described initial ID validation for v1 and v2 but gave no post-upload ID change instructions (L9–11, L76, L188). On December 29, 2026, Stripe clarified that after the first upload, editing manifest `id` does not change registered `public_id`. Developers must use the Dashboard or `stripe apps update-public-id` to change it and submit the current ID on subsequent uploads (L13, L78, L190). Both captures directed developers to run `stripe apps migrate` for v1 to v2 and required v2 `id`, `name`, `version` and `extensions`, allowing an empty array (November 7 L140, L184, L194 and December 29 L142, L186, L196).

Approved in the independent source review.

## S5022 · How Workflows work

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-workflows.md` → `wiki/sources/source-stripe-workflows-define-workflows.md` → `raw/stripe-workflows-define-workflows-2026-12-29.md`.

**For How Workflows work, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the December 29, 2026 Stripe Dashboard guide, build a workflow with one event, recurring schedule or on-demand trigger and at least one action. Only event triggers accept trigger conditions. Use a list result directly in a later step or condition, or loop over it to act on each item (L47, L102, L121, L150, L215–L217). To wait for an existing object’s event, choose one listed trigger and set a whole-number timeout in minutes, hours, days or weeks from 5 minutes through 90 days. Creation events and generic updates with more specific alternatives are excluded. The matching event supplies data, while timeout fails the step and run and skips later steps. The timeout counts toward the 365-day combined limit. A wait cannot end the workflow, and stopping a waiting run requires confirming **Cancel run** in the Dashboard even if the workflow is deactivated (L223–L241).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described list actions within loops without specifying whether they could be used elsewhere. It documented waits for a duration or target time (L121, L227–L232). On December 29, 2026, Stripe explicitly allowed list actions anywhere and direct use of collections in later steps or conditions. It also documented waiting for one selected event on an existing object with a required timeout of 5 minutes through 90 days. A matching event supplies its data. Timeout fails the step and run and prevents later steps from running (L121, L223–L235). Both captures retained per-item loops, the 365-day combined wait limit and the rule that deactivation does not stop waiting runs. December explicitly counts trigger timeouts toward that limit (November L219–L221, L234–L236, December L215–L217, L237–L241). The invoice retrieval example changed its link from `api/invoice-payment/retrieve.md` to `api/invoices/retrieve.md` while retaining the same task (both L109).

Approved in the independent source review.

## S2593 · Webhook commands

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-webhooks.md` → `raw/stripe-cli-webhooks-2026-12-29.md`.

**For Webhook commands, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe CLI guide covers sandbox-only API log streaming and local webhook testing without a Dashboard endpoint. With `listen`, using `--forward-to` or `--forward-connect-to` without `--events`, `--all-snapshot` or `--all-thin` causes an error. `--events` accepts named snapshot and thin events but excludes `*`. One URL cannot receive both formats. `--events-from` defaults to your account and connected accounts, with `@self` and `@accounts` available separately. `listen` defaults to the account API version and a sandbox, with `--latest` and `--live` available (lines 9–17, 108–160). `trigger` creates API objects and may generate other events. Use `stripe trigger --help` for supported events and avoid skipping steps needed later (lines 216–230, 374–378). `events resend` requires an event ID from the last 30 days and defaults to a sandbox. For connected account events, pass `--account` with the connected account ID. Using `--stripe-account` causes an error. A running listener receives the event locally as a Connect event unless you specify a platform Connect endpoint subscribed to that type with `--webhook-endpoint` (lines 419–435, 449–462).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe documented snapshot events by default, separate thin selection and forwarding flags, and a `--forward-to` example without a selector (lines 112–149, 184–188). On December 29, 2026, the guide says `--forward-to` and `--forward-connect-to` fail without `--events`, `--all-snapshot` or `--all-thin`. `--events` accepts both formats by name and excludes `*`. A single URL cannot receive both formats. `--events-from` scopes receipt to your account, connected accounts or both. The guide separately recommends replacements for the older thin flags and `--format json` for `--print-json` (lines 112–149, 165–181). December identifies the trigger list as partial, directs readers to `stripe trigger --help` and explains that a later step referencing a skipped fixture fails (November 7 lines 209–210, 354–358, 376–380, December 29 lines 229–230, 374–378). Both captures retain sandbox-only logs, trigger object creation, the 30-day resend window and `--account` for platform Connect resends. December clarifies delivery to running listeners through the local Connect endpoint, the failure caused by `--stripe-account` and the need for a specified platform Connect endpoint to listen for the event type (November 7 lines 9–17, 198–203, 393–407, 433–434, December 29 lines 9–17, 218–223, 419–435, 461–462).

Approved in the independent source review.

## S4439 · Add server-side logic

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-build-backend.md` → `raw/stripe-stripe-apps-build-backend-2026-12-29.md`.

**For Add server-side logic, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use an HTTP backend to verify Dashboard actions and make Stripe API calls for the signed-in user. The December 29, 2026 guide requires an initial `stripe apps upload` for local signing, then sends the `fetchStripeSignature` result in `Stripe-Signature`. Verify with the app secret using additional signed fields in their original order followed by `user_id` and `account_id`. Users without API permission receive a permission error (L27–61, L96–127, L133–183). Pass the current user’s `stripeAccountId` for backend calls (L246–261, L283–285). For webhook processing, private apps listen on their own account and public Marketplace apps listen on connected accounts with `event_read` and per-event permissions. Use the Event payload’s `account` to identify the triggering business. A public app installed in both live and test mode sends test-instance events to both environments, while live-instance events go only to live endpoints (L354–401, L417–427, L464–469).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the Stripe Apps example placed extra fields before `user_id` and `account_id` but passed `request.body` directly to verification. On December 29, 2026, the guide made that order explicit, read the signature header locally and used `JSON.stringify(request.body)`. Both Express examples now return after sending HTTP 400 (November 7 L96–127, L135–179, December 29 L96–127, L135–183). The CLI examples retained `--forward-to` for private apps and `--forward-connect-to` for public apps, adding `--all-snapshot` to both. The public trigger previously lacked a separate account ID and now places the event name before `--stripe-account` and its connected account ID (November 7 L481–505, December 29 L485–509). Webhook permissions and installation-mode routing stayed the same (November 7 L350–377, L413–423, December 29 L354–381, L417–427). The December 29 Accounts v2 note also named Global Payouts alongside Connect as generally available. The November 7 note named only Connect. Both specified public preview for other Stripe users and required preview participants to specify a preview version (both L9–15).

Approved in the independent source review.

## S4060 · New Zealand BECS Direct Debit payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-nz-becs-debit.md` → `wiki/sources/source-stripe-nz-becs-debit.md` → `raw/stripe-payments-nz-bank-account-2026-12-29.md`.

**For New Zealand BECS Direct Debit payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To collect domestic NZD payments from New Zealand bank accounts, a New Zealand business must request approval, complete additional identity checks, check business restrictions and collect bank details and a Direct Debit Authority. Checkout and Payment Element collect acceptance. If you don’t use Stripe-hosted mandate collection, display the terms and confirm acceptance separately. The minimum is NZD 0.50 and the scheme maximum is NZD 999,999,999.99. Both account limits apply, by default NZD 10,000 per transaction and initially NZD 10,000 weekly (2026-12-29 lines 9–16, 18–91, 174–192). Recurring payments are listed as supported, but off-session payments are marked unsupported with a private-preview qualifier (lines 93–94, 216–225). Email mandate confirmation within 5 days of collection and notify the customer of each debit no later than the debit day. By default, Stripe sends mandate confirmation immediately and debit notifications automatically. Contact Stripe support for assistance disabling Stripe emails if you want to send your own (lines 262–264). Show processing until Stripe reports success or failure through webhooks. Standard success and funds availability are T+2 business days after submission at 00:00 UTC, with an 18:20 Pacific/Auckland cutoff (lines 246–258, 313–325).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For New Zealand BECS Direct Debit, the 2026-11-07 guide described one automatic insufficient-funds retry within 30 days of the original attempt. The 2026-12-29 guide shortens that window to 5 calendar days. Both cover enabled retries for subscription invoices, one-off invoices or both, with no debit failure fee for Stripe’s automatic retry (November lines 257–263, December lines 293–299). November said a refund request before submission canceled the payment and a pending refund after submission was marked failed if payment failed. December omits that pre-submission instruction, says you can’t cancel a refund and says Stripe cancels the pending refund if the charge fails. Both require refund submission within 90 days of the original payment and give a typical processing time of 3–5 business days (November lines 96–106, December lines 118–134). December adds explicit business-category classifications, no merchant dispute appeal and a private-preview qualifier to the unsupported off-session entry. Neither capture establishes off-session eligibility. Both distinguish submission from success, and December explicitly directs businesses to show processing and use webhooks for the result (November lines 20–45, 126–138, 191–196, 275–281, 309–324, December lines 20–67, 148–172, 216–221, 311–325).

Approved in the independent source review.

## S3003 · Send events to Amazon EventBridge

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-event-destinations.md` → `wiki/sources/source-stripe-event-destinations-eventbridge.md` → `raw/stripe-event-destinations-eventbridge-2026-12-29.md`.

**For Send events to Amazon EventBridge, what is the concrete task and what limits, prerequisites or decision points affect it?**

To route Stripe events to AWS targets, enable Workbench and create an Amazon EventBridge destination in the Dashboard or through the API for a live account or sandbox. Select the account scope, subscribed event types, AWS account ID and region. The API uses `@accounts` for a Connect platform’s connected accounts, `@organization_members` for organization members and `@organization_members/@accounts` for their connected accounts (2026-12-29, lines 9–27, 35–68 and 77–85). Associate the partner source with an AWS event bus within 7 days of destination creation or AWS deletes it and Stripe disables the destination, requiring a new one. Configure rules and targets for enabled events only. Check matching events in CloudWatch Logs, bearing in mind that missing entries alone cannot prove Stripe delivery failure (lines 89–107 and 123–135). Stripe retries live deliveries for up to three days with exponential backoff and sandbox deliveries three times over a few hours. A disabled or deleted destination at retry time stops further retries for that event. Stripe offers no manual resend, and an archive can replay only events it received after creation (lines 186–200). Use a webhook endpoint for real-time `issuing_authorization.request` decisions or to influence Checkout redirects. EventBridge cannot subscribe to that authorization event and its `checkout.session.completed` delivery cannot affect redirects (lines 293–300).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe recommended a CloudWatch Logs target for each EventBridge bus (lines 131–133). On 2026-12-29, Stripe also explained that `PutEvents` graphs aggregate AWS account and Region activity while Stripe uses `PutPartnerEvents`. Inspect the CloudWatch Logs target of an **All events** rule for subscribed events delivered to the partner bus. Missing logs alone cannot distinguish Stripe delivery failure from rule, filter or target issues (lines 131–135). The thin usage-billing example changed its `Stripe-Version` from `2026-10-28.preview` to `2026-12-16.preview` without changing the example subscription (both dates, lines 66–86). The guide changed `checkout_sessions.completed` to `checkout.session.completed` while retaining the webhook requirement for influencing Checkout redirects (2026-11-07, line 296 and 2026-12-29, line 300). Both captures require partner source association within 7 days of destination creation and restrict rule delivery to events enabled at the Stripe destination (lines 91 and 127 in both).

Approved in the independent source review.

## S2972 · Dispute evidence best practices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-3d-secure.md` → `wiki/sources/source-stripe-disputes-best-practices.md` → `raw/stripe-disputes-best-practices-2026-12-29.md`.

**For Dispute evidence best practices, what is the concrete task and what limits, prerequisites or decision points affect it?**

To challenge a payment dispute, the seller submits relevant evidence through Stripe’s Dashboard or API. The bank decides the outcome. For fraud claims, include available authorization proof such as 3DS authentication (2026-12-29, lines 9–13, 54–64 and 117–126). Submit one file per type in PDF, JPEG or PNG, with at most 4.5 MB combined and fewer than 50 pages combined. Some acquirers might impose lower limits. Stripe checks saved evidence with proposed API changes even when `submit=false`. On HTTP `400` with `dispute_evidence_page_limit_exceeded`, reduce text or file pages and retry (lines 95–115 and 150–160). Visa fraud disputes require at least one qualifying Compelling Evidence item. When Stripe identifies qualifying prior payments for CE 3.0, review **Related prior transactions** and supply missing product descriptions for the current and two prior payments before sending (lines 235–256).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Both 2026-11-07 and 2026-12-29 specify at most 4.5 MB and fewer than 50 pages combined, with dispute-specific API limits. December adds an explicit warning about lower acquirer limits (both, lines 95–115 and 156–160). November described many Dashboard background fields as separate from Supporting evidence. December directs sellers to categories determined by the dispute and their answers. The labels changed from Email, Other and Product or service details Description to Customer email address, Customer purchase IP and Product description. The corresponding API fields stayed `customer_email_address`, `customer_purchase_ip` and `product_description` (both, lines 220–233). Both describe Stripe adding qualifying Visa CE 3.0 transactions and filling available required information. December shortens the badge from “Required for Visa CE 3.0” to “Required for CE 3.0” and tells sellers who have qualifying prior payments to review **Related prior transactions** and complete missing product descriptions for the current and two prior payments before sending (2026-11-07, lines 247–254 and 2026-12-29, lines 247–256).

Approved in the independent source review.

## S3004 · Send events to Azure Event Grid

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-event-destinations.md` → `wiki/sources/source-stripe-event-destinations-eventgrid.md` → `raw/stripe-event-destinations-eventgrid-2026-12-29.md`.

**For Send events to Azure Event Grid, what is the concrete task and what limits, prerequisites or decision points affect it?**

To route Stripe events to an Azure handler, register `Microsoft.EventGrid`, authorize Stripe in the intended subscription and resource group, then create a live or sandbox destination through Workbench or the API. Choose the source accounts and event types and supply the Azure subscription ID, resource group and region. Stripe recommends 90 days for authorization in most cases. Expiry leaves existing topics and delivery intact (2026-12-29 lines 15–83). Activate the topic within 7 days of destination creation or Azure deletes it, Stripe disables the destination and you need a new one. Add at least one Azure event subscription with a handler or Event Grid retains events for 24 hours without forwarding them (lines 105–120). Use a webhook for real-time `issuing_authorization.request` decisions or to influence Checkout redirects. Event Grid only supports notification for `checkout.session.completed` (lines 239–246).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide linked Azure region selection to AWS, described a billing validation example without a request and printed `checkout_sessions.completed` (lines 74, 79–85, 226). The 2026-12-29 guide links to Microsoft’s Azure regions list, shows `POST /v2/core/event_destinations` with `2026-12-16.preview`, `azure_event_grid`, a thin payload and `v1.billing.meter.error_report_triggered`, and uses `checkout.session.completed` (lines 74, 79–103, 246). The preview version belongs to the example. Both captures require activation within 7 days of Stripe destination creation and direct readers to a webhook to affect Checkout redirects (2026-11-07 lines 87, 226 and 2026-12-29 lines 107, 246).

Approved in the independent source review.

## S0029 · Stripe Payments handler for UCP

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-shared-payment-tokens.md` → `wiki/sources/source-stripe-agentic-commerce-protocols-ucp-stripe-payments-handler.md` → `raw/stripe-agentic-commerce-protocols-ucp-stripe-payments-handler-2026-12-29.md`.

**For Stripe Payments handler for UCP, what is the concrete task and what limits, prerequisites or decision points affect it?**

For Stripe UCP checkout, enable the agent integration and approve the seller-initiated orchestrated commerce agreement in the Dashboard before transacting. The live examples require both profiles in live mode. Use seller discovery for the handler ID and the checkout response for payment configuration (December 29, 2026, lines 230–244). On the agent server, exchange `pan` details or an agent-owned `PaymentMethod` ID supplied as `credential.token` with `credential.type=stripe_payment_method` for an SPT. Only card-funded methods qualify, including Link and Apple Pay or Google Pay cards. Apple Pay merchant tokens are excluded (lines 248–252, 292–293, 318–329). Use HTTPS, PCI-compliant card collection and a server-side secret key. Bind the checkout ID, use the checkout handler’s seller profile, and match the total in minor units and currency. The default expiry is one hour after issuance (lines 252, 298–302, 470–475). Once `ready_for_complete` with a buyer email, submit one selected `card` instrument with `stripe_payment_token`. Direct Apple Pay uses an eligible seller merchant identifier and `pk_payment_token`. Stripe-hosted Google Pay uses `com.google.pay` and `PAYMENT_GATEWAY` (lines 62–65, 356–392, 415–428). For seller-owned card checkout, the seller creates and confirms a PaymentIntent for the total with the SPT and a restricted key with PaymentIntents write permission, then completes checkout on payment success. Stripe handles payment for hosted checkout (lines 214–226).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe explicitly excluded Link completion through `com.stripe.payments` even when Link appeared in configuration, and documented `pan` tokenization (lines 9–11, 64–66, 287–296). On December 29, 2026, agents can also tokenize an agent-owned, card-funded `PaymentMethod` using `stripe_payment_method` and its ID, then submit the SPT as a card. This covers card-funded Link and Apple Pay or Google Pay cards, excluding Apple Pay merchant tokens. The guide adds optional buyer IP and user-agent signals, optional Payment Element collection and ownership and funding checks for failures (lines 62–65, 254, 303–305, 318–351, 450). Both captures require `ready_for_complete`, a buyer email and one selected instrument with the discovered handler ID. Direct Apple Pay and Google Pay still bypass PAN tokenization, with Google Pay using its separate handler (November 7 lines 309–337, 341–345, 368 and December 29 lines 356–384, 388–392, 415). The Stripe handler schema version remains `2026-06-25` (November 7 line 432 and December 29 line 479).

Approved in the independent source review.

## S4773 · Testing use cases

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-testing.md` → `wiki/sources/source-stripe-testing-use-cases.md` → `raw/stripe-testing-use-cases-2026-12-29.md`.

**For Testing use cases, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use a general sandbox and its test keys to check simulated payment outcomes without moving money. Stripe’s December 29, 2026 guide allows up to five general sandboxes. A legacy test mode sandbox, if present, is separate from that limit and can share live settings. Without a Dashboard notification disabling live settings, assume changes affect live mode unless a test data banner appears (L19–L35, L49–L54). For server-side Postman testing, set the sandbox `secret_key` in `Initial Value`. In Automatic Capture, Auth Only, Failed Charge and To be Refunded, enable `allowed_payment_method_types[]=card` in each `x-www-form-urlencoded` body, remove `payment_method_types[]` and save. Otherwise, on API versions 2023-08-16 and later, automatic payment methods require `return_url` at confirmation even with `pm_card_visa`. The older parameter is rejected from stable `2026-09-30.endive` and preview `2026-08-26.preview` (L160–L175). Manual authorization shows `requires_capture` and successful capture shows `succeeded` (L142–L143).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe said the sandbox secret key was enough to begin Postman requests. On December 29, 2026, it also directed readers to save `allowed_payment_method_types[]=card` as an enabled form entry and remove `payment_method_types[]` from all four PaymentIntent creation requests. Without that restriction, automatic payment methods require `return_url` at confirmation from API version 2023-08-16, even with `pm_card_visa`. The guide dates rejection of the older parameter to stable `2026-09-30.endive` and preview `2026-08-26.preview`. Runtime scripts still retain IDs for later requests (November L316–L318, December L170–L177). December qualifies use of the legacy sandbox on still having it, although its glossary retains November’s universal inclusion wording. Both recommend general sandboxes for new integrations and warn that test mode settings can affect live mode (November L19–L33, December L19–L35). December replaces the ambiguous customer win or loss with your dispute outcome and says a win restores the original charge funds less the dispute fee. Dispute and inquiry examples switch from `charge_id` to `charge` while retaining the asynchronous events and statuses (November L172–L266, December L146–L151).

Approved in the independent source review.

## S2613 · Handle verification with tokens

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-tokens.md` → `wiki/sources/source-stripe-connect-account-tokens.md` → `raw/stripe-connect-account-tokens-2026-12-29.md`.

**For Handle verification with tokens, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Account and Person Tokens to submit connected-account KYC details for Stripe verification before charges and payouts can be enabled. In the December 29, 2026 guide, create tokens with a live publishable key in live mode or a secret or publishable key in a sandbox. Pass `account_token` or `person_token` to the corresponding server-side create or update call. The company flow needs both for legal entity and person details, while individual onboarding can use an Account Token alone (lines 9–25, 31, 46–52, 156). French platforms must use Account Tokens for v1. In v2, if the account has or the request adds `merchant`, they must tokenize `identity` except `identity.country`, plus `display_name`, `contact_email` and `contact_phone`. Direct submission of those protected fields fails with `account_token_required` without a token or `param_alongside_account_token` alongside one. Creating or updating a Person on an account with `merchant` requires a Person Token for French platforms. Elsewhere both v2 tokens are optional and recommended (lines 27–42). In the v1 flow, account creation with a token requires acceptance. Only platforms allowed to accept through the API can specify `tos_shown_and_accepted`. Use a fresh token for changes to token-set details and a direct empty-string update only to clear optional fields (lines 122–124, 383–411).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe said `tos_shown_and_accepted` was ignored on token updates. On December 29, 2026, the v1 guide says platforms eligible to accept through the API can use a new Account Token with that flag set to `true` on update to record `tos_acceptance.date`, `ip` and `user_agent`. Only `tos_acceptance.service_agreement` can be set directly on update (November 7 lines 105–107, 378–386 and December 29 lines 122–124, 397–405). December adds a live publishable-key requirement for creating either token for create or update operations, permits either key type in a sandbox and adds direct publishable-key API calls for React Native apps because the SDK supports neither token (November 7 lines 23–25, 234–236, 364 and December 29 lines 23–25, 251–255, 383). November’s general French Account Token mandate is now explicit for v1. For v2, French platforms must tokenize `identity` except `identity.country`, plus `display_name`, `contact_email` and `contact_phone` when the account has or the request adds `merchant`, and use Person Tokens for Person creation or updates on accounts with `merchant` (November 7 lines 17–25 and December 29 lines 17–42). Both captures retain the two-token company flow for legal entity and person details, the Account Token option for individuals and direct empty-string clearing of optional fields only (November 7 lines 35, 389–391 and December 29 lines 52, 409–411).

Approved in the independent source review.

## S2954 · Stripe decline codes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-declines.md` → `wiki/sources/source-stripe-decline-codes.md` → `raw/stripe-declines-codes-2026-12-29.md`.

**For Stripe decline codes, what is the concrete task and what limits, prerequisites or decision points affect it?**

Identify the code source and payment method before deciding what to tell the customer or whether to retry. For raw network codes such as `05` or `R01`, select the returning payment method or card network in the network reference. Look up other API errors by `code` and check for optional `advice_code` (December 29, 2026, lines 11–19). For Stripe card `processing_error`, ask the customer to retry and contact their issuer if processing still fails. The local payment method `processing_error` row gives no retry instruction, and `invalid_billing_agreement` says retries won’t succeed (lines 63, 93–95).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described Stripe codes as more detailed than issuer codes and pointed to other API errors (lines 9–13). December 29, 2026 explicitly directs readers to separate Stripe, network and API error references and tells them to select the payment method or network that returned a raw network code (lines 11–19). The lookup guidance changed. Optional `advice_code`, card next steps and local payment method outcome mappings and messages stayed the same (November lines 9, 19–70, 76–106 and December lines 19, 25–76, 82–112).

Approved in the independent source review.

## S4102 · Import 3D Secure results

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-3d-secure.md` → `wiki/sources/source-stripe-3ds-import.md` → `raw/stripe-payments-payment-intents-three-d-secure-import-2026-12-29.md`.

**For Import 3D Secure results, what is the concrete task and what limits, prerequisites or decision points affect it?**

Import external 3DS results from a travel aggregator or third-party provider. The December 29, 2026 guide lists AU, CA, CH, EU, GB, HK, MX, NZ, SG and US, excludes IN, MY and TH, and labels other Stripe card-payment markets private preview. Match the provider’s values exactly, review its documentation and the applicable network rules, and reuse cryptograms only where those rules permit it (lines 9–41). For payments, create and confirm a `PaymentIntent` in one call with card details or a PaymentMethod ID, setting `confirm=true` and `error_on_requires_action=true` to prevent a 3DS request during a soft decline. Use raw card data for payment shortly after tokenization, subject to PCI DSS validation, Stripe review and additional controls (lines 43–94, 279–289). For future payments, create and confirm a `SetupIntent` with a non-payment authentication cryptogram and either form of card identification (lines 96–117). Cartes Bancaires processing requires the authenticated network and `cb_avalgo` for cryptogram imports (lines 176–185, 199–206).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe required exact provider-value matching and then described payment processing (lines 37–45). On December 29, 2026, Stripe also explicitly directs importers to review network rules and provider documentation, permits cryptogram reuse only when network rules allow it and makes the importer responsible for compliance (lines 37–49). Both PaymentIntent `confirm` links changed from SetupIntent to PaymentIntent creation. The one-call payment flow, `confirm=true`, soft-decline protection with `error_on_requires_action=true` and non-payment cryptogram for future setup remained unchanged (November 7 lines 43–45, 70–72, 92–110 and December 29 lines 47–49, 74–76, 96–114).

Approved in the independent source review.

## S4391 · How SDK versioning works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-sdks.md` → `wiki/sources/source-stripe-sdks-versioning.md` → `raw/stripe-sdks-versioning-2026-12-29.md`.

**For How SDK versioning works, what is the concrete task and what limits, prerequisites or decision points affect it?**

To upgrade a Stripe SDK, check the runtime table and migration guide for the target major. Major releases can break compatibility, and only the latest major receives fixes and features. The SDK generally uses the API version current at release unless overridden (December 29, 2026, L9–23). Extended support generally lasts 1–2 years, with language-specific exceptions. Stripe warns against relying on unsupported runtimes because any release can break them without a changelog explanation (L35–39). For .NET 9 STS, the guide gives November 2026 end of life and March 2027 support removal (L162–179). For `2026-12-16.preview`, use `beta` or Python `b` for public preview and, after invitation, `alpha` or Python `a` for private preview (L198–202, L214–218).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 .NET 9 STS example gave May 2026 end of life and September 2026 support removal. On December 29, 2026, it matched the unchanged table’s November 2026 and March 2027 dates. The hypothetical LTS removal changed from September 2027 to March 2028 (both captures L162, L179). PHP 7.3 and 7.2 end of life changed from November 2020 and December 2019 to December 2021 and November 2020 respectively. Both captures marked them unsupported, with September 2026 removal and last compatible SDK `v21.3.2` (L108–109). The listed preview API version advanced from `2026-10-28.preview` to `2026-12-16.preview`. Public `beta` or Python `b` and invitation-only private `alpha` or Python `a` package guidance stayed the same (both captures L198–202, L214–218).

Approved in the independent source review.

## S4499 · Embedded Stripe Apps integration guide

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-embedded-apps.md` → `raw/stripe-stripe-apps-embedded-apps-2026-12-29.md`.

**For Embedded Stripe Apps integration guide, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide shows Connect platforms how to embed QuickBooks Sync by Acodei, Xero sync by Xero or Mailchimp. Request private-preview access by email and use Connect.js and preview Stripe SDKs. For Account Sessions v1, enable `app_install` and `app_viewport` for the connected account and list the app ID in each component’s `features.allowed_apps`. Installation grants Stripe data access and the viewport supports OAuth and synchronization settings (L15–46, L114, L284–294). For private-preview Account Sessions v2, list app IDs in the top-level `scopes.allowed_stripe_app_ids` (App install and App viewport, December 29, 2026, each L28–34, L47–48). For destination charges made on behalf of connected accounts, update the connected account’s charge after one-time or recurring payment completion and refunds. Each charge event needs that account’s Customer ID because the app skips events without it. Acodei requires `refund_amount` in base currency sub-units and `currency_converted` when using `fees_names`, which overrides `charges.application_fee` (L141–161, L170, L179, L185, L228). Both schemas list `platform_product_name` while the example uses `product_name` (L164, L193, L257). Direct charges allow optional platform-specific metadata (L271–282).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Connect’s private-preview embedded Stripe Apps, November 7, 2026 placed `features` under `allowed_apps` in prose. December 29, 2026 clarifies that Account Sessions v1 uses `features.allowed_apps` for each of `app_install` and `app_viewport`, as both examples show. The v1 example version changed from `2026-10-28.preview` to `2026-12-16.preview`, retaining `embedded_connect_beta=v2` (both L15–17, L33–43). The separate private-preview Account Sessions v2 flow uses top-level `scopes.allowed_stripe_app_ids` (App install and App viewport, December 29, 2026, each L28–34, L47–48). React now documents `onAppInstallStateFetch` and `onAppInstallStateChange` in place of `onAppInstallStateFetched` and `onAppInstallStateChanged`. JavaScript retains `setOnAppInstallStateFetched` and `setOnAppInstallStateChanged`, and both interfaces still report `INSTALLED` or `UNINSTALLED` (November L102–114, December L102–110). December corrects the accounting `fees_values` example from 350 USD to 3.50 USD for 350 base currency sub-units (November L175, December L171). The connected-account Customer ID requirement for destination charges made on behalf of connected accounts and optional direct-charge metadata remain unchanged (November L145–159, L275–286, December L141–155, L271–282).

Approved in the independent source review.

## S5025 · Trigger workflows

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-workflows.md` → `wiki/sources/source-stripe-workflows-triggers.md` → `raw/stripe-workflows-triggers-2026-12-29.md`.

**For Trigger workflows, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the December 29, 2026 Stripe guide, choose one trigger per workflow. Only Stripe event triggers support conditions and receive the event payload. Recurring schedules take no input, allow intervals from one hour to one year and cannot be started manually (L19–L26, L40–L43, L83–L94, L122–L125). For on-demand runs, use the Dashboard or call `POST /v2/extend/workflows/{id}/invoke` with the configured inputs. API callers need the workflow invoke permission and an `active` workflow with a manual trigger. In public preview, view input schemas in the Dashboard because workflow configuration retrieval omits them (L137–L167, L312–L326, L339–L341). API acceptance can precede execution. Retrieve the run by ID or monitor webhook events to distinguish `started` from `succeeded` or `failed` (L178, L208–L218, L247).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed `not_found` for HTTP 404 on workflow invocation and illustrated run filtering with unindexed `workflow` and `status` query parameters (L270–L273, L308). On December 29, 2026, Stripe also listed `invalid_object_id` and described the workflow ID as missing or invalid. The revised list example used `workflow[0]` and `status[0]` with `curl -G` (L268–L273, L308). Both guides allowed one or more workflow IDs or statuses, required an active manual workflow and invoke permission for API invocation, and described asynchronous execution (November 7 L162, L180, L276–L279, L341 and December 29 L162, L178, L276–L279, L341). The example change does not establish a new filter requirement.

Approved in the independent source review.

## S4187 · TWINT payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-twint.md` → `wiki/sources/source-stripe-twint.md` → `raw/stripe-payments-twint-2026-12-29.md`.

**For TWINT payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept TWINT from Swiss customers, obtain approval for B2C payments of CHF 0.50 to CHF 5,000. Check the business location and merchant category, meet the public website requirements, show CHF by checkout and offer Swiss shipping for physical goods. For connected accounts with an Express Dashboard or no Stripe-hosted Dashboard, request `twint_payments` and verify `active` before accepting payments (December 29, 2026, lines 14–29, 35–61, 109–128, 258–264). The customer approves in the TWINT app. Check the PaymentIntent for `requires_action` while pending, `succeeded` on success or `requires_payment_method` after failure or decline (lines 240–250). One-time payments need no mandate. Off-session payments are in private preview and require customer authorization for future use. Only one mandate can be active per business and customer, and a second mandate for indirect Connect payments without `on_behalf_of` revokes the first even across connected accounts (lines 187–203, 221–226).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 listed off-session TWINT payments without a preview qualification and said Stripe forwarded `statement_descriptor` without guaranteeing display (lines 231–236, 251–255). December 29, 2026 marks off-session payments private preview, explicitly lists Billing subscriptions and says `statement_descriptor` cannot change the displayed business name (lines 221–231, 252–256). Both guides use the connected account’s name for direct charges and charges with `on_behalf_of`, and the platform’s name for destination charges and separate charges and transfers without `on_behalf_of` (November line 255 and December line 256). Both retain Swiss customers, CHF 0.50 to CHF 5,000, recurring payment support and one active mandate per business and customer (November lines 122–130, 202–204 and December lines 121–129, 201–203).

Approved in the independent source review.

## S2581 · API resources and HTTP commands

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-resources-http-commands.md` → `raw/stripe-cli-resources-http-commands-2026-12-29.md`.

**For API resources and HTTP commands, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe CLI resource help to choose a supported operation, or use `get` with an ID or path, `post` with a create or update path, and `delete` with a deletion path. GET list requests accept a `--limit` value of 1–100, default 10. HTTP requests default to a sandbox, `--live` selects live requests and `--confirm` bypasses the CLI warning prompt (2026-12-29 lines 7–39, 113–167, 308–348 and 419–471). For ordered requests, pass a JSON file to `stripe fixtures`. A later reference to a skipped named step fails at that later step. With `expected_error_type` set, a matching error permits continuation and a different error type fails the fixture (lines 484–546).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 past-due subscription example used `/subscriptions/%` without `--confirm`. The 2026-12-29 example uses `/v1/subscriptions/% --confirm`, skipping Stripe CLI confirmation while retaining `xargs -p` (both dates, lines 300–305 and 434–435). December replaces November’s list illustration missing `$` with `${pi_jenny_rosen:payment_method_types.0}` for the first item, changes the nested Customer example to `address.country` and explains that a later reference to a skipped step fails there (both dates, lines 495–499 and 545–546). December adds running messages to November’s setup output, which does not establish payment success (2026-11-07 lines 595–599, 2026-12-29 lines 595–602). Resource and HTTP command choices, sandbox defaults and expected-error matching stayed the same (both dates, lines 7–24, 154–155, 338–339, 449–450 and 525–526).

Approved in the independent source review.

## S4081 · Przelewy24 payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-p24.md` → `wiki/sources/source-stripe-p24.md` → `raw/stripe-payments-p24-2026-12-29.md`.

**For Przelewy24 payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept Stripe P24 payments from customers in Poland, check the listed business locations, website requirements and category restrictions. Activation is immediate subject to review. For connected accounts using the Express Dashboard or no Stripe-hosted Dashboard, request `p24_payments` and verify `active` before accepting payments (December 29, 2026, lines 11–14, 18–49 and 305–311). P24 is single-use, supports EUR and PLN and specifies a EUR 0.50 minimum without giving a PLN minimum. Customers must authorize within one hour of checkout. Billing subscriptions require `send_invoice` collection. Recurring payments, manual capture, `setup_future_usage` and SetupIntents are unsupported (lines 11, 186–205, 249–266 and 281–283).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed Billing and Invoicing without identifying which entry carried the `send_invoice` restriction (lines 250–265). On December 29, 2026, Stripe explicitly limited Subscriptions to `send_invoice` and listed Invoicing separately (lines 255–266). Both captures exclude recurring P24 payments and future-use setup (November lines 193 and 259–263, December lines 192 and 249–253). December replaces instant provisional access with immediate activation subject to review and drops the explicit merchant and Connect account-type row and domestic coverage label. Both retain possible review after activation, Polish customers, EUR and PLN, cross-border support and the EUR 0.50 minimum. The omissions do not establish withdrawal of support (November lines 11–23 and 174–178, December lines 11–21, 35 and 186–190).

Approved in the independent source review.

## S2732 · Create payment links with Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-connect-payment-links.md` → `raw/stripe-connect-payment-links-2026-12-29.md`.

**For Create payment links with Connect, what is the concrete task and what limits, prerequisites or decision points affect it?**

Create a Stripe Connect payment link using the connected account’s Dashboard or API context for direct charges. For destination charges, create the product, price and link on the platform, specify `transfer_data[destination]` and optionally set `on_behalf_of` for connected-account settlement and branding. Separate charges and transfers require Dashboard link creation with payment splitting unchecked and a later manual transfer (2026-12-29 lines 13–116, 237). Optional API fees are fixed for one-time prices only and percentage-based for subscriptions, from 0 to 100 with at most two decimal places (lines 186–211).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For connected accounts without full Dashboard access, the 2026-11-07 guide showed platforms how to update `settings.branding` through Accounts v1 (lines 235–253). The 2026-12-29 guide retains v1 and adds an Accounts v2 example using `configuration.merchant.branding` with `Stripe-Version: 2025-11-17.preview` (lines 235–285). Both captures assign branding to the connected account for direct charges and destination charges with `on_behalf_of`, and to the platform for other destination charges (line 237 in both). The revised Ruby example adds logging for unhandled event types but still verifies signatures and only prints the connected account ID and session for `checkout.session.completed` (2026-11-07 lines 146–181, 2026-12-29 lines 143–181).

Approved in the independent source review.

## S4875 · Integrate a custom fee to the tax calculation

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-adobe-commerce.md` → `wiki/sources/source-stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees.md` → `raw/stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees-2026-12-29.md`.

**For Integrate a custom fee to the tax calculation, what is the concrete task and what limits, prerequisites or decision points affect it?**

To include a taxable custom fee in Adobe Commerce, the fee developer selects a Stripe Tax observer event by stage and item or whole-document scope. For quotes and invoices, pass the total `amount`, `tax_class_id` and `code` through `additional_fees_container` using `addAdditionalFee()`. Include both parent and child quantities when separately configurable (December 29, 2026, L13–L24, L26–L71). For credit memos, keep `amount`, reuse the invoice fee `code` and replace `tax_class_id` with `amount_tax` containing the fee tax to refund (L267–L279, L322–L328, L372–L378).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Adobe Commerce credit memo examples used `tax_amount` with `$taxAmount` for an item and `$taxClassId` for the whole memo. The whole memo PHP class was `AddAdditionalFeeForInvoice`, inconsistent with its XML registration and filename (L324, L338–L339, L349, L359, L374). On December 29, 2026, both examples used `amount_tax` with `$taxAmount`, and the PHP class matched `AddAdditionalFeeForCreditmemo` (L324, L338–L339, L349, L359, L374). Both captures specified the same six events and instructed developers to replace `tax_class_id` with the tax amount to refund in `amount_tax` and reuse the invoice fee `code` (both dates, L44–L51, L267–L279). The edits resolve the example discrepancies without establishing a module behavior change.

Approved in the independent source review.

## S5028 · Workload Identity Federation with AWS

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-workload-identity-federation.md` → `wiki/sources/source-stripe-workload-identity-federation-aws.md` → `raw/stripe-workload-identity-federation-aws-2026-12-29.md`.

**For Workload Identity Federation with AWS, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide describes authenticating AWS workloads to Stripe without a long-lived API key. It requires a Stripe organization with private-preview access and AWS permissions to create roles and change account settings (L5–L17). Enable outbound federation and grant the workload role `sts:GetWebIdentityToken` for `https://access.stripe.com/wif`. For ECS, use the task role (L23–L38, L47–L67). If Terraform enables federation, destroying the configuration disables it account-wide. Set `manage_outbound_federation` to `false` if already enabled (L130–L145). Register the AWS issuer URL and role ARN, assign service principal permissions and supply its client ID and the target Stripe account context. Only Node.js and Ruby are listed for the preview, which requires private-preview builds of the SDK and federation dependency (L285–L320).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 AWS guide limited private-preview support to Node.js (L303–L311). The December 29, 2026 guide also lists Ruby and clarifies that `stripeContext` is the Node.js parameter for the target Stripe account (L303–L320). Both retain the same AWS role and Stripe service principal setup (both dates L23–L67, L285–L299). Both show Node.js examples using private-preview packages and a local test that creates a Stripe customer and prints its ID on success (November 7 L305–L309, L379–L419 and December 29 L305–L311, L383–L425). The December capture supplies no Ruby example.

Approved in the independent source review.

## S3614 · Metadata use cases

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-metadata.md` → `wiki/sources/source-stripe-metadata-use-cases.md` → `raw/stripe-metadata-use-cases-2026-12-29.md`.

**For Metadata use cases, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose the Stripe object whose events need your data. In subscription-mode Checkout, use top-level `metadata` for `checkout.session.completed` and `subscription_data.metadata` for the Subscription created after checkout completes. Read the latter from Subscription `metadata` in `customer.subscription.created` or from `parent.subscription_details.metadata` on subscription-created invoices in the `2026-12-16.endive` `invoice.finalized` example (December 29, 2026, lines 217–309). Exclude sensitive data, limit each string to 500 characters and use an external lookup key for excess data (lines 11, 318–328).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 `invoice.finalized` example showed subscription metadata at `subscription_details.metadata` under `2024-06-20` (lines 282–305). The December 29, 2026 example shows `parent.subscription_details.metadata` under `2026-12-16.endive` (lines 282–309). Match the invoice field path to the payload version. Both captures keep Session metadata separate from `subscription_data.metadata` and show the Session and Subscription events under `2024-06-20` (lines 217–280 in both). Changes to sample IDs and the Payment Links reference establish no new integration requirement (lines 108–109, 126–127, 153, 160, 167 and 228 in both).

Approved in the independent source review.

## S3015 · How custom actions work

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-extensions-custom-actions-how-custom-actions-work.md` → `raw/stripe-extensions-custom-actions-how-custom-actions-work-2026-12-29.md`.

**For How custom actions work, what is the concrete task and what limits, prerequisites or decision points affect it?**

To add a custom action to the Stripe Workflows builder, package `extend.workflows.custom_action` in a Stripe App, declare `workflow_custom_action_run_write` and obtain installer acceptance. Implement `execute` for saved inputs and optionally `get_form_state` for dynamic forms. Its response can omit unchanged values but must include full `config`, `options` and `schema` for each dynamic field, and `outputConfig` even if empty. Make `execute` idempotent because Stripe retries failures such as timeouts. Managed TypeScript has a 30-second execution timeout and a self-hosted HTTP endpoint must respond within 20 seconds and verify Stripe’s signature (December 29, 2026, lines 9–17, 29–51, 176–193, 247, 265, 277–283 and 287).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 `GetFormStateResponse` interface required `values` and did not list `outputConfig` (lines 185–188). The December 29, 2026 interface allows partial updates or omission of `values`, preserves omitted field values and requires `outputConfig` for dynamic output schemas, using `{}` when none apply (lines 185–189). The request still supplies current `values`, and the response still needs complete dynamic field `config` with `options` and `schema` on each entry (November 7 lines 165–191 and 286, December 29 lines 165–192 and 287).

Approved in the independent source review.

## S3957 · Managed Payments changelog

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-managed-payments.md` → `wiki/sources/source-stripe-managed-payments-changelog.md` → `raw/stripe-payments-managed-payments-changelog-2026-12-29.md`.

**For Managed Payments changelog, what is the concrete task and what limits, prerequisites or decision points affect it?**

To identify Managed Payments transactions and subscriptions in Stripe Sigma, look for `managed_payments_enabled` in `payment_intents`, `setup_intents`, `checkout_sessions` and `subscriptions` (2026-12-29, lines 61–63). At Managed Payments Checkout Session creation, choose `payment_intent_data.setup_future_usage` for general future usage or `payment_method_options.{payment_method}.setup_future_usage` for individual methods (line 19). Pay Invoice finalizes and attempts payment on a Managed Payments invoice using its associated payment method. You can’t override that method or include other payment-related parameters (line 13).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the April 22 reporting entry listed `checkout_session` in Sigma (lines 61–63). On 2026-12-29, it lists `checkout_sessions` in Stripe Sigma with the same `managed_payments_enabled` field and three other tables (lines 61–63). This documents a table-name correction without establishing a database migration. December clarifies general versus per-method future usage at Managed Payments Checkout Session creation while retaining both parameters (both captures, line 19). Both captures say Pay Invoice finalizes and attempts payment on a Managed Payments invoice using its associated payment method and prohibits overrides and other payment-related parameters (line 13 in each).

Approved in the independent source review.

## S4665 · Deploy your app in the Dashboard

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-apps-on-devices.md` → `wiki/sources/source-stripe-terminal-apps-on-devices-deploy-dashboard.md` → `raw/stripe-terminal-features-apps-on-devices-deploy-in-dashboard-2026-12-29.md`.

**For Deploy your app in the Dashboard, what is the concrete task and what limits, prerequisites or decision points affect it?**

To deploy an Android app through the Stripe Terminal Dashboard, enable Apps on Devices for the account, confirm Stripe approval and register readers at a Terminal location. Only readers matching the deploy group’s device type at assigned locations receive the deployment (December 29, 2026, lines 13–26). Choose a newer version, rollout plan, mandatory update configuration and kiosk app (lines 59–76). Updates are enforced immediately on newly unboxed devices, devices missing a planned `device_asset` and devices offline or inactive for an extended period. After three failed installation attempts, users can postpone the update to continue processing payments (lines 98–108). Predefined progressive plans start at 0% and require manual advancement before any reader receives the release (lines 191–196, 203).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s Dashboard guide required a Terminal location with readers and a device type selection but said all readers at assigned locations received updates (lines 17, 27–28). On December 29, 2026, it explicitly instructed readers to enable Apps on Devices for the account, register readers and expect deployment only to the selected device type at assigned locations (lines 13–18, 26, 36–37). December added the organization’s Terminal app sharing settings route for creating a sharing group. Both captures required contacting sales for sharing access and restricted version uploads to the owner account (November lines 139–147, December lines 148–158). Stripe approval, newer versions, rollout and mandatory update settings, and kiosk selection remained part of deployment (November lines 50–67, December lines 59–76).

Approved in the independent source review.

## S5018 · How Workbench works

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-workbench.md` → `wiki/sources/source-stripe-workbench-overview.md` → `raw/stripe-workbench-overview-2026-12-29.md`.

**For How Workbench works, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to use Stripe Workbench to debug requests, inspect objects, manage event destinations and run API commands. A Stripe account is required, and only Administrators and Developers have full access (L13–L18, L24–L28). To trace a change, select the relevant request in the object’s Inspector **Logs** tab. For a team member’s Dashboard change, `User` identifies the member. Most integration requests show the `API key` without identifying who or what used it, so check which systems use that key (L118). Shell permits only reads in live mode. Creating, modifying or deleting objects through Shell requires a sandbox (L179).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide directed readers to **Upgrade available** in the API versions widget to upgrade the Stripe account’s default API version (L55). On December 29, 2026, it directed them to **Settings** > **Developers** > **Preferences** (L55). The November guide described object logs and request filters (L95, L100–L116). December added how to identify a Dashboard team member through `User` and explained that most integration requests reveal the `API key` without identifying the person or system using it (L118). Both guides described the same breakdown of API versions used in recent requests and required **Refresh logs** to fetch the latest requests (November 7 and December 29, L55, L116 in both).

Approved in the independent source review.

## S4574 · Resolve tax addresses

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-address-resolution.md` → `raw/stripe-tax-address-resolution-2026-12-29.md`.

**For Resolve tax addresses, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 preview guide invites email access requests and directs you to set up Stripe Tax. Send an `address` to `POST /v2/tax/operations/resolve_address` as shown with `2026-12-16.preview` (L16–47). Only `none` prevents tax calculation. Other levels may yield an approximate rate. Empty `precision_details.issues` means the best available rate, even below `address` precision, which is US-only (L65–105). Prompt customers for flagged fields before creating their records. Resolve your business’s origin before configuring tax settings (L143–154, L171–189, L208–227). The API excludes `line2`, and precision guarantees cover only Stripe Tax. Exceeding the daily limit in live mode or sandboxes returns HTTP `422` with `resolve_address_usage_limit_exceeded`. Contact Stripe support for a higher limit (L513–517).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s preview guide generally called for configured tax settings but allowed earlier origin validation. It said a Spanish postal code without a state always triggered a `state` issue, conflicting with `38003`, and gave no error code for exceeding daily limits (L28–36, L200–202, L324–339, L378–395, L416–420). On December 29, 2026, the guide calls for Stripe Tax setup, shows `2026-12-16.preview` requests and directs businesses to resolve their origin before configuring settings. It limits the Spanish instruction to postal codes outside the Canary Islands and Ceuta and documents HTTP `422` with `resolve_address_usage_limit_exceeded` for exceeding the daily live-mode or sandbox limit (L28–44, L208–227, L373–400, L457–484, L513–517). Both captures show `38003` reaching `state` without issues and `29001` reaching `country` with a `state` issue. Both allow tax calculation at any precision except `none` and use empty issues to signal the best available rate (November 7, L80–89, L324–339, L378–395 and December 29, L77–86, L375–400, L457–484).

Approved in the independent source review.

## S4162 · Save a card without bank authentication

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-saved-payment-methods.md` → `wiki/sources/source-stripe-save-card-without-auth.md` → `raw/stripe-payments-save-card-without-authentication-2026-12-29.md`.

**For Save a card without bank authentication, what is the concrete task and what limits, prerequisites or decision points affect it?**

For businesses operating primarily in the US and Canada, Stripe’s December 29, 2026 guide shows how to collect a card with Elements, send the PaymentMethod ID to the server and attach it to a new or existing Customer for later charges. A Stripe account, customer opt-in, a record of written agreement and HTTPS for live checkout are required. Use an authentication-capable flow where saving cards requires authentication, including India (lines 11–28, 68–70, 97 and 115–133). To decline payments requiring customer action, confirm the PaymentIntent with `error_on_requires_action=true` and `allowed_payment_method_types[]=card`. The flag is incompatible with Dashboard-managed payment methods. On HTTP 402, inspect the error, notify the customer and return them to the form for replacement card details before attaching the new PaymentMethod and retrying (lines 157–176).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s saved-card charge and combined save-and-charge examples used `error_on_requires_action=true` without an explicit card restriction (lines 157–169 and 178–192). On December 29, 2026, Stripe explicitly says the flag cannot be used with Dashboard-managed payment methods and shows `allowed_payment_method_types[]=card` in both requests (lines 157–170 and 180–194). Both captures retain server confirmation, decline payments requiring customer action and show `setup_future_usage=on_session` for combined saving and charging with an existing Customer. The new guidance documents a constraint without establishing when enforcement began.

Approved in the independent source review.

## S4927 · Migrate from SuiteSync to the Stripe Connector for NetSuite

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-netsuite.md` → `wiki/sources/source-stripe-use-stripe-apps-netsuite-migration-get-started.md` → `raw/stripe-use-stripe-apps-netsuite-migration-get-started-2026-12-29.md`.

**For Migrate from SuiteSync to the Stripe Connector for NetSuite, what is the concrete task and what limits, prerequisites or decision points affect it?**

Existing SuiteSync users must migrate before April 13, 2027 to continue syncing Stripe and NetSuite data or using payment links in NetSuite. Sign in separately to each Stripe account and follow its guide to reproduce the live configuration. Use a copied general Stripe sandbox to keep SuiteSync testing active. If legacy test mode is needed and available, check for and disable any active SuiteSync test integration before enabling the connector there. Never run both products in the same mode for the same Stripe account ID. Contact Stripe if you lack a NetSuite sandbox (December 29, 2026, L9–L13, L25–L38, L42–L59). When creating the NetSuite access token, choose **SuiteSync** under **Application name** if listed, otherwise choose **Stripe Connector for NetSuite**. Test syncing and customizations, then use **Get migration support** early enough for Stripe to review the configuration and coordinate cutover (L110–L112, L145–L157).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe said users could select the SuiteSync integration record if the bundle or integration retained that name (L108). On December 29, 2026, Stripe explained that even a bundle update leaves the integration record’s original name intact. When creating the NetSuite access token, select **SuiteSync** if it appears under **Application name**, otherwise select **Stripe Connector for NetSuite** (L110–L112). Both guides identified shared authentication bundle `178262`, preserved the production SuiteSync token dependency through cutover and instructed users to migrate before April 13, 2027 (November 7 L9, L108 and December 29 L9, L112).

Approved in the independent source review.

## S4284 · Rate limits

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-operations.md` → `wiki/sources/source-stripe-rate-limits.md` → `raw/stripe-rate-limits-2026-12-29.md`.

**For Rate limits, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 guide to throttle API traffic per account and named operation. Global maximums are 100 requests per second live and 25 in a sandbox, with 25 per second per endpoint unless otherwise specified. Account creation allows 30 per second live and 5 in a sandbox for `Accounts v1`, or 20 per second in either environment for `Accounts v2` (L15–28). For a `429`, use `Stripe-Rate-Limited-Reason` to decide whether to lower request frequency or reduce simultaneous requests, then retry with exponential backoff and jitter. A `429` without that header can indicate a lock timeout, which SDK automatic retries cover, unlike rate-limited `429`s (L41–55, L69–81).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed both account versions at 30 creations per second live and 5 in a sandbox (L32–35). On December 29, 2026, `Accounts v1` retained those limits, while `Accounts v2` was listed at 20 per second in both environments (L27–28). The payout limits stayed at 15 create requests per second and 30 concurrent requests per business, with December explicitly naming `Payouts v1`, `OutboundPayments v2` and `PayoutIntents v2` (November L30–31, December L26). December also added separate claimable sandbox creation limits for `testing` of 2 per minute and 5 per hour and for `public` of 4 per minute and 50 per hour (November L19–37, December L31).

Approved in the independent source review.

## S4786 · Financial accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-financial-accounts.md` → `wiki/sources/source-stripe-treasury-connect-account-management-financial-accounts.md` → `raw/stripe-treasury-connect-account-management-financial-accounts-2026-12-29.md`.

**For Financial accounts, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe financial accounts to store, send and receive funds for connected accounts. Only `available` is immediately spendable. Stripe reserves an equivalent amount from the platform’s payments balance for a connected account deficit, releases the reserve when resolved and uses it to clear an outstanding deficit after 180 days (2026-12-29 L7–29). Choose multiple same-currency addresses on one balance when your platform owns the sender relationship and reconciles incoming funds in its own system. Request private preview access from your Stripe representative, handle payment exceptions and consider disabling ACH debits as Stripe recommends. Bank transfers let Stripe match funds to a customer’s open payment or invoice. Both models can coexist (L31–69). Storage requires active inbound capabilities per currency to create accounts and receive funds and outbound capabilities to send funds. US platforms using Prebuilt embedded finance in the payments private preview must use the automatically created payments financial account ID and applicable active `money_manager` capabilities for money management. Permanent closure requires `open` status plus a zero balance or forwarding settings for incoming transactions (L87–109, L197–219).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 US Prebuilt embedded finance payments private preview example used `type=payments` and `balances.available.value` with `2026-10-28.preview` (L56–93). The 2026-12-29 example used `types[0]=payments` and `balance.available.usd.value` with `2026-12-16.preview` (L100–137). Both required the payments financial account ID and applicable active `money_manager` capabilities for money management. December also linked multi-currency accounts for eligible users and added private previews for multiple same-currency addresses on one balance with separately requested access and for interest-bearing savings for UK connected accounts (2026-11-07 L9, L29–31, L54–58 and 2026-12-29 L9, L31–69, L96–102). Permanent closure still required `open` status and either a zero balance or forwarding settings for incoming transactions (2026-11-07 L153–158 and 2026-12-29 L197–202).

Approved in the independent source review.

## S4949 · Stripe invoices in NetSuite

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-netsuite-reconciliation.md` → `wiki/sources/source-stripe-use-stripe-apps-netsuite-stripe-invoices-netsuite.md` → `raw/stripe-use-stripe-apps-netsuite-stripe-invoices-netsuite-2026-12-29.md`.

**For Stripe invoices in NetSuite, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the Stripe Connector for NetSuite to sync invoices created through Stripe Billing subscriptions or Stripe Invoicing. The connector applies customer payments to paid invoices and records initiated refunds with a credit memo and customer refund (December 29, 2026, L9–L15). Stripe discourages customer invoice balance offsets. This guidance excludes billing credit grants and customer cash balances. A negative balance can cover part or all of an invoice, but the connector cannot allocate credit across individual lines. When a plan change or manual adjustment creates a positive balance below the invoice currency’s payment minimum, the connector does not create the invoice in NetSuite if its amount is also below that minimum (L56–L60).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described paying invoices with a customer credit balance (L62). On December 29, 2026, Stripe clarified that customer invoice balance is another name for that balance and that the NetSuite guidance covers invoice adjustments, excluding billing credit grants and customer cash balances (L56). Both captures discourage this approach and describe the same partial or full credit coverage and generic item for multiple lines. Both also state that in the positive balance adjustment scenario, an invoice below the invoice currency’s payment minimum is not created in NetSuite (November 7 L62–L66, December 29 L56–L60).

Approved in the independent source review.

## S2632 · Set reserves on your connected accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-connect-connected-account-reserves.md` → `raw/stripe-connect-connected-account-reserves-2026-12-29.md`.

**For Set reserves on your connected accounts, what is the concrete task and what limits, prerequisites or decision points affect it?**

A Stripe Connect platform can hold a single amount or reserve a percentage of each charge for refunds and disputes. Choose a fixed plan for a common release date or a rolling plan for a per-charge window. The December 29, 2026 guide specifies Radar Plus or Radar Pro for Dashboard setup and marks the Reserves API private preview, with object links using `2025-08-27.preview` (lines 7–28, 92–98). Consider the account’s operating needs and explain the policy in your Terms of Service (lines 71–75, 90). A hold cannot be increased or scheduled beyond 180 days from creation. It can be released manually in full or in part. Smaller refunds or disputes than the associated hold debit the connected balance without automatically releasing the hold, potentially making the balance negative (lines 102, 115–131). Disabling a plan is permanent, and release completion timing remains unresolved because line 135 says immediate release while the earlier Disable a ReservePlan reference described asynchronous release.

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe recommended fixed plans for recurring refund windows and rolling plans for shared fraud-review or probation deadlines. On December 29, 2026, it recommends rolling for recurring windows and fixed for those shared deadlines (November lines 28, 33–34, December lines 34, 39–40). December specifies Radar Plus or Radar Pro for Dashboard setup, explicitly labels the Reserves API private preview and clarifies that a manually created `ReserveHold` can join an existing `ReservePlan`, correcting November’s `ReleaseHold` and `ReleasePlan` wording. Both captures link API objects using `2025-08-27.preview` (November lines 9–20, 86–98, December lines 9–28, 92–104). Both retain the 180-day limit from hold creation, the automatic release threshold of a refund or dispute at least equal to the associated hold, and the distinction that fixed-date changes update associated holds while rolling-duration changes affect only future holds (November lines 109–125, December lines 115–131).

Approved in the independent source review.

## S4395 · Integration security guide

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-security.md` → `wiki/sources/source-stripe-security-guide.md` → `raw/stripe-security-guide-2026-12-29.md`.

**For Integration security guide, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to secure a Stripe payment integration. Businesses must attest to PCI compliance annually. A low-risk integration that sends payment information directly to Stripe without passing through the business’s servers reduces PCI obligations. Handling sensitive card data directly may require more than 300 controls and external auditors (L13–24). Payment pages require TLS 1.2 or later. Testing can proceed without HTTPS if necessary, but live charges require it and server calls through Stripe libraries always require it (L34–47). Use TLS for webhook endpoints, verify signatures and allowlist Stripe IP addresses (L62). For Connect embedded components, you can omit the listed `style-src` hash if `'unsafe-inline'` already allows inline styles. Adding a hash or nonce makes browsers ignore that allowance for affected styles and can block them (L81–90).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 (L81–88) listed the Connect embedded components `style-src` hash and required `connect-src` to allow the CSS URL when loading web fonts through CSS. December 29, 2026 (L81–90) retained both and clarified that the hash is unnecessary if `'unsafe-inline'` already permits inline styles. Adding a hash or nonce to `style-src` makes browsers ignore `'unsafe-inline'` for styles it governs, potentially blocking existing styles. Both captures at L62 instructed webhook users to use endpoint TLS, verify signatures and allowlist Stripe IP addresses. December described a configurable endpoint receiving certain event notifications from an event destination instead of November’s JSON push notification description. The wording change establishes no change to payload delivery.

Approved in the independent source review.

## S5026 · Workflows use cases

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-workflows.md` → `wiki/sources/source-stripe-workflows-use-cases.md` → `raw/stripe-workflows-use-cases-2026-12-29.md`.

**For Workflows use cases, what is the concrete task and what limits, prerequisites or decision points affect it?**

In Stripe’s December 29, 2026 Dashboard guide, configure `payment_intent.succeeded` to notify Slack for payments of at least 1,000 USD. You can adjust or remove the threshold. Before publishing, install and connect the Slack app if needed, invite it to the channel if absent and set the channel and message (L13–24, L38–57). The separate tagging example emails a team member for a successful payment over 1,000 USD and sets customer metadata `Tier` to `VIP` only if that same payment exceeds 2,000 USD. Both currency fields default to the business location (L63–72, L90–99, L123–134). For a Radar early fraud warning, retrieve the charge by ID and refund it only below your regional dispute fee. At or above the fee, the guide calls for investigation by email, though the suggested body requests a handwritten thank-you note before shipping (L145–151, L165–180, L193–215).

PASS · Q1 covers Stripe Dashboard Workflows. A successful PaymentIntent of at least 1,000 USD triggers the configurable Slack alert, subject to the documented app, workspace, channel and message setup (December 29, 2026 L13–24, L38–57). The separate tagging example emails above 1,000 USD and sets customer metadata Tier to VIP above 2,000 USD on the same payment, with business-location currency defaults (L63–72, L90–99, L123–134). The Radar example retrieves the charge and refunds only below the applicable dispute fee. Otherwise it calls for investigation, despite the contradictory email body (L145–151, L165–180, L193–215).

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s first Dashboard example emailed a team member to include a handwritten note for a successful payment over 1,000 USD, with currency defaulting to the business location (L13–20, L38–48). On December 29, 2026, it selects USD explicitly, includes payments of exactly 1,000 USD and sends a Slack alert. Readers can change or remove the threshold and must configure the Slack channel and message before publishing (L13–24, L38–57). The separate tagging example retained its strict thresholds of over 1,000 USD for email and over 2,000 USD for VIP status, while its recipe link changed from `order_personalization` to `customer_tagging` (November 7 L81–89, December 29 L68–76). The Radar example now directs readers to enter their regional dispute fee and treats `15` as illustrative, replacing the US example’s instruction to enter 15 USD. Both captures refund only below the fee and call for review otherwise, despite the conflicting thank-you note email body (November 7 L161–166, L192–195, L210–214, December 29 L147–151, L177–180, L195–199).

PASS · Q2 correctly compares the dated Dashboard examples. The first changed from handwritten-note email above 1,000 USD with automatic currency selection to Slack notification at or above 1,000 USD with explicit USD selection and an adjustable threshold (November 7, 2026 L13–20, L38–48 and December 29, 2026 L13–24, L38–57). The tagging recipe changed from order_personalization to customer_tagging while retaining both strict thresholds (November 7 L81–89 and December 29 L68–76). The fraud setup now directs readers to enter their regional dispute fee, with 15 illustrative. The strict refund comparison, fallback review and conflicting email body persisted (November 7 L161–166, L192–195, L210–214 and December 29 L147–151, L177–180, L195–199).

## S4226 · Complete a redaction job

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-privacy-redaction-jobs.md` → `wiki/sources/source-stripe-privacy-redaction-example.md` → `raw/stripe-privacy-redaction-example-2026-12-29.md`.

**For Complete a redaction job, what is the concrete task and what limits, prerequisites or decision points affect it?**

In Stripe’s December 29, 2026 sandbox guide, create a test `Customer` and submit its ID to redact personal data from the API and Dashboard. Each new job accepts up to 10 identifiers and discovers related customer objects automatically (L9, L22–30, L48–69). With default `validation_behavior=error`, an incomplete `PaymentIntent` causes validation to fail with `invalid_state`. Confirm or cancel it through the API or Dashboard, or select `fix` if there is no business reason to retain the data (L92–127). Changing the mode only updates configuration. Revalidate until `ready`, then run the job. Running applies destructive fixes when `validation_behavior=fix` is selected. Check for `succeeded` through a configured webhook or job retrieval (L71–85, L129–226). If another job holds the objects, cancel it after validation and before redaction, then wait for `canceled` before creating an overlapping job or revalidating the blocked one (L276–287).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described sandbox job status webhooks generally and said cancellation released overlapping objects (L71–85, L266–277). On December 29, 2026, Stripe explains how to receive optional webhook notifications and lists `privacy.redaction_job.created`, `privacy.redaction_job.ready`, `privacy.redaction_job.validation_error`, `privacy.redaction_job.succeeded` and `privacy.redaction_job.canceled`. Readers can alternatively retrieve the job to check its status (L71–96). The December guide explicitly directs readers to verify that the holding job reaches `canceled` before creating another overlapping job or revalidating a blocked one (L276–287). The December `PaymentIntent` creation example moves `amount`, `currency`, `customer` and `description` out of `objects` to the top level (both dates L32–39). Both captures retain the 10-identifier limit per new job, explicit revalidation after failure and destructive fixes applied when running a `ready` job with `validation_behavior=fix` (November 7 L22–24, L148–190 and December 29 L22–24, L158–200).

Approved in the independent source review.

## S4225 · Redact personal data

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-privacy-redaction-jobs.md` → `wiki/sources/source-stripe-privacy-redaction.md` → `raw/stripe-privacy-redaction-2026-12-29.md`.

**For Redact personal data, what is the concrete task and what limits, prerequisites or decision points affect it?**

Stripe’s December 29, 2026 public-preview guide explains how to remove personal data from Dashboard and API access for consumer deletion requests. Sign in to request access, test in a sandbox before live mode and choose a supported root carefully because redaction cascades to related objects (L9–23, L37–50). Creation validates without redacting. Resolve all default `error` failures or review `fix` actions applied at Run and resolve anything Stripe cannot fix. Revalidate after `failed`, run only from `ready`, or cancel from either state without redacting (L52–65, L94–120). Transactions must be terminal and generally wait 90 days from creation. Failed and sandbox transactions qualify immediately and refunded transactions upon refund completion. If the customer requests both a refund and redaction, refund the payment first because redaction is irreversible, bars refunds and causes automatic dispute losses (L29–33, L63, L122–137). Guest Customers require Support. Identifying and redacting all associated data can take up to 30 days (L143–151).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s public-preview guide required passing validation before Run but grouped Run and Cancel after both `ready` and `failed` without specifying each action’s eligible states (L19–21, L94–101). On December 29, 2026, it explicitly instructed readers to correct errors and revalidate after `failed`, run only from `ready`, and cancel from `ready` or `failed` (L94–105). This clarifies the instructions without establishing a runtime change. Both captures retain default `error` validation, automatic `fix` actions at Run, and the usual 90-day wait from transaction creation with immediate eligibility for failed and sandbox transactions and eligibility after refund completion for refunded transactions (November 7 L56–65, L118–126, December 29 L56–65, L122–130).

Approved in the independent source review.

## S4079 · OXXO payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vouchers.md` → `wiki/sources/source-stripe-oxxo.md` → `raw/stripe-payments-oxxo-2026-12-29.md`.

**For OXXO payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

To accept a single-use OXXO payment from a customer in Mexico for 10–10,000 MXN, enable OXXO in Stripe’s payment method settings for front-end products or follow the manual configuration guide. Stripe lists CA, MX, SG and US accounts, with private preview in the EEA and UK plus Switzerland in the table. Activation is subject to review and merchant category restrictions (December 29, 2026, lines 9–13, 20–21, 27–60, 74–80, 163–167). The customer supplies a name and email and pays cash at an OXXO store. Vouchers default to 5 days, adjustable to 1–7 days on the PaymentIntent. Use `payment_intent.succeeded` for processed payment, since `payment_intent.requires_action` signals voucher issuance. Confirmation comes by the next business day after payment and settlement takes up to 4 business days. Recurring payments, refunds and standard chargebacks are unsupported (lines 13–23, 81–112, 141–155).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe explicitly supported merchant and Connect platform or marketplace accounts and domestic and cross-border OXXO payments (lines 27–33, 75–81). It marked Billing unsupported (lines 124–131). On December 29, 2026, Stripe omitted the account-type row and domestic label, retained Connect and cross-border support, and named Subscriptions, Invoicing and Customer Portal as unsupported under Billing (lines 27–32, 74–80, 123–138). These edits do not establish a change in eligibility or domestic support. Both captures retain immediate activation subject to review, Mexico customers, the 10–10,000 MXN range, a 5-day voucher default adjustable to 1–7 days, confirmation by the next business day after payment and settlement in up to 4 business days (November lines 13–23, 33, 75–81 and December lines 13–23, 32, 74–80).

Approved in the independent source review.

## S3022 · Define configuration, custom input, and custom output

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-extensions-scripts-define-config-and-schemas.md` → `raw/stripe-extensions-scripts-define-config-and-schemas-2026-12-29.md`.

**For Define configuration, custom input, and custom output, what is the concrete task and what limits, prerequisites or decision points affect it?**

Define activation fields in the Stripe extension’s `src/index.ts` configuration interface. Stripe generates the schema at build or upload, validates the Dashboard form on submission and passes static values through `config`. Optional fields can have `@defaultValue`, and Number supports `@minimum` and `@maximum` (December 29, 2026, lines 20–41, 54–85). Only Workflows custom actions support per-step input and downstream output. Custom input requires an input schema, and an optional UI schema must include a `Control` for each displayed field. Read `request.customInput` in `execute` (lines 90–101, 128–152, 169–171). To send downstream values, declare the output schema and return `customOutput` with `result` set to `"customOutput"`. Output types are string, boolean, integer, object or arrays of strings, booleans or integers. Stripe drops extra fields, supplies `null` for missing declared fields and accepts explicit `null`. A type mismatch fails without retry. Returning `{}` or omitting `custom_output` succeeds without values (lines 190–198, 217–235, 257–263).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide used `@displayName` in a field example and mentioned a numeric maximum without listing Number validators or explaining optional defaults (lines 41–74). The December 29, 2026 guide explains that `@displayName` labels a field or titles the form when applied to the interface, `@defaultValue` sets an optional field’s default, and Number accepts `@minimum` and `@maximum` (lines 54–85). Both captures distinguish activation configuration from Workflows-only per-step input and downstream output, with the same schema requirements and non-retryable output type errors (November 7 lines 13–27, 76–87, 138–143, 176–184, 205–221, 243–249 and December 29 lines 13–27, 90–101, 152–157, 190–198, 219–235, 257–263).

Approved in the independent source review.

## S2766 · Settlement reserves

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-reserves.md` → `wiki/sources/source-stripe-connect-risk-management-settlement-reserves.md` → `raw/stripe-connect-risk-management-settlement-reserves-2026-12-29.md`.

**For Settlement reserves, what is the concrete task and what limits, prerequisites or decision points affect it?**

To review Stripe Connect settlement reserves, grant a restricted key `reserve_read` and `balance_read` for the guide’s requests. List plans with `status=active` and `destination=settlement_reserved` using the illustrated `2026-09-30.preview` requests (December 29, 2026, lines 15–30). Check plan status through the Reserves API because a reserved balance can persist after disabling and settled reserve funds still cannot fund payouts. Match holds to `source_charge` to avoid double counting and reconcile asynchronous `plan_disabled` releases across the plan to confirm all funds returned. Released funds keep their original availability date (lines 11, 93–95, 129, 160–162 and 218–222).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

For Stripe Connect settlement reserve requests, the November 7, 2026 guide specified `reserve_plan_read`, `reserve_hold_read`, `reserve_release_read`, `balance_amount_read` and `balance_read` for restricted keys (line 19). The December 29, 2026 guide specifies `reserve_read` and `balance_read` (line 19). Both captures retain the `2026-09-30.preview` request examples, `status=active` and `destination=settlement_reserved` filters, and plan-level reconciliation of asynchronous `plan_disabled` releases (November 7 and December 29, lines 23–30 and 160–162). The revised example IDs and curl quoting document no change to the lookup or reconciliation procedure (both dates, lines 37, 105–122, 139–153 and 183–206).

Approved in the independent source review.

## S3608 · Managed Support

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-managed-support.md` → `raw/stripe-managed-support-2026-12-29.md`.

**For Managed Support, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Managed Support to route authenticated card and account holder calls and assign agreed financial-product workflows to Stripe. The December 29, 2026 guide covers US businesses in English and Spanish. International stablecoin cardholder coverage depends on program and region. Confirm location and issuer eligibility with Stripe (lines 9–19). All four profiles are in public preview. Consumer credit requires full-service support unless Stripe approves an exemption. Discuss any exemption with your Stripe account team before launch. Consumer debit and Treasury consumer wallets require regulated support. Full service is recommended for US consumer debit. Outside the US, confirm whether full service is required for debit or Treasury. Stablecoin-backed cards require Managed Support, with regulated-only coverage possible if the platform retains support operations. Alternatives depend on approved scope (lines 23–40). Branded service requires 30,000 projected card or account holders, while unbranded service has no minimum (lines 46–53). The platform must meet agreed integration, disclosure, routing and operational requirements, review authentication before building the interface and test before launch (lines 67–69, 85–91).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described US program eligibility and direct full-service or routed disputes-only support without specifying mandatory coverage by program (lines 25–33). On December 29, 2026, the public-preview table requires full service for consumer credit unless Stripe approves an exemption, regulated support for consumer debit and Treasury consumer wallets, and Managed Support for stablecoin-backed cards. It recommends full service for US consumer debit, directs platforms outside the US to confirm debit and Treasury requirements, and allows international stablecoin cardholder coverage subject to program and regional availability (lines 15–32). Both captures describe English and Spanish support, a branded minimum of 30,000 projected holders and customizable branded IVR scripts (November lines 25–29, 96–98, December lines 15, 49–50, 89–91). December adds prelaunch testing and clarifies that standard service excludes direct access to Stripe’s internal case system (lines 85–97). November’s pricing table and email setup instructions (lines 51–56, 112–158) are absent from the December overview, which does not establish that fees or setup obligations ended.

Approved in the independent source review.

## S4513 · Migrate a Connect extension to Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-migrate-connect-extension.md` → `raw/stripe-stripe-apps-migrate-connect-extension-2026-12-29.md`.

**For Migrate a Connect extension to Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

To migrate a legacy Connect extension, upload and publish the Stripe App on the extension owner’s account. Use a separate account to avoid prompting existing users or to publish an unrelated app. Existing users must reauthorize in the Dashboard, which replaces the extension’s unrestricted grant, so include all necessary manifest permissions before migration. Marketplace listing requires App Review. New users can still join the legacy extension through website Connect OAuth (December 29, 2026, L55–62, L106, L123–134).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide linked to building optional Dashboard UI components (L81–86). The December 29, 2026 guide also explained that developers can give the app its own full-page view accessible from the Dashboard’s left navigation (L81–86). Both captures retained the same migration conditions. Publishing on the owning account after upload enables migration, and existing users must reauthorize permissions in the Dashboard, replacing the unrestricted extension grant (both dates, L55–62, L106, L127).

Approved in the independent source review.

## S2951 · Write queries

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-sigma-scheduled-query-runs.md` → `wiki/sources/source-stripe-data-write-queries.md` → `raw/stripe-data-write-queries-2026-12-29.md`.

**For Write queries, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide lets account members with permission to view reports compose ANSI SQL in the Stripe Sigma Dashboard editor, use templates or copy saved queries. Run successfully after any SQL edits before saving. Other team members on the account can read the shared query and edit a copy (lines 7–31, 48, 183–191). **Generate** overwrites loaded SQL. **Edit** modifies it. The assistant answers English questions about the Stripe schema only. Mention connected accounts explicitly for their data. Sigma settings allow opting out of chat use for training and improvement (lines 98–118, 131–156). The table shows up to 1,000 results, charts require fewer than 10,000 and CSV includes all results. Amounts use the lowest available currency unit. For programmatic saving and execution, the public-preview `Queries API` requires no Stripe Sigma subscription (lines 164–181).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed saved queries under **Reports > Saved** and examples under **Templates**, linked the public-preview `Queries and Reports API` at `data/api/query-runs.md` and said to save after running, with an automatically generated editable title (lines 22, 179–185, 189). On December 29, 2026, the guide uses **Queries** > **Saved** and **Reports**, links the public-preview `Queries API` at `data/api/queries.md` and explicitly says that API requires no Stripe Sigma subscription. New queries start as **Untitled query**. The guide specifies a successful run after any SQL changes and describes automatic title generation when saving an untitled query in an individual account (lines 22, 28, 179–185, 189). Both captures retain the Dashboard report-viewing permission, 1,000-result display cap, chart threshold of fewer than 10,000 results, full CSV export and read-only sharing with teammates who can edit a copy (both dates, lines 9, 164–177, 189–191).

Approved in the independent source review.

## S4495 · Getting started with Stripe Apps

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-create-app.md` → `raw/stripe-stripe-apps-create-app-2026-12-29.md`.

**For Getting started with Stripe Apps, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe tutorial builds a Dashboard UI extension with `stripe apps create helloworld`. The default is full-page. Add `--template hello-world` for drawer views. Use a globally unique ID and React 18-compatible dependencies (L125–146). Setup requires Stripe CLI 1.52.0+, Node.js 22+, pnpm, Apps plugin 1.19.0+ and Generate plugin 0.11.5+. Extension authors need pnpm 10+ and should request access for private-preview features (L27–68, L75–85, L95–117). For private apps, choose the account or sandbox for installation and testing. For public live publication, use a live account. External testing after upload can include live and sandbox accounts if the app supports sandbox installs. Uploads from a supported sandbox restrict external testing to other sandbox or test-only accounts. Marketplace publication requires a live account with verified email and business details and excludes Connect platform accounts (L43–48, L70–73). Run `stripe apps start` in `helloworld`, press Enter, select Continue and enable local network access before viewing. The guide excludes Safari. Open the full-page app from Apps and save edits to `src/pages/Home/OverviewTab.tsx` while the Dashboard and server remain open (L146–189).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe used `stripe generate app helloworld` for a Customer details extension, required React 17 and tested edits in `Home.tsx` by breaking the `</ContextView>` closing tag (L9, L107–126, L138, L174–176). On December 29, 2026, `stripe apps create helloworld` defaults to a routed full-page app, with `--template hello-world` for drawer views. The guide requires React 18 and tests edits in `src/pages/Home/OverviewTab.tsx` by removing `<` from the `<OverviewPage>` opening tag (L125–146, L182–184). November specified the same CLI and Dashboard account, an activated Marketplace account, extensions private-preview access and pnpm 10 with 11 unsupported (L37, L52–67). December specifies the target account or sandbox for private apps and a live account for public live publication. It limits external testing from supported sandbox uploads to other sandbox or test-only accounts, makes preview access feature-specific and lists pnpm 10 or later for extension authors (L43–48, L70–85). Both captures retain the minimums of Stripe CLI 1.52.0, Node.js 22, Apps plugin 1.19.0 and Generate plugin 0.11.5, the Marketplace email verification and business details requirements, the Connect platform publication exclusion and local preview with `stripe apps start` and local network access (November 7 L52–67, L140–168, December 29 L70–85, L148–176).

Approved in the independent source review.

## S4095 · Migrate to Confirmation Tokens

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-elements.md` → `wiki/sources/source-stripe-payment-element-migration.md` → `raw/stripe-payments-payment-element-migration-ct-2026-12-29.md`.

**For Migrate to Confirmation Tokens, what is the concrete task and what limits, prerequisites or decision points affect it?**

For Stripe's web Payment Element, call `stripe.createConfirmationToken()` with Elements and put PaymentMethod parameters in `params.payment_method_data`. Show immediate errors to the customer and stop on error. Otherwise send the token ID to the server and pass it as `confirmation_token` when confirming the PaymentIntent (December 29, 2026, L13–17, L44–82, L121–132). The server can omit `shipping` and `return_url` already on the token. Direct PaymentIntent or SetupIntent confirmation parameters take precedence (L88–90, L145). If consistency checks conflict with method-dependent `setup_future_usage` or `capture_method`, omit these settings from Elements initialization and the Intent's top level and set them per method under `payment_method_options` (L147–153).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

In both Stripe server examples, the JSON key for `intent.client_secret` changed from `client_secret` on November 7, 2026 (L105–107, L133–135) to `clientSecret` on December 29, 2026 (L105–107, L133–135). Readers copying the examples should match that key in their client code. The conditional PaymentIntent example changed from JavaScript (November 7, L155–169) to cURL (December 29, L155–163) with the same off-session setup for cards and iDEAL and manual capture only for cards. Both captures retain the browser's immediate-error handling and token ID request, server-side confirmation, parameter precedence and conditional settings guidance (L68–82, L121–153 in both).

Approved in the independent source review.

## S3647 · After a payment link payment

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-payment-links-post-payment.md` → `raw/stripe-payment-links-post-payment-2026-12-29.md`.

**For After a payment link payment, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide explains how to track Payment Links payments, automate fulfillment and alert your team when a delayed Checkout payment fails. Use `checkout.session.completed` for fulfillment and reconciliation, and listen for additional webhooks if you enable methods such as bank debits or vouchers, which can take 2–14 days to confirm (lines 21–23, 38–44). For no-code failure alerts, choose recipients before publishing the Workflows template. It emails them the customer’s email, amount and Checkout Session ID when a delayed Checkout payment fails (lines 46–48).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide moved from partner and API fulfillment directly to confirmation settings (lines 38–46). The December 29, 2026 guide adds a no-code Workflows template for delayed Checkout payment failures and tells readers to choose team recipients before publishing it (lines 38–50). Both guides retain `checkout.session.completed` for fulfillment and reconciliation and instruct integrations to listen for additional webhooks when methods such as bank debits or vouchers are enabled because confirmation can take 2–14 days (November 7 and December 29, lines 21–23).

Approved in the independent source review.

## S4509 · How Stripe Apps work

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-how-stripe-apps-work.md` → `raw/stripe-stripe-apps-how-stripe-apps-work-2026-12-29.md`.

**For How Stripe Apps work, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose a Stripe App architecture based on whether you need a Dashboard UI, backend processing or both. Full-stack apps authenticate the UI to the backend with OAuth or a shared secret. For either UI-bearing architecture, assign viewports for drawer, full-page or settings views. Drawer access to a details page’s object requires permission (How Stripe Apps work, December 29, 2026 L34–44, L48–76, L80–86). Platform installation cannot authorize connected-account access. Only eligible connected accounts can install directly. Installing in the creating account requires separate webhook configuration to reproduce connected-account delivery (L92–100). Grant explicit permissions with `stripe apps grant` before upload and list third-party destination URLs in the manifest (L104–113, L125–131). The guide requires both app and user permission for UI API calls but leaves unclear whether its exception for actions beyond the user’s permissions applies only to the backend (L119–121). It requires apps to have object-read permission to subscribe to that object’s webhook events (L117). The Permissions reference says account-wide event destinations can deliver payloads even when the key lacks underlying resource read access, and `webhook_write` permits receipt of payloads including snapshots in snapshot events (December 29, 2026 L155). How these rules interact remains unresolved. Do not assume `webhook_write` alone satisfies every app subscription requirement.

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, How Stripe Apps work described UI placement generally and instructed developers to use `stripe app grant` when uploading (L65, L121). On December 29, 2026, it explained how viewports place views in the drawer, on a dedicated page or in settings, and changed the instruction to `stripe apps grant` before upload (L78–86, L131). Both captures retain the same three architectures, installation restrictions, app-level object-read requirement for webhook subscriptions and unresolved tension between the dual-permission rule for UI calls and the backend’s responsibility to check user permissions (November 7 L34–76, L80–90, L107–111, December 29 L34–76, L90–100, L117–121). The December 29, 2026 Permissions reference separately describes account-wide destination subscriptions and payload delivery when the key lacks read access to the triggering resource, including receipt of snapshot-event object snapshots with `webhook_write` (L155). It leaves unresolved how that delivery permission interacts with the app-level subscription requirement.

Approved in the independent source review.

## S4435 · OAuth 2.0

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-api-authentication-oauth.md` → `raw/stripe-stripe-apps-api-authentication-oauth-2026-12-29.md`.

**For OAuth 2.0, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Apps guide describes authenticating API requests on behalf of a user who selects an account and approves installation. Configure a public OAuth app with the required permissions and allowed callbacks. Use the appropriate External test link for testing and public Settings links for Marketplace review. Public links depend on publication except for Stripe’s review team (L7–13, L20–45, L65–84). The backend must exchange the single-use code within five minutes at `POST /v1/oauth/token` using the developer account’s matching live or test key or the app’s managed sandbox key. Use a secret key or a restricted key with `Write` on `Connect OAuth`. Missing that permission causes `invalid_client` on code exchange (L88–107). Authenticate refresh calls with either eligible API key and send the refresh token in the body. Access tokens last one hour. Each refresh invalidates the previous refresh token and starts a new one-year lifetime. Store the replacement securely on the backend (L125–152).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s OAuth code exchange instructions identified the environment-specific key, while refresh troubleshooting directed developers to use a secret key and avoid restricted keys (L97–105, L150). On December 29, 2026, the guide explicitly allowed a secret key or a restricted key with `Write` on `Connect OAuth` for both operations. It recommended a restricted key for code exchange and documented `invalid_client` if that permission is missing (L97–107, L152). The verification example added a trailing colon to `curl -u` without stating a new requirement (November L154–157, December L156–159). Both captures retained the five-minute single-use authorization code, one-hour access tokens and refresh token rotation with a one-year lifetime from each issuance (November L88, L123–148, December L88, L125–150).

Approved in the independent source review.

## S4552 · Store secret credentials and tokens in your app

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-store-secrets.md` → `raw/stripe-stripe-apps-store-secrets-2026-12-29.md`.

**For Store secret credentials and tokens in your app, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Apps’ Secret Store API to set, find or delete credentials by name and scope, or list them by scope. The December 29, 2026 guide requires `secret_write` to set a secret. Choose `account` for all Dashboard users of the installing account or `user` for one Dashboard user. The app backend can access either. Each scope holds 25 secrets, so delete at least one before adding another to a full scope (L25–32, L55–61, L99, L136, L172–174). Stripe prohibits sensitive personal data, personal account numbers and other PCI-covered data (L19). Optional `expires_at` uses Unix seconds, cannot be in the past or more than 100 years ahead and causes automatic deletion after expiry (L45–51). The guide conflicts on access by the developer’s other uploaded apps and rules out sharing between published apps and access by third-party app requests (L9, L23).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide capped each Stripe Apps `account` or `user` scope at 10 secrets (L31–32, L172). The December 29, 2026 guide raises the documented cap to 25 (L31–32, L172). Both retain the same scope audiences, `secret_write` setup, expiration bounds, automatic deletion and requirement to delete at least one secret before adding another to a full scope (both L31–32, L45–61, L172). The UI extension examples changed API version from `2026-10-28.endive` to `2026-12-16.endive` without specifying a required upgrade (both L76, L114, L151, L189). December drops the Simple demo and Dropbox OAuth with PKCE example app links (November L207–218, December L205–211).

Approved in the independent source review.

## S2889 · Version your custom objects

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-custom-objects-versioning.md` → `raw/stripe-custom-objects-versioning-2026-12-29.md`.

**For Version your custom objects, what is the concrete task and what limits, prerequisites or decision points affect it?**

Edit the app’s custom object definitions and run `stripe apps upload`. Stripe assigns one forward-only semantic version across the definitions without changing existing records. Restricted changes fail even with no records, and private preview versions cannot be retired or unpublished (December 29, 2026, lines 15–19, 56–64 and 88–104). After an app ID change, use apps plugin `1.25.0` or later for subsequent uploads of versioned custom objects. If an older plugin fails because an existing group retains an earlier `public_id`, run `stripe plugin upgrade apps` and retry (lines 66–72). Separately, uploads must submit the current `public_id`, and local manifest updates through `stripe apps update-public-id` require apps plugin `1.29.0` or later (Upload and install your Stripe App, December 29, 2026, line 82).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the guide described automatic forward-only publication and proceeded directly to schema change rules (lines 56–68). On December 29, 2026, it retained that publication process and added that an app ID change preserves definitions and version history. Subsequent uploads of versioned custom objects require apps plugin `1.25.0` or later. The documented older-plugin failure applies only to an existing versioned custom object group under an earlier ID. Upgrade with `stripe plugin upgrade apps` and retry (lines 56–72).

Approved in the independent source review.

## S3017 · Handle script endpoint fetch errors

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-node-sdk.md` → `wiki/sources/source-stripe-extensions-handle-errors.md` → `raw/stripe-extensions-handle-errors-2026-12-29.md`.

**For Handle script endpoint fetch errors, what is the concrete task and what limits, prerequisites or decision points affect it?**

For a Stripe custom workflow action, create an extension and configure an endpoint before using the runtime-injected `endpointFetch`. It throws on non-2xx responses, network failures and misconfiguration. The example creates a missing contact on 404 and rethrows other errors. Let `ERR_CONFIG` propagate and fix the manifest or deployment. Stripe describes at most one immediate call retry for 5xx or no response if time remains. The table’s retry labels and example return flags do not establish automatic retries for 429 (December 29, 2026, lines 9–45, 120–131, 209–237, 241–257).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s custom workflow action examples parsed `result.body` and checked `e.status` directly (lines 30–44, 74, 119–129, 167–171). On December 29, 2026, they assert `result.body!`, cast `e` to `EndpointFetchError` and guard against an undefined status before testing `>= 500` (lines 30–45, 75, 120–131, 169–175). These TypeScript edits add no runtime body validation. Both captures retain the 404 fallback, rethrow unmatched errors in that example and describe at most one immediate `endpointFetch` retry for 5xx or no response if time remains (November 7 lines 17–44, 238 and December 29 lines 17–45, 241).

Approved in the independent source review.

## S0016 · Authorize your agent with Link Agent Wallet

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-link-cli.md` → `wiki/sources/source-stripe-agentic-commerce-agents-link-agent-wallet-oauth.md` → `raw/stripe-agentic-commerce-agents-link-agent-wallet-oauth-2026-12-29.md`.

**For Authorize your agent with Link Agent Wallet, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide connects a hosted agent to a customer’s Link account through OAuth authorization codes. You need a Stripe account and a confidential client with server-side credentials. Customers must be in the US or Canada, and financial insights require US customers. Your business can be outside the US (lines 9–21). Register in live mode with a description of nine words or fewer, a logo and 1 to 10 unique HTTPS redirect URIs with paths. Match the redirect URI exactly and wait for Stripe approval before requesting access (lines 23–35). Request only approved scopes. Payments require `payment_methods.agentic`. External account data requires Financial Connections data access registration, and financial insights require matching scopes and `authorization_details` (lines 29, 69–85). The table calls PKCE optional but recommended for confidential clients, while the security section directs you to always use `S256` PKCE (lines 67–68 and 172). Validate `state` and exchange the single-use code within 10 minutes. Decline or scope ineligibility returns an error. Check the actual grant because customers can approve a subset (lines 97–105 and 128). Refresh before expiry, immediately save the rotating refresh token and revoke the grant and delete local tokens on disconnect (lines 132–143 and 155–177).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe instructed hosted-agent developers to apply through a form and receive a `client_id` and `client_secret` from Stripe (lines 21–26). On December 29, 2026, the guide directs them to register in the live-mode Dashboard, supply a description of nine words or fewer and a logo, register 1 to 10 unique HTTPS redirect URIs with paths, select scopes and obtain Stripe approval before requesting customer access. Developers then retrieve credentials in Link settings (lines 21–35). The existing configuration remains effective during review of edits and if Stripe declines them. Adding or removing scopes requires customer reauthorization to use the changed scopes in new tokens. Requested scopes must be approved, and Dashboard registration automatically includes `userinfo:read` (lines 43–47 and 73–75). Both captures require a Stripe account, US or Canadian customers with US-only financial insights, exact callback matching, `state` validation and exchange of a single-use code within 10 minutes (November 7 lines 15–16, 24 and 77–80, December 29 lines 15–16, 28 and 97–99).

Approved in the independent source review.

## S3046 · Test Financial Connections

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-automated-testing.md` → `wiki/sources/source-stripe-financial-connections-testing.md` → `raw/stripe-financial-connections-testing-2026-12-29.md`.

**For Test Financial Connections, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use sandbox test keys to create a Financial Connections Session and pass its token to Stripe.js to link simulated accounts. Account for strict sandbox API rate limits. Stripe recommends manually testing both OAuth and non-OAuth because the client flow can change (2026-12-29 lines 13–23 and 61). For Canadian PAD payments or setup, configure `acss_debit`, use `cad` for standard accounts and choose instant verification. Accept the PAD agreement, complete confirmation and check `PaymentMethod.acss_debit.financial_connections_account`. If you requested additional data permissions, retrieve the data and check its refresh status. Handle the final asynchronous payment result before fulfillment or wait for `SetupIntent` success before reuse with the same customer and currency (lines 27–33). Setting `usd` does not convert a CAD test account. A USD account requires matching setup and later payment currencies. Use PAD test account numbers for manual entry and microdeposit verification. Test payment method tokens bypass account collection and verification and do not exercise Financial Connections (lines 35–37).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The 2026-11-07 guide moved from sandbox webhooks directly to client authentication scenarios (lines 23–29). The 2026-12-29 guide added a Canadian PAD payment and setup procedure using sandbox keys, `acss_debit`, `cad` for standard accounts and instant verification. It explains how to check the linked account, handle the final asynchronous payment result before fulfillment and wait for `SetupIntent` success before reuse with the same customer and currency. It also distinguishes USD account currency matching and manual microdeposit tests from tokens that bypass Financial Connections (lines 25–37). Both captures separate sandbox and live webhooks, warn about sandbox rate limits, recommend manual OAuth and non-OAuth testing and describe the same authentication, tokenized account number, deactivation and relink fixtures (2026-11-07 lines 13–23 and 25–73, 2026-12-29 lines 13–23 and 39–87).

Approved in the independent source review.

## S2812 · Issuing cards list

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-issuing.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-issuing-cards-list.md` → `raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-12-29.md`.

**For Issuing cards list, what is the concrete task and what limits, prerequisites or decision points affect it?**

Embed `issuing-cards-list` only for users who may see every card in the connected account. Enable `issuing_cards_list` in the Account Session and initialize ConnectJS before mounting it. To edit displayed spending controls, enable `spend_control_management` under the v1 component’s features or set the v2 session scope `manage_issuing_spending_controls` to `enabled`. Account Sessions v2 requires private-preview access (2026-12-29 lines 9–36, 58–67, 79–107). Disabling Stripe authentication defaults to `false` and requires `application` in Accounts v1 `controller.requirement_collection` or Accounts v2 `defaults.responsibilities.requirements_collector`. Stripe recommends 2FA or equivalent and assigns the platform liability for unpaid connected-account negative balances in supporting configurations (lines 69–77). To let admins view virtual-card numbers in Stripe-hosted iframes, provide a server-side JSON exchange for `card_id` and `nonce` and an async callback returning `issuingCard`, `nonce` and `ephemeralKeySecret`. A valid key enables `Show numbers` (lines 126–141, 158–179).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 Stripe showed v1 component features for the Issuing cards list, including `spend_control_management` for editing, and documented only `controller.requirement_collection=application` for disabling Stripe authentication (lines 15–25, 39–47, 61–68). On 2026-12-29 it retains those instructions and adds private-preview Account Sessions v2 with top-level scopes, including `manage_issuing_spending_controls` set to `enabled` for editing. The creation link names `2026-11-18.preview`, while the examples use `2026-12-16.preview`. For Accounts v2 the authentication condition is `defaults.responsibilities.requirements_collector=application` (lines 15–56, 69–77, 91–124). The ephemeral-key endpoint now explicitly accepts JSON with `card_id` and `nonce`. The Node.js sample changed from URL-encoded parsing and `2026-10-28.endive` to JSON parsing and `2026-12-16.endive` (2026-11-07 lines 86–112, 2026-12-29 lines 141–166). Both captures restrict the list to users with account-wide card access and show `Show numbers` only with a valid ephemeral key (2026-11-07 lines 13, 82 and 2026-12-29 lines 13, 137).

Approved in the independent source review.

## S2838 · Adding funds to your platform balance with payment method

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-topups.md` → `wiki/sources/source-stripe-connect-top-ups-with-payment-method.md` → `raw/stripe-connect-top-ups-with-payment-method-2026-12-29.md`.

**For Adding funds to your platform balance with payment method, what is the concrete task and what limits, prerequisites or decision points affect it?**

To fund your Stripe Connect merchant balance, use a `PaymentMethod` for an external US bank account you own. Enable US bank account payments, obtain the user’s debit authorization and record offline mandate acceptance. Create a `SetupIntent` with `inbound` in `flow_directions` and `attach_to_self=true`, using an existing `payment_method` or inline `payment_method_data` (2026-12-29 lines 11–13, 21–37, 84). For `requires_action`, follow `next_action`. Once setup succeeds, no further verification is needed and you can reuse the `PaymentMethod` with `/v1/topups`. After successful confirmation, Stripe emails the customer the mandate and bank details by default unless you send a custom notification (lines 73–80, 86–100). The documented successful test flow is in a sandbox. Test bank numbers require test secret keys (lines 102–116).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 the Stripe Connect introduction described a platform funding a merchant balance from a user’s external bank account. On 2026-12-29 it specifies a US bank account up front and gives the payment method and top-up steps directly. Both captures describe the source as an external account you own and retain the inbound setup, debit permission and verification instructions (2026-11-07 lines 7–15, 25–41, 77–88 and 2026-12-29 lines 7–11, 21–37, 73–84). The December examples quote the default bank account argument and use a PaymentMethod ID placeholder in place of `pm_123`. Neither edit changes which ID to supply (2026-11-07 lines 61–75, 94–102 and 2026-12-29 lines 57–71, 90–98).

Approved in the independent source review.

## S4294 · Marketing analytics

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payments-analytics.md` → `wiki/sources/source-stripe-reports-marketing-analytics.md` → `raw/stripe-reports-marketing-analytics-2026-12-29.md`.

**For Marketing analytics, what is the concrete task and what limits, prerequisites or decision points affect it?**

To attribute purchases to the last ad clicked, Stripe’s December 29, 2026 guide requires private preview access, a Google Ads or Meta Ads account and a back end that creates Checkout Sessions or Customers. Without access, `marketing_attributions` produces an unknown parameter error (L30–46). Use existing click tracking or capture landing-page parameters, then have the back end send one object in the `marketing_attributions` array at Checkout Session creation if using Checkout, otherwise at Customer creation (L48–54, L83–87, L193–206). The table marks `utm_id` required but describes organic attribution when absent. Supply a nonfuture Unix capture timestamp in `occurred_at`. The optional `click_id` requires `utm_source` when supplied, and Stripe ignores the ID if the source does not identify a supported platform (L197–206). Connect the ad account in the Dashboard. Optional conversion sharing requires customer consent, and Meta also requires a Pixel, valid HTTPS `source_url` and browser `user_agent` (L348–378). Verify test attribution in the Sandbox Dashboard and observe applicable notice, consent and tracking obligations (L380–386).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described Stripe MCP analysis and optimization and optional conversion signals to Google Ads only (L13–14). December 29, 2026 describes MCP analysis and adds Meta Ads as a conversion destination (L9–16). It explicitly requires private preview access, explains last-touch attribution and directs the back end to send one object in the `marketing_attributions` array at Checkout Session creation for Checkout or Customer creation otherwise. The click ID is optional and requires `utm_source` if supplied (L30–46, L193–206). It also documents consent, Meta delivery requirements and Sandbox verification (L352–386). Both captures retain Google Ads and Meta Ads campaign reporting, ROAS accounting for subscriptions, trial conversions, refunds and disputes, and the email waitlist (November L9–12, L16–18, December L11–14, L18–20).

Approved in the independent source review.

## S4903 · Configure the Mirakl app

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mirakl.md` → `wiki/sources/source-stripe-use-stripe-apps-mirakl-configuration.md` → `raw/stripe-use-stripe-apps-mirakl-configuration-2026-12-29.md`.

**For Configure the Mirakl app, what is the concrete task and what limits, prerequisites or decision points affect it?**

Before installing the Mirakl app, marketplace operators can copy the sample configuration file and rename it to `.env`. Generate `APP_SECRET` and `OPERATOR_PASSWORD`, use a Stripe API secret key without restrictions and supply a Mirakl operator key (December 29, 2026, L9, L17–L23). Match the Mirakl shop’s read-only `Link` field code to `MIRAKL_CUSTOM_FIELD_CODE` and set `Required field` to `No` (L35, L53–L68). Configure separate webhook endpoints and secrets for connected accounts’ `account.updated` and your account’s `charge.succeeded` and `charge.updated`, choosing an API version for each (L37–L51, L83–L97). Product and service splits and refunds default to `false`. Use `ENABLE_SERVICE_PAYMENT_SPLIT` for service order splits (L77–L80).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide printed `NABLE_SERVICE_PAYMENT_SPLIT` (L78). The December 29, 2026 guide gives `ENABLE_SERVICE_PAYMENT_SPLIT` (L78). Both describe service order payment splitting with a `false` default. The revised spelling alone establishes no runtime change. November described a webhook as a JSON push notification over HTTPS, while December describes a configurable endpoint triggered by event notifications. Both retain the same webhook endpoint type, account scopes, event selections, API version choice, URLs and secret assignments (November 7 and December 29, 2026, L41–L51, L87–L97).

Approved in the independent source review.

## S4662 · Prepare for app review

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-apps-on-devices.md` → `wiki/sources/source-stripe-terminal-apps-on-devices-app-review.md` → `raw/stripe-terminal-features-apps-on-devices-app-review-2026-12-29.md`.

**For Prepare for app review, what is the concrete task and what limits, prerequisites or decision points affect it?**

Build and test the app on a DevKit and confirm sandbox payment support. Stripe requires review before deployment for apps from P2PE users and all apps intended for Verifone devices. Automated approval covers apps used on Stripe readers without P2PE, DevKit-only development and testing, or re-uploading an APK Stripe previously reviewed and approved (December 29, 2026, lines 9–20). Stripe typically reviews apps within 2 working days of submission and most submissions within 5 working days. These estimates are nonbinding, exceptional cases can take longer, and incomplete information can delay review or cause submission failure (lines 24–30). Use the reader for sensitive card and PIN collection, omit manual entry of PINs, authentication values and payment information, and support a minimal charge such as 1 USD or equivalent if live payments are necessary (lines 40–50). Fix defects that prevent full review. Supply self-contained instructions with login information if applicable and a fixed authentication code valid indefinitely if applicable. Reviewer credentials must prevent access to sensitive information and functionality with side effects. Allowlist `65.87.144.8/32–65.87.144.11/32` for the app (lines 52–81).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe already directed developers to test on a DevKit before submission and accept sandbox payments, and described the Terminal SDK prompt (lines 37–49). On December 29, 2026, Stripe added an upfront checklist to build and test on a DevKit and confirm sandbox payment support. It also explicitly said developers can display the SDK prompt after discovering and connecting to the reader (lines 17–20, 42–54). The review and automated approval criteria stayed the same, as did the nonbinding review estimates of typically within 2 working days of submission and within 5 working days for most submissions. Exceptional cases such as the last week of December can take longer, and incomplete information can delay review or cause submission failure (November 7, lines 9–15, 19–25, December 29, lines 9–15, 24–30).

Approved in the independent source review.

## S4562 · Stripe fee credits

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-fee-credits.md` → `wiki/sources/source-stripe-fee-credits.md` → `raw/stripe-stripe-fee-credits-2026-12-29.md`.

**For Stripe fee credits, what is the concrete task and what limits, prerequisites or decision points affect it?**

To offset eligible future Stripe fees, check product eligibility and accept the terms to activate the credit within an individual account. Stripe applies one active credit per fee, prioritizing nearest expiration, then prepayments over incentives, then the smallest balance. Usage before activation is excluded even if invoiced later, while eligible usage attributed before expiration still qualifies if invoiced afterward. Some transaction-deducted fees require a one-time account opt-in to standalone fees that may affect custom reports (December 29, 2026 L9–50, L56–58). Use All Fees and `fee_credit_id` to identify the credit used without a join. Only credits issued on or after April 2, 2026 appear in Balance Activity and the Balance Transactions API. To trace daily deductions to individual fees, join Balance Activity and All Fees for the same period on `fee_transaction_id` (L73–99, L103–130).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the reconciliation section opened with All Fees (L52–56). On December 29, 2026, Stripe also directed readers to Invoice history for Stripe-issued invoices and credit notes and to **Organization settings** → **Plans and fees** → **Fee credits** after switching to the organization in the Dashboard. The guide now explicitly limits activation to an individual account (L52–62). Both captures give the same usage timing, credit priority and standalone-fee opt-in rules, recommend All Fees for itemized reconciliation and limit balance reporting to credits issued on or after April 2, 2026 (November 7 L13–50, L54–75, L93–124 and December 29 L13–50, L60–81, L99–130).

Approved in the independent source review.

## S4434 · Managed API keys

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-api-authentication-managed-api-keys.md` → `raw/stripe-stripe-apps-api-authentication-managed-api-keys-2026-12-29.md`.

**For Managed API keys, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Apps preview guide describes creating and managing keys for users. Request preview access by email, add `api_key_write` to the manifest and resubmit for explicit approval even if an earlier version was approved. Creation requires standard installation, user authorization and the permission grant, plus account activation for live mode (L9–20, L40–54). Use the app’s unrestricted key or a restricted key with the `api_key_write` Connect permission and pass the user’s account ID in `Stripe-Context`. The `2026-12-16.preview` examples use `POST /v2/iam/api_keys`. Live mode secret tokens require a PEM-encoded RSA public key for JWE with `RSA-OAEP-256` and `A256GCM`. Publishable tokens are plaintext only (L58–62, L92–113, L128–144). Users retain expiration controls, and apps must use Connect webhooks to receive connected-account key lifecycle events (L30, L146–159).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described live mode secret-token encryption as RSA-OAEP and AES-256-GCM while its Node.js example imported the private key with `RSA-OAEP-256` (L62, L122). On December 29, 2026, Stripe clarified the JWE values as `alg` = `RSA-OAEP-256` and `enc` = `A256GCM`, matching the unchanged import (L62, L122). The secret and publishable creation examples moved from `2026-10-28.preview` with `{{CONTEXT_ID}}` on November 7 to `2026-12-16.preview` with `{{CONTEXT}}` on December 29 (both L95–100, L131–136). Both captures retained the same approval, installation and live mode activation requirements, the user’s account ID in `Stripe-Context`, plaintext publishable tokens and Connect webhook requirement (both L40–60, L128, L146–159). The example edits do not establish a runtime change.

Approved in the independent source review.

## S4548 · Stripe Apps quality requirements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-review-requirements.md` → `raw/stripe-stripe-apps-review-requirements-2026-12-29.md`.

**For Stripe Apps quality requirements, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s December 29, 2026 qualitative checklist alongside the primary Marketplace publishing guide before submitting an app for review. Declare sandbox installation support in the manifest. Setting it to `false` excludes sandbox installation (L9, L29–31). For full-page apps, provide meaningful functionality and distinct, populated tabs. Give each tab and detail view a descriptive URL that restores the view on reload or return through a bookmark or shared link, support browser back and forward navigation, and redirect unmatched URLs to a valid view with `redirectOnNotFound` (L63–71). When republishing any app, preserve uninterrupted use without upgrades requiring user intervention. Submit from the previous publishing account and contact Stripe support if that is impossible and you need assistance. Apps with a full-page view must also preserve published URLs and redirect renamed or removed paths to their new destinations (L73–77).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe required clear paths forward and back and uninterrupted upgrades, suggested URL-friendly tab IDs and `DetailPage` where useful, and covered linking drawers paired with full-page views (L47–48, L62–63, L76–79). On December 29, 2026, the general navigation and upgrade requirements remained. Stripe specified titles and back links for drawer views (L52–53, L75). For full-page apps, Stripe specified selected-tab highlighting, detail breadcrumbs, descriptive URLs that restore each tab and detail view, working browser back and forward buttons, and `redirectOnNotFound` for unmatched URLs. When a settings view is paired with a full-page view, link the two and guide users through required setup before they reach the full-page view (L52–53, L67–71). When republishing an app with a full-page view, preserve published URLs and redirect renamed or removed paths to their new destinations (L76).

Approved in the independent source review.

## S2885 · Limits and limitations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-custom-objects-limitations.md` → `raw/stripe-custom-objects-limitations-2026-12-29.md`.

**For Limits and limitations, what is the concrete task and what limits, prerequisites or decision points affect it?**

Plan a Stripe custom object integration using a private app installed in your own account. The December 29, 2026 private-preview guide allows no quota increases and sets limits of 50 definitions per account, 100 fields per definition, 150 million records per definition, 1,048,576 bytes per request and 1,000 `fields` entries including array items and reference properties (lines 9–22). Use the API or generated SDK for writes. The Dashboard is read-only, bulk deletion and imports are unavailable, and every field is indexed, so keep sensitive data out (lines 30–32). After changing the app ID, use apps plugin 1.25.0 or later to upload versioned custom objects (line 43).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe listed bulk creation, updates, deletion and imports as unavailable and warned that create retries could duplicate records because creates lacked idempotency-key support (lines 31–33). On December 29, 2026, only bulk deletion and imports remain on that list, and the retry warning is absent (lines 31–33). The omissions do not establish bulk create or update support or idempotent retries. December adds a requirement to use apps plugin 1.25.0 or later when uploading versioned custom objects after changing the app ID (November lines 42–44, December lines 41–44). Both captures retain the fixed private-preview quotas, same-account private app requirement and read-only Dashboard (lines 13–22 and 30–31 in both).

Approved in the independent source review.

## S4147 · QRIS payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-qris.md` → `wiki/sources/source-stripe-payments-qris.md` → `raw/stripe-payments-qris-2026-12-29.md`.

**For QRIS payments, what is the concrete task and what limits, prerequisites or decision points affect it?**

Stripe’s December 29, 2026 guide describes an approval-required, single-use QRIS preview for B2B and B2C businesses with Stripe accounts in Indonesia or the US and customers in Indonesia. Present prices in IDR ending in `.00`, from USD 0.50 or its IDR equivalent through IDR 10,000,000.00 (L9–39). Connect, recurring payments and manual capture are unsupported. Off-session payments remain marked unsupported even with the private preview label (L41–55, L101–117). Enable QRIS in payment method settings for Stripe front-end products or follow the manual configuration guide if you list methods yourself (L142–146). The `PaymentIntent` stays in `requires_action` while the customer scans the code and approves within 15 minutes. After the customer returns, verify `succeeded` before displaying confirmation (L118–134).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026 Stripe explicitly listed merchant eligibility, excluded Connect platforms and marketplaces, and listed both domestic and cross-border QRIS payments. On December 29, 2026 the account-type row was absent and only cross-border support was explicit. Both captures marked QRIS as a preview for US and Indonesian Stripe accounts and customers in Indonesia, with approval required and IDR presentment (November 7 L11–36, December 29 L11–35). December replaced the general Billing exclusion with individual exclusions for Subscriptions, Invoicing and Customer Portal. Connect remained unsupported and off-session payments gained a separate “Private preview” label while retaining the unsupported mark (November 7 L97–111, December 29 L101–117). These edits do not establish a change in eligibility or availability. Both guides require customer authorization within 15 minutes and merchant verification of `PaymentIntent` status `succeeded` before confirmation (November 7 L124–128, December 29 L130–134).

Approved in the independent source review.

## S2822 · Product tax code selector

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-product-tax-code-selector.md` → `raw/stripe-connect-supported-embedded-components-product-tax-code-selector-2026-12-29.md`.

**For Product tax code selector, what is the concrete task and what limits, prerequisites or decision points affect it?**

A connected account chooses a product tax code, and the platform uses the selection event to update the product for correct Stripe Tax calculation. Either party can be liable for collection. The demo differs from production, where Stripe gives Custom accounts without Dashboard access as an example requiring no user authentication (2026-12-29, lines 9–15). Request component preview access and separate v2 preview access if applicable. Enable `components.product_tax_code_selector.enabled` in the connected account’s v1 or v2 Account Session, initialize `Connect.js` and render the selector (lines 19–51, 96–98). Handle `null` when the selection is cleared and reserve the changeable `analyticsName` for analytics (lines 78–94).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, the guide showed `/v1/account_sessions` with `2026-10-28.preview` and `embedded_connect_beta=v2` (lines 19–29). On 2026-12-29, it retains v1 and its beta flag and adds a separate private-preview `/v2/core/account_sessions` JSON example with an access request. Both December requests show `2026-12-16.preview`, although the v2 creation link specifies `2026-11-18.preview` (lines 19–51). Both captures enable the same selector before initializing `Connect.js` and rendering it. Component preview access, nullable callbacks and the analytics-only restriction remain unchanged (2026-11-07, lines 56–76 and 2026-12-29, lines 78–98).

Approved in the independent source review.

## S1122 · Best practices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-batch-jobs.md` → `wiki/sources/source-stripe-batch-api-best-practices.md` → `raw/stripe-batch-api-best-practices-2026-12-29.md`.

**For Best practices, what is the concrete task and what limits, prerequisites or decision points affect it?**

Prepare and test Stripe Batch Jobs files within 5 GB and the target endpoint’s line limit, which defaults to 2 million but can be lower. Set `skip_validation` to `false` when partial processing would cause problems. Use `true` for faster startup with previously validated input or when partial processing is acceptable. Run a small test, check every result for non-`200` statuses and retry corrected failures in a new job (December 29, 2026, lines 11–31). Generate the file before creating the job because the upload URL expires after 5 minutes. For `/v1/subscriptions/:id/migrate`, select intended subscriptions explicitly because canceled and incomplete subscriptions also migrate (lines 27, 35–41).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described 2 million lines as a uniform cap and `skip_validation=false` as the default. It required active subscriptions for `/v1/subscriptions/:id/migrate` and said repeat migration failed (lines 11, 17, 27, 47–50). December 29, 2026 says some endpoints allow fewer than 2 million lines and no longer identifies a validation default. Migration ignores status, including for canceled and incomplete subscriptions. Already flexible subscriptions return `200` unchanged, while an unsupported feature returns `400` with `param` set to `billing_mode.type` (lines 11, 17, 27, 47–49). Both guides retain the 5 GB cap, recommend `false` when partial processing would cause problems and advise testing a small batch and inspecting each result (both dates, lines 11, 17, 23, 31).

Approved in the independent source review.

## S4878 · Using the Adobe Commerce admin panel

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-adobe-commerce.md` → `wiki/sources/source-stripe-use-stripe-apps-adobe-commerce-payments-admin.md` → `raw/stripe-use-stripe-apps-adobe-commerce-payments-admin-2026-12-29.md`.

**For Using the Adobe Commerce admin panel, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe guide directs Adobe Commerce merchants to cancel an **Authorize Only** order or use the invoice’s **Credit Memo** and **Refund** for an **Authorize and Capture** order. **Refund Offline** affects only Adobe Commerce (L11–L19). For phone orders, **Authorize and Capture** charges immediately, while **Authorize Only** requires **Invoice** then **Submit Invoice** within the bank’s hold of up to 7 days. Expiry releases the funds and optional reauthorization can fail (L23–L35, L39–L51). Merchants can email a hosted payment form to avoid collecting card details by phone or request a bank-transfer-only Stripe Billing invoice. If itemization fails, the invoice lists only the order number and amount due, and the admin panel displays a warning (L55–L71).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Adobe Commerce guide described Stripe capture as often asynchronous after authorization (L23). The December 29, 2026 guide clarified that automatic capture can occur immediately after authorization and manual capture can occur asynchronously (L23). Both guides kept the same decision for admin card orders. **Authorize and Capture** charges immediately, while **Authorize Only** requires separate capture through **Submit Invoice**. The hold lasts up to 7 days, after which the authorization is canceled and funds are released if uncaptured. Optional reauthorization can fail (November 7 and December 29, L23–L35, L51). Refund, phone order and invoice instructions were unchanged (both dates, L11–L19, L39–L71).

Approved in the independent source review.

## S3071 · Stripe profiles

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-links.md` → `wiki/sources/source-stripe-get-started-account-profile.md` → `raw/stripe-get-started-account-profile-2026-12-29.md`.

**For Stripe profiles, what is the concrete task and what limits, prerequisites or decision points affect it?**

In the 2026-12-29 guide, create a Stripe business profile in the Dashboard with a display name and unique `@` handle. Stripe excludes India. To receive payments from other Stripe businesses, select or create an active **Customers choose what to pay** Payment Link in profile settings and click **Save details** (lines 17–30, 86–94). Hide individual contact details to limit autofill while remaining discoverable, or make the profile private to leave Dashboard and Directory search. Anyone with the URL can still see the display name, handle and branding without signing in (lines 48–84).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe said private profiles disappeared from search but remained viewable by URL (lines 42–49). On 2026-12-29, Stripe specified that only the display name, handle and branding remain visible by URL. It also explained that going private leaves invoices others already sent you unchanged, omits your username from new invoices you send and removes its link from previously sent hosted invoice pages. Previously generated PDFs and previously sent emails retain your handle (lines 64–84). December also documents individual contact controls and an automatic Nonprofit indicator that qualifying businesses cannot hide (lines 50–60, 96–102). Both captures require an active **Customers choose what to pay** Payment Link for profile payments and leave Strong subscriber retention sharing off by default (2026-11-07 lines 51–59, 61–83 and 2026-12-29 lines 86–94, 104–126).

Approved in the independent source review.

## S4558 · Upload and install your Stripe App

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-upload-install-app.md` → `raw/stripe-stripe-apps-upload-install-app-2026-12-29.md`.

**For Upload and install your Stripe App, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide requires a globally unique app ID. Run `stripe login` for the intended account and `stripe apps upload` from the project root. Stripe validates the manifest before sandbox installation. For private apps, test in the chosen sandbox and upload again from the live account before live installation. For public apps intended for live publication, log in to the live account. General sandbox testing requires manifest support before upload and completion of sandbox setup. Uploads from supported sandboxes or test-only accounts allow external testing only on other sandboxes or test-only accounts (L19–47). Check the installed version on **Details**. Sandbox access follows team members’ sandbox access. Live installation enables access to real customer data and makes the app available to all account team members. Uninstall the live app before switching to Marketplace publication (L43, L49–78). After an ID change, submit the current `public_id`. Apps plugin 1.29.0 or later supports `stripe apps update-public-id`. If a client submits an old ID, correct the manifest `id` using the error and retry. Use plugin 1.25.0 or later for versioned custom objects. The older-plugin guard applies only to an existing group under an earlier ID (L80–92).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 went directly from live uninstallation to related links (L70–83). December 29, 2026 adds instructions for uploads after an ID change (L80–92). The Dashboard leaves the local manifest unchanged until the apps plugin replaces the old ID on upload or you run `stripe apps update-public-id` with the new ID using plugin 1.29.0 or later. Clients that submit the previous `public_id` receive the current ID in an error. Update the manifest `id` and retry. For versioned custom objects, use plugin 1.25.0 or later. The upgrade guard applies only when an existing group uses an earlier ID, and definitions and version history continue. The Installed Apps destination changed from `/settings/apps/` to `/apps/installed/` (November 7 and December 29, L74). Both captures retain the same account and sandbox restrictions, private-app reupload before live installation, live installation for real customer data and live removal before Marketplace publication (both L19–47, L55–72, L75–78).

Approved in the independent source review.

## S2826 · Tax threshold monitoring

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-tax-threshold-monitoring.md` → `raw/stripe-connect-supported-embedded-components-tax-threshold-monitoring-2026-12-29.md`.

**For Tax threshold monitoring, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s private-preview Connect component to show connected accounts sales volume and totals for Stripe-processed payments across monitored tax locations. It excludes unattributed revenue. The integration must follow the Tax on Connect software platforms guide, under which connected accounts are liable for tax collection. They must register with tax authorities before adding registrations to the platform. The platform must collect registrations and render Tax settings and Tax registrations for compliance controls (2026-12-29 lines 9–20). Request component access and, if using v2, separate Account Sessions preview access. Enable `components.tax_threshold_monitoring.enabled` in v1 or v2, initialize ConnectJS and render the component. The v2 creation link names `2026-11-18.preview` but the example sends `2026-12-16.preview`. Optional two-letter country filters limit visible locations and default to all countries (lines 24–55, 79–93).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07 Stripe showed only `/v1/account_sessions` for enabling tax threshold monitoring (lines 22–31). On 2026-12-29 Stripe retained v1 and added `/v2/core/account_sessions` with a separate private-preview access request. The v2 creation link specifies `2026-11-18.preview` while the example sends `2026-12-16.preview` (lines 24–53). Both captures require following the Tax on Connect software platforms guide, under which connected accounts are liable for tax collection. Registration prerequisites, separate compliance components, ConnectJS rendering, optional two-letter country filters and private-preview component access also stayed the same (2026-11-07 lines 9–20, 33–71 and 2026-12-29 lines 9–20, 55–93).

Approved in the independent source review.

## S3626 · Set up the customer portal

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-no-code-customer-portal.md` → `raw/stripe-no-code-customer-portal-2026-12-29.md`.

**For Set up the customer portal, what is the concrete task and what limits, prerequisites or decision points affect it?**

With a Stripe account, activate the login link in Customer portal settings, choose whether customers can update payment methods, change plans or cancel subscriptions, then share the link directly or on a website. Connect platforms using indirect charges with `on_behalf_of` set must use the API-based portal (December 29, 2026, lines 10–20 and 40–42). Stripe emails a session link using the profile address matched against `contact_email` for Accounts v2 or `email` for Customers v1. For duplicate addresses, Stripe selects the newest matching customer with an active subscription. Customers can edit a prefilled login field but cannot change their saved address through the link (lines 44–51 and 58–62).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described selecting an optional Stripe Tax code and said a product descriptor overrides account descriptors for recurring payments (lines 29–30). December 29, 2026 says to select a tax code if using Stripe Tax and replacing the preset code. The product descriptor overrides the charge-type default but is ignored when an invoice descriptor is set (lines 34–35). The December guide also names configurable permissions and explains how to check or edit the saved customer email. Activation, email-based access, duplicate-address selection and the API-only route for Connect indirect charges with `on_behalf_of` set remain the same (November 7, lines 35–52 and 63, December 29, lines 18 and 40–51).

Approved in the independent source review.

## S4770 · Install the Stripe Terraform provider

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terraform.md` → `wiki/sources/source-stripe-terraform-install.md` → `raw/stripe-terraform-install-2026-12-29.md`.

**For Install the Stripe Terraform provider, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide shows how to configure `stripe/stripe` in `main.tf`, set `STRIPE_API_KEY`, run `terraform init` to download the provider, then plan and apply a product, monthly recurring price and webhook endpoint. It discourages embedding the key in production configuration (L11–L80). The sample uses `0.4.0`, but advanced Billing v2 usage-based billing resources require private preview access and version `0.2.3` or earlier. Pin `0.2.3` for those resources because `0.3.0` and later exclude them (L107–L120). Match each isolated workspace to its environment’s key. For large deployments, Stripe recommends 2–5 concurrent operations given limits of up to 100 reads per second in live mode and 25 in sandbox mode, plus endpoint-specific limits (L122–L168).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the sample used `0.1.3` and showed `terraform plan`, `terraform apply` and `terraform output` after key setup. On December 29, 2026, it used `0.4.0` and added `terraform init` before those same commands (November L21–L22, L67–L79, December L21–L22, L67–L80). Both captures required Billing v2 private preview access for advanced usage-based billing. December clarified that these resources are included through `0.2.3`, excluded from `0.3.0` onward and require pinning an eligible version, with `0.2.3` recommended (November L105–L118, December L107–L120). December also listed `stripe_promotion_code` and omitted the billing meter lookup data source while retaining the meter resource. The omission alone does not establish removal from the provider (November L85–L124, December L86–L122). Separate workspace state, matching API keys and rate-limit guidance stayed the same (November L126–L172, December L122–L168).

Approved in the independent source review.

## S4560 · Manage your app's versions and releases

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-versions-and-releases.md` → `raw/stripe-stripe-apps-versions-and-releases-2026-12-29.md`.

**For Manage your app's versions and releases, what is the concrete task and what limits, prerequisites or decision points affect it?**

To ship a Stripe app with a new ID, change the ID first, update `version` in the manifest, upload the version and create a live release from **App Details**. Changing the ID alone leaves existing installations on their current version, and earlier uploads retain their original IDs (December 29, 2026, L17–22, L41–46). Publish to your own account or pass App Review for Marketplace listing. Releases can only move forward in creation order, even if an earlier upload has a higher version number. Users must reauthorize changed permissions (L37–39, L48–54, L58–64).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 guide explained how to upload a Stripe app version without addressing ID changes (L13–20). The December 29, 2026 guide clarified that an ID change takes effect immediately, uploads nothing and leaves existing installations on their current version. Each upload keeps its ID, so change the ID before uploading and releasing a version that needs it (L17–22). Both captures described the same sandbox testing options, Marketplace review requirement, forward-only release order and user reauthorization for permission changes (November 7 L22–62, December 29 L24–64).

Approved in the independent source review.

## S2793 · App install

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-app-install.md` → `raw/stripe-connect-supported-embedded-components-app-install-2026-12-29.md`.

**For App install, what is the concrete task and what limits, prerequisites or decision points affect it?**

To let a connected account install a Stripe App, request access to the private preview component and use preview Stripe SDKs. Enable `app_install` in the connected account’s Account Session and list the App ID in v1 `components[app_install][features][allowed_apps][]` or v2 `scopes.allowed_stripe_app_ids`. Account Sessions v2 has a separate private preview access request. Initialize ConnectJS and select the app with JavaScript `setApp` or React `app`. The fetch callback reports state on render and the change callback reports subsequent changes as `INSTALLED` or `UNINSTALLED`. Stripe identifies `stripe.app-explorer` as a pre-approved sample (December 29, 2026, lines 9–11, 13–53, 55–77, 88–119 and 121–127).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 documented only v1 and reversed `features` and `allowed_apps` in prose. December 29, 2026 confirms the existing request’s `components[app_install][features][allowed_apps][]` nesting, updates the v1 example from `2026-10-28.preview` to `2026-12-16.preview` and adds separately gated Account Sessions v2 with `scopes.allowed_stripe_app_ids` (November 7, lines 13–23, December 29, lines 13–53). The React table now lists `onAppInstallStateFetch` and `onAppInstallStateChange` in place of `onAppInstallStateFetched` and `onAppInstallStateChanged`. Both captures retain the component’s private preview SDK requirement, JavaScript `setOnAppInstallStateFetched` and `setOnAppInstallStateChanged`, and states `INSTALLED` and `UNINSTALLED` (November 7, lines 9 and 78–94, December 29, lines 9 and 107–119). The captures establish a documentation change without establishing an SDK breaking release.

Approved in the independent source review.

## S4575 · Tax for AI

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-ai.md` → `raw/stripe-tax-ai-2026-12-29.md`.

**For Tax for AI, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide tells AI sellers in supported countries to set up Stripe Tax registrations and automated filing, monitor sales thresholds and assign product codes by cloud-only versus combined cloud and downloadable delivery and personal versus business use (L11–13, L19–38). For US sales, avoid `txcd_10000000` because state tax rules vary. Sellers of covered AI services to California customers should prepare for January 1, 2027 and classify products with their tax advisor (L42–48). EU VAT registration depends on customer location and where the seller is established. Cross-border B2B sales outside the US often qualify for reverse charge, and applying it requires the customer’s tax ID (L52–61).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe’s US guidance began with state tax differences and warned against `txcd_10000000` (L42–46). On December 29, 2026, Stripe added instructions for sellers of covered AI services to California customers to prepare for the January 1, 2027 software tax changes and consult their tax advisor on classification (L42–44). The US code warning remained (December 29 L46–48), as did the delivery and customer distinctions for AI product codes and the setup steps (November 7 and December 29 L19–38).

Approved in the independent source review.

## S4400 · Stripe Signals

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-signals.md` → `wiki/sources/source-stripe-signals.md` → `raw/stripe-signals-2026-12-29.md`.

**For Stripe Signals, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Signals to inform your own risk, retry and customer decisions. The December 29, 2026 guide says to supply relevant metadata or link an existing entity, including for other processors, then review scores and explanations against your business goals (L9–17). Use name verification alongside other indicators. Smart Retries in private preview suggests an immediate retry only when recommended for a failed off-session payment (L31–37). Pay-as-you-go abuse is labeled public preview and issuing authorization fraud is labeled private preview (L33–35). Private preview delinquency signals distinguish risk of a negative balance lasting more than 90 days from dollars at risk from disputes and refunds if a connected account becomes delinquent (L51–53). Both growth signals are labeled private preview. User affinity concerns US-based Link customers, while buyer classification estimates whether a customer is buying for a business (L55–59).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Compared with November 7, 2026 (L19–45), the December 29, 2026 guide adds bot detection, card testing, name verification and private preview Smart Retries for failed off-session payments (L27–37). It also adds private preview estimates of US-based Link customer affinity and whether a customer is purchasing for a business (L55–59). Previously unlabeled pay-as-you-go abuse now carries a public preview label. Issuing authorization fraud and both delinquency signals now carry private preview labels. Their assessment criteria stayed the same (November L27–29, L43–45 and December L33–35, L51–53). Both captures retain cross-processor integration, business control over decisions and outcome feedback (L15–17 in both). The labels document preview status without establishing a rollout date.

Approved in the independent source review.

## S4851 · Working with Transactions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-transactions.md` → `wiki/sources/source-stripe-treasury-connect-transactions-working-with-transactions.md` → `raw/stripe-treasury-connect-transactions-working-with-transactions-2026-12-29.md`.

**For Working with Transactions, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe’s Treasury v2 transaction records to reconcile financial account movements. Stripe creates them automatically. Platforms can’t create them directly (December 29, 2026 L7–13). Both `v2.money_management.transaction.created` and `v2.money_management.transaction.updated` are thin events. Retrieve `related_object.url` for the full transaction and use `flow.type` to identify the source. The examples use `2026-12-16.preview` (L17–24, L30–55). `pending` is in progress, `posted` is complete and `void` means canceled or reversed before posting. The latter two are terminal (L64–68). Platforms must offer receipts and present disclosures to connected accounts’ customers participating in regulated transactions. Provide the receipt URL to connected accounts without Dashboard access and don’t store it. An `available` URL expires at `regulatory_receipt.url_expires_at`. Call `refresh_regulatory_receipt` for `url_expired` or optionally for `not_applicable` (L70–78).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 documented only `v2.money_management.transaction.created` and ended with transaction statuses (L15–21, L55–65). December 29, 2026 adds `v2.money_management.transaction.updated` when Stripe updates a financial account transaction (L17–24). It also tells platforms to offer receipts and present disclosures to connected accounts’ customers participating in regulated transactions, provide expiring URLs to connected accounts without Dashboard access, avoid storing URLs and refresh expired ones. Receipts are optional for `not_applicable` (L70–78). Both captures describe automatic creation, thin-event retrieval through `related_object.url`, source identification through `flow.type` and terminal `posted` and `void` states (November L9–11, L21–29, L42–47, L61–65, December L9–13, L24–32, L45–50, L64–68). The examples changed from `2026-10-28.preview` to `2026-12-16.preview` without stating a migration requirement (November L31–36, L48–53, December L34–39, L51–56).

Approved in the independent source review.

## S1121 · Batch jobs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-batch-jobs.md` → `wiki/sources/source-stripe-batch-api.md` → `raw/stripe-batch-api-2026-12-29.md`.

**For Batch jobs, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use Stripe Batch Jobs for asynchronous migrations or mass updates against one supported endpoint. Separate dependent steps and avoid multiple updates to the same object because processing order is unspecified (December 29, 2026, lines 7–24 and 30–39). Upload a JSONL file of up to 5 GB using `PUT` within 5 minutes of job creation. Request rows allow only `POST` or `DELETE`. Check the endpoint’s line limit, which can be lower than the default 2 million per run, and split larger workloads into sequential jobs. The overview says exceeding that limit fails validation before any requests run and does not specify what happens when validation is skipped. Match results by `id`. Processing times out after 7 days with partial results available, and downloads remain available for 30 days after the job finishes (lines 45–63).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe described a cap of 2 million lines per batch run and said exceeding it failed validation and created no resources (line 57). On December 29, 2026, Stripe called 2 million the default and documented lower limits for some endpoints. Check the selected endpoint’s limit because exceeding it fails validation without processing any requests (line 57). Neither overview specifies the outcome with validation skipped. Both retain the 5 GB JSONL file limit, one endpoint per job, `POST` or `DELETE` request rows and sequential splitting for excess lines (November 7 and December 29, 2026, lines 45–51 and 57).

Approved in the independent source review.

## S4191 · UnionPay

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-unionpay.md` → `raw/stripe-payments-unionpay-2026-12-29.md`.

**For UnionPay, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use an existing Stripe card integration for UnionPay and check business location and integration support. The December 29, 2026 guide limits UnionPay through Apple Pay to 37 listed Stripe account locations, compatible mobile browsers, desktop Safari and iOS apps (L9–55). It excludes card validation, setup-only flows, zero totals including free trial setups, saving for future off-session payments, recurring payments, off-session payments and other merchant-initiated transactions (L57–64). Stripe enables UnionPay automatically for eligible merchants using the listed managed web integrations. For custom web requests and iOS, enable EMV exactly when the final network list includes UnionPay or Mastercard payments might fail if EMV is enabled alone (L68–88, L96–115). On iOS, enable UnionPay at SDK startup and apply the final check in each integration used, after other PaymentSheet handler changes or before creating `STPApplePayContext` or presenting a custom PassKit controller (L101–115, L119–164).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

November 7, 2026 described UnionPay through Apple Pay as web-only and explicitly excluded setup-only flows (L13, L78–80). December 29, 2026 also documents iOS apps, with separate PaymentSheet and standalone button steps, and adds explicit exclusions for card validation, zero totals, saving for future off-session payments, recurring payments, off-session payments and other merchant-initiated transactions (L13, L57–64, L90–166). Both captures list the same 37 Stripe account locations, retain the setup-only exclusion and tie custom web `supportsEMV` to `chinaUnionPay` in the final network list (November L15–55, L72–80, December L15–64, L81–88). December explicitly warns that EMV without UnionPay might cause Mastercard failures on web and iOS (L88, L113). November also instructed custom request builders to retain `supports3DS` and existing credit or debit funding capabilities (L76). December’s custom web instructions omit that sentence without directing readers to remove those capabilities (L79–88).

Approved in the independent source review.

## S2828 · Terminal hardware shop

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal-hardware-orders.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-terminal-hardware-shop.md` → `raw/stripe-connect-supported-embedded-components-terminal-hardware-shop-2026-12-29.md`.

**For Terminal hardware shop, what is the concrete task and what limits, prerequisites or decision points affect it?**

To let connected accounts order hardware directly from Stripe, first enable Terminal hardware shop configurations in the platform Dashboard. By default they can buy any Terminal reader available in their country, and the platform can restrict visible SKUs. Enable `terminal_hardware_shop` in the connected account’s Account Session using v1 or request private preview access for v2, then initialize ConnectJS and render the shop. The optional callback reports checkout completion, and orders appear in Terminal hardware orders (2026-12-29 lines 7–11, 17–49, 64–87).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On 2026-11-07, Stripe showed only the v1 Account Session request using `2026-10-28.preview` (lines 15–25). On 2026-12-29, the v1 example uses `2026-12-16.preview` with the same `embedded_connect_beta=v2` flag, and Stripe adds a private preview v2 JSON request using `2026-12-16.preview` for platforms that request access (lines 17–47). Both captures require Dashboard configuration, default to readers available in the connected account’s country, allow SKU restrictions and document optional checkout completion callbacks (2026-11-07 lines 51–65, 2026-12-29 lines 73–87).

Approved in the independent source review.

## S2794 · App viewport

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-connect-supported-embedded-components-app-viewport.md` → `raw/stripe-connect-supported-embedded-components-app-viewport-2026-12-29.md`.

**For App viewport, what is the concrete task and what limits, prerequisites or decision points affect it?**

To display an installed Stripe App for a connected account, request App viewport preview access, use preview Stripe SDKs and enable `app_viewport` in the Account Session. Allow the app ID through `components[app_viewport][features][allowed_apps][]` in v1 or `scopes.allowed_stripe_app_ids` in v2, which has a separate private preview access request. After initializing Connect.js, select the app with `setApp` or the React `app` prop. The view won’t render without installation (December 29, 2026, lines 9, 15–25, 28–55, 57–80 and 86–90).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, the v1 prose named App install and placed `features` under `allowed_apps`, while the example enabled `app_viewport` and placed `allowed_apps` under `features` (lines 13–23). On December 29, 2026, the prose matches that example, the v1 example advances from `2026-10-28.preview` to `2026-12-16.preview`, and a new private preview v2 path lists app IDs in `scopes.allowed_stripe_app_ids` with a separate access request (lines 15–53). Both captures require preview SDKs and an installed app for rendering and retain the same JavaScript and React controls (November lines 9, 26–51 and December lines 9, 55–80).

Approved in the independent source review.

## S4774 · Test your integration

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-testing.md` → `wiki/sources/source-stripe-testing-overview.md` → `raw/stripe-testing-overview-2026-12-29.md`.

**For Test your integration, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 guide explains how to test Stripe payments, errors and edge cases before launch without moving money or using card networks (L7–L9). You can create up to five sandboxes. Use separate general sandboxes for local development and CI. Existing integrations that retain access can use legacy test mode if they depend on it or a required feature lacks general sandbox support (L13–L17). Use test cards with test API keys or method-specific non-card values. Trigger test events from the Dashboard or Stripe CLI to check webhook handling (L21–L27).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe recommended general sandboxes for new integrations, separate local and CI environments, and test mode for existing integrations that depended on it or when a required feature lacked general sandbox support (L15). On December 29, 2026, Stripe explicitly specified separate general sandboxes for local development and CI and limited its legacy test mode guidance to existing integrations that still have access and meet either condition (L15–L17). Both captures documented up to five sandboxes, test cards with test API keys, method-specific non-card values and webhook tests through the Dashboard or Stripe CLI (November 7 L13, L19–L25, December 29 L13, L21–L27).

Approved in the independent source review.

## S3634 · Open banking support

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-open-banking.md` → `raw/stripe-open-banking-2026-12-29.md`.

**For Open banking support, what is the concrete task and what limits, prerequisites or decision points affect it?**

Choose the Stripe open banking API documentation for the account product and region. Under PSD2, authorized providers need the user’s consent. AISPs can view accounts, balances and transactions. PISPs can check funds before payment completion and initiate payments from the user’s account (December 29, 2026, L7–15). Stripe describes EU and UK support for Payments and Issuing Accounts and links to regional v1 documentation (L17–29). For `FinancialAccounts`-based products, it links to EU v2 documentation and a UK sandbox, which does not establish UK production availability (L33–43).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

Stripe replaced the EU and UK metrics PDF links for both product groups and reworded the reporting description between November 7, 2026 (L25, L31, L39, L45) and December 29, 2026 (L25, L31, L39, L45). Both captures describe quarterly updates covering the previous quarter. Consent and AISP and PISP permissions remained unchanged, as did the Payments and Issuing EU and UK v1 routes and the `FinancialAccounts` EU v2 and UK sandbox routes (November 7 and December 29, 2026, L7–23, L29, L37, L43).

Approved in the independent source review.

## S4288 · Product release phases

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-operations.md` → `wiki/sources/source-stripe-release-phases.md` → `raw/stripe-release-phases-2026-12-29.md`.

**For Product release phases, what is the concrete task and what limits, prerequisites or decision points affect it?**

Use the release phase to assess access and integration risk. On December 29, 2026, Stripe described private preview as invitation-only for selected accounts. Stripe account holders could opt in to most public preview and GA features, with access requests required for some. Both previews had specific terms, incomplete functionality and expected breaking changes. GA features were expected to be complete without breaking changes, with future breaking API changes handled through version upgrades (L9, L13–15). Frontier APIs and Stripe CLI features in rapidly changing areas offered opt-in that Stripe could close to new participants. Core functionality had fewer extension and interoperability options, and Frontier APIs had greater breaking-change risk. New features could require integration updates. Contact the product team for private preview and Frontier or Stripe support for public preview and GA (L13–16).

Approved in the independent source review.

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

On November 7, 2026, Stripe said any future GA changes would go through API version upgrades and pointed Frontier readers to Stripe docs and labeled API references (L19–23, L28–31). On December 29, 2026, Stripe limited that GA statement to future breaking API changes and listed only Stripe docs for Frontier (L15–16). The revised wording does not establish a change in API behavior or removal of reference labels. Both captures retained invitation-only private preview, mostly self-service public preview and GA with access requests for some features, potentially limited Frontier enrollment, the same phase-specific breaking-change expectations and support contacts, and specific terms for both previews (November 7 L15–33, December 29 L9, L13–16).

Approved in the independent source review.

## S4544 · Stripe Apps CLI reference

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-apps-reference-cli.md` → `raw/stripe-stripe-apps-reference-cli-2026-12-29.md`.

**For Stripe Apps CLI reference, what is the concrete task and what limits, prerequisites or decision points affect it?**

The December 29, 2026 Stripe Apps CLI reference covers creating, developing, configuring and uploading apps for review. Use Stripe CLI 1.8.11 or newer, sign in with the same account in the Dashboard and CLI, install the Apps plugin and enable local network access before Dashboard viewing (L11–31, L45–52). To change the app ID, run `stripe apps update-public-id <public_id>` with the requested ID. Test credentials are the default. `--live` selects live credentials and `--yes` skips confirmation. Non-interactive and JSON runs require `--yes`. The command uploads nothing and leaves existing installs on their current version (L53). With Apps plugin 1.29.0 or later, it updates the local manifest in the directory where it runs. The separate plugin 1.25.0 minimum applies only to subsequent uploads of versioned custom objects with an existing group under an earlier ID (Upload and install your Stripe App, December 29, 2026, L82, L90–92).

PASS · Q1 covers managing Stripe Apps through the CLI, including changing an app’s ID. The December 29, 2026 CLI reference establishes same-account login, Stripe CLI 1.8.11 or newer, plugin installation and local network access before Dashboard viewing (L11–31, L45–52). L53 supplies the requested <public_id> argument, test credential default, --live option, confirmation bypass and mandatory --yes for non-interactive and JSON runs. The command uploads nothing and preserves installed versions. The December 29 upload guide confirms the stripe apps update-public-id command prefix and local manifest update in the working directory with plugin 1.29.0 or later (L82). Its separate 1.25.0 upload guard concerns versioned custom objects with an existing group under an earlier ID (L88–92).

**Compared with the previous capture, what changed for the reader and what stayed the same? Give dated evidence for both.**

The November 7, 2026 Stripe Apps CLI reference listed no app ID change command (L41–53). The December 29, 2026 reference added `update-public-id <public_id>` to change the app ID without uploading anything or changing installed versions. It defaults to test credentials, accepts `--live` for live credentials and requires the confirmation bypass `--yes` for non-interactive and JSON runs (L53). Upload and install your Stripe App, December 29, 2026, L82, specifies Apps plugin 1.29.0 or later for updating the local manifest in the directory where the command runs. Its separate plugin 1.25.0 minimum applies only to subsequent uploads of versioned custom objects with an existing group under an earlier ID (L90–92). Both CLI captures retained the same-account login, Stripe CLI 1.8.11 minimum, plugin setup, local network access instruction for Dashboard viewing and separate `upload` command for review (November 7 and December 29, 2026, L11–52).

PASS · Q2 correctly identifies the addition of update-public-id in the December 29, 2026 CLI command table (L53), absent from the November 7, 2026 table (L41–53). Both captures retain identical prerequisites, plugin setup, development, configuration and upload instructions (L11–52). The December 29 upload guide independently supports the manifest and custom-object version qualifications (L82, L88–92). The comparison describes documented changes without inferring when the command became available.
