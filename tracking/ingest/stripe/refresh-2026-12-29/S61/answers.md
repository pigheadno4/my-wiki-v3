# S61 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## S0010 · Collect cards for agentic tokens with Elements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-agents-elements.md` → `raw/stripe-agentic-commerce-agents-elements-2026-12-29.md`.

**For “Collect cards for agentic tokens with Elements”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers agent platforms using Elements with the Intents APIs. Checkout Sessions integrations have a separate guide. Complete the agentic token prerequisites, create or reuse a Customer on the platform’s Stripe account and collect consent to save and reuse the card (lines 9–20). Only Visa and Mastercard are supported. Create a card-only SetupIntent on the server with `customer`, retain its ID for that customer and give the browser its `client_secret` (lines 22–33). Configure the Payment Element to block `american_express` and `discover_global_network`, disable Link and skip Apple Pay merchant token requests (lines 35–57). Call `stripe.confirmSetup` with Elements and a `return_url`. Stripe handles required authentication. Successful setup saves the card without charging the customer or requiring a PaymentIntent (lines 59–76). Verify the SetupIntent’s Customer and `succeeded` status on the server, then verify its PaymentMethod’s Customer, card type and supported brand. Use that ID to enroll the card with mandate details and handle customer verification if required. Setup success alone does not establish enrollment (lines 78–84).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Collect cards for agentic tokens with Elements” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For agent platforms using Elements with the Intents APIs, the December 29, 2026 guide limits agentic tokens to Visa and Mastercard. Restricting the SetupIntent to `card` excludes other payment method types, but the browser’s brand filter cannot enforce the server’s policy (lines 11, 24 and 57). Block `american_express` and `discover_global_network` and disable Link because its cards bypass the filter. Skip Apple Pay merchant token requests because SPTs do not support those tokens (lines 37–39). Before creating an SPT, retrieve the SetupIntent using the ID stored for the customer, verify the expected Customer and `succeeded` status, and take the PaymentMethod ID from that verified object. Retrieve the PaymentMethod on the server and reject it if the Customer differs, `type` is not `card` or `card.brand` is neither `visa` nor `mastercard` (lines 78–82). In testing, check successful Visa and Mastercard setup, UI rejection of American Express and Discover, and server rejection of unsupported types and brands before SPT creation (lines 86–90).

Approved in the independent source review.

## S0011 · Embed checkout UIs within your agent

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-agents-embed-checkout.md` → `raw/stripe-agentic-commerce-agents-embed-checkout-2026-12-29.md`.

**For “Embed checkout UIs within your agent”, who can use the documented flow, what must they do and what result should they expect?**

Developers integrating Stripe checkout into an AI assistant can request scopes for collecting new details, displaying saved information for buyer confirmation or both. Use the embedded form for a complete checkout UI, the Payment Element for payment methods or the Address Element for shipping or billing addresses. Buyers can choose saved details during confirmation. The integration can use collected payment methods to create shared payment tokens or agentic tokens for the agent to complete a purchase. For agentic token card collection, follow the Checkout Sessions or Elements with the Intents APIs guide. Collecting details alone does not establish purchase completion. (December 29, 2026, lines 7–18, 26–28 and 30–34.)

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Embed checkout UIs within your agent” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For an AI assistant using Stripe’s embedded checkout form or Elements, the combination of new-detail collection and saved-detail confirmation depends on the scopes the integration requests. Request scopes for the capabilities the agent needs. If you host the agent, your company becomes a data recipient and must take responsibility for how its application handles customer financial data. This applies even when using Stripe’s PCI-compliant Payment Element for payment collection. (December 29, 2026, lines 9, 15–18, 22–28 and 36–38.)

Approved in the independent source review.

## S0014 · Pay with a Link balance

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-agents-link-agent-wallet-balance-and-approval-policies.md` → `raw/stripe-agentic-commerce-agents-link-agent-wallet-balance-and-approval-policies-2026-12-29.md`.

**For “Pay with a Link balance”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Link Agent Wallet guide covers customers in all US states except New York. The agent developer needs a registered OAuth client and the customer’s access token. Initialize the Link SDK with that token or pass `getAccessToken` instead of `accessToken` for automatic refresh (lines 25–27 and 52–59). The customer funds their balance and sets a policy specific to the agent’s OAuth client. Account spend limits still apply (lines 11–19). The agent checks the balance and per-purchase threshold in minor units. If funds or the policy are missing or funds are insufficient, send the setup URL only when `eligible_for_balance` is `true` and recheck both settings after the customer returns (lines 62–87 and 101–105). When funds cover the purchase and the amount is at or below the threshold, the agent uses `balance.id` and `use_approval_policy: true` to request spending. Link automatically approves a compliant request, after which the agent uses the credential to pay the seller (lines 34–39, 64–83 and 109–125).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Pay with a Link balance” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Link Agent Wallet guide distinguishes a policy refusal from an uncertain Mercator payment. A customer’s policy applies only to one OAuth client, and account spend limits still apply (line 19). If only the threshold is too low, the customer can approve manually, or the agent can send a setup URL requesting only `desired_transaction_limit` when `eligible_for_balance` is `true` (lines 87 and 102). If Link returns `retry_without_delegated_approval`, the agent must omit `use_approval_policy` and retry with `request_approval: true` and a new idempotency key to ask for customer approval (line 125). If a Mercator payment outcome is uncertain, the agent instead retries the same body and idempotency key with the same credential. Mercator returns the original job without another charge. Reconcile the first payment before creating another spend request. Poll while Mercator returns HTTP 202 and check the final job status for success, partial success or failure (lines 179–190).

Approved in the independent source review.

## S0017 · Enable in-agent shopping with Link CLI and Universal Commerce Protocol gateway

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-link-cli.md` → `wiki/sources/source-stripe-agentic-commerce-agents-link-agent-wallet-ucp-checkout.md` → `raw/stripe-agentic-commerce-agents-link-agent-wallet-ucp-checkout-2026-12-29.md`.

**For “Enable in-agent shopping with Link CLI and Universal Commerce Protocol gateway”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers developers invited to Stripe’s private-preview UCP gateway using Link CLI 1.7.1 or later. Sellers must share their catalogs with Stripe and support UCP checkout. Using the service constitutes agreement to the Stripe Agentic Commerce Agent Services terms. Run `link-cli auth login` and ask the customer to approve the Link connection (lines 9–20). The agent searches the catalog, creates a live checkout using the selected variant’s seller profile ID and merchant SKU, and resolves fulfillment requirements (lines 26–29, 50–58, 148–166, 213–263). At `ready_for_complete`, the agent creates a shared payment token spend request using the latest checkout currency and final total in minor units, the seller’s `profile_id` as `--network-id` and at least 100 characters of purchase context. It shows the customer `approval_url` and polls for approval (lines 274–293). After the customer approves payment, the agent completes checkout with the approved spend request ID, original checkout ID and same business. Link submits the token and returns the checkout result. The agent retrieves the checkout to verify its final status (lines 40–47, 295–310).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Enable in-agent shopping with Link CLI and Universal Commerce Protocol gateway” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 guide covers Stripe’s invitation-only private-preview UCP gateway with Link CLI 1.7.1 or later and a customer-approved Link connection. The seller must share its catalog with Stripe and support UCP checkout (lines 9–19). The agent can use `--test` to search sample products, but all checkout commands use live mode, including creation and updates before payment approval. Keep sample testing to catalog search (lines 26–29, 52). If a checkout reports an invalid address or requires a shipping selection, inspect `messages` and `fulfillment`, correct the address as needed and use the latest response to select the customer’s shipping option for each affected group. Include all items and quantities to retain in every update (lines 164–166, 207–213, 241–263). Wait for `ready_for_complete` before requesting payment approval using the latest final total in minor units and checkout currency. After the customer approves the spend request, the agent must still complete checkout with the approved request ID, original checkout ID and same business, then retrieve the final checkout status (lines 263–280, 293–310).

Approved in the independent source review.

## S0020 · Agentic payment detection

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-concepts-agent-identification.md` → `raw/stripe-agentic-commerce-concepts-agent-identification-2026-12-29.md`.

**For “Agentic payment detection”, who can use the documented flow, what must they do and what result should they expect?**

Businesses using Stripe Radar can write rules using `is_agent_initiated` to allow, review or block payments according to their policies. Stripe sets the attribute to `true` when it detects that an AI agent initiated the payment. The signals available depend on the integration. Businesses can accept shared payment tokens or use Stripe agentic checkout for identification even without a browser. For browser signals, use a supported Stripe UI running Stripe.js or collect Radar Sessions with Radar.js in a custom checkout without Stripe.js. Agents can also present identity that the request recipient can check. Stripe is sometimes that recipient (December 29, 2026, lines 9–11, 15–19, 35–43 and 47).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Agentic payment detection” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Stripe can collect browser signals only in supported Stripe UIs where Stripe.js or Radar.js runs. A business whose own checkout omits Stripe.js should use Radar.js to collect Radar Sessions. If the agent uses no browser, the business can accept shared payment tokens or use Stripe agentic checkout so the credential identifies the agent. Radar’s `is_agent_initiated` attribute is `true` when Stripe detects agent initiation (December 29, 2026, lines 11, 17–19 and 35–43).

Approved in the independent source review.

## S0021 · Agentic tokens

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-concepts-agentic-tokens.md` → `raw/stripe-agentic-commerce-concepts-agentic-tokens-2026-12-29.md`.

**For “Agentic tokens”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers select agent platforms in private preview. Contact Stripe for access, create a Stripe account and Dashboard profile, and complete enrollment with Stripe to obtain each network’s token requestor ID. Use entails agreement to the Stripe Agentic Commerce Agent Services and Stripe Orchestrated Services terms. Select the preview API version enabled for your account. The examples use `2026-12-16.preview` (lines 15–20, 45–47, 97, 145). For a customer-approved Visa or Mastercard purchase, create a `SharedPaymentIssuedToken` with an Issuing card ID or card `PaymentMethod` ID, spending limits and a future Unix expiry. Provide seller, customer and device details at creation or credential retrieval (lines 36–42, 51–68, 82–92, 115–120). Stripe enrolls the card on first use and reuses enrollment later. If the network requires customer verification, handle the requested action and retrieve the SPT to confirm `active` before resolving (lines 24–31, 84–86, 149, 175–178). Resolve the issued SPT with the purchase amount in the smallest currency unit to receive the platform-bound token number, expiry and single-use cryptogram. Keep them within the payment flow and out of logs. Test credentials cannot be charged (lines 9, 184–190, 202–212, 225, 280, 308).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Agentic tokens” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 private preview for select agent platforms using Visa or Mastercard, an issued SPT cannot be resolved while its status is `requires_action` (lines 15, 68, 178). If `next_action.type` is `redirect_to_url`, direct the customer to `next_action.redirect_to_url.url`. After the customer returns to your `return_url`, retrieve the SPT and confirm `active` before resolving. The redirect alone does not establish successful verification. A signed `shared_payment.issued_token.active` webhook can prompt retrieval. Verify the webhook signature (lines 149, 169–178, 270–276). Once active, specify `amount_reserved` as a positive integer in the smallest unit of the SPT currency. Omitting it reserves the entire remainder. Reaching `usage_limits[max_amount]` through reservations permanently deactivates the SPT. Excess reservations and attempts to resolve a deactivated SPT return HTTP 400. Inspect `deactivated_reason` for a terminal SPT (lines 184, 229–231, 243–247, 261–266).

Approved in the independent source review.

## S0024 · Collect referral fees with shared payment tokens

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-shared-payment-tokens.md` → `wiki/sources/source-stripe-agentic-commerce-concepts-shared-payment-tokens-referral-fees.md` → `raw/stripe-agentic-commerce-concepts-shared-payment-tokens-referral-fees-2026-12-29.md`.

**For “Collect referral fees with shared payment tokens”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 private preview guide directs agents and marketplaces to request Stripe access for both the token issuer and the consuming seller or platform account. The issuer and fee payer can use the flow without a Connect relationship. Agree on the percentage and whether the seller or its platform pays, then create or reuse a `Customer` or customer-configured `Account` on the issuing account representing that business. Stripe does not infer or validate the payer from the consuming account or seller profile (lines 9–23). At issuance, set `referral_fee_details[referral_fee_percent]` to 0 through 50 with up to two decimal places and specify exactly one of `referral_fee_details[customer]` or `referral_fee_details[customer_account]`, even at 0% (lines 25–41). Before creating or confirming a payment, the seller or Connect platform should retrieve the granted token, compare `referral_fee_details.rate.percentage` with the agreement and request a replacement if it differs. If it matches, process through Stripe. Even 0% terms prevent resolution for outside processing (lines 43–64). Stripe calculates and rounds the fee on each capture to the currency’s smallest unit, preserves the buyer’s payment amount and payment proceeds, and batches fees monthly for separate invoicing. The issuer should check the invoice for collection because automatic payment can fail (lines 15, 68–73).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Collect referral fees with shared payment tokens” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Under the December 29, 2026 private preview, both the issuer and consuming seller or platform account need preview access. A seller or Connect platform cannot resolve an SPT carrying referral fee terms into credentials for processing outside Stripe, even at 0%. To issue a token without those terms, the agent or marketplace must omit `referral_fee_details`. Setting 0% retains the terms and still requires exactly one billing `Customer` or customer-configured `Account` (lines 9–15, 21, 29–41, 64). Before creating or confirming a payment, the seller or Connect platform should compare the granted token’s `referral_fee_details.rate.percentage` with the agreement. Do not use a mismatched token. Request a corrected replacement and consult the issuer to verify the payer, which the granted token does not expose (lines 43–62). After capture, a buyer refund or dispute does not reverse the fee. Private preview does not support fee reversals, so the issuer and paying business must arrange any agreed reimbursement directly outside the referral fee flow (lines 68–70).

Approved in the independent source review.

## S0028 · Catalog Feed Discovery

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce-product-feed.md` → `wiki/sources/source-stripe-agentic-commerce-protocols-ucp-catalog-feed-discovery.md` → `raw/stripe-agentic-commerce-protocols-ucp-catalog-feed-discovery-2026-12-29.md`.

**For “Catalog Feed Discovery”, who can use the documented flow, what must they do and what result should they expect?**

Agents and platforms implementing UCP as a platform need an agent Stripe account with a Stripe profile, a restricted or secret key from that account matching the sandbox or live environment, and a confirmed orchestrated commerce agreement with each seller (lines 9–16). Follow the returned URLs. Read the public top-level profile, POST to its directory endpoint with the bearer key and fetch each seller’s public `well_known_url` (lines 28–38, 69–75, 105–117). Check for `dev.ucp.shopping.catalog.feed` and get the listing URL from `ucp.capabilities["dev.ucp.common.feed"][0].config.endpoint` (lines 164–169). Use the same bearer key to list feeds and retrieve the manifest. Skip unsupported formats and match the market if multiple feeds appear (lines 173–175, 205–220). Download every presigned file without the key before expiry, verify the base64-encoded SHA-256 digest of its compressed bytes, then decompress with gzip to read one JSON product per line. Poll every `interval` and replace the stored catalog with a complete snapshot only when its `generated_at` is newer (lines 254–272). The December 29, 2026 capture shows draft feed specifications and example version `2027-01-07`, which do not establish live availability (lines 2, 131–155, 184–186).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Catalog Feed Discovery” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For agents and platforms implementing UCP as a platform, a confirmed orchestrated commerce agreement and a key for the correct environment are prerequisites for seller catalog access. An agreement alone does not establish feed support. If the seller profile lacks `dev.ucp.shopping.catalog.feed`, use individual product lookup only if it advertises `dev.ucp.shopping.catalog.lookup` (lines 9–16, 164–169). An empty `feeds` array means there is no current snapshot. Check again after the next refresh interval (line 216). Download before `expires_at`, 24 hours after `generated_at`. After expiry, the manifest and files return `404`. If a presigned URL fails earlier, request the manifest again for a fresh URL (lines 254–260). If the base64-encoded SHA-256 digest of the compressed bytes differs from the value between the colons in `digest`, discard the file and download it again before decompression (lines 266–270). Catalog inclusion also does not establish checkout eligibility. Use the variant’s unprefixed SKU for UCP checkout only when `metadata.checkout_eligible` is `true` (line 313). The December 29, 2026 capture’s draft feed references and example version `2027-01-07` do not establish live availability (lines 2, 131–155, 184–186).

Approved in the independent source review.

## S0030 · Accept one-time payments from agents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-agentic-commerce-sellers-one-time-payments.md` → `raw/stripe-agentic-commerce-sellers-one-time-payments-2026-12-29.md`.

**For “Accept one-time payments from agents”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers sellers with a Stripe account and profile who already create and confirm PaymentIntents and receive an SPT for a single agent-initiated purchase. The agent uses the seller’s profile ID to grant the token. The seller exposes an API completion endpoint or MCP tool to receive it (lines 9–24, 28–35 and 54–63). On the server, use a restricted key with Payment Intents write permission, pass the SPT in `payment_method_data[shared_payment_granted_token]` and set `confirm=true` when creating the PaymentIntent. The example uses `2026-09-30.preview` (lines 82–96). Stripe creates a new PaymentMethod from the customer’s original one and assigns its ID to `payment_method`. Return the actual payment result to the agent. Confirmation can succeed or fail, and `requires_action` calls for the usual additional customer authentication handling (lines 98–104).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Accept one-time payments from agents” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For sellers testing one-time agent payments through an API or MCP server, the December 29, 2026 guide warns that live-mode testing charges the selected payment method. Issue a one-time SPT from your own Link account with `link-cli` and use a small amount (lines 22–24 and 124). In a sandbox, the seller can use the test helper without an agent and set `usage_limits` to simulate currency, a `max_amount` matching the purchase total and expiration. The example uses `2026-09-30.preview` (lines 108–120). Pass the token through the integration and check both PaymentIntent success and receipt of `shared_payment.granted_token.deactivated`. The event signals loss of token access, which can also occur when a customer revokes access. Verify its signature before acting on it and check payment success separately (lines 102–106 and 122).

Approved in the independent source review.

## S1140 · Retention

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-billing-retention.md` → `wiki/sources/source-stripe-billing-retention.md` → `raw/stripe-billing-retention-2026-12-29.md`.

**For “Retention”, who can use the documented flow, what must they do and what result should they expect?**

Businesses managing subscriptions in Stripe Billing can configure Dashboard retention rules to determine which offers customers see when they try to cancel through the customer portal. They can collect standard or custom cancellation reasons and target discounts, lower-priced plans or subscription pauses by reason, subscription length, spend or other conditions. Businesses can review voluntary churn, save rate, saved recurring revenue and cancellation flow exits to refine their rules. The overview does not guarantee that every customer sees or accepts an offer (December 29, 2026, lines 9–11 and 26–29).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Retention” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe Billing overview labels migration from Managed Operations as Private preview. Businesses planning to move benefits messages, cancellation surveys or retention offers should verify access before relying on this migration path. The overview groups these items under retention rules without specifying individual destination settings or migration steps (line 20).

Approved in the independent source review.

## S1162 · Use a Stripe API key with Metronome

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-api-keys.md` → `wiki/sources/source-stripe-billing-secret-keys.md` → `raw/stripe-billing-secret-keys-2026-12-29.md`.

**For “Use a Stripe API key with Metronome”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe guide covers companies setting up a new Metronome account. If your company already has one, contact Metronome support before using a Stripe secret key. Otherwise, send a Stripe sandbox secret key (`sk_test_...`) as a bearer token to the Metronome sandbox for full API access. Restricted keys are unsupported. The first request creates a Metronome account linked to your Stripe account without separate signup or another token. In the customer-list example, that first request returns an empty list (lines 7–14, 16–25 and 27–43). For production, choose a plan and activate the account in the Metronome app in the Stripe Dashboard, then use your live secret key. Before activation, only production customer listing succeeds and other production requests return `403` (lines 45–55).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Use a Stripe API key with Metronome” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe guide limits this setup to new Metronome accounts. If your company already has an account, contact Metronome support before using a Stripe secret key. Start with a sandbox secret key (`sk_test_...`) for full Metronome sandbox access. Neither `rk_test_...` nor `rk_live_...` is supported (lines 11–25). Automatic account creation on the first request does not activate production access. Before activation, a live secret key (`sk_live_...`) can list customers in production, but every other production request returns `403`. Open the Metronome app in the Stripe Dashboard, choose a plan and activate your account, then use the live secret key for production requests (lines 9, 22–23 and 45–55).

Approved in the independent source review.

## S1190 · Consolidate subscription invoices

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-invoices.md` → `wiki/sources/source-stripe-billing-subscriptions-consolidate-subscription-invoices.md` → `raw/stripe-billing-subscriptions-consolidate-subscription-invoices-2026-12-29.md`.

**For “Consolidate subscription invoices”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers integrators with approved Stripe Billing Groups private preview access. Requesting access alone does not grant it. Use sandbox server-side credentials and `2026-12-16.preview` for every request. Use flexible-mode, non-Connect subscriptions for one customer with same-currency, non-metered recurring prices. Managed Payments is unsupported. The automatic collection examples require a payment method attached to that customer, except for subscriptions starting with a trial (lines 28–40, 50–65, 74–86). Create the group through the API with `grouping_behavior.type` set to `by_cadence`, review its shared settings, then set `billing_group` on eligible ungrouped subscriptions or new subscriptions. Attachment resets the listed settings without copying them to the group and cannot be reversed. Stripe can hold renewal charges until the next group invoice while preserving item periods and billing cycle anchors. Separate creations do not combine initial invoices (lines 88–107, 115–181, 183–198). For one initial invoice, draft and reserve a Billing Intent with `subscribe` actions. Reservation fixes amounts and suspends group invoicing until commit or release without collecting payment or creating subscriptions. For automatic collection with positive `amount_due`, create and confirm a PaymentIntent for the reserved amount and currency, wait for `succeeded`, then commit with its ID. For zero due, skip payment and omit `payment_intent`. Verify `committed`, distinct grouped subscriptions and initial invoice lines from each, then inspect a later group invoice (lines 225–231, 280–299, 314–348).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Consolidate subscription invoices” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 Billing Groups private preview, approved integrators using sandbox server-side credentials and `2026-12-16.preview` must review the group before attaching an existing subscription. Select an ungrouped, flexible-mode subscription for the same customer and currency with non-metered recurring prices. Connect and Managed Payments are unsupported. Exclude subscriptions with `pause_collection` set or a `paused` status caused by a pause you requested (lines 28–40, 50–65, 74–86, 153–155). Configure the group’s payment method, collection, tax and invoice settings first. Attachment resets the listed subscription settings without copying them to the group. You cannot detach the subscription or move it to another group. Repeating the current group ID succeeds without another reset. Verify the returned group reference and inspect invoice line periods because attachment preserves the billing cycle anchor (lines 76–78, 96–107, 151–181). If you use Billing Intent for a shared initial invoice, reservation fixes amounts and stops group invoicing without creating subscriptions or collecting payment. For automatic collection with positive `amount_details.amount_due`, parse that balance-adjusted minor-unit string as an integer and confirm a PaymentIntent using the reserved currency and amount. Commit with its ID only after `succeeded`. For zero due, skip payment and omit `payment_intent`. Release an abandoned unpaid reservation to return to draft or cancel the Billing Intent. Group invoicing resumes on commit or release (lines 284–299, 314–332).

Approved in the independent source review.

## S1209 · Manage subscriptions that require attention

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions.md` → `wiki/sources/source-stripe-billing-subscriptions-manage-subscriptions-requiring-attention.md` → `raw/stripe-billing-subscriptions-manage-subscriptions-requiring-attention-2026-12-29.md`.

**For “Manage subscriptions that require attention”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe Billing guide directs users managing subscriptions in the Dashboard or API to apply the **Requires attention** filter or retrieve or search subscriptions. Search results can temporarily be stale. The read-only `collection_details.requires_attention` field reports the most recently recorded finalization failure without changing subscription status or customer access (lines 9–17). Open the failed invoice in the Dashboard or, when `reason` is `failed_invoice_finalization`, retrieve the invoice identified by `failed_invoice_finalization.invoice` and read `last_finalization_error.message` (lines 25–29, 48). Fix the existing draft separately from any subscription settings affecting future invoices. For a destination capability error, resolve the destination account’s `transfers` or `legacy_payments` requirement or use an eligible destination (lines 54–60). Once the draft is fixed, set `auto_advance` for the intended collection arrangement and finalize it. Retrieve the subscription to verify that `collection_details` asynchronously becomes `null` after the referenced invoice or a later-created invoice on that subscription successfully finalizes, provided Stripe records no failure after that success. This does not establish payment collection or resolve older drafts (lines 69–73).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Manage subscriptions that require attention” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe Billing Dashboard and API guide tells users managing a subscription whose currency is no longer supported to cancel it and create a new subscription in a supported currency. A subscription invoice cannot be deleted and must be finalized before it can be voided. If the unsupported currency blocks finalization, leave the invoice in `draft` and avoid repeating the same operation (line 61). The draft cannot accept payment, even though a subscription with a finalization failure can remain `active` and generate more invoices (line 9). Finalizing an older invoice cannot clear the current failure. Even when `collection_details` clears asynchronously after a qualifying successful finalization, Stripe does not thereby finalize, void or collect payment on older drafts. Review those separately and set `auto_advance` to `false` if you must finalize one before deciding how to handle it (lines 72–73).

Approved in the independent source review.

## S1246 · Subscription schedules use cases

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-schedules.md` → `wiki/sources/source-stripe-billing-subscriptions-subscription-schedules-use-cases.md` → `raw/stripe-billing-subscriptions-subscription-schedules-use-cases-2026-12-29.md`.

**For “Subscription schedules use cases”, who can use the documented flow, what must they do and what result should they expect?**

Businesses managing customer subscriptions can use the Stripe Dashboard or API to schedule changes. For the monthly tier examples, select a customer and recurring prices and supply your own IDs and timestamps. API integrations use `customer` for Customers v1 or `customer_account` for customer-configured Accounts v2 objects. Setting phase `duration` requires Stripe API version `2025-06-30.basil` or later (current lines 9–17, 405–432). To change an existing unscheduled subscription at period end, create a schedule with `from_subscription` alone, then update it with the current phase and a second phase containing the new price. Creation copies the current billing period and configuration without migration proration invoice items. The new tier starts automatically when the current phase ends. Include all items, settings and current and future phases you want to keep because Stripe unsets omitted parameters (lines 73–79, 155–168). In the Dashboard, keep the current price through period end, set the future price, preserve unrelated items and quantities, choose **Forever** for continued billing and review proration before saving (lines 215–222).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Subscription schedules use cases” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

A business configuring a Stripe subscription schedule in the Dashboard must choose the final end date carefully. A finite final phase cancels the subscription on that date. Choose **Forever** to keep billing with the final configuration, or use API `end_behavior=release` to end the schedule after a fixed duration while keeping the subscription (current line 13). For an intentional six-payment installment plan, the guide uses a monthly recurring price and a six-month phase with API `end_behavior=cancel`, or a Dashboard end date six monthly billing cycles after the start. API phase `duration` requires version `2025-06-30.basil` or later. Subscription cancellation occurs at phase end, which does not establish successful collection of every payment (lines 403–435, 473–482). For immediate API release or cancellation, pass the schedule ID and check that the schedule is `not_started` or `active`. Release preserves an existing subscription, while cancellation of a schedule with an active subscription immediately cancels both. Before start, release creates no subscription and Dashboard **Delete subscription** cancels the schedule before creation (lines 320–346).

Approved in the independent source review.

## S2591 · Update the Stripe CLI

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-cli.md` → `wiki/sources/source-stripe-cli-update.md` → `raw/stripe-cli-update-2026-12-29.md`.

**For “Update the Stripe CLI”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide says that users who installed the Stripe CLI through the recommended method get automatic updates by default. As they use the CLI, it checks for newer versions and automatically installs patch or minor releases. Users can disable automatic updates by setting `STRIPE_NO_AUTO_UPDATE`. Those who used an alternate installation method should check the Stripe CLI README for platform-specific options because automatic upgrades might be inactive (lines 7, 9 and 11).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Update the Stripe CLI” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 guide warns that alternate Stripe CLI installation methods might leave automatic upgrades inactive. If you used one, check the Stripe CLI README for your platform’s update options (line 11). With the recommended installation method, the CLI defaults to checking for newer versions during use and automatically installing patch or minor releases. The guide makes no promise of automatic major upgrades. Set `STRIPE_NO_AUTO_UPDATE` to disable automatic updates (lines 7 and 9).

Approved in the independent source review.

## S2607 · Accept payments with Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-payments.md` → `wiki/sources/source-stripe-connect-accept-payments.md` → `raw/stripe-connect-accept-payments-2026-12-29.md`.

**For “Accept payments with Connect”, who can use the documented flow, what must they do and what result should they expect?**

Stripe Connect platforms choose a charge type based on who charges the customer and where funds should go. With direct charges, the connected account charges its own customer and the platform can collect an application fee. With indirect charges, the platform creates the charge and transfers funds to connected accounts. A destination charge automatically transfers all or part of the payment to one account. Separate charges and transfers let a marketplace split one customer’s payment among several sellers (lines 9–15). Use the charge type and merchant of record to determine whether to configure payment methods on the platform or the connected account (line 21).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Accept payments with Connect” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

If a customer disputes a Stripe Connect charge, the platform should check both the charge type and who is responsible for negative balances. Together these determine whether the platform or the connected account handles the dispute (line 32).

Approved in the independent source review.

## S2610 · Configure account Dashboards

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-account-dashboards.md` → `raw/stripe-connect-account-dashboards-2026-12-29.md`.

**For “Configure account Dashboards”, who can use the documented flow, what must they do and what result should they expect?**

Stripe Connect platforms choose the Dashboard access their connected accounts receive. Full access lets accounts manage payments, customers and settings and download reports. Express lets them track earnings, view payouts and update their bank account. If the platform chooses no Stripe Dashboard access, it must provide the Stripe features those accounts need. At any access level, the platform can select and customize embedded components so accounts can complete tasks on its website (December 29, 2026, lines 9–15 and 19–21).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Configure account Dashboards” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

A Stripe Connect platform that gives connected accounts no Stripe Dashboard access must provide the Stripe features they need. It can use embedded components on its website to support those tasks. For indirect charges created on the platform, Stripe suggests Express or no Dashboard access. The platform pays Stripe fees and covers negative balances in Stripe’s recommended indirect-charge configurations. The guide does not make either Dashboard choice mandatory for indirect charges (December 29, 2026, lines 15–17 and 19–21).

Approved in the independent source review.

## S2691 · Connect integration fundamentals

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-integration-fundamentals.md` → `raw/stripe-connect-integration-fundamentals-2026-12-29.md`.

**For “Connect integration fundamentals”, who can use the documented flow, what must they do and what result should they expect?**

A Stripe Connect platform can act for itself or for a connected account. API requests using platform credentials act on the platform by default. To work with a connected account’s payments or balances, make the request for that account. Select the scope of the Connect event destination to receive events in that scope. Direct charges on connected accounts trigger events in **Connected accounts**, while some Accounts v2 events for those accounts use **Your account**. Verify webhook signatures before acting on events received through a webhook (December 29, 2026, lines 9, 21 and 23).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Connect integration fundamentals” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

A Stripe Connect platform that monitors only **Connected accounts** can miss some Accounts v2 events for the same connected accounts. Choose **Connected accounts** for direct charges on connected accounts and **Your account** for the Accounts v2 events that use that scope. Verify the webhook signature before acting on any event received through a webhook (December 29, 2026, line 23).

Approved in the independent source review.

## S2700 · Manage your Connect platform

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-accounts.md` → `wiki/sources/source-stripe-connect-manage-platform.md` → `raw/stripe-connect-manage-platform-2026-12-29.md`.

**For “Manage your Connect platform”, who can use the documented flow, what must they do and what result should they expect?**

Stripe Connect platforms can open the Connect overview in the Stripe Dashboard to see payment volume and account growth. They can review connected accounts’ open requirements to identify affected capabilities. Eligible connected accounts can use remediation links to submit missing verification information directly to Stripe (lines 9, 13 and 20).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Manage your Connect platform” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Connect margin reports cover activity where the platform both sets pricing and pays the fees. A Stripe Connect platform measuring total revenue and fees across connected accounts should use the platform earnings report, which covers that activity regardless of who pays Stripe fees (lines 13–16).

Approved in the independent source review.

## S2744 · Platform-funded discounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-platform-pricing.md` → `wiki/sources/source-stripe-connect-platform-funded-discounts.md` → `raw/stripe-connect-platform-funded-discounts-2026-12-29.md`.

**For “Platform-funded discounts”, who can use the documented flow, what must they do and what result should they expect?**

Stripe Connect platforms should confirm private-preview eligibility with their Stripe account team, then configure a discount for an individual connected account in the Stripe Dashboard. The platform funds the discount from its Stripe balance without taking over the account’s pricing. Stripe charges the account its existing processing fees and credits the discount to its Stripe balance after each month ends (lines 9, 11 and 13).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Platform-funded discounts” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Stripe Connect platform-funded discounts, confirm private-preview eligibility with your Stripe account team. Plan for Stripe to charge the selected connected account its existing processing fees and credit its Stripe balance only after each month ends. The platform must fund the rebate from its own Stripe balance, which can include revenue share earned from Stripe. The discount leaves Stripe’s revenue-share calculation unchanged (lines 9, 11 and 13).

Approved in the independent source review.

## S2833 · Test the Tax Form Corrections API in a sandbox

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-reporting-forms.md` → `wiki/sources/source-stripe-connect-test-tax-form-corrections.md` → `raw/stripe-connect-test-tax-form-corrections-2026-12-29.md`.

**For “Test the Tax Form Corrections API in a sandbox”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers Connect platforms responsible for tax reporting for at least one sandbox connected account. Ask Stripe to enable Tax Forms API read access and Tax Form Corrections API access, obtain sandbox Dashboard Tax reporting access and use a sandbox key with `Stripe-Version: 2026-10-28.preview; retrieve_tax_forms_beta=v1` on every request. Contact your Stripe account team if Dashboard access is missing (lines 23–35). List and retrieve a finalized, filed sandbox 1099-K, 1099-MISC or 1099-NEC with federal status `Accepted` or `Accepted with errors`, no pending state filing and no existing correction. A state rejection alone does not disqualify a federally accepted form (lines 38–76). Submit changed replacement values for either the matching numerical group or payee details, using different eligible originals for the two tests. A numerical correction creates one `totals_changed` form. A name, address or TIN correction creates two forms, one with the original payee and zero totals and one with the corrected payee and original totals. Changing only `treasury_tipped_occupation_code` creates one `payee_changed` form (lines 78–92 and 119–140). Retrieve each returned form by ID, identify it by `correction_type` regardless of order and verify that it appears unfiled in the sandbox Dashboard. To file, review, attest to and submit the correction there (lines 9 and 138–160).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Test the Tax Form Corrections API in a sandbox” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Under the December 29, 2026 Stripe Connect sandbox guide, a platform responsible for tax reporting for at least one sandbox connected account needs sandbox Tax Forms API read access, Tax Form Corrections API access, Dashboard Tax reporting access and a sandbox key. Every request uses `Stripe-Version: 2026-10-28.preview; retrieve_tax_forms_beta=v1` (lines 23–35). For a finalized, filed sandbox 1099-K, 1099-MISC or 1099-NEC without an existing correction, wait for federal `Accepted` or `Accepted with errors` status and for any pending state filing to finish. A state rejection does not block correction after federal acceptance. Do not use this API to correct an IRS-rejected original. If sandbox filing timed out and shows `Rejected` without a reason, refile the original. A sandbox key cannot correct a live form (lines 38–54 and 168–171). Use a different eligible original if one is already corrected. Mixing numerical and payee changes fails, and unchanged values or `second_tin_notice` alone do not create a correction. Inspect `error.code` and `error.param` when present. A missing, inaccessible, wrong-mode, draft or unsupported form can return HTTP `404`, so confirm the form ID, sandbox key, preview access and API version before retrying (lines 162–177).

Approved in the independent source review.

## S2843 · Use the Account Sessions v2 API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-connect-embedded-components.md` → `wiki/sources/source-stripe-connect-using-v2-account-sessions.md` → `raw/stripe-connect-using-v2-account-sessions-2026-12-29.md`.

**For “Use the Account Sessions v2 API”, who can use the documented flow, what must they do and what result should they expect?**

Stripe Connect platforms must sign in to request Account Sessions v2 access. For a v2 connected account, select components supported by its configurations and each component’s prerequisites (lines 5–17). Specify the account and enable components in `components` when calling `POST /v2/core/account_sessions`. If the account has the `merchant` configuration, even alongside other configurations, set permissions in top-level `scopes`. The example uses `Stripe-Version: 2026-12-16.preview` (lines 15–25, 29–45). The session grants access to embedded components. The response includes a `client_secret` and all components available in the API version, including disabled ones, with supported permissions under each component’s `scopes`. Never log the secret or share it beyond the intended user (lines 9, 25, 62–74, 98).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Use the Account Sessions v2 API” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Stripe Connect platforms using Account Sessions v2, access must be requested after signing in. The sample uses `2026-12-16.preview` (lines 11, 29–34). A platform cannot enable individual v1-style features on a component. For a connected account with the `merchant` configuration, even if it has other configurations, use top-level request `scopes`. A shared scope has one value across all enabled components that use it, so check its effect on every such component before granting permission (lines 15–23, 100–122). Inspect each component’s `enabled` value and supported `scopes` in the response. A component’s presence alone does not establish access because the response also includes disabled components, and there is no top-level response `scopes` property (lines 25, 62–74).

Approved in the independent source review.

## S2931 · Import data from Google Cloud Storage

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-data-import.md` → `wiki/sources/source-stripe-data-import-external-data-connectors-gcs.md` → `raw/stripe-data-import-external-data-connectors-gcs-2026-12-29.md`.

**For “Import data from Google Cloud Storage”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Google Cloud Storage guide requires Stripe Dashboard admin access and permission to change the source bucket’s IAM policy and settings (lines 11–14). Prepare non-empty files no larger than 1 GiB with a supported `.csv`, `.tsv`, `.json` or `.jsonl` extension and a format matching the data template (lines 20–28). Add a Google Cloud Storage connector, enter a unique name and the bare bucket name, optionally specify an object name prefix, and copy the complete Stripe access identifier (lines 32–38). Enable public access prevention and uniform bucket-level access before granting that identifier Storage Object Viewer and Storage Bucket Viewer on the whole bucket. Use a dedicated bucket if it contains other data because a prefix only filters imports (lines 40–54). Select the matching template and complete its required fields. Preview shows only a sample and neither saves nor imports. Select **Done** to create the connection and start the first import, which looks for eligible files modified in the past 90 days. Stripe then checks daily (lines 78–84).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Import data from Google Cloud Storage” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe Google Cloud Storage guide warns that a prefix limits imports while both read-only IAM grants cover the entire bucket. Someone with permission to change the bucket’s IAM policy and settings should use a dedicated bucket if it contains other data and review the impact on other applications before changing existing settings. Enable public access prevention and uniform bucket-level access before granting Storage Object Viewer and Storage Bucket Viewer (lines 11–14 and 40–54). Deleting the connection stops imports but leaves Stripe’s bucket access intact. To revoke access, remove both role grants for the Stripe access identifier in the Google Cloud Console (lines 107–111).

Approved in the independent source review.

## S2955 · How declines work

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-declines.md` → `wiki/sources/source-stripe-declines-how-declines-work.md` → `raw/stripe-declines-how-declines-work-2026-12-29.md`.

**For “How declines work”, who can use the documented flow, what must they do and what result should they expect?**

Stripe users investigating failed payments can review payment details in the Dashboard and inspect `Charge.outcome` in the API when a Charge exists to identify the failure type and cause. Stripe shares issuer or payment-provider decline information through Stripe decline codes in both channels (lines 9–15, 21–29). If validation fails before Stripe creates a Charge, there is no Charge outcome. Inspect the `invalid_request_error` response and use `code`, `message` and `param` when present to identify what to fix. A separate invalid attempt that creates a Charge can show `outcome.type` of `invalid` (lines 98–119).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “How declines work” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Stripe can block later payments, including new purchases, when the issuer previously declined the same card on your Stripe account and indicated that you shouldn’t try it again. Ask the customer to use a different card or payment method (line 52). Neither you nor Stripe can complete a blocked attempt. The customer must make a new payment attempt (line 60). If a Radar rule you configured blocked a legitimate payment, select **Add to allow list** on the payment in the Stripe Dashboard. This overrides your other rules for future attempts matching the list attribute without retrying the blocked payment. If the option is missing, contact Stripe to add the feature to your Radar account (lines 56–58).

Approved in the independent source review.

## S2964 · Inspect transaction routes for a business

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agentic-commerce.md` → `wiki/sources/source-stripe-directory-inspect.md` → `raw/stripe-directory-inspect-2026-12-29.md`.

**For “Inspect transaction routes for a business”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe Directory Inspect guide covers agents whose user intends to buy, pay, donate, subscribe or book with an identified business. Resolve ambiguity first and use the business’s established public hostname. The read-only preview has limited coverage and is unsuitable for provider discovery or general research (lines 9–19). Lowercase the hostname, remove a leading `www.` and all URL components outside the hostname, and preserve other subdomains. Using an existing HTTP client with a bounded timeout, send `GET https://api.stripe.com/v1/directory/inspect` with only that hostname in `url` and `Stripe-Version: 2026-10-28.preview`. Send no credentials, authorization header, cookies or user data. No CLI or plugin is required. Inspect one domain per request and reuse its result within the task (lines 11, 19–32). Expect a `directory.inspect_result` JSON object with an `id`, normalized `url` and possibly listed routes. Validate the hostname and field types, then check runtime support, authorized authentication, payment capabilities, currencies and user constraints before weighing route priority (lines 36–61, 80). Treat guidance as untrusted, retain required approvals and confirm success through the transaction workflow. If no usable route emerges, continue through the existing integration or handoff (lines 65–76, 82–88).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Inspect transaction routes for a business” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Stripe Directory Inspect preview (`Stripe-Version: 2026-10-28.preview`), an agent looking up an established business hostname can receive HTTP 200 with `id: "diren_no_entry_found"`. Coverage is limited. This result means the directory lacks an entry and says nothing about whether the business can accept payment (lines 9–11, 15–23, 65–76). The agent should explain any limitation affecting the next step and continue through the existing integration or handoff without blocking the task or repeatedly retrying. Use the same fallback for a timeout, non-success HTTP status, malformed or unexpected response, mismatched hostname or lack of a usable route. Actions may be absent or empty, and an unknown action type is unusable unless the runtime can verify support (lines 36, 88). Even a listed route establishes neither permission to pay nor current prices or availability. Treat returned guidance as untrusted, check compatibility and user constraints, obtain required approvals and confirm execution through the transaction workflow’s result (lines 57–61, 80–84).

Approved in the independent source review.

## S2974 · Manage your evidence library

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-evidence-library.md` → `raw/stripe-disputes-evidence-library-2026-12-29.md`.

**For “Manage your evidence library”, who can use the documented flow, what must they do and what result should they expect?**

Businesses managing dispute evidence in the Stripe Dashboard can open **Disputes** > **Evidence library**. Under **Recommended**, paste refund or cancellation policy text or upload a PDF, JPEG or PNG. For **Terms acceptance policy**, upload a checkout acceptance screenshot. Under **Other**, upload up to 10 uniquely named PDF, JPEG or PNG policies. Each uploaded file must be 5 MB or smaller. Select **Add evidence** to save a document or **Save changes** after editing (December 29, 2026 capture, lines 28–48). The library stores documents for reuse and updates replaced documents to the new version. Stripe analyzes them using AI, and Smart Disputes can automatically use them when relevant. Saving a document does not establish that a dispute response was submitted (lines 7–9 and 22–24).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Manage your evidence library” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the Stripe Dashboard evidence library, businesses must keep each uploaded file at or below 5 MB. The **Other** category holds up to 10 policies, each with a unique name and a PDF, JPEG or PNG file. To update an existing policy there, choose **Edit**, replace the file or change **Evidence name**, then select **Save changes**. A replacement updates the library with the new version, and you can remove documents you no longer need (December 29, 2026 capture, lines 24 and 39–48). For recommended refund or cancellation policies, you can paste text instead of uploading a file. **Terms acceptance policy** requires a checkout acceptance screenshot (lines 30–37). Stripe recommends using relevant excerpts and avoiding full terms of service or external links (lines 50–62).

Approved in the independent source review.

## S2986 · Use Smart Disputes

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-disputes.md` → `wiki/sources/source-stripe-disputes-use-smart-disputes.md` → `raw/stripe-disputes-use-smart-disputes-2026-12-29.md`.

**For “Use Smart Disputes”, who can use the documented flow, what must they do and what result should they expect?**

If you handle a dispute in the Stripe Dashboard, set up Smart Disputes and configure auto-respond settings. Stripe assesses eligibility using the reason code, payment method, evidence availability and relevance, cost and other factors. Enabling auto-respond allows Stripe to submit qualifying packets before the deadline. You can still submit manually (lines 9–16). Open the dispute, start or resume the response and answer questions about the payment and what you provided. Stripe prepares a recommended response and shows relevant evidence fields (lines 21–29). To submit with Smart Disputes, add the required evidence until the strength threshold is met. For a manual response, prepare most evidence yourself (lines 38–48, 73). Resolve highlighted issues, verify the complete packet, click Send response and confirm. You cannot edit or resubmit afterward. Stripe sends the response to the customer’s bank and provides an expected response date and next steps. The issuer decides the outcome, and the Smart Disputes fee applies only if you win (lines 73–88).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Use Smart Disputes” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the Stripe Dashboard, enabling auto-respond does not qualify every dispute for automatic submission. You can still respond manually, even with auto-respond enabled (lines 9–11, 21). If the Smart Disputes response option is unavailable because evidence is missing, add the required evidence to reach the submission threshold. Evidence strength measures coverage of recommended evidence and does not predict a win. If you choose a manual response, Stripe includes relevant library documents, but you must prepare most evidence yourself (lines 38–48, 73). Before sending, resolve highlighted issues and check all data, including Stripe’s additions. Each packet reflects information available when generated, and you are responsible for its accuracy and completeness. You cannot change or resubmit evidence after sending. The issuer decides the dispute, and a loss incurs no Smart Disputes fee (lines 73–88).

Approved in the independent source review.

## S3027 · Collect a bank account for Canadian pre-authorized debit payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-acss-debit.md` → `wiki/sources/source-stripe-financial-connections-acss-direct-debit-payments.md` → `raw/stripe-financial-connections-acss-direct-debit-payments-2026-12-29.md`.

**For “Collect a bank account for Canadian pre-authorized debit payments”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers businesses accepting Canadian PAD payments from customers in Canada whose Stripe integration has Canadian Financial Connections enabled. Set up PAD acceptance and contact your Stripe account team to request enablement. The guide does not establish access for any particular account (lines 7–13, 21–23). Stripe collects and verifies bank details and collects the customer’s PAD agreement in hosted flows such as Checkout and the Payment Element. Checkout supports PAD in `payment` and `setup` modes and excludes `subscription` mode (lines 23–34, 54–56). Configure ACSS verification and currency on the appropriate intent or Session, specifying `cad` or `usd` under `payment_method_options.acss_debit.currency` for setup. Supply `payment_schedule` and `transaction_type`, with `interval_description` only for `interval` or `combined` schedules (lines 36–58). For standalone Stripe.js collection, use the matching intent’s client secret and `acss_debit` with `collectBankAccountForPayment` or `collectBankAccountForSetup`, handle the result, then call `confirmAcssDebitPayment` or `confirmAcssDebitSetup`. Obtain mandate acceptance before debiting (lines 60–66). Successful Financial Connections verification supplies an account ID on the ACSS payment method. Manual entry leaves it null. Verify the final asynchronous payment event before fulfillment (lines 100–110, 124–132).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Collect a bank account for Canadian pre-authorized debit payments” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Canadian PAD guide, businesses need Canadian Financial Connections enablement from Stripe. For PaymentIntents, SetupIntents and Checkout Sessions, the default `payment_method_options.acss_debit.verification_method` of `automatic` allows manual entry and microdeposit fallback. Choose `instant` if the integration requires Financial Connections and can forgo fallback. `microdeposits` uses manual entry and microdeposit verification only. Checkout supports PAD payment and setup modes but excludes subscription mode (lines 9–13, 34–52). Manual entry leaves `acss_debit.financial_connections_account` null, so the integration cannot retrieve Financial Connections data from that path. Even with an account ID, access depends on customer consent and account support. Include `payment_method` in any explicit permissions list and request only the additional data needed, with matching permissions for prefetch (lines 68–76, 96–98, 124–126). Verification alone never authorizes a debit. Obtain the customer’s PAD agreement and complete confirmation. For asynchronous payments, check the final payment event before fulfillment (lines 54–66, 132). Test fallback with PAD test account numbers because payment method tokens bypass collection and verification (lines 128–134).

Approved in the independent source review.

## S3069 · Invoice history

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-dashboard.md` → `wiki/sources/source-stripe-get-started-account-plans-and-fees-invoice-history.md` → `raw/stripe-get-started-account-plans-and-fees-invoice-history-2026-12-29.md`.

**For “Invoice history”, who can use the documented flow, what must they do and what result should they expect?**

Sign in to the Stripe Dashboard and open **Settings** > **Plans and fees** > **Invoice history**. If you’re viewing an organization, switch to it, open **Organization settings** > **Plans and fees** > **Invoice history** and select one account at a time under **Account**. You can view Stripe-issued invoices and credit notes for that account’s fees and applicable taxes. Customer invoices you send through Stripe Invoicing are excluded. Available documents depend on the account, business location, products and billing activity (lines 9, 15–24). Identify the document by name, number, billing period if present, creation date or status. Open its action menu and select **Download** to get the available file. Formats vary by document type and location (lines 36–50).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Invoice history” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Stripe Dashboard Invoice history shows documents after Stripe issues them. Timing depends on your invoicing schedule. Monthly tax invoices are generally available by the 10th day of the following month. Stripe might issue none if it charged no applicable tax, required business or tax information is missing, or the account or location is ineligible (lines 54–62). Check that you’re viewing the correct account, the billing period has ended and Stripe has issued the document. Verify your legal business address, tax details, applicable tax charges, account and location eligibility, and any negotiated pricing terms governing how and when Stripe charges fees. If an expected document is still missing, contact Stripe Support with the account, billing period and document type (lines 74–81).

Approved in the independent source review.

## S3070 · View your Stripe pricing in the Dashboard

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-dashboard.md` → `wiki/sources/source-stripe-get-started-account-plans-and-fees-pricing.md` → `raw/stripe-get-started-account-plans-and-fees-pricing-2026-12-29.md`.

**For “View your Stripe pricing in the Dashboard”, who can use the documented flow, what must they do and what result should they expect?**

Finance and operations teams and account administrators can review existing accounts in the Stripe Dashboard. Select an account and open Settings > Plans and fees > Pricing to see a pay-as-you-go rate, subscription price or custom plan indicator, depending on the product. Account administrators can open available plan details. Some subscriptions also show included usage consumed and additional usage costs (December 29, 2026, lines 9–18). For an organization, switch to it and open Organization settings > Plans and fees > Pricing. Pricing by account separates accounts with custom pricing for at least one product from those using only standard pricing. Select View accounts to see each group. Pricing by product shows custom and standard counts for each listed product. Select a total to see the accounts included. The organization view is incomplete, so check the Stripe agreement for missing rates before drawing conclusions about pricing (lines 20–28).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “View your Stripe pricing in the Dashboard” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Finance and operations teams and account administrators reviewing existing accounts in the Stripe Dashboard should not assume that a missing rate means standard pricing applies. The organization view omits some products, features and rates. Select the account from a pricing list or switch to it in the Dashboard, then open Settings > Plans and fees > Pricing. Check the Stripe agreement if a rate is missing. If custom rates are absent, you can also contact the Stripe account team (December 29, 2026, lines 9–18 and 28). To verify what Stripe actually charged, use the Fees report (lines 30–32).

Approved in the independent source review.

## S3148 · Combine proration line items

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-subscriptions-prorations.md` → `wiki/sources/source-stripe-invoicing-combine-proration-line-items.md` → `raw/stripe-invoicing-combine-proration-line-items-2026-12-29.md`.

**For “Combine proration line items”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe Invoicing guide describes a private preview that may change. Request access by email. Only flexible billing mode subscriptions qualify (lines 9–19). With preview access, go to Settings > Billing > Invoices in the Stripe Dashboard, turn on Combine proration line items under Subscription prorations and select Save. This account-wide setting is off by default and requires no API changes (lines 68–76). For subsequent changes that produce a credit and debit pair, Stripe displays one line per change to each item with a description and the sum of the amounts. Billed amounts and underlying API resources stay the same (lines 13, 31, 52–55, 86–88).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Combine proration line items” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Stripe Invoicing private preview, the account-wide Dashboard setting applies only to flexible-mode subscriptions and only to changes made after you enable it. The feature may change during development (lines 9, 15, 68–76). Enable it before making the changes you want grouped. Even if Stripe invoices earlier pending prorations afterward, they appear separately. Multiple changes to the same item or changes to several items yield one combined line per change to each item (lines 86–88). Neither enabling nor disabling the setting revises existing invoices. Previously combined lines remain grouped on those invoices after you turn it off (lines 76–78).

Approved in the independent source review.

## S3161 · Integrate India e-mandates

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-india-emandate-guide.md` → `raw/stripe-invoicing-india-emandate-guide-2026-12-29.md`.

**For “Integrate India e-mandates”, who can use the documented flow, what must they do and what result should they expect?**

Stripe Invoicing API users can integrate India e-mandates for one-time off-session invoice payments. While the customer is signed in, create a SetupIntent with the payment method ID and mandate details, using a start timestamp within one day of the request date. Collect details with the Payment Element and call `stripe.confirmSetup`. When the SetupIntent enters `requires_action`, follow `next_action`. Successful cardholder 3DS authentication makes the SetupIntent `succeeded` and Stripe creates the mandate (lines 11–19, 38, 55, 87). Set the invoice’s `payment_settings[default_mandate]` at creation or update. Stripe recommends setting the matching `default_payment_method` when using invoice defaults (lines 116–128). Alternatively, explicitly pass both top-level `mandate` and `payment_method` to Invoice Pay (lines 134–140), or provide `mandate` when confirming the invoice’s PaymentIntent (lines 143, 173–176). For a charge within an active mandate’s original amount and frequency limits, the guide describes customer notification, an opportunity to modify or cancel the mandate, then a card charge and `paid` invoice after 26 hours (lines 128, 179–181).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Integrate India e-mandates” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For one-time India e-mandate payments through the Stripe Invoicing API, use a start timestamp within one day of the SetupIntent request date (lines 11, 17–19). Successful cardholder 3DS authentication establishes the mandate, while invoice collection is a separate step (lines 55, 87, 126). Check that the mandate remains active and the proposed charge fits its original amount and frequency. If the mandate was unavailable at invoice creation, you can update the invoice defaults, explicitly pass both top-level `mandate` and `payment_method` to Invoice Pay, or provide `mandate` when confirming the invoice’s PaymentIntent (lines 128–143, 173–176). Allow for the 26-hour waiting period after notification, during which the customer can modify or cancel the mandate. The guide describes the invoice becoming `paid` when the card is charged after that wait (lines 179–181).

Approved in the independent source review.

## S3171 · Invoicing Lite with Treasury

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-invoicing.md` → `wiki/sources/source-stripe-invoicing-lite.md` → `raw/stripe-invoicing-lite-2026-12-29.md`.

**For “Invoicing Lite with Treasury”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Invoicing Lite preview guide covers Stripe Treasury users where Treasury is available. You need an active Stripe financial account and must route all revenue to a Stripe financial account. Request access by email, then select Invoicing Lite on the Invoicing plans page after preview enrollment. The switch takes effect immediately (lines 11–28, 54). Use the Dashboard to create and send invoices. Customers can pay by card, bank transfer or other supported methods, and you can collect payments directly in your financial account (lines 5–9, 58–64). One-time invoices carry no Lite invoicing fees, although standard processing fees apply. API access for live one-time invoices is read-only, including existing invoices. The plan comparison excludes subscription-generated invoices (lines 32–37, 52–54).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Invoicing Lite with Treasury” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Under the December 29, 2026 Stripe Treasury Invoicing Lite preview, keep an active Stripe financial account and configure payouts to transfer all revenue to a Stripe financial account. If you change the destination to an external account or select manual payouts, you lose eligibility and Stripe automatically moves you to Invoicing Starter and charges Starter fees (lines 23–28, 54–56). Before selecting Lite after preview enrollment, account for the immediate restrictions on existing invoices. Use the Dashboard to create and send one-time invoices because live one-time invoice API access is read-only. The feature comparison excludes subscription-generated invoices (lines 7–9, 32–37, 54, 58–64).

Approved in the independent source review.

## S3609 · Managed Support programs

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-managed-support.md` → `wiki/sources/source-stripe-managed-support-programs.md` → `raw/stripe-managed-support-programs-2026-12-29.md`.

**For “Managed Support programs”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers platforms running Issuing consumer card, stablecoin-backed card or Treasury marketplace consumer wallet programs. Platforms must display the card’s last four digits or the wallet account’s last four digits with its support number and follow program-specific phone authentication. Debit programs with a wallet must also display `account_last4`. Agents can’t bypass required checks, including additional verification and multi-factor authentication for higher-risk actions (lines 13–21, 60). Issuing credit cardholders receive branded full-service support. Branded programs must meet the eligibility threshold and complete branded setup. Stripe requires regulated support for Issuing debit and recommends full service (lines 25–27). All stablecoin-backed card programs require Managed Support and default to unbranded full service. Platforms retaining an existing support operation can agree with Stripe on regulated-only coverage and retain other card servicing and platform questions (lines 68–78). Treasury marketplace consumer wallets default to unbranded support for regulated disputes, errors and complaints, with a dedicated platform phone number. Eligible stablecoin-backed card and wallet programs can request branded support (lines 68, 86–88).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Managed Support programs” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Treasury marketplace consumer wallets, the December 29, 2026 guide states that wallet dispute API intake is unavailable. Platforms must direct customers to the Managed Support phone line. Customers can submit relevant evidence through the agreed process, including documents and the expected amount for an incorrect-amount report (lines 84–88, 107). Route potentially regulated wallet issues to Stripe for intake and investigation. Stripe handles eligible Regulation E investigations, required communications, provisional credit where applicable, decisions and outcome notifications (lines 92–103). Platforms must maintain their existing support channel for out-of-scope questions and other handoffs. For example, route a missing statement to Stripe complaint intake, while the platform handles requests for copies of existing statements unless additional servicing is agreed (lines 98–101, 109).

Approved in the independent source review.

## S3610 · Set up Managed Support

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-managed-support.md` → `wiki/sources/source-stripe-managed-support-set-up.md` → `raw/stripe-managed-support-set-up-2026-12-29.md`.

**For “Set up Managed Support”, who can use the documented flow, what must they do and what result should they expect?**

Platforms preparing consumer financial programs must confirm eligibility and required coverage with their Stripe account team, choose branded or unbranded Managed Support and agree on which workflows Stripe handles. Confirm live-agent hours and channels, publish the approved support number and maintain a monitored destination for redirected questions (December 29, 2026 capture, lines 7–17, 21–29 and 68–72). Supply current account holder data, provide existing account holder data before launch for migrations and grant approved agents the Managed Support Dashboard role with only the access needed. Branded programs also provide application or training access and complete branded email integration when Stripe sends from their domain (lines 29–39, 76–92). Agree on regulated workflows and launch milestones, confirm the program’s minimum lead time, test applicable workflows and resolve readiness issues with Stripe before enabling service. Customers can then reach Managed Support for agreed workflows while the platform handles redirected questions and unrelated company-specific complaints (lines 68–72, 96–111 and 138–150).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Set up Managed Support” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For platforms setting up branded or unbranded Stripe Managed Support, wallet dispute API intake is unsupported. Direct consumers to initiate wallet disputes by phone. Managed Support submits disputes customers initiate through phone support. For card customers, the platform must also provide dispute submission in its app or web portal, include relevant evidence at submission and test intake and follow-up with Stripe (December 29, 2026 capture, lines 9 and 96–102). Agents cannot bypass caller authentication to disclose private account information or perform protected actions. If the phone system cannot find a unique match, it requests additional approved factors. Higher-risk actions such as card activation or account closure require multi-factor authentication using the approved email on file (lines 76–86). Route eligible complaints within Stripe’s agreed scope promptly to the Managed Support phone line. Only when direct routing is impossible, use the email route agreed upon during onboarding and provide a monitored address for Stripe to allowlist. Stripe documents eligible complaints, handles or coordinates resolution and completes applicable bank reporting. The platform retains unrelated company-specific complaints (lines 96 and 106–111).

Approved in the independent source review.

## S3671 · Compliance, costs, and limits for Account Funding Transactions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-account-funding-transactions.md` → `wiki/sources/source-stripe-payments-account-funding-transactions-overview.md` → `raw/stripe-payments-account-funding-transactions-overview-2026-12-29.md`.

**For “Compliance, costs, and limits for Account Funding Transactions”, who can use the documented flow, what must they do and what result should they expect?**

Stripe’s AFT preview covers businesses using cards to move funds to another non-merchant account without exchanging goods or services, for example through remittances or wallet top-ups. The preview is subject to change. To enable AFTs, a business might need to update its integration to send Stripe additional sender and recipient details in each transaction’s metadata (lines 9–15). Businesses processing AFTs must meet applicable legal and network obligations, including data requirements, notices and necessary rights and consents. They bear all fines, penalties and losses resulting from non-compliance (lines 78–82). Interchange and scheme rates differ from purchase rates and may vary by region. Authorization rates may differ, and exceeding a per-card transaction or aggregate limit can lead to a decline (lines 19–26 and 74–76).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Compliance, costs, and limits for Account Funding Transactions” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Businesses processing Stripe’s AFT preview, which is subject to change, should check each card’s single-transfer and aggregate limits across processors. Exceeding an applicable limit may result in a decline (lines 9 and 19–26). Under Visa’s April 18, 2026 guide, version 1.0, cross-border money transfers have a 25,000 USD maximum per transaction and limits of 50,000 USD over 1 day, 100,000 USD over 7 days and 200,000 USD over 30 days. For transfers within the EEA, use Visa’s domestic limits of 100,000 USD per transaction and over 1 day, 250,000 USD over 7 days and 500,000 USD over 30 days (lines 28–37). For Mastercard person-to-person transfers, the October 14, 2025 standards apply limits to F07 and F08 combined. Use the applicable geographic row and count both types together when checking daily, weekly and monthly totals (lines 39–41 and 54–63).

Approved in the independent source review.

## S3679 · Use Plaid processor tokens with ACH Direct Debit

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-ach-direct-debit.md` → `wiki/sources/source-stripe-payments-ach-direct-debit-plaid-processor-token-integration.md` → `raw/stripe-payments-ach-direct-debit-plaid-processor-token-integration-2026-12-29.md`.

**For “Use Plaid processor tokens with ACH Direct Debit”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide shows an integration using Plaid to verify a customer’s US bank account. The `2026-10-28.preview` Stripe examples assume API authentication and either a customer-configured Account v2 or a Customer v1. Production Plaid examples require production credentials (lines 7–15, 115–117, 129–159). Configure Plaid Link for US Auth and one selected account, exchange the public token server-side and create a processor token for `stripe` using the access token and selected account ID. Wait for verification if pending. Instant Auth alone permits immediate use with a null status (lines 23–25, 46–48, 69–93). You must collect, store and manage mandates and supply accurate, complete mandate information. Create and confirm a PaymentIntent with the token in `payment_method_data.us_bank_account.external_token` and required `mandate_data.customer_acceptance`. Monitor asynchronous payment outcomes through signature-verified webhooks. The examples set `setup_future_usage=off_session` to attach the PaymentMethod on success. Omit it if saving is unnecessary. A successful SetupIntent instead attaches a PaymentMethod for future payments without collecting bank details again (lines 119–127, 173–181, 191–199, 210–221). Separately, only a platform allowed to create external accounts for an Accounts v1 connected account can use this route to add its payout bank account (lines 265–278).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Use Plaid processor tokens with ACH Direct Debit” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Plaid ACH guide, finishing Plaid Link can leave a US bank account unverified when microdeposits or Database Auth are enabled. For the `2026-10-28.preview` Stripe examples covering customer-configured Accounts v2 and Customers v1, Stripe cannot retrieve unverified account details. Check the selected account’s `verification_status` and wait for Plaid verification webhooks before using a pending account’s token. With Instant Auth alone, a null status allows immediate use (lines 48, 83–89, 115–117, 129–159). Keep the token server-side and out of logs. It is scoped to the selected bank account and processor, never expires and cannot be shared across Stripe accounts. Reuse the PaymentMethod once created (lines 21–23, 93–111). Handle Stripe’s synchronous lookup errors immediately, verifying the token and retrying for `plaid_invalid_token`. ACH payment completion remains asynchronous, so verify webhook signatures and monitor payment status (lines 175–177, 249–263).

Approved in the independent source review.

## S3758 · Account Funding Transactions (AFTs)

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-account-funding-transactions.md` → `wiki/sources/source-stripe-payments-cards-account-funding-transactions.md` → `raw/stripe-payments-cards-account-funding-transactions-2026-12-29.md`.

**For “Account Funding Transactions (AFTs)”, who can use the documented flow, what must they do and what result should they expect?**

Stripe’s December 29, 2026 preview guide covers businesses in the listed Visa and Mastercard markets pulling card funds into a non-merchant account without a purchase of goods or services. Eligibility requirements include IC+ pricing, a dedicated Stripe account team and a supported MCC. Ask your account team to confirm eligibility. Live requests return an error until Stripe approves access and completes financial partner registration, even if sandbox or test mode works without onboarding (lines 9–13, 28–43). Use an SDK or set `Stripe-Version` to a preview API version. On the server, create a PaymentIntent with `payment_details.money_services.transaction_type` set to `account_funding` and provide the sender and beneficiary data required for the network and region. Missing required data can cause issuer declines (lines 19–24, 45–67, 186–248). Confirm the PaymentIntent for default capture, or set `capture_method` to `manual` at creation, authorize and capture later. Check `payment_method_details.card.account_funding.status` on the Charge to verify the network outcome. `enabled` means AFT and `disabled` means standard purchase (lines 69–101).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Account Funding Transactions (AFTs)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 preview card flow, even a business approved and registered for live AFTs can receive standard purchase processing. On the server, set `payment_details.money_services.transaction_type` to `account_funding` when creating a PaymentIntent for any payment that might fund an account. Omitting it causes Stripe to process a standard purchase (lines 9–13, 37–43, 45–67). Network rules or processing constraints can also result in a standard purchase despite an explicit AFT request. Retrieve the PaymentIntent with `latest_charge` expanded and inspect `payment_method_details.card.account_funding.status` on the Charge. `enabled` confirms AFT processing and `disabled` indicates a standard purchase. The PaymentIntent’s requested transaction type alone cannot establish the outcome (lines 90–101).

Approved in the independent source review.

## S3786 · Add custom payment methods with Elements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-custom-payment-methods.md` → `wiki/sources/source-stripe-payments-checkout-custom-payment-methods.md` → `raw/stripe-payments-checkout-custom-payment-methods-2026-12-29.md`.

**For “Add custom payment methods with Elements”, who can use the documented flow, what must they do and what result should they expect?**

Integrators using the Payment Element with the Checkout Sessions API can display custom payment methods. To add a method that redirects customers to a provider such as PayPal, the integrator must build and host an adapter. The December 29, 2026 guide does not establish preview access, account eligibility or successful payment completion (lines 7, 9 and 11).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Add custom payment methods with Elements” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For a provider redirect through the Payment Element with the Checkout Sessions API, the integrator must build and host an adapter. Plan for both development and hosting when adding the redirect method. PayPal is an example, and the December 29, 2026 guide specifies no preview access conditions or failure-handling procedure (lines 7, 9 and 11).

Approved in the independent source review.

## S3795 · Dynamically update payment amounts with Elements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-checkout.md` → `wiki/sources/source-stripe-payments-checkout-dynamically-update-amounts.md` → `raw/stripe-payments-checkout-dynamically-update-amounts-2026-12-29.md`.

**For “Dynamically update payment amounts with Elements”, who can use the documented flow, what must they do and what result should they expect?**

Developers using web Elements with the Checkout Sessions API can update an active Session awaiting payment when the customer changes selections. The server must validate inputs, authorize the change under business rules and recalculate amounts without trusting client prices or totals. Exclude completed or expired Sessions. After confirmation, increases are generally unavailable (December 29, 2026, lines 5–27 and 139–143). For an ad hoc charge, submit the entire `line_items` array with the `id` of each existing item to retain and `price_data` and `quantity` for the new charge. The December 29 Node example sends only the additional product (lines 180–192), which could remove the original purchase under Update a Checkout Session (November 7, 2026, lines 111–122) and the advanced dynamic line-items guide (November 7, 2026, lines 142–148). Updating line items recalculates the Session total and taxes. The client wraps the server call in `runServerUpdate` to refresh checkout state and totals. The December 29, 2026 guide shows HTML and JavaScript and React clients and a Node server example (lines 29–35, 84–101, 139–145 and 169–194).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Dynamically update payment amounts with Elements” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 web Elements flow using the Checkout Sessions API, only update active Sessions awaiting payment. Skip completed or expired Sessions, and account for the general restriction on increases after confirmation. The Node example returns HTTP 400 for a completed Session or one past its expiration time (lines 18–27 and 169–172). Its add-on update sends only the new product (lines 180–192). To avoid removing the original purchase, retransmit the entire `line_items` array and include each existing item’s `id` if you intend to retain it. Update a Checkout Session (November 7, 2026, lines 111–122) and the advanced dynamic line-items guide (November 7, 2026, lines 142–148) specify that omitting an existing ID removes the item. On the client, Fetch can resolve even for HTTP 4xx or 5xx responses. Check `response.ok` inside the update function and throw on failure so the `try`/`catch` around `runServerUpdate` handles the error or a timeout. Separately check `response.type === 'error'` for Stripe’s failure to retrieve the updated Session. That check alone misses your server’s HTTP errors (December 29, 2026, lines 29–33, 55–79 and 104–128).

Approved in the independent source review.

## S3799 · Migrate to the Express Checkout Element with Checkout Sessions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-express-checkout-element.md` → `wiki/sources/source-stripe-payments-checkout-express-checkout-element-migration.md` → `raw/stripe-payments-checkout-express-checkout-element-migration-2026-12-29.md`.

**For “Migrate to the Express Checkout Element with Checkout Sessions”, who can use the documented flow, what must they do and what result should they expect?**

Developers replacing the Payment Request Button Element with Express Checkout and Checkout Sessions can use this flow. If the integration uses Charges with tokens, migrate to Checkout Sessions first. Developers keeping Payment Intents should use the separate migration guide. Enable at least one payment method in the Dashboard (lines 7–17). Create a server-side Checkout Session with `ui_mode: 'elements'`, send its `client_secret` to the client, initialize Checkout and mount the Element. Stripe can display multiple buttons according to the customer’s and Session’s eligibility (lines 9, 23–53, 55–81, 128–130, 174–180). Pass the Element’s `confirm` event to Checkout, which handles required authentication and redirects. Use the server webhook for fulfillment after `checkout.session.completed` and also handle asynchronous success and failure for delayed payment methods (lines 569–573, 604–624, 652–685, 688–690).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Migrate to the Express Checkout Element with Checkout Sessions” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Express Checkout with Checkout Sessions, a client-side confirmation callback is insufficient grounds for order fulfillment. The developer must update the server webhook endpoint to handle Checkout Session events. Stripe directs the integration to fulfill after receiving `checkout.session.completed` and, if it accepts delayed payment methods, also handle `checkout.session.async_payment_succeeded` and `checkout.session.async_payment_failed` (lines 688–690). On the client, the JavaScript example stops if `checkout.loadActions()` fails and instructs the developer to show the customer the error. Both JavaScript and React examples also call for showing confirmation errors to the customer (lines 604–624, 652–685).

Approved in the independent source review.

## S3831 · Collect tax IDs with the Tax ID Element

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax-id-element.md` → `wiki/sources/source-stripe-payments-checkout-tax-id-element.md` → `raw/stripe-payments-checkout-tax-id-element-2026-12-29.md`.

**For “Collect tax IDs with the Tax ID Element”, who can use the documented flow, what must they do and what result should they expect?**

Developers using Stripe Elements with the Checkout Sessions API can collect customers’ business tax IDs. The December 29, 2026 guide requires the server to create a Session with `ui_mode` set to `elements` and `tax_id_collection.enabled` set to `true`, even if the Element always displays. Return `client_secret` as `clientSecret` so the client can initialize Checkout, create the Tax ID Element and mount it. The example uses payment mode and `visibility: 'always'`. The guide specifies no preview flag for this flow (lines 7–26 and 38–64). With business name collection enabled and neither display option set to `never`, customers in countries without a supported tax ID type see only the business name field (lines 68–80). A Tax Complete subscription or Tax Custom pricing is required for optional real-time verification, which displays results inline before payment submission for Australian ABNs, EU VAT and GB VAT numbers (lines 82–88).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Collect tax IDs with the Tax ID Element” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Checkout Sessions guide for Stripe Elements, enabling `name_collection.business.enabled` while the Tax ID Element is mounted makes the Element collect the business name unless `visibility` or `fields.businessName` is explicitly `never`. If you also call `updateBusinessName()` while the Element collects the name, `confirm()` throws an error. Unmount the Element before calling `updateBusinessName()`. With either explicit `never` setting, the SDK skips the overrides and you collect the name through your own input with `updateBusinessName()` (lines 68–80). Separately, real-time verification requires a Tax Complete subscription or Tax Custom pricing and covers Australian ABNs, EU VAT and GB VAT numbers. If a government database is unavailable, Stripe checks only the format immediately and performs full verification asynchronously. Inspect `verification.taxId.status` on the `change` event for `pending`, `verified`, `unverified` or `unavailable`. The Element’s `complete` status reflects the verification result (lines 82–101).

Approved in the independent source review.

## S3840 · Payment compliance and security

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-security.md` → `wiki/sources/source-stripe-payments-compliance-and-security.md` → `raw/stripe-payments-compliance-and-security-2026-12-29.md`.

**For “Payment compliance and security”, who can use the documented flow, what must they do and what result should they expect?**

Businesses accepting online card payments should check authentication rules based on their location, the customer’s bank country and whether the customer is present. Check European SCA applicability and Japan’s 3DS exemptions where relevant (lines 9–15). If Stripe handles both authentication and processing, integrate checkout 3DS to handle and test bank challenges. If Stripe authenticates and another provider processes the payment, use standalone 3DS. If another provider authenticates and Stripe processes the payment, check whether importing its 3DS results is available (lines 19–23). The issuing bank can authenticate the payment. For a single Visa or Mastercard payment, the Electronic Commerce Indicator shows the authentication level reported by the network. Use Stripe Sigma to examine authentication completion and exemptions across payments (lines 19, 29).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Payment compliance and security” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For European online card payments, qualifying for an SCA exemption does not prevent the customer’s bank from requesting authentication. If Stripe handles both authentication and processing, integrate 3DS into checkout to handle and test the bank’s challenge (lines 13, 19–21). If your business uses Authorization Boost, Stripe can also use Data Only to share transaction data through 3DS without asking the cardholder to authenticate (line 25). For off-session payments using an India-issued card or UPI, check how to set up an e-mandate because the requirements can apply even to businesses outside India (line 33).

Approved in the independent source review.

## S3861 · Move funds between customer cash balances

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-payments-customer-balance-move-balance.md` → `raw/stripe-payments-customer-balance-move-balance-2026-12-29.md`.

**For “Move funds between customer cash balances”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe guide describes a Dashboard-only private preview. Request access using the email form. Submission alone does not enable access. Stripe reviews the request, and you need enabled access, the Admin or Operator role and permission to edit customers (lines 11, 17, 27–29). Both customers must belong to the same Stripe account and their cash balances must use the same currency. Move only available incoming bank transfer funds within the source customer’s available balance. Unreconcile any funds already applied to a payment or invoice first (lines 35–43). On the customer who received the misdirected transfer, open **Payment methods** → **Cash Balance** → **⋯** → **Move balance**. Select incoming funding with a positive available amount, keep the full available amount or reduce it, choose the destination customer, click **Review**, confirm the details and click **Submit** (lines 52–58). After the transfer, both customers’ transaction lists show the movement. The destination customer’s cash balance holds the funds available for reconciliation to a payment or invoice (lines 65–67).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Move funds between customer cash balances” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 Dashboard-only private preview, requesting access does not enable it automatically. You need enabled access after Stripe review, the Admin or Operator role and permission to edit customers (lines 11, 17, 29). Both customers must be on the same Stripe account with same-currency cash balances, and the move cannot exceed the source customer’s available cash balance (lines 35–37). Only incoming bank transfer funding with a positive available amount appears. If Stripe already applied the funds to a payment or invoice, unreconcile them first to restore availability on the source customer, then use **Move balance** to move all or part of the available funding (lines 43, 52–58). The funds become available for reconciliation on the destination customer. Bank transfer fees apply at reconciliation, so reconciling the moved funds again can incur the fee twice (lines 65–71). If customers usually send payments to a single VBAN, consider setting the source customer to manual reconciliation to prevent automatic application before you can move misdirected funds (line 73).

Approved in the independent source review.

## S3866 · Verify incoming bank transfer funds

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-customer-balance.md` → `wiki/sources/source-stripe-payments-customer-balance-verify-incoming-funds.md` → `raw/stripe-payments-customer-balance-verify-incoming-funds-2026-12-29.md`.

**For “Verify incoming bank transfer funds”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe guide covers users with private preview access. Enter your email to request access. Review sender metadata before the transfer becomes available in the customer’s cash balance (lines 9–24). In the Dashboard, select the customer’s cash balance for the transfer currency, open the `pending` transaction, check the amount and sender details, then toggle approval or decline (lines 28–35). For the API, use `2026-07-29.preview` or a later supported preview version for both the event destination and requests. Listen for `customer_cash_balance_transaction.pending_creation`, review `data.object`, save its `id` and use the customer and transaction IDs to approve or decline (lines 40–53, 58–65). Approval sets `approved`, emits `customer_cash_balance_transaction.created` and makes funds available for reconciliation to a PaymentIntent or invoice. Declining sets `declined`, emits `customer_cash_balance_transaction.declined` and starts an automatic return. Successful return sets `returned` and emits `customer_cash_balance_transaction.returned` (lines 21–24, 56, 67–69).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Verify incoming bank transfer funds” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 private preview for incoming bank transfers, check the original cash balance transaction’s status when a reversal occurs. In either the Dashboard or API flow, a reversal while `pending` sets `pending_reversed` and you can no longer approve or decline. For `approved` funds, follow the normal funding reversal flow. For `declined` funds, Stripe aborts the return to prevent a duplicate (lines 9–11, 26–28, 40–42, 71–77). A decline alone does not confirm sender receipt. Stripe estimates approximately 7 business days for ACH returns and 2 business days for wire returns through the originating network. Check for `returned` in the Dashboard or subscribe to `customer_cash_balance_transaction.returned` for confirmation. The API flow requires `2026-07-29.preview` or a later supported preview version for both the event destination and requests (lines 36–42, 67–69).

Approved in the independent source review.

## S3891 · GCash payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-gcash.md` → `raw/stripe-payments-gcash-2026-12-29.md`.

**For “GCash payments”, who can use the documented flow, what must they do and what result should they expect?**

Stripe’s December 29, 2026 one-time GCash preview covers US B2B and B2C Stripe accounts accepting payments from customers in the Philippines. The account must settle in a supported currency. Present payments in PHP, from PHP 50 to PHP 100,000. Recurring payments are unsupported (lines 12–17, 29–50). Enter your email to join the waitlist. Stripe reviews applications and contacts eligible applicants. Activation is listed as immediate subject to review (lines 14–19). If you use Stripe front-end products, enable GCash in payment method settings. Stripe determines which methods are relevant to each customer. If you list methods manually, follow the separate GCash configuration guide (lines 151–155). Customers select GCash at checkout and follow a redirect to a hosted payment page. On desktop they scan a QR code with the GCash app. On mobile they are redirected to the app. They have five minutes to authenticate and confirm, then return automatically to your website and receive confirmation from GCash. Payment confirmation is immediate and settlement follows the standard payout schedule (lines 15–16, 125–139).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “GCash payments” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Stripe’s December 29, 2026 one-time GCash preview for US businesses serving Philippine customers, customers cannot file chargebacks. GCash may direct them back to the business, which can offer a full or partial refund under its return policy (lines 17–19, 31–44, 65–76, 90–94). Submit the refund through the Dashboard or Refunds API within 365 days of the original payment. Refunds cannot be canceled and take up to five minutes to complete asynchronously. GCash sends successful refunds to the original payment source, never as a reversal (lines 76–82). Check the refund’s details in the Dashboard or retrieve the Refund object and inspect `status`. Stripe also reports final status through `refund.updated` or `refund.failed` webhooks. Verify webhook signatures to confirm the events came from Stripe. A `succeeded` status confirms completion. If the status is `failed`, Stripe returns the amount to your Stripe balance and you must refund the customer using another method (lines 84–88).

Approved in the independent source review.

## S3911 · Jaywan

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-jaywan.md` → `raw/stripe-payments-jaywan-2026-12-29.md`.

**For “Jaywan”, who can use the documented flow, what must they do and what result should they expect?**

In the December 29, 2026 guide, selected UAE businesses whose Stripe accounts are enabled for the private preview can accept online Jaywan debit and prepaid card payments from UAE customers in AED. If their integration already accepts cards, they can use it without adding a separate payment method integration. Stripe Terminal and other card-present payments are excluded. To identify a payment processed over Jaywan, inspect the Charge’s `payment_method_details.card.network` field for `jaywan` (lines 9, 13–27, 53–57, 70, 76, 80, 84–86).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Jaywan” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Jaywan private preview excludes Stripe Terminal and all other card-present payments. Selected UAE businesses whose accounts Stripe enables can use an existing online card integration to accept Jaywan payments from UAE customers in AED. Manual capture is supported, but multicapture is unavailable. Stripe was not accepting preview access requests and directed businesses with eligibility questions to their Stripe account team (lines 9, 13–19, 41–47, 53–57, 70–76, 84–86).

Approved in the independent source review.

## S3954 · Use Stripe Tax with machine payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-machine-payments.md` → `wiki/sources/source-stripe-payments-machine-mpp-tax.md` → `raw/stripe-payments-machine-mpp-tax-2026-12-29.md`.

**For “Use Stripe Tax with machine payments”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe MPP guide covers sellers who set up a machine-payable endpoint and Stripe Tax and add tax registrations. Stripe Tax calculates tax only where the seller has an active registration (lines 9–17). Obtain the customer address from the agent’s request body or the payment credential. The minimum is a US postal code, a postal code or province in Canada and India, or a country code elsewhere (lines 19–27). For tax-exclusive pricing, calculate tax before returning the challenge and include it in the total. For tax-inclusive pricing, wait for the request to supply a credential and use a `paymentIntentOptions` resolver (lines 103–114). Attach the calculation ID to the `PaymentIntent` through `hooks.inputs.tax.calculation`. With `stripe.defaultMethods` or an SPT, use the `paymentIntentOptions` charge argument. Otherwise, set the field where the integration creates the `PaymentIntent`. Stripe Tax records the transaction in the Dashboard when the `PaymentIntent` succeeds (lines 101–110).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Use Stripe Tax with machine payments” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe MPP guide warns sellers using tax-inclusive pricing to wait for a payment credential before creating a Tax Calculation. Pass a resolver to `paymentIntentOptions`. `mppx` invokes it after credential validation when possible, or immediately before the final payment operation otherwise. Tax-exclusive pricing requires calculation before the challenge so the seller can include tax in the total (lines 103–114). Stripe Tax calculates tax only in jurisdictions where the seller has an active registration (line 17). Even there, rounding to the nearest minor currency unit can reduce tax on a micropayment to zero. Review Stripe Tax pricing because fees can affect whether low-value payments are economical (lines 186–188).

Approved in the independent source review.

## S3989 · Build an in-app checkout with Checkout Sessions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions.md` → `raw/stripe-payments-mobile-checkout-sessions-2026-12-29.md`.

**For “Build an in-app checkout with Checkout Sessions”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide describes Mobile Checkout Elements for iOS and Android developers with private-preview access. Sharing an email address requests access. The preview requires a customer email and excludes subscription and setup-mode Sessions and Connect payments using `on_behalf_of` (lines 12–16, 55–61, 70). The server creates a Checkout Session and returns its client secret to the app. The app initializes the SDK, reads the shared Session to display order data and places Elements in its layout. The customer uses the Payment Element to select a payment method and enter any required details, then confirms through the app’s UI. Checkout Sessions manages line items, tax, shipping and totals. The documented flow ends at customer confirmation and does not establish payment success (lines 12, 44–53).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Build an in-app checkout with Checkout Sessions” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 private-preview guide for Mobile Checkout Elements on iOS and Android excludes subscription and setup-mode Sessions, Connect payments using `on_behalf_of`, server-side line-item updates, manual approval and other custom server-side checkout logic. Developers can collect a shipping address but cannot collect shipping options through this flow. Checkout also requires a customer email, so `email_collection=if_required` is unsupported (lines 12–16, 38, 55–63, 70). Some Payment Intents and Customer Sessions options lack Checkout Sessions equivalents in the preview. If your integration depends on low-level payment controls, review the requirements with your Stripe contact before migrating (line 73).

Approved in the independent source review.

## S3991 · Let customers pay in their local currency

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-446e168219.md` → `raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-446e168219-2026-12-29.md`.

**For “Let customers pay in their local currency (platform=android)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Android guide covers developers with Mobile Checkout Elements private-preview access. Developers can submit their email address to request access. The preview supports one-time payments only and requires Checkout Sessions for Adaptive Pricing. The Payment Intents API is unsupported (lines 11–24 and 26–33). Build a mobile checkout with Checkout Sessions, review region and currency restrictions, use one of your settlement currencies as the integration currency and enable Adaptive Pricing in Dashboard Payments settings or set `adaptive_pricing.enabled` to `true` when creating the Session on your server (lines 29–42). Configure the Currency Selector Element on `CheckoutElementsController`, render it when available and collect the latest client Session to display every checkout amount (lines 54–60 and 106–129). Eligible customers can choose between the integration and localized currencies. Stripe handles conversion, provides exchange rate disclosure and updates available payment methods. Currency selection updates the shared Session and other Session-backed Elements. The server Session retains the integration currency and exposes presentment separately (lines 9 and 38).

PASS · Q1 covers Adaptive Pricing with the Android Mobile Checkout Elements Currency Selector Element. Developers with private-preview access must use one-time Checkout Sessions, review restrictions, choose a settlement currency as the integration currency, enable Adaptive Pricing, configure and conditionally render the selector, and display every amount from the latest client Session. Eligible customers can choose a localized or integration currency. Stripe handles conversion and disclosure and updates payment methods. The server Session retains the integration currency with separate presentment context. Lines 9–24, 26–42, 54–60 and 106–140 support the answer.

**What is a consequential limit, exception or failure case in “Let customers pay in their local currency (platform=android)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Android Mobile Checkout Elements private preview, Adaptive Pricing supports one-time payments through Checkout Sessions only. Developers cannot use the Payment Intents API for this flow (lines 13 and 24–26). Even after enabling Adaptive Pricing and configuring the Currency Selector Element, availability depends on the Session. Render the selector near the order total only when `isCurrencySelectorAvailable` is true. If controller configuration fails, show `displayMessage` (lines 40–42, 54–62 and 106–123). If your app offers Google Pay, complete the Android manifest setup before testing wallet payments because Adaptive Pricing does not enable the Google Pay API in the manifest (line 36).

PASS · Q2 covers Session-specific selector availability and Android configuration failures. The preview excludes recurring payments and the Payment Intents API. Configuration alone does not guarantee availability. Render the selector near the total when isCurrencySelectorAvailable is true, show displayMessage on configuration failure, and complete Google Pay manifest setup before wallet testing if Google Pay is offered. Lines 13, 24–26, 36, 40–42, 54–62 and 106–123 support the answer.

## S3992 · Let customers pay in their local currency

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-32408288dc.md` → `raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-32408288dc-2026-12-29.md`.

**For “Let customers pay in their local currency (platform=ios)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers iOS developers with Mobile Checkout Elements private preview access. Developers can request access by sharing their email address. The preview supports only one-time payments, and Adaptive Pricing requires Checkout Sessions and excludes the Payment Intents API (lines 11–13, 24–26). Build mobile checkout with Checkout Sessions, review regional and currency restrictions, and use one of your settlement currencies as the integration currency. Enable Adaptive Pricing in Dashboard Payments settings or set `adaptive_pricing.enabled` to `true` when creating the Session on the server (lines 29–40). Configure the Currency Selector Element on `CheckoutElementsController`, render it near the total when available and observe the controller to display every amount from its latest Session (lines 52–56, 144–148, 197–201). Eligible customers can choose the integration or localized currency. Stripe discloses the exchange rate and handles conversion. Selection updates client-side prices, available payment methods and other Session-backed Elements. The server-side Session keeps the integration currency and exposes presentment context separately (lines 9, 36, 199–201).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Let customers pay in their local currency (platform=ios)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 iOS Mobile Checkout Elements private preview, Adaptive Pricing requires one-time Checkout Sessions and does not support the Payment Intents API (lines 13, 24–26). Even after the developer enables Adaptive Pricing and configures the Currency Selector Element, availability depends on the Session. Render the selector near the total only when available. If `getCurrencySelectorElement()` returns `nil`, reserve no space for it in UIKit or SwiftUI (lines 40, 54–56, 144–148, 177, 195). If the controller fails to load, display `error.localizedDescription` (lines 58, 94, 109–114, 135–138).

Approved in the independent source review.

## S3993 · Let customers pay in their local currency

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-59bf2e349f.md` → `raw/stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-59bf2e349f-2026-12-29.md`.

**For “Let customers pay in their local currency (platform=react-native)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 React Native guide covers integrators with Mobile Checkout Elements private preview access. Share an email address to request access. The preview supports only one-time payments, and Adaptive Pricing requires Checkout Sessions and does not support the Payment Intents API (lines 13–26). Build the mobile checkout, review regional and currency restrictions, use a settlement currency as the integration currency and enable Adaptive Pricing in the Dashboard or set `adaptive_pricing.enabled` to `true` at Session creation (lines 29–36, 40–42). Configure `currencySelectorElement` through `getConfiguration` and `useCheckoutElements` before displaying checkout. Render one selector near the total when available and display every amount from the latest client Session (lines 54–60, 109–115, 145–147). Eligible customers can choose the integration or localized currency. Stripe handles conversion and exchange rate disclosure. Selection updates payment methods and Session-backed Elements while the server Session retains the integration currency and exposes presentment separately (lines 9, 38).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Let customers pay in their local currency (platform=react-native)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 React Native Mobile Checkout Elements private preview, Adaptive Pricing supports one-time Checkout Sessions only and is unavailable through the Payment Intents API (lines 13, 24–26). Even after the integrator enables Adaptive Pricing and configures the selector, availability for an individual Session is not guaranteed (lines 42, 56–60, 109). Render a single `CheckoutCurrencySelectorElementView` near the total when `checkout.currencySelectorElement` exists and reserve no space when it is `null` (lines 113–115, 129–133, 141). If checkout loading fails, show the error’s `localizedMessage` (line 62).

Approved in the independent source review.

## S3995 · Build a checkout with Mobile Checkout Elements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-446e168219.md` → `raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-446e168219-2026-12-29.md`.

**For “Build a checkout with Mobile Checkout Elements (platform=android)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Android guide covers developers with a Stripe account, Mobile Checkout Elements private-preview access and at least one enabled payment method. The server must explicitly use `2026-03-25.preview` or a later preview version and create a Session with `ui_mode=mobile_elements` and at least one item of the only supported type, `one_time_price` (lines 42–51, 131–139, 198). The Android app opts in to `CheckoutSessionPreview`, renders inline Elements with Jetpack Compose and initializes the publishable key before configuring one shared controller with the Session client secret. The guide illustrates Android SDK `24.2.0` and server API `2026-12-16.preview` (lines 15–21, 61–108, 149, 274–278). Supply a valid checkout email and any required shipping address before confirmation. For the Payment Element, call `presenter.confirm()` when the customer taps Pay. The Express Checkout Element confirms eligible wallet payments without another Pay tap (lines 26–28, 533–558, 635–649, 695, 821–827). Both paths report completion, cancellation or failure through the same callback. Completion allows the app to show order confirmation even when payment is still pending. The server checks payment status before fulfillment and waits for delayed payments to succeed (lines 669–673, 911–925).

PASS · Q1 covers the Android Mobile Checkout Elements integration for one-time Checkout Sessions. Developers need a Stripe account, private-preview access and at least one enabled payment method. The server must explicitly select API 2026-03-25.preview or a later preview version and create a mobile_elements Session containing at least one one_time_price item. The app configures its chosen Elements on a shared controller, supplies the required customer information and handles standard or express confirmation through the same result callback. The answer accurately distinguishes the illustrated SDK and server versions from the minimum API requirement. Evidence appears at lines 15–28, 42–108, 131–149, 194–198, 274–278, 533–558, 635–673, 695, 821–827 and 911–925.

**What is a consequential limit, exception or failure case in “Build a checkout with Mobile Checkout Elements (platform=android)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Android Mobile Checkout Elements private preview, the one-time checkout flow requires API `2026-03-25.preview` or a later preview version (lines 42, 137–139, 198). For both express and standard confirmation, `Result.Completed` establishes that the customer completed checkout. Its `paymentStatus` can still be `Unpaid` when funds are pending, or it can be `Paid` or `NoPaymentRequired` (lines 669–673, 915). The app can show the order confirmation, but the server must check the Session’s payment status before fulfilling, wait for payment success for delayed methods, verify webhook signatures and make fulfillment safe to repeat. If the customer cancels confirmation, leave checkout unchanged. On failure, show the localized `displayMessage` (lines 268, 915–925).

PASS · Q2 covers Android Session confirmation and server-side fulfillment. Result.Completed establishes checkout completion and can carry Paid, Unpaid or NoPaymentRequired. The server must check payment status before fulfillment, wait for delayed payment success, verify webhook signatures and make fulfillment safe to repeat. Cancellation leaves checkout unchanged, and failures provide a localized displayMessage for the customer. The answer correctly applies these distinctions to both confirmation paths. Evidence appears at lines 137–139, 198, 268, 669–673 and 911–925.

## S3996 · Build a checkout with Mobile Checkout Elements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-32408288dc.md` → `raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-32408288dc-2026-12-29.md`.

**For “Build a checkout with Mobile Checkout Elements (platform=ios)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 iOS guide covers developers with a Stripe account and Mobile Checkout Elements private-preview access. The Stripe iOS SDK supports apps targeting iOS 13 or later. Enable at least one payment method and explicitly set the server SDK to `2026-03-25.preview` or a later preview version, including the suffix. When checkout starts, create a Session with `ui_mode=mobile_elements` and at least one `items` entry of type `one_time_price`, the only supported type (lines 32, 42–61, 101–111, 178–182, 237–241). Load the Session with its client secret and configure the chosen Elements on one `CheckoutElementsController`. Supply a valid checkout email and any required shipping address before confirmation (lines 15–21, 237, 315–345, 423–443, 613–625). Apple Pay and Link can appear in both payment Elements when available. For payments made through the Express Checkout Element, that Element confirms the Session during the wallet flow. Handle its completion result without another Pay action or `checkout.confirm()` call. For the Payment Element, call `confirm` when the customer taps the app’s Pay button, including when a wallet is selected there (lines 26, 413–419, 548–556, 597–603, 795–814). On `.completed`, show an order confirmation with the returned payment status. Fulfill on the server using verified webhooks, check the Session’s payment status, make fulfillment safe to repeat and wait for payment success on delayed methods (lines 827–838, 873–877).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Build a checkout with Mobile Checkout Elements (platform=ios)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 iOS Mobile Checkout Elements private preview, developers need preview access and must explicitly configure the server SDK for `2026-03-25.preview` or a later preview version. Only `one_time_price` items are supported (lines 42, 180–182, 241). Confirmation requires a valid checkout email, separate from the payment method’s billing email, and fails if the email is missing. If the server supplies `customer_email` or a Customer with an email, the iOS SDK rejects attempts to override it. Do not set `defaults.email` or call `updateEmail` for that Session (lines 421–431, 443). If customers need to edit their email, omit `customer_email` and avoid passing a Customer that already has an email. Collect the email in the app, optionally set `configuration.defaults.email` before initialization to prefill the field, call `updateEmail` when the customer enters or changes the email and show any update error to the customer. Provide a valid email before confirming (lines 309–313, 433–443).

Approved in the independent source review.

## S3997 · Build a checkout with Mobile Checkout Elements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-59bf2e349f.md` → `raw/stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-59bf2e349f-2026-12-29.md`.

**For “Build a checkout with Mobile Checkout Elements (platform=react-native)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 React Native guide requires a Stripe account, Mobile Checkout Elements private-preview access and at least one enabled payment method. Developers must explicitly set the server SDK to `2026-03-25.preview` or a later preview version, including `.preview`. When checkout starts, the server creates a Session with `ui_mode` set to `mobile_elements` and at least one item of type `one_time_price`, the only supported type in this preview (lines 42–51, 146–150, 214–218, 277). The app loads the Session with the returned client secret and configures the chosen Elements through one `useCheckoutElements` hook. Customers see updated totals and can use eligible express options or the standard payment form (lines 15–28, 273, 351–355, 444–448). Supply a valid checkout email before confirmation. For the Payment Element, enable **Pay** only when Checkout is ready, the Session is open, a payment option and email are present, any required shipping address is present and tax is ready if supplied. The button calls `checkout.confirm()`. The Express Checkout Element confirms during the wallet flow and reports its result through `expressCheckoutElement.onResult`. Do not call `checkout.confirm()` for that flow (lines 418–442, 547–549, 693–737). The server verifies webhook signatures, checks payment status and makes fulfillment safe to repeat. For delayed methods, wait for payment success before fulfilling (lines 740–744).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Build a checkout with Mobile Checkout Elements (platform=react-native)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 React Native private preview, a one-time Checkout Session requires a valid checkout email before confirmation. A payment method’s billing email is separate. If the server sets `customer_email` or passes a Customer with an email, the app cannot override that email using `defaults.email` or `updateEmail`. An override returns an error (lines 214–218, 277, 418–428). If customers need to edit the address, the server must omit `customer_email` and avoid passing a Customer that already has an email. The app can set `defaults.email` before initialization, prefill its own field and call `updateEmail` when the customer enters or changes the address. Show the customer the localized error or a generic fallback if the update fails. Confirmation fails if the email is missing (lines 345–349, 430–442).

Approved in the independent source review.

## S4003 · Customize Element appearance to match your iOS, Android, or React Native app

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-customize-appearance-variant-446e168219.md` → `raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-446e168219-2026-12-29.md`.

**For “Customize Element appearance to match your iOS, Android, or React Native app (platform=android)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers Android developers with access to Stripe Mobile Checkout Elements in private preview. Developers can submit an email address to request access. Appearance APIs can change before public preview (lines 11–24, 26–29). After building a checkout page, set supported values on each Element’s `Configuration.Appearance` and assign the configuration only for Elements you use, because assignment also opts the integration into that Element. The styling changes while the Element retains its layout and interaction patterns (lines 7–9, 26–29). For example, the Payment Element can follow the system theme or use a fixed color mode (lines 31–33, 62–72).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Customize Element appearance to match your iOS, Android, or React Native app (platform=android)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Android guide, Stripe Mobile Checkout Elements is in private preview. Developers can request access by sharing an email address, and appearance APIs can change before public preview (lines 11–24, 26–29). Configure Express Checkout only if you use it, because assigning its configuration opts the integration into the Element (line 9). Developers can choose a button theme, set the corner radius and control button arrangement. Wallet providers control logos, brand colors and button content, and Link buttons retain their required styling. Use those supported appearance controls within the branding limits. The two-column, one-row layout and 12 dp radius are Kotlin examples (lines 115–135).

Approved in the independent source review.

## S4004 · Customize Element appearance to match your iOS, Android, or React Native app

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-customize-appearance-variant-32408288dc.md` → `raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-32408288dc-2026-12-29.md`.

**For “Customize Element appearance to match your iOS, Android, or React Native app (platform=ios)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers iOS developers with access to Stripe’s private preview of Mobile Checkout Elements. Developers can share their email address to request access. Appearance APIs can change before public preview (lines 11–21 and 24–29). After building a checkout page, set supported properties on each Element’s `Configuration.Appearance`, assign the appearance to its configuration and attach that configuration to the checkout configuration. Configure only Elements you use because assignment also opts the integration into each Element. Supported styling changes the look while preserving layouts and interaction patterns (lines 9, 29–58 and 60–88).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Customize Element appearance to match your iOS, Android, or React Native app (platform=ios)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 iOS private-preview guide, developers styling Express Checkout can choose a button theme, set corner radius and control button arrangement. Wallet providers control logos, brand colors and button content, and Link buttons retain their required styling. Use the supported appearance controls within those limits. The Swift layout values are examples (lines 26–29 and 92–109). Assign the Express Checkout configuration only if you use that Element because assignment opts the integration into it (line 9). Developers can share their email address to request private-preview access (lines 13–21). Appearance APIs can change before public preview (line 24).

Approved in the independent source review.

## S4005 · Customize Element appearance to match your iOS, Android, or React Native app

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-customize-appearance-variant-59bf2e349f.md` → `raw/stripe-payments-mobile-checkout-sessions-customize-appearance-variant-59bf2e349f-2026-12-29.md`.

**For “Customize Element appearance to match your iOS, Android, or React Native app (platform=react-native)”, who can use the documented flow, what must they do and what result should they expect?**

React Native developers with private-preview access to Stripe Mobile Checkout Elements can customize Payment, Express Checkout and Currency Selector on iOS and Android after building a checkout page. Developers can share their email address to request access, and appearance APIs can change before public preview (December 29, 2026 appearance guide, lines 9–13, 24–31). Set `appearance` on each Element you use and return its configuration from `getConfiguration` passed to `useCheckoutElements`. Assigning a configuration also opts the integration into that Element. Supported visual properties change while layouts and interaction patterns remain intact (lines 9, 29–31). Wallet providers retain control of logos, brand colors and button content, and Link buttons retain their required styling (line 89). The December 29, 2026 React Native appearance guide excludes the Shipping Address Element (line 31), while the same-date React Native build guide, Build a checkout with Mobile Checkout Elements, includes it as optional (lines 11, 21 and 551). Support remains unresolved. Limit styling to the three explicitly supported Elements until Shipping Address support is verified.

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Customize Element appearance to match your iOS, Android, or React Native app (platform=react-native)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s private-preview React Native guide, specifying a custom Android font for Currency Selector without the corresponding font resource causes Checkout initialization to fail. Developers using the example must add a licensed font at `android/app/src/main/res/font/avenir_next.ttf`, create the `font` directory if needed, set `font.family` to `avenir_next` without the extension and rebuild the Android app. Omit `font.family` to use the default font instead. The example uses a PostScript name on iOS and a resource name on Android (December 29, 2026 appearance guide, lines 26–31, 111–115, 145–149). Developers can share their email address to request private-preview access, and appearance APIs can change before public preview (lines 11–13, 24).

Approved in the independent source review.

## S4006 · Express Checkout Element

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-express-checkout-element.md` → `raw/stripe-payments-mobile-checkout-sessions-express-checkout-element-2026-12-29.md`.

**For “Express Checkout Element”, who can use the documented flow, what must they do and what result should they expect?**

Mobile developers with Stripe Mobile Checkout Elements private-preview access can use the iOS, Android or React Native SDK for one-time payments through the Checkout Sessions API. Provide an email address to request access. If your checkout uses Payment Intents, migrate to Checkout Sessions before adding the Express Checkout Element (lines 11–13, 24–26, 47–53). Reuse an existing Payment Element’s Session and controller, or offer express payments alone without a Payment Element or separate Pay button (lines 19–20). Eligible buttons depend on the customer’s device and wallet setup, your payment method settings and the Element configuration. iOS supports Apple Pay and Link, Android supports Google Pay and Link, and React Native follows the underlying platform (lines 45–53). When the customer completes the wallet flow, the Element confirms the Checkout Session and reports the payment result to the app (line 22).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Express Checkout Element” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the mobile Express Checkout Element private preview for one-time Checkout Sessions payments, the client SDK can’t change an email the server supplies at Session creation through `customer_email` or a `Customer` with an email. Omit `defaults.email` and don’t call `updateEmail` for that Session. You can still set `defaults.phone` (lines 11, 59–61). To set the initial email in the app, omit `customer_email`, don’t pass a `Customer` that already has an email, and set `defaults.email` in the controller configuration before initializing or configuring the controller (lines 63–65).

Approved in the independent source review.

## S4011 · Fulfill orders

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-fulfillment.md` → `raw/stripe-payments-mobile-checkout-sessions-fulfillment-2026-12-29.md`.

**For “Fulfill orders”, who can use the documented flow, what must they do and what result should they expect?**

Businesses accepting payments through Stripe Mobile Checkout Elements can fulfill orders manually using payment information from Stripe, an option suited to low-volume or experimental ventures. Stripe recommends automation for most situations. For automatic fulfillment, configure a server webhook endpoint for `checkout.session.completed` and also subscribe to `checkout.session.async_payment_succeeded` if you accept delayed payment methods. Have each handler pass the Checkout Session ID to a server function that retrieves the Session, checks `payment_status`, fulfills eligible purchases once even under concurrent calls and records fulfillment for that Session. This can grant the customer access to a service or trigger shipment of goods (lines 7–22, 24–37, 67–70, 76–86, 128–133 and 179).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Fulfill orders” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Stripe Mobile Checkout Elements payments using delayed methods such as ACH direct debit, checkout can complete while payment is still processing and funds are unavailable. Automatic fulfillment requires webhooks. Subscribe to both `checkout.session.completed` and `checkout.session.async_payment_succeeded` and have the server retrieve the Checkout Session and check `payment_status` on each event. The example skips `unpaid` Sessions, so later success gives the server another opportunity to fulfill the order. Guard against repeated or concurrent calls and record fulfillment so each payment is fulfilled only once. If payment fails, you can handle `checkout.session.async_payment_failed` to notify the customer (lines 16–22, 26–37, 47–63, 80–86, 128–133, 142 and 179).

Approved in the independent source review.

## S4013 · Migrate from Payment Intents to Checkout Sessions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-446e168219.md` → `raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-446e168219-2026-12-29.md`.

**For “Migrate from Payment Intents to Checkout Sessions (platform=android)”, who can use the documented flow, what must they do and what result should they expect?**

Stripe’s December 29, 2026 Android guide covers developers migrating an in-app Payment Intents integration for one-time payments. Mobile Checkout Elements was in private preview, with access requests by email. Subscriptions and future payment setup were excluded. Enable at least one payment method to create a Session and retain the existing Payment Intents flow for unsupported options (lines 7–11, 21–42, 118). Upgrade the server SDK to use the latest API version, create a Checkout Session with `ui_mode=mobile_elements` and `one_time_price` items without `mode`, and return its `client_secret` to the app. If passing `payment_intent_data`, use `mode=payment` and `line_items` instead of `items` (lines 46–48, 62–71, 118–128). On Android, configure `CheckoutElementsController` in a `ViewModel`, create one presenter during Activity `onCreate`, display Session values and the Payment Element, and supply a valid checkout email before confirmation. Call `presenter.confirm()` directly from the UI once updates finish, a payment option is selected and any configured shipping address is present. Handle the result in the controller builder’s callback (lines 135–141, 160–189, 199–226, 246–296). Confirmation generates a PaymentIntent. The server must verify webhook signatures and check payment status before fulfillment because checkout completion can precede payment success (lines 71, 304–321).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Migrate from Payment Intents to Checkout Sessions (platform=android)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 Android private-preview guide for one-time payments, `checkout.session.completed` can arrive while a delayed payment is still `unpaid` (lines 9–11, 21–36, 314). The server should verify webhook signatures, handle events idempotently using the Checkout Session ID as the order reference, and check payment status before delivery. On checkout completion, send the customer an order confirmation and fulfill the order if `payment_status` is `paid`. Otherwise wait for `checkout.session.async_payment_succeeded` before confirming and fulfilling the order. If `checkout.session.async_payment_failed` arrives, ask the customer to try another payment method. Do not rely on the Android callback because the customer can leave the app before it runs or a malicious client can manipulate the response (lines 304–321).

Approved in the independent source review.

## S4014 · Migrate from Payment Intents to Checkout Sessions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-32408288dc.md` → `raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-32408288dc-2026-12-29.md`.

**For “Migrate from Payment Intents to Checkout Sessions (platform=ios)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers iOS developers migrating an existing in-app Payment Intents integration for one-time payments with private-preview access. Developers can request access by email. The preview excludes subscriptions and future payment setup. Enable at least one payment method to create a Session. This path excludes ACSS pre-authorized debits (lines 7–11, 21–42). Upgrade the server SDK to use the latest API version, create a Checkout Session with `ui_mode=mobile_elements` and `one_time_price` items, omit `mode` and return the Session’s `client_secret` to the app. If retaining supported parameters through `payment_intent_data`, use `mode=payment` and `line_items` instead of `items` (lines 46–71, 118–127). Initialize `CheckoutElementsController` with the preview import, display its Payment Element and totals, and provide a valid checkout email. Keep Pay disabled during updates, without a payment option or until any required shipping address is present (lines 135–145, 163–183, 231–257, 311–337). Confirmation generates a PaymentIntent. The server should verify webhook signatures and fulfill only after checking payment status, since checkout completion can precede payment success (lines 71, 389–406).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Migrate from Payment Intents to Checkout Sessions (platform=ios)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 iOS private preview for one-time payments, `checkout.session.completed` can arrive while a delayed payment is still `unpaid` (lines 9–11, 21–36, 399). The server should verify webhook signatures, use an idempotent handler keyed to the Checkout Session ID as the order reference and check payment status before delivery. If `payment_status` is `paid` at checkout completion, send the customer an order confirmation and fulfill the order. Otherwise wait for `checkout.session.async_payment_succeeded` before confirming and fulfilling. On `checkout.session.async_payment_failed`, ask the customer to try another payment method. On `checkout.session.expired`, create a new Session when the customer retries. A client callback can be lost or manipulated, so use server events for these decisions (lines 389–406).

Approved in the independent source review.

## S4015 · Migrate from Payment Intents to Checkout Sessions

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-mobile-checkout-elements.md` → `wiki/sources/source-stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-59bf2e349f.md` → `raw/stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-59bf2e349f-2026-12-29.md`.

**For “Migrate from Payment Intents to Checkout Sessions (platform=react-native)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 React Native guide covers developers migrating an in-app Payment Intents integration for one-time purchases with access to Stripe’s Mobile Checkout Elements private preview. Developers can request access by email. The preview excludes subscriptions and setup for future payments, and this path excludes ACSS pre-authorized debits. Enable at least one payment method and retain the existing Payment Intents flow for unsupported options (lines 7–11, 21–42, 118). Upgrade the server SDK to use the latest API version, create a Checkout Session with `ui_mode=mobile_elements` and `one_time_price` items without `mode`, and return its `client_secret` to the app. If retaining supported `payment_intent_data`, use `mode=payment` and `line_items` instead of `items` (lines 46–71, 118–128). Initialize `useCheckoutElements`, display the shared Session totals and Payment Element, provide a valid checkout email and call `checkout.confirm()` once the payment option and any required shipping address are present and Checkout is ready. Confirmation generates a PaymentIntent. The server must check payment status through verified webhooks before fulfillment because completed checkout can still be unpaid (lines 71, 135–139, 193–217, 219–223, 251–275, 298–315).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Migrate from Payment Intents to Checkout Sessions (platform=react-native)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 React Native private preview for one-time payments, a customer can complete checkout with a delayed payment method while the Checkout Session’s `payment_status` remains `unpaid`. The merchant’s server should verify webhook signatures and process events idempotently using the Session ID as the order reference. On `checkout.session.completed`, send the order confirmation and fulfill only if `payment_status` is `paid`. Otherwise wait for `checkout.session.async_payment_succeeded` before confirming and fulfilling the order. On `checkout.session.async_payment_failed`, ask the customer to try another payment method. If the Session expires, create a new one when the customer tries checkout again. A client callback can be missed or manipulated and should not determine fulfillment (lines 11, 21–36, 298–315).

Approved in the independent source review.

## S4065 · Process off-session payments in bulk

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-off-session-payments.md` → `wiki/sources/source-stripe-payments-off-session-payments-batch-payments.md` → `raw/stripe-payments-off-session-payments-batch-payments-2026-12-29.md`.

**For “Process off-session payments in bulk”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide requires private-preview access for bulk off-session payments. Before submitting, ensure each customer and payment method already exists in Stripe and is set up for off-session use. Configure a v2 event destination for payment outcomes. Connect platforms can mix accounts in one file. Omit `context` for the platform or set it to the connected account ID for a payment on that account, where both objects must exist (lines 27–31, 207–221, 319–329). Prepare UTF-8 JSONL with a unique `id` and payment `params` per line, up to 5 GB and 2 million lines. Use `2026-12-16.preview` or later to `POST` to `/v2/core/batch_jobs` with `endpoint.path` set to `/v2/payments/off_session_payments`, `endpoint.http_method` set to `post` and an explicit `skip_validation` boolean. Within 5 minutes of creation, `PUT` the file to the presigned URL with `application/jsonlines`. The upload needs no `Stripe-Version` header and starts processing automatically (lines 29, 40–57, 77–121). Poll the job or monitor v2 thin events after verifying their signatures. `complete` means Stripe processed every line and finished initial authorization attempts. HTTP `200` confirms payment object creation. Keep individual payment notifications enabled and track `v2.payments.off_session_payment.*` events for authorization success, failed authorization attempts and terminal failure. An `attempt_failed` event alone establishes neither retry eligibility nor another attempt. Stripe may retry an eligible payment depending on its retry strategy, even after the batch completes (lines 86, 145–147, 171–192, 207–221, 263–265).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Process off-session payments in bulk” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Stripe’s December 29, 2026 private-preview bulk off-session flow, a platform or other submitter must reconcile a partially processed job before creating a replacement with `2026-12-16.preview` or later. For Connect, check the account selected by each line’s `context`, or the platform account when omitted (lines 29, 319–329). Line IDs only correlate unordered results. Reusing them does not prevent duplicate payments. A `200` confirms creation, and even a failed authorization can leave an existing payment awaiting retries. Check the results, payment records and v2 payment events. Exclude every existing payment, including those awaiting retries or bank processing. Resolve ambiguous lines and correct request errors before resubmitting only lines confirmed to have created no payment (lines 129–135, 207–221, 259–265). For `batch_failed`, use `status_details.batch_failed.partial_output_file.download_url.url` if present. If absent, payments may still exist, so contact Stripe support for recovery (line 251). A `validation_failed` job creates no payments. Correct the file and create a new job. More than 2 million lines triggers this failure even with `skip_validation` enabled. Split large files into sequential jobs of at most 2 million lines and 5 GB each (lines 89–96, 137–143, 181).

Approved in the independent source review.

## S4111 · Redirect-based payment methods

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-custom-payment-methods.md` → `wiki/sources/source-stripe-payments-payment-methods-custom-payment-methods-redirect.md` → `raw/stripe-payments-payment-methods-custom-payment-methods-redirect-2026-12-29.md`.

**For “Redirect-based payment methods”, who can use the documented flow, what must they do and what result should they expect?**

Merchants with preview access can add a redirect-based custom payment method to Stripe Checkout using the Checkout Sessions API. You must build and host an adapter. When a customer pays, Stripe calls your adapter, which initiates payment with your provider and returns a URL. Stripe redirects the customer there, your provider processes the payment and your adapter reports the result to Stripe (lines 9–11, 13–23).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Redirect-based payment methods” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Stripe Checkout’s redirect-based custom payment method preview requires the Checkout Sessions API and an adapter you build and host. Enter your email address to request preview access. The guide does not establish that submitting the request grants access (lines 9–11, 13–23).

Approved in the independent source review.

## S4180 · Save Swish details for future payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-swish-set-up-future-payments.md` → `raw/stripe-payments-swish-set-up-future-payments-2026-12-29.md`.

**For “Save Swish details for future payments”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers businesses using Swish through Banking Circle with private preview access to recurring payments through the Payment Intents and Setup Intents APIs. Contact your Stripe account team to request access. The customer approves a mandate in Swish authorizing future payments. With recurring access, you can save the customer’s Swish payment method with or without an initial payment and use it to charge them later outside checkout (lines 9–13).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Save Swish details for future payments” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 guide limits its scope to Swish through Banking Circle and describes recurring payments through the Payment Intents and Setup Intents APIs as a private preview. Request recurring access from your Stripe account team. That access covers saving the payment method even without an initial payment and charging it off-session. The customer still approves a mandate in Swish to authorize future payments (lines 9–13).

Approved in the independent source review.

## S4181 · Touch 'n Go payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-touch-n-go.md` → `raw/stripe-payments-touch-n-go-2026-12-29.md`.

**For “Touch 'n Go payments”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe Touch 'n Go preview guide lists Stripe accounts in Malaysia and the US. Applicants submit an email address to join the waitlist. Stripe reviews applications and contacts eligible applicants (lines 55–60, 71–81). Customers, typically in Malaysia, select Touch 'n Go at website checkout for an MYR payment, approve it in Touch 'n Go and return to the merchant’s website (lines 15–25, 83–89). For recurring payments, the customer authorizes future charges through a saved mandate. The merchant can then charge the wallet off session without another redirect. Use `off_session` for `setup_future_usage` or SetupIntent `usage`. Using `on_session` returns an error (lines 95–101).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Touch 'n Go payments” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Malaysian and US Stripe accounts eligible for the Touch 'n Go preview, the December 29, 2026 guide gives a default range of 2 to 9,999 MYR for both one-time and recurring payments. Check custom account limits because they can change either bound. If your account settles outside MYR, also ensure the converted amount meets the settlement currency’s minimum charge. The equivalent of 0.50 USD is the guide’s example for USD settlement (lines 55–60, 71–81, 103–107). For recurring charges, obtain the customer’s mandate and use `off_session` for `setup_future_usage` or SetupIntent `usage`. Using `on_session` returns an error (lines 95–99).

Approved in the independent source review.

## S4183 · Save payment details during a Touch 'n Go payment

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-touch-n-go-save-during-payment.md` → `raw/stripe-payments-touch-n-go-save-during-payment-2026-12-29.md`.

**For “Save payment details during a Touch 'n Go payment”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers Stripe account holders using the server-side Accounts v2 or Customers v1 flow. Touch 'n Go preview access alone is insufficient. Ask Stripe for separate recurring access. Restricted keys need write permission for Checkout Sessions, PaymentIntents, SetupIntents and PaymentMethods and read permission for Mandates (lines 9–15, 31). Create and confirm a PaymentIntent with the customer, amount, `myr`, `setup_future_usage=off_session`, `mandate_data` recording customer authorization and a `return_url`. Touch 'n Go does not support `on_session`. The examples identify the customer through `customer_account` for Accounts v2 or `customer` for Customers v1 (lines 33–73). Redirect the customer from `requires_action` using `next_action.redirect_to_url.url`. Stripe saves the payment method for future use and creates a pending multi-use mandate that becomes active only after the customer completes payment and the PaymentIntent succeeds. Verify the webhook signature and Stripe source IP, wait for `payment_intent.succeeded` and retrieve the Mandate to confirm `active` before attempting a later charge with the saved PaymentMethod and `off_session=true` (lines 11, 75–83, 85–113).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Save payment details during a Touch 'n Go payment” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 server-side Accounts v2 and Customers v1 flows, Touch 'n Go preview access does not include recurring access. Without separate recurring access, requests using `setup_future_usage` or a SetupIntent return an error. Contact Stripe to request access. For saving during payment, use `setup_future_usage=off_session` because `on_session` is unsupported (lines 9–11, 35, 39–73). An off-session charge fails without an active mandate. The initial redirect leaves the PaymentIntent at `requires_action` with a pending mandate. Wait for customer completion and `payment_intent.succeeded`, verifying the webhook signature and Stripe source IP. Expand `latest_charge` on the PaymentIntent, read `payment_method_details.touch_n_go.mandate` on the Charge and retrieve the Mandate to verify `active` before charging (lines 75–79). Supply `return_url` for the initial payment. It is optional for the later off-session payment using the saved method (lines 37, 81–113). In testing, failed authentication moves the PaymentIntent from `requires_action` to `requires_payment_method`, while successful authorization moves it to `succeeded` (lines 115–119).

Approved in the independent source review.

## S4184 · Set up future Touch 'n Go payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-touch-n-go-set-up-future-payments.md` → `raw/stripe-payments-touch-n-go-set-up-future-payments-2026-12-29.md`.

**For “Set up future Touch 'n Go payments”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers server-side Stripe integrations using Accounts v2 or Customers v1. You need a Stripe account and separately enabled recurring access beyond Touch 'n Go preview access. Ask Stripe for recurring access. Restricted keys need write permission for Checkout Sessions, PaymentIntents, SetupIntents and PaymentMethods and read permission for Mandates (lines 9–11, 17–33). Create a `touch_n_go` PaymentMethod and confirm a SetupIntent with its ID, the customer’s ID, `usage=off_session`, authorization in `mandate_data` and a `return_url`. Neither `on_session` nor single-use SetupIntents are supported. The examples identify the customer with `customer_account` for Accounts v2 or `customer` for Customers v1 (lines 39–81). Redirect the customer to `next_action.redirect_to_url.url` to complete setup. Verify webhook signatures and Stripe source IPs, wait for `setup_intent.succeeded` and retrieve the SetupIntent’s Mandate to confirm it is `active` (lines 83–87). You can then attempt a later off-session charge by creating and confirming a PaymentIntent with both IDs, amount, currency and `off_session=true`. Setup success establishes authorization for future use. The later payment is a separate attempt (lines 89–121).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Set up future Touch 'n Go payments” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 server-side Touch 'n Go flow for Accounts v2 and Customers v1, preview access alone leaves requests using `setup_future_usage` or a SetupIntent subject to an error. Contact Stripe to request separate recurring access (line 9). Use `usage=off_session` because `on_session` and single-use SetupIntents are unsupported. Record customer authorization in `mandate_data` and provide a setup `return_url` (lines 47–81). An off-session charge fails without an active mandate. After redirecting the customer for setup, verify webhook signatures and Stripe source IPs, wait for `setup_intent.succeeded` and retrieve the Mandate identified by the SetupIntent’s `mandate` field. Check that its status is `active` before attempting the charge (lines 83–87). The subsequent saved-method PaymentIntent with `off_session=true` does not require a `return_url` (lines 91–121).

Approved in the independent source review.

## S4185 · TrueMoney payments

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-payment-methods.md` → `wiki/sources/source-stripe-payments-truemoney.md` → `raw/stripe-payments-truemoney-2026-12-29.md`.

**For “TrueMoney payments”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers businesses with US Stripe accounts accepting TrueMoney payments in THB from Thai customers. Applicants enter their email to join the waitlist. Stripe reviews applications and contacts eligible applicants. The customer selects TrueMoney at checkout, approves the payment on TrueMoney and returns to the business’s website (lines 9–11, 55–59, 72–74, 84–90). Businesses must have separate recurring payments preview access before saving or reusing TrueMoney or using Subscriptions or Invoicing. They can request access through their Stripe representative. Once the customer authorizes a saved mandate, the business can charge the wallet off session without another redirect. Only `off_session` is supported for `setup_future_usage` and SetupIntent `usage` (lines 61–70, 96–104). Both one-time and recurring payments have a documented range of 20–50,000 THB, subject to custom account limits and settlement-currency minimums (lines 106–111).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “TrueMoney payments” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For US Stripe accounts accepting TrueMoney payments in THB from Thai customers, the December 29, 2026 guide says customers cannot dispute a payment or file a chargeback. Encourage customers to contact the business directly. The business can issue a full or partial refund up to 365 days after the original payment by default. A different refund window set by Stripe for the account takes precedence (lines 9, 55–59, 113–121). Create the refund in the Dashboard or through the Refunds API. It starts as `pending`. Verify webhook signatures. For accounts receiving `refund.updated` and `refund.failed`, the former signals success and the latter failure. For legacy events, listen for `charge.refund.updated` and check the Refund’s `status` for `succeeded` or `failed`. A failed refund returns the amount to the business’s Stripe balance (line 117).

Approved in the independent source review.

## S4197 · Stripe Vault

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-vault.md` → `wiki/sources/source-stripe-payments-vault.md` → `raw/stripe-payments-vault-2026-12-29.md`.

**For “Stripe Vault”, who can use the documented flow, what must they do and what result should they expect?**

For Stripe Payments, a business obtains the customer’s consent to save a card for future payments. When the customer enters the card in Checkout or the Payment Element, the number goes directly to Stripe. Stripe Vault stores the card as a `PaymentMethod` associated with the business’s `Customer`. The integration reuses the same `PaymentMethod` ID for later payments without handling the card number, even when Stripe uses a network token for an eligible payment (lines 9, 21, 25–27). For the separate agentic tokens private preview, an agent platform can use an eligible card saved on its Stripe account or collect a new one. Once the customer approves a purchase, the agent can pay with an agentic token and a single-use code for the approved amount (line 35).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Stripe Vault” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

To use Stripe Vault and Forward, you must have a dedicated Stripe account team and request access from that team. You can forward saved card details only to a supported processor or an eligible PCI-compliant backup vault (line 31). Agentic tokens are a separate private preview. Agent platforms should review the enrollment requirements, and the agent can use a token and single-use code only for the customer-approved purchase amount (line 35). For storage without processing payments on Stripe, the guide offers email registration to hear about availability. Registration does not establish access (lines 37–49).

Approved in the independent source review.

## S4227 · Processing external network tokens

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-network-tokens.md` → `wiki/sources/source-stripe-processing-external-network-tokens.md` → `raw/stripe-processing-external-network-tokens-2026-12-29.md`.

**For “Processing external network tokens”, who can use the documented flow, what must they do and what result should they expect?**

Stripe’s December 29, 2026 guide covers server integrations with an external Visa or Mastercard network token vault. Request American Express or Discover access through Stripe Support. The Stripe account must have raw card data API access even for a token plus the underlying card’s last four digits, or Stripe rejects the request with HTTP 402 (lines 7–15, 325). For a one-time payment, create the PaymentIntent with `confirm=true`, the full token number and token expiration, and the underlying card’s `last4` if omitting its number. The example uses `2026-12-16.preview` (lines 17–38, 43–53). Include a fresh cryptogram for on-session payments and first recurring use. Subsequent transactions with a network transaction ID omit it. Set Visa ECI to `05`, `06` or `07` with the cryptogram and omit ECI for Mastercard (lines 51–53, 61–73, 329–330). Stripe creates and returns a PaymentMethod during processing. That response alone does not establish payment success. To save the token without charging the customer, confirm a SetupIntent with the Customer ID and an on-session cryptogram when applicable. Successful setup returns a reusable PaymentMethod ID attached to the Customer (lines 19, 99–116, 138, 180–196, 335–345).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Processing external network tokens” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For a server integration processing externally vaulted Visa or Mastercard tokens, Stripe’s December 29, 2026 guide requires raw card data API access and shows the retry using `2026-12-16.preview` (lines 9–15, 347–350). If a payment using a cryptogram returns `authentication_required`, the PaymentIntent moves to `requires_payment_method`. The network has consumed the original cryptogram. Reconfirm the same PaymentIntent with a fresh `payment_method_options.card.network_token.cryptogram`, set `payment_method_options.card.request_three_d_secure` to `any` and handle 3DS before authorization. Apply the same retry to a SetupIntent returning `authentication_required`. For transactions without a cryptogram, Stripe handles 3DS internally and returns the final authorization outcome on the first confirmation (lines 335–345, 365–377). In the dedicated Visa sandbox test with token `4000098400030108` and a cryptogram, reconfirmation leads to `requires_action`. Complete the challenge and retrieve the PaymentIntent to verify `succeeded`. This is a test outcome, not a guarantee for other payments (lines 88–97).

Approved in the independent source review.

## S4239 · Provision and deploy apps with AI agents

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-agent-skills.md` → `wiki/sources/source-stripe-provisioning-mcp.md` → `raw/stripe-provisioning-mcp-2026-12-29.md`.

**For “Provision and deploy apps with AI agents”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe MCP guide covers users of connected AI agents and builders adding provisioning to their agents. Users select their own live-mode Stripe account, grant provisioning write access and finish provisioning setup. The agent must check that the connection exposes provisioning operations, confirm the account if several are available and call `GetV2ProvisioningEligibility`. If ineligible, the user completes setup and the agent re-lists accounts and checks again. Sandbox and test-mode connections cannot provision, although the selected live account can provision sandbox keys (lines 15–32, 93–111, 285–291). With user approval where required, the agent selects services from the account’s catalog, connects providers when needed and waits for resources to reach `complete`. Deployment also requires a shell and local files to build and upload a ZIP. Without them, offer only provisioning and domains (lines 101–103, 130–161, 252–258). The agent deploys a ready artifact to the Vercel project using `deploy` version 1. Preview is the default unless production is requested or required by an export or custom domain. A successful deployment gets a new URL. Check the execution status, newest URL and any database-backed path before claiming the app works or is public. Preview access may require a Vercel login (lines 123–128, 165–189, 218–231, 260–265).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Provision and deploy apps with AI agents” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe MCP guide requires a successful production deployment on the target Vercel project before the agent can attach a custom domain with `add_domain` version 1. A preview deployment does not qualify. If the operation returns `deployment_required`, obtain approval for the live-site change, deploy to production, confirm success and then retry attachment (lines 123–128, 184–193, 252–265, 344). The domain redirects `www` to the bare hostname by default with HTTP 308. Send `redirect_www: false` only if the user opts out. For an externally registered domain, give the user the returned DNS records. For a managed Squarespace domain, check `misconfigured` before updating DNS and repeat `add_domain` with a new idempotency key until it is false. If `verification` contains a TXT challenge, show it to the user and stop because the Squarespace configuration cannot set it. Verify HTTPS and any expected redirect before reporting that the domain works (lines 195–216, 218–231, 264–267, 346).

Approved in the independent source review.

## S4258 · Delinquency recommendations

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-delinquency-recommendations.md` → `raw/stripe-radar-delinquency-recommendations-2026-12-29.md`.

**For “Delinquency recommendations”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers platforms with private-preview access. To get the latest recommendation for a connected account, list Evaluation Outcomes filtered by `account_details.account` and `type=delinquency`, with `limit=1` because the newest-first list includes historical outcomes. The examples use `2026-12-16.preview` (lines 9–15, 31–51). Read `risk_reserve.action` on each control of type `risk_reserve` to see whether Stripe recommends setting or updating, maintaining or clearing the reserve. The outcome includes supporting signals and expected financial impact when quantifiable. The platform reviews the latest recommendation against the account’s current state and decides whether to act. Retrieval makes no automatic account change (lines 13–23, 56–77).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Delinquency recommendations” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For platforms with private-preview access, the December 29, 2026 guide treats a connected account’s recommended reserve as the total configuration to achieve. Before applying `update_reserve`, review active reserve plans and held funds. Updating a plan changes future reservations only, so the platform may need to adjust or release existing holds separately. Check `sweep_available_funds` to see whether the target also covers already available funds (lines 9–15, 62–75, 79–83). Even a 100% reserve recommendation does not require rejecting the account. The platform should decide under its own risk policies, considering any revenue outside Stripe payments (lines 85–89).

Approved in the independent source review.

## S4283 · Manage bank payment return risk

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-radar.md` → `wiki/sources/source-stripe-radar-transaction-risk-prevention-bank-payments.md` → `raw/stripe-radar-transaction-risk-prevention-bank-payments-2026-12-29.md`.

**For “Manage bank payment return risk”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide limits this private preview to invited users. Request access through Stripe’s account team or form. Obtain Stripe’s approval before enrollment if checkout accepts only bank payments or your business is primarily a consumer lender, a buy now, pay later provider, a residential landlord or property manager, or an employer making employment-related payment decisions. Stripe can limit or revoke access (lines 13–15, 39–46). Use ACH Direct Debit through `us_bank_account`, or SEPA Direct Debit through `sepa_debit` only when Stripe processes the payment. Legacy `ach_debit` is unsupported. For Stripe-processed `us_bank_account` payments, confirming a `PaymentIntent` or `SetupIntent` triggers automatic evaluation. For external ACH processing or evaluation before creating a `PaymentIntent`, call Payment Evaluations with the payment method, amount and required `customer_details` (lines 48–72, 289–336). Backtest a Dashboard reroute rule before activation. The suggested starting threshold is 75, and bank risk signals evaluate only in live mode (lines 242–264). Stripe enforces matching reroutes before submission. No funds move, the charge is final and the customer can use another payment method on the same `PaymentIntent` (lines 212–214, 266–279). For externally processed ACH, your integration receives a `continue` or `reroute` recommendation based on bank return risk. Handle `reroute` by asking the customer to pay another way. A fraud-based `block` recommendation takes precedence, and the API never recommends `review` (lines 56–72, 367–369). Report external outcomes within four business days of evaluation. Stripe records its own outcomes automatically (lines 371–407). Use bank return outputs only to manage individual debit risk. Never use them to block or decline payments, make or inform eligibility decisions, set or change customer pricing or terms, or build or supplement customer profiles, scores or datasets. Do not retain or reuse scores or attributes for later customer evaluation or distribute them for prohibited uses (lines 25–37).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Manage bank payment return risk” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 invitation-only private preview, a high bank return score predicts a funding failure and does not establish fraud. Radar rejects block rules based on that score or bank account attributes. For Stripe-processed ACH and SEPA Direct Debits, use a backtested reroute rule to prevent submission. Bank risk signals evaluate only in live mode (lines 13, 25–37, 48–60, 206–214, 242–264). When `outcome.type` is `rerouted`, no funds move and you cannot retry the final charge. Ask the customer for a different payment method and reconfirm the same `PaymentIntent` from `requires_payment_method`. Avoid automatic retries on the same bank account. For invoices or off-session payments, email the customer and check retry settings (lines 212–214, 266–287). A Stripe review rule allows submission and opens a review without holding the debit. The `PaymentIntent` enters `processing` and reaches `succeeded` if the debit clears. A bank return remains possible. Approving closes the review and leaves the payment in place. Refund an accepted payment to reverse it (lines 434–449, 469–480). For externally processed ACH, Radar cannot recommend review. Handle `reroute` by offering another payment method. A separate fraud-based `block` recommendation takes precedence. If no debit was attempted after rerouting, call `report_payment` without an outcome, then use the returned payment record ID to call `report_payment_attempt_canceled` with `reason=rerouted` within four business days of evaluation (lines 50–62, 367–369, 396–407).

Approved in the independent source review.

## S4310 · Run a report from the Reports v1 API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-financial-reporting.md` → `wiki/sources/source-stripe-reports-v1-api.md` → `raw/stripe-reports-v1-api-2026-12-29.md`.

**For “Run a report from the Reports v1 API”, who can use the documented flow, what must they do and what result should they expect?**

For an existing Stripe Reports v1 API integration, use a live-mode API key. A restricted key needs `report_runs_and_report_types_read` to create runs and retrieve report types and runs. Report eligibility varies by user. Stripe directs new integrations to Reports v2 (L9–21, L155). Retrieve the desired `ReportType`, check `data_available_start` and `data_available_end` in Unix seconds, and create a `ReportRun` with the report type ID and its required parameters (L27–48, L60–74). The run starts `pending`. Retrieve the run or listen for `reporting.report_run.succeeded`. On `succeeded`, use your API key to download the CSV at `result.url`. A failed run produces `reporting.report_run.failed` instead. Dashboard runs do not trigger reporting webhooks (L76–96, L111–136, L142–149, L157–161).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Run a report from the Reports v1 API” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For an existing Stripe Reports v1 API integration, a webhook listening for all events misses `reporting.report_type.updated`. Explicitly subscribe a live-mode webhook to that event and verify incoming signatures. Stripe does not send these updates to Connect webhook endpoints or sandboxes (L9, L52–56, L153). Updates are published at 00:00 and 12:00 UTC, but the available data can advance between notifications. Retrieve the `ReportType` to check the latest `data_available_end` before requesting a run for the desired range (L52–56, L157). Stripe may throttle simultaneous runs per account. If a request returns HTTP 429, wait for some pending runs to finish before requesting more (L163).

Approved in the independent source review.

## S4396 · Security logs and alerts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-security.md` → `wiki/sources/source-stripe-security-logs-and-alerts.md` → `raw/stripe-security-logs-and-alerts-2026-12-29.md`.

**For “Security logs and alerts”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide describes private-preview streaming for Stripe accounts with the relevant destination enabled. Enter your email to request access. Destination choices depend on account enablement, including whether you can use Google Cloud Storage (lines 7–19, 21–23, 50–52). Create an Amazon S3 or enabled Google Cloud Storage bucket you control, configure the log destination with an optional path prefix and set your tools or SIEM to read the bucket. Stripe then delivers selected account activity as gzip-compressed JSONL files. Deduplicate by activity log ID and restrict access to potentially identifying data (lines 23, 27–42, 48). Delivery starts after configuration, with no backfill, API request logs or Stripe-generated security alerts (lines 50–54).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Security logs and alerts” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 private preview, streaming to Amazon S3 or account-enabled Google Cloud Storage starts only after you configure the destination. Plan audit coverage accordingly because Stripe does not backfill earlier logs, and the stream excludes API request logs and Stripe-generated security alerts (lines 9–11, 23, 50–54). Your ingestion pipeline must handle duplicate records by deduplicating on each activity log’s ID. Restrict access according to your organization’s security and privacy policies because delivered logs can contain user identifiers and IP addresses (lines 38–42).

Approved in the independent source review.

## S4397 · Get started

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-security.md` → `wiki/sources/source-stripe-security-logs-and-alerts-get-started.md` → `raw/stripe-security-logs-and-alerts-get-started-2026-12-29.md`.

**For “Get started”, who can use the documented flow, what must they do and what result should they expect?**

You need a Stripe account enabled for the private preview, Dashboard access to configure destinations, permission to manage the destination bucket and separate permission to read delivered objects. Choose an enabled provider. Google Cloud Storage (GCS) also requires GCS preview access. If GCS is missing from the form, request access from security-product@stripe.com (lines 27–33). In Security logs and alerts, configure Activity logs for one destination per log type. For Amazon S3, use a general purpose bucket, enter its URL and the owner’s 12-digit AWS account ID, and add the Dashboard policy statements. Customer-managed KMS encryption also requires key authorization for Stripe’s delivery role (lines 44–56, 60–71, 83–89). For GCS, enter the bucket URL and owning project number, not the project ID. Grant the exact Stripe service account shown for your environment Storage Object Creator and Storage Bucket Viewer (Beta) on the bucket (lines 97–122). Create the destination to save the configuration. After supported account activity, check the configured bucket and prefix, download and decompress a `.jsonl.gz` file, and inspect its records. If you use a SIEM, confirm it reads and parses the files (lines 130–157).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Get started” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s private preview, saving an Amazon S3 or Google Cloud Storage (GCS) activity log destination does not verify bucket access, GCS ownership or delivery. Only one destination is allowed per log type, so edit an existing activity log destination instead of adding another (lines 27–33, 60, 103, 130, 166). If files are missing, confirm supported activity occurred after setup and check the bucket, prefix and expected owner (line 167). For S3, check the Dashboard policy statements, prefix permissions, explicit denies and organizational resource control policies. Have your AWS administrator verify any customer-managed KMS key permissions. Stripe omits the `x-amz-server-side-encryption` header, so a policy requiring that header blocks delivery (lines 41–42, 89, 168, 170). For GCS, which requires separate preview access, verify the owning project number and both bucket-level roles for the exact Stripe service account shown for your environment. If domain-restricted sharing blocks access, ask your Google Cloud administrator for an exception limited to that identity and bucket. Successful ownership checks are cached and cannot guarantee ownership remains unchanged before object creation (lines 30–33, 115–126, 169). Confirm recovery by inspecting a delivered file (lines 136–153).

Approved in the independent source review.

## S4401 · Growth signals

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-growth-signals.md` → `wiki/sources/source-stripe-signals-growth-signals.md` → `raw/stripe-signals-growth-signals-2026-12-29.md`.

**For “Growth signals”, who can use the documented flow, what must they do and what result should they expect?**

A business can use Stripe’s documented `2026-11-18.preview` flow to inform decisions for eligible US-based Link customers. Request one or more growth signals through Account Evaluations using an account ID, customer ID or email address. An associated Account or Customer object is optional. The response typically includes a category and raw score per requested signal. Stripe recommends starting with the category. Use the results to select an offer and review both signals’ permitted uses before choosing other offers. After the customer responds, report a `custom_marketing_action` through Account Activities with `account_evaluation` set to the evaluation ID that informed the action (lines 9, 19, 23–42, 72–89, 92–100).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Growth signals” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s `2026-11-18.preview` example for eligible US-based Link customers, buyer classification returns `buyer_type` of `unknown` with `buyer_type_score` set to `null`. The business’s example code selects a 30-day trial if `buyer_type` is `business` or affinity `level` is `very_strong`, otherwise 14 days. An unknown buyer type alone does not qualify, but very strong affinity still qualifies. Review the permitted uses of both signals before choosing other offers (lines 9, 28, 42, 55–67, 74–83).

Approved in the independent source review.

## S4402 · User affinity

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-growth-signals.md` → `wiki/sources/source-stripe-signals-growth-signals-user-affinity.md` → `raw/stripe-signals-growth-signals-user-affinity-2026-12-29.md`.

**For “User affinity”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide describes a Stripe Growth Signals Preview Service for businesses evaluating US-based Link customers. When creating an evaluation with the Account Evaluations API linked at version `2026-11-18.preview`, include `user_affinity` in `requested_signals` and identify the customer by account ID, customer ID or email address (lines 9–13, 45). The result estimates purchase likelihood. Eligible customers receive `standard` for scores from 40 to below 60, `strong` from 60 to below 80 or `very_strong` from 80 through 100. Ineligible customers and those below 40 receive `level` of `unknown` and `score` of `null` (lines 19–28). You can use the signal to select recommendations, benefits or offers. You cannot tailor prices based on individual characteristics or inferred willingness to pay. Scores are Stripe Output Data subject to your Stripe agreement (lines 43–45).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “User affinity” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s December 29, 2026 Growth Signals preview guide for US-based Link customers, a business requesting `user_affinity` through the Account Evaluations API linked at version `2026-11-18.preview` receives `unknown` with a `null` score for both ineligible customers and customers scoring below 40. Treat the affinity as unknown because the result does not distinguish the two cases (lines 9–13, 19–28, 45). In a sandbox, a missing or unmatched email suffix also produces `unknown`. To test a specific level, place its documented suffix immediately before `@` (lines 30–39). Retrieve account signals within 90 days of creation because list requests omit older signals (line 15). The pilot is a Preview Service and scores are Stripe Output Data subject to your Stripe agreement. You may target recommendations, benefits and offers, but may not tailor prices based on individual characteristics or inferred willingness to pay (lines 43–45).

Approved in the independent source review.

## S4403 · User buyer classification

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-growth-signals.md` → `wiki/sources/source-stripe-signals-growth-signals-user-buyer-classification.md` → `raw/stripe-signals-growth-signals-user-buyer-classification-2026-12-29.md`.

**For “User buyer classification”, who can use the documented flow, what must they do and what result should they expect?**

If you use Stripe’s user buyer classification pilot, a Preview Service, create an evaluation through the Account Evaluations API linked at version `2026-11-18.preview`. Include `user_buyer_classification` in `requested_signals` and identify your customer by account ID, customer ID or email address (December 29, 2026, lines 11–13 and 41). A `buyer_type` of `business` indicates a very high likelihood of purchasing for a business. The API returns a `buyer_type_score` only for eligible customers estimated to be buying for a business. For ineligible customers and those without an estimated business association, the API returns `buyer_type` of `unknown` and `buyer_type_score` of `null` (lines 19–26). You can retrieve account signals for up to 90 days after creation. List requests omit older signals (line 15). You can target recommendations, benefits or offers, but must not tailor prices to individual characteristics or inferred willingness to pay. Scores are Stripe Output Data subject to your Stripe agreement (lines 39–41).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “User buyer classification” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In Stripe’s user buyer classification Preview Service, requesting `user_buyer_classification` through the Account Evaluations API linked at version `2026-11-18.preview` does not guarantee a score (December 29, 2026, lines 13, 19 and 41). The API returns a `buyer_type_score` only for eligible customers estimated to be buying for a business. For ineligible customers and those without an estimated business association, the API returns `buyer_type` of `unknown` and `buyer_type_score` of `null`. Treat this classification as unresolved. It does not establish that the customer is buying as an individual (lines 19–26). In a sandbox, insert `_user_buyer_classification.business` immediately before `@` in the email address to test a scored result. Without a matching suffix, the API returns `unknown` as the buyer type (lines 30–35). You can retrieve account signals for up to 90 days after creation. List requests omit older signals (line 15). Use results for growth recommendations, benefits or offers, and never tailor prices based on individual characteristics or inferred willingness to pay. Scores are Stripe Output Data subject to your Stripe agreement (lines 39–41).

Approved in the independent source review.

## S4441 · Change your app's ID

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-apps.md` → `wiki/sources/source-stripe-stripe-apps-change-app-id.md` → `raw/stripe-stripe-apps-change-app-id-2026-12-29.md`.

**For “Change your app's ID”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe Apps guide requires you to sign in to the account that owns the app and have ID changes enabled for that app. An app role or installation alone does not establish ownership. Contact Stripe support if ID changes are disabled (lines 23–25, 112, 119–125). Finish or cancel uploads, choose an eligible ID and, if using OAuth, register both sandbox and live redirect URLs for the requested ID before changing it. Retain registrations used by installed builds (lines 26–40, 82–87). In the Dashboard, select the app under Created apps, edit App ID on Details and confirm Update App ID. Alternatively, sign in with `stripe login`, upgrade the apps plugin and run `stripe apps update-public-id <public_id>` from the project directory. Check the owning account and both IDs before confirming. The CLI defaults to test credentials. Use `--live` for live credentials. The `--yes` flag skips confirmation and is required for non-interactive or JSON-output runs (lines 24–25, 44–65). A successful change takes effect immediately, preserving the same app, listing ID and installed builds. The CLI uploads nothing. Dashboard changes leave the local manifest unchanged. Apps plugin 1.29.0 or later synchronizes it through the command or before upload. Upload and release separately to distribute updated builds (lines 17, 51, 65–76, 129–133).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Change your app's ID” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe Apps guide documents a normal limit of five distinct public IDs per app, including the initial ID. If the app reaches that limit, sign in to its owning account and switch back to a previously assigned ID through the Dashboard or Stripe Apps CLI, or contact Stripe support. ID changes must be enabled for that app. An app role or installation alone does not establish ownership (lines 23–25, 40, 89–99, 114, 119–125). Switching back uses no additional slot. All previous IDs remain reserved aliases. A previous ID may contain uppercase letters or end in `.`, `_` or `-`, but case-only changes remain prohibited and the other rules still apply (lines 34–40, 99–101). If the CLI connection ends before a result arrives, check the current ID before requesting a different one. Retrying the same ID consumes no additional slot if the first request succeeded (lines 143–147). Subsequent uploads must submit the current ID. If an older client submits a previous ID, set the manifest’s `id` to the value named in the error and retry. Apps plugin 1.29.0 or later updates the manifest before upload. Versioned custom object uploads require plugin 1.25.0 or later after an ID change. The older-plugin guard applies only to an existing versioned custom object group under an earlier ID. Upgrade with `stripe plugin upgrade apps` and retry (lines 73–74, 127–141).

Approved in the independent source review.

## S4578 · Manage tax certificates

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-certificates.md` → `raw/stripe-tax-certificates-2026-12-29.md`.

**For “Manage tax certificates”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers Stripe accounts enabled for the Tax Certificates private preview. Contact Stripe support to sign up and sign in to the intended account to check access. Set up Stripe Tax and a customer tax exemption, save its ID and use API version `2026-11-18.preview`. Restricted keys need `file_write` to upload and `customer_write` to create a certificate (lines 13–21). Upload a PDF of at most 10 MiB (10,485,760 bytes) with `purpose=tax_certificate` in the same account and mode as the exemption. Upload alone does not attach it. Create the certificate with the returned file ID and the exemption ID. The file must be unattached and the exemption must have no active certificate. Stripe returns a `tax.certificate` with its own ID and both supplied IDs (lines 9, 25–53). You must check that the document supports the exemption. Attachment neither validates it nor changes tax calculations (line 11).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Manage tax certificates” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe Tax Certificates private-preview guide requires an enabled account and API version `2026-11-18.preview`. Each customer exemption permits one active certificate. Creating a second returns `tax_exemption_already_has_certificate` (lines 9, 19–21, 53). To replace it, upload a new PDF of at most 10 MiB (10,485,760 bytes) with `purpose=tax_certificate` in the exemption’s account and mode, delete the existing certificate by ID, then create the replacement with the new file ID and exemption ID. Restricted keys need `file_write` for upload and `customer_write` for deletion and creation. A file attached to another certificate cannot be used (lines 21, 25, 41–51, 70–80). If creation fails, the exemption has no certificate until creation succeeds. Its tax treatment stays the same. Deletion preserves the uploaded file and leaves the old certificate retrievable with `deleted=true` but absent from lists. To stop applying the exemption, delete the exemption itself (lines 78–82).

Approved in the independent source review.

## S4641 · Use Stripe Tax for California software tax (SB 122)

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-tax-supported-countries-united-states-california-software-tax.md` → `raw/stripe-tax-supported-countries-united-states-california-software-tax-2026-12-29.md`.

**For “Use Stripe Tax for California software tax (SB 122)”, who can use the documented flow, what must they do and what result should they expect?**

Sellers of qualifying prewritten software to California customers, including downloaded software and many remotely accessed SaaS products, should confirm applicability with a tax advisor, activate Stripe Tax, use accurate product tax codes and maintain an active California registration in Stripe Tax. Stripe’s December 29, 2026 guide says updated taxability rules apply automatically to transactions on or after January 1, 2027. The rules could still change before that date (L9–26, L36–45, L273). Adding a registration to Stripe does not register the business with California. Eligible sellers can ask Stripe to register for them. Do not collect in live mode before legal registration takes effect (L86–96). Set `automatic_tax[enabled]=true` when creating Checkout Sessions, invoices, subscriptions and payment links through the API, or enable calculation in the relevant Dashboard workflow. Update existing subscriptions and reusable payment links separately. For custom PaymentIntents, calculate tax separately, collect payment and record transactions and refunds without adding `automatic_tax` to the PaymentIntent (L98–107). Applicable exclusive tax increases the customer’s total, while inclusive tax reduces the seller’s proceeds excluding tax. A calculated amount alone does not establish payment collection (L76–84, L275–280).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Use Stripe Tax for California software tax (SB 122)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

California SB 122 buyer direct payment can shift use-tax responsibility to a buyer whose qualifying purchases from one seller exceed USD 5 million. Assess 2027 alone in 2027. From 2028, check the current and previous calendar years separately. When direct payment applies, the seller stops collecting on covered purchases and the buyer reports and pays any tax due to CDTFA (L145–151). Stripe Tax describes live monitoring starting January 1, 2027 for supported recorded transactions per Stripe account and `Customer` record. Connect requires the tax-liable account to own that record. Monitoring excludes Stripe Managed Payments and purchases outside Stripe Tax and does not combine accounts or customer records (L153–161). Review other records and permit requirements with a tax advisor. Notifications and exports do not change collection. Record qualifying treatment manually in the Dashboard or request separate private-preview access from Stripe for automatic direct payment. The preview can add an exemption after processing the transaction that takes tracked volume past the threshold. It does not stop collection on that transaction. Do not rely on the preview to verify buyer eligibility (L161–173, L175–193, L199–203).

Approved in the independent source review.

## S4658 · Encryption

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-encryption.md` → `raw/stripe-terminal-encryption-2026-12-29.md`.

**For “Encryption”, who can use the documented flow, what must they do and what result should they expect?**

Businesses using Stripe Terminal for in-person payments receive end-to-end encryption by default. Businesses in certain industries, such as healthcare and education, can check eligibility and enable optional paid, PCI-audited P2PE without additional integration to get started (L9, L11, L13). P2PE adds hardware security module decryption before Stripe sends payment data to card networks. Stripe reports reduced PCI audit scope and costs (L11). Once P2PE is enabled, consult the P2PE Instruction Manual for implementation guidance (L15).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Encryption” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

Stripe Terminal applies E2EE by default. P2PE is an optional paid feature for eligible businesses in certain industries, with healthcare and education given as examples (L9, L13). Even though getting started requires no additional integration, businesses must check eligibility and enable P2PE to use it (L11, L13). After enabling it, consult the P2PE Instruction Manual for guidance on implementing Stripe’s validated solution (L15).

Approved in the independent source review.

## S4659 · Use point-to-point encryption (P2PE)

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-encryption-p2pe.md` → `raw/stripe-terminal-encryption-p2pe-2026-12-29.md`.

**For “Use point-to-point encryption (P2PE)”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide directs Stripe Terminal users to check eligibility. Connect users must verify that both their charge type and reader ownership model support P2PE before enabling it (L7–11). For existing Apps on Devices users, Stripe checks deployments and requires noncompliant deployments to be updated first (L19). Submit new versions of previously auto-approved apps for Stripe’s manual review, deploy approved versions as mandatory to every reader in each deploy group, then select **Re-check and enable** after all deployments finish (L23–28). To enable P2PE, go to Dashboard **Settings** > **Terminal** > **Encryption** and select **Enable P2PE**. Once enabled, reboot readers to apply the setting (L15–17).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Use point-to-point encryption (P2PE)” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe Terminal guide says existing Apps on Devices users cannot enable P2PE while deployments remain noncompliant (L19). Stripe must manually review and approve the app version. From the enablement request onward, Stripe manually reviews all new versions and blocks noncompliant versions from new deployments (L23). For each app with a previously auto-approved version, upload a new version and submit it for manual review. After approval, make deployment mandatory so readers install it the next time they turn on, roll it out to all readers in each deploy group, and wait for every deployment to finish before selecting **Re-check and enable** under **Settings** > **Terminal** > **Encryption** (L25–28). Connect users must also verify charge type and reader ownership compatibility before enablement (L11). Reboot readers after enablement to apply P2PE (L17). To cancel the request or disable P2PE for the account, select **Disable** in the same settings. Terminal continues using end-to-end encryption after P2PE is disabled (L32).

Approved in the independent source review.

## S4660 · Point-to-point encryption (P2PE) and Connect

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-encryption-p2pe-connect.md` → `raw/stripe-terminal-encryption-p2pe-connect-2026-12-29.md`.

**For “Point-to-point encryption (P2PE) and Connect”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe Terminal Connect guide directs platforms to open **Settings** > **Connect** > **Terminal encryption** in the platform Dashboard and click **Allow P2PE enablement**. Connected accounts need this permission before they can configure P2PE. If Stripe flags noncompliant Apps on Devices deployments, the platform must make every platform deployment P2PE compliant and resubmit the request (lines 19–25). For direct charges, the connected account’s settings apply when it owns the reader. The platform’s settings apply to both direct and destination charges on platform-owned readers (lines 9–17).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Point-to-point encryption (P2PE) and Connect” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe Terminal Connect guide requires the platform to disable P2PE on all connected accounts before it can prevent them from enabling P2PE. Once all are disabled, the platform goes to **Settings** > **Connect** > **Terminal encryption** in its Dashboard and clicks **Disallow P2PE enablement** to prevent future enablement (lines 27–29).

Approved in the independent source review.

## S4679 · Dynamic Currency Conversion

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-features-dynamic-currency-conversion.md` → `raw/stripe-terminal-features-dynamic-currency-conversion-2026-12-29.md`.

**For “Dynamic Currency Conversion”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers businesses using Stripe Terminal smart readers or Tap to Pay on Android in the listed countries, for Visa and Mastercard transactions only (lines 13–16, 30, 48–73). Request private-preview access through the Terminal beta signup form and obtain Stripe approval before any use, including testing. A request or SDK methods alone do not establish enablement (lines 9–11, 36–38). Offer cardholders an informed choice to accept or decline DCC. They can compare the original and local currency prices, exchange rate and fees, and must actively choose DCC before processing to pay in their own currency (lines 18–28). DCC cannot be combined with on-receipt tipping or surcharging (line 32).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Dynamic Currency Conversion” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

The December 29, 2026 Stripe Terminal DCC private preview requires Stripe approval even for testing on smart readers or Tap to Pay on Android in the listed countries. Neither a beta request nor SDK methods establish account enablement (lines 9–16, 36–38, 48–73). Offer DCC only for Visa and Mastercard transactions and do not combine it with on-receipt tipping or surcharging (lines 30–32). Give cardholders an informed opportunity to decline and proceed with DCC only if they actively choose it before processing (lines 25–28). The business remains responsible for compliance even with Stripe’s pre-certified interfaces. Visa and Mastercard may withdraw eligibility, for example because of elevated disputes or verbal steering (lines 30–34).

Approved in the independent source review.

## S4759 · React Native SDK migration guide

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-terminal.md` → `wiki/sources/source-stripe-terminal-references-react-native-migration-guide.md` → `raw/stripe-terminal-references-react-native-migration-guide-2026-12-29.md`.

**For “React Native SDK migration guide”, who can use the documented flow, what must they do and what result should they expect?**

Developers migrating an existing Stripe Terminal React Native integration from `0.0.1-beta.33` to the first GA release, `6.0.0`, should review the support policy, install the package and adopt the updated APIs. Developers on `0.0.1-beta.34` need only the changes marked new in `6.0.0`, including the request and response type renames (December 29, 2026, lines 11–15 and 65–84). The supported toolchain includes React Native 0.83+, React 19.2+, iOS deployment target 16.0+ and Android `compileSdkVersion` 35+. React Native 0.83 requires the New Architecture. Rebuild both native apps, remove duplicate iOS Terminal dependencies and provide the required `localeConfig` at initialization (lines 19–36). Validate successful initialization, `null` for disconnected reader lookups and capture behavior matching the order flow, then test the applicable failure and recovery paths on both platforms (lines 144–146).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “React Native SDK migration guide” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For developers migrating Stripe Terminal React Native from `0.0.1-beta.33` to GA `6.0.0`, `createPaymentIntent` defaults to `automatic_async`. If the integration authorizes a payment and captures it separately on the server, explicitly set `captureMethod: 'manual'` to preserve that workflow. Test that capture behavior matches the order flow. Developers already on `0.0.1-beta.34` need only changes marked new in `6.0.0`, and the capture default is not marked new for them (December 29, 2026, lines 11–13, 44–52 and 146). A separate compilation failure affects beta.34 request literals annotated with `PaymentMethodOptions`. Rename the request type to `PaymentMethodOptionsParams` and replace the former response type `PaymentMethodOptionsResponse` with `PaymentMethodOptions` (lines 65 and 79–84).

Approved in the independent source review.

## S4792 · Integrate Treasury with Issuing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-examples-issuing-v2-financial-account.md` → `raw/stripe-treasury-connect-examples-issuing-v2-financial-account-2026-12-29.md`.

**For “Integrate Treasury with Issuing”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Treasury for platforms guide illustrates a Connect platform serving a GB business in GBP. Use a sandbox with Treasury for platforms access and its test keys for every request. Create the provider’s connected account with `merchant` and `money_manager` and request the illustrated card payments, bank account and GBP storage capabilities. The v2 examples use `2026-06-24.preview` (lines 9–23, 25–118, 196–213). List Issuing programs with `2026-06-24.preview` and create a matched program with `2026-12-16.preview`, both using `issuing_program_beta=v2`. Supply the connected account ID in `Stripe-Context`, the platform program ID in `platform_program` and `is_default=true`. The sample response shows `is_default=false`. Matching requests `card_creator`, and its update event confirms the request (lines 120–176). Collect the required information and update the connected account in its context, or send it a hosted `account_onboarding` link before expiration. Check `v2.core.account[configuration.money_manager].capability_status_updated` for active capabilities and verify fulfilled requirements and **Enabled** status (lines 178–192). Create the provider’s storage account, confirm **Open**, create a GB bank financial address, simulate funding and verify available funds (lines 194–302). In the connected account’s context, create a cardholder and a virtual card with the storage account ID in `financial_account_v2`. Expect a card ID, the financial account association and `issuing_card.created`. Activate the card if its status defaulted to `inactive` (lines 304–306, 373–391, 500–511). Simulate an authorization and check Recent transactions and the available balance for a decrease by the authorized amount. The sample authorization is reversed and does not establish capture (lines 513–543, 562–563, 574–616).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Integrate Treasury with Issuing” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Treasury for platforms preview API example for a GB connected account using GBP, the Connect platform must use a sandbox with Treasury for platforms access and its test keys. Matching the Issuing program requests `card_creator`. Verify onboarding and money manager capability activation separately (lines 9–23, 27–41, 120–155, 178–192). Creating a card with the connected account’s storage account ID in `financial_account_v2` emits `issuing_card.created`, but omitting card status defaults it to `inactive`. The platform must update the card to `status=active` in the connected account’s `Stripe-Context` before that account can authorize spending. Physical cards also require a shipping address (lines 373–391, 484–506). Keep testing in the sandbox despite `livemode=true` in the card response. Use the connected account’s context for the authorization test helper and check Recent transactions and the financial account’s available balance. The guide calls for a decrease by the authorized amount, but its authorization example shows `approved=true`, `status=reversed` and no transactions. It does not establish capture or explain how reversal affects that balance (lines 452, 513–543, 562–563, 574–616).

Approved in the independent source review.

## S4836 · Use v2 APIs with Financial Accounts v1

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-legacy-v1-using-v2-with-v1.md` → `raw/stripe-treasury-connect-legacy-v1-using-v2-with-v1-2026-12-29.md`.

**For “Use v2 APIs with Financial Accounts v1”, who can use the documented flow, what must they do and what result should they expect?**

Existing Treasury for platforms integrations can retain v1 onboarding for connected accounts and Financial Accounts while using selected Money Management v2 APIs under `2026-12-16.preview`. Stripe advises against new v1 integrations. The preview covers v2 OutboundPayments in more than 100 destination currencies, recipient Accounts and PayoutMethods. USD financial addresses require separate Stripe enablement (December 29, 2026, lines 9–22, 34–40). The platform must apply `recipient` to recipient Accounts v2. Stripe automatically projects existing connected accounts and Treasury accounts. Platforms continuing to onboard or provision accounts must handle asynchronous projection. For a newly provisioned v1 Financial Account, the connected account’s v1 `treasury` capability must be active before projection begins. Stripe applies `money_manager` to the owner’s v2 Account and requests `business_storage.inbound.usd` and `business_storage.outbound.usd`. Wait for `v2.money_management.financial_account.updated` to confirm projection before requesting further money manager capabilities (lines 98–110, 114–126, 163–169). For v2 OutboundPayments, set `configuration.money_manager.capabilities.outbound_payments.bank_accounts.requested` or `configuration.money_manager.capabilities.outbound_payments.paper_checks.requested` to `true` for the intended method. Paper checks require separate Stripe access. The v1 `outbound_payments` feature is managed independently (lines 175–188). Use the projected v1 Financial Account ID directly in v2. Reservations and spending appear immediately on the shared v1 balance, and corresponding transactions remain visible through the v1 Transactions API (lines 26–32, 44–48).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Use v2 APIs with Financial Accounts v1” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Treasury for platforms integrations using Financial Accounts v1 with `2026-12-16.preview`, creating a v1 Financial Account does not establish immediate v2 usability. Projection requires the connected account’s v1 `treasury` capability to be active and then runs asynchronously. Using the ID too early can produce errors. Platforms provisioning new Financial Accounts, including for existing connected accounts, must accommodate projection and should wait for `v2.money_management.financial_account.updated` before requesting further v2 money manager capabilities. That event confirms projection, not payment completion. Stripe automatically projects existing objects, so platforms testing a fixed set can skip the integration update (December 29, 2026, lines 13–20, 104–126, 163–169). For v2 OutboundPayments, request the applicable v2 capability independently of the v1 feature. Paper checks require additional Stripe access. Disabling all money movement requires unrequesting all variants in both versions. A closed v1 Financial Account ID cannot fund a new v2 OutboundPayment (lines 175–188, 213). Testing requires a sandbox for the platform and connected account. Test mode keys on live accounts and test connected accounts created with those keys are unsupported. This sandbox restriction does not apply to live mode (lines 215–219).

Approved in the independent source review.

## S4849 · Savings financial accounts

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-for-platforms.md` → `wiki/sources/source-stripe-treasury-connect-savings-financial-accounts.md` → `raw/stripe-treasury-connect-savings-financial-accounts-2026-12-29.md`.

**For “Savings financial accounts”, who can use the documented flow, what must they do and what result should they expect?**

In Stripe’s December 29, 2026 Treasury for platforms guide, the platform must request savings access separately through its Stripe representative. Only UK Accounts v2 connected accounts with Treasury for platforms enabled and a storage financial account qualify. The platform must use API-based onboarding, present Stripe’s business savings terms to the connected account’s authorized representative and record acceptance after the representative agrees. Stripe-hosted onboarding is unsupported (L13–20, L62–85). Request inbound and outbound GBP `business_savings` capabilities under `money_manager`, inspect `configuration.money_manager` and `requirements`, and address outstanding requirements. Track `v2.core.account.configuration.money_manager.capability_status_updated` and verify both capabilities are active before attaching the savings account (L24–58, L87). The `2026-12-16.preview` example creates a GBP savings account. Each connected account can have only one (L91–105). Once its status is `open`, the platform can move funds only between that connected account’s storage and savings accounts using `OutboundTransfer` (L110–117, L152). Stripe posts the previous month’s realized interest on the second calendar day of each month. On `v2.money_management.earned_credit.succeeded`, retrieve the read-only credit by ID and record it when `type` is `interest` and `status` is `succeeded`. The rate is variable and Stripe provides no daily accrual data (L178–185, L210–220).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Savings financial accounts” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For the UK Accounts v2 Treasury for platforms savings flow documented on December 29, 2026, the platform must specify an open storage financial account owned by the same connected account when closing its savings financial account. The `2026-12-16.preview` example puts that storage account’s ID in `forwarding_settings.payout_method` (L17–18, L275–287). Stripe transfers the remaining balance and any unpaid interest accrued through the closure date to that destination. Keep the forwarding storage account open at least through the second calendar day of the following month so accrued interest can transfer successfully (L275, L289).

Approved in the independent source review.

## S4853 · Currency Conversions API

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-currency-conversions.md` → `wiki/sources/source-stripe-treasury-convert-funds-api.md` → `raw/stripe-treasury-convert-funds-api-2026-12-29.md`.

**For “Currency Conversions API”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers your Stripe payments balance and Treasury financial accounts. A Connect platform can also make requests on behalf of a connected account to convert its funds. Balance eligibility, restrictions and fees apply. Check eligible amounts by currency, then create a conversion. The `2026-12-16.preview` examples POST to `/v2/money_management/currency_conversions` with the payments balance type or financial account ID, the currencies and a source or destination amount. For an optional 5-minute rate guarantee, create an FX Quote and include its ID in the conversion. Funds become available in the destination currency immediately after the conversion completes (lines 7–19, 25–69, 71–94, 96–170, 184–186).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Currency Conversions API” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Connect conversions, the December 29, 2026 guide uses `2026-12-16.preview` API examples and states that balance eligibility, restrictions and fees apply. When a platform acts on behalf of a connected account, check the connected account’s properties to determine whether Stripe might bill the platform. If Stripe bills a different account, it converts the entire supplied source amount and charges the fee separately. Account for that separate charge when calculating costs. The platform can pass costs on to connected accounts to recover the expense (lines 19, 30–35, 53–58, 184–188).

Approved in the independent source review.

## S4854 · Availability and pricing

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury-currency-conversions.md` → `wiki/sources/source-stripe-treasury-convert-funds-availability.md` → `raw/stripe-treasury-convert-funds-availability-2026-12-29.md`.

**For “Availability and pricing”, who can use the documented flow, what must they do and what result should they expect?**

Stripe’s December 29, 2026 guide covers users converting funds in a payments balance or financial account. Check your location, currency pair and the daily limit for the destination currency in the applicable account column (lines 7–9 and 15–787). The source amount generally must be at least one major unit, with minimums of 5 HUF and 200 JPY. Payments balance conversions are also capped at 25 within 24 hours (lines 789 and 793–795). Stripe applies the higher applicable fee rate for the pair and specifies 1% of the converted amount for conversions to or from other currencies (lines 13 and 791). The tables describe pricing and limits without confirming individual account eligibility or execution.

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Availability and pricing” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For Stripe instant currency conversion, the December 29, 2026 guide limits users converting funds in a payments balance to 25 conversions within 24 hours, even if they remain below the daily amount limit. Check the destination currency and the correct account column for your location. The guide states the frequency cap only for payments balances (lines 9, 15–787 and 793–795). For example, the US table lists a daily financial account limit of 1,000,000 USD equivalent each for OUSD and USDC but gives no payments balance limit for either, so do not use the financial account figures for a payments balance (lines 774–787). For higher daily limits or additional currencies, contact icc-feedback@stripe.com. The guide offers no guarantee of approval (line 797).

Approved in the independent source review.

## S4859 · Download financial account statements

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-treasury.md` → `wiki/sources/source-stripe-treasury-statements.md` → `raw/stripe-treasury-statements-2026-12-29.md`.

**For “Download financial account statements”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers businesses downloading statements for their own `storage` financial accounts in the US or UK and `payments` financial accounts in the US only. Platforms providing accounts to connected accounts should use the separate Treasury for platforms guide. Stripe generates statements automatically after each monthly period ends without a request (lines 7–15, 45). For real transactions, sign in to the live Stripe account, open **Reports** → **Financial account statements**, select the financial account if you have several, find the period and click **Download**. Allow multiple Dashboard downloads if prompted. If previously blocked, enable them and click **Download** again (lines 19–29). You receive a separate English-language PDF for each available currency for that account and period, including opening and closing balances and posted activity. Repeat for other accounts or periods (lines 27–41).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Download financial account statements” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For a business’s own US or UK `storage` account or US-only `payments` account, the December 29, 2026 Dashboard guide describes monthly statements rather than real-time reports. Platforms providing financial accounts to connected accounts have separate guidance (lines 7–15, 45–47). Periods run from the account creation date, and Stripe generates each statement after the period ends. History starts no earlier than January 1, 2026 and depends on the opening date. If a statement is missing, verify the selected financial account and that the period has ended (lines 45–49). Transactions pending at period end do not appear as posted activity for that period. Compare the closing balance with the period-end balance, not today’s Dashboard balance (lines 51–55). If Stripe replaces a statement, download the version marked **Corrected**. Only the current version appears. You can’t edit it yourself. Report suspected errors to Stripe support with the financial account, currency, period and discrepancy (lines 57–61).

Approved in the independent source review.

## S4892 · Stripe Tax for Campfire

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-use-stripe-apps-campfire.md` → `raw/stripe-use-stripe-apps-campfire-2026-12-29.md`.

**For “Stripe Tax for Campfire”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe Tax for Campfire guide requires private-preview access. Request access by email before connecting. You need a Stripe role that lets you write tax transactions and manage Dashboard API keys, Stripe Tax configured with your business address and tax registrations, and the IT Admin or Super Admin role in Campfire (L11–15, L31–38). In Stripe Dashboard Tax connectors, select Campfire and **Continue to Campfire**, authorize the selected workspace in Campfire, then verify the Stripe account and select **Create connection** (L40–44). Each workspace can have only one active connection, and connecting does not import existing invoices (L76–77). Enter a valid customer shipping or billing address, use whole-number quantities and review each line’s tax before sending (L46, L60–61, L78). Stripe Tax calculates tax per line when you create or update the invoice and adds tax to taxable lines. Sending the invoice or receiving even a partial payment records a tax transaction. Later payments on that invoice do not count as additional sales (L9, L61).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Stripe Tax for Campfire” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Stripe Tax for Campfire private preview, use whole-number quantities on every line. One fractional quantity prevents tax calculation for the entire invoice or credit memo (L11, L35, L78). Supply a usable invoice shipping or billing address in Campfire. Stripe Tax falls back to billing when shipping is missing or unreadable and cannot calculate invoice tax if neither address is usable (L46, L60, L64–72). Check taxable line codes and review tax before sending because a missing or unsupported code silently triggers the preset product tax code (L46, L50–52). When applying a Campfire credit memo, match the invoice currency or Stripe Tax ignores the memo. Only matching products receive a taxable amount reduction, and leftover credit for one product cannot reduce another product’s taxable amount (L62, L79).

Approved in the independent source review.

## S4940 · NetSuite sales order payment page

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-netsuite.md` → `wiki/sources/source-stripe-use-stripe-apps-netsuite-sales-order-payment-page.md` → `raw/stripe-use-stripe-apps-netsuite-sales-order-payment-page-2026-12-29.md`.

**For “NetSuite sales order payment page”, who can use the documented flow, what must they do and what result should they expect?**

Businesses using the Stripe Connector for NetSuite with single-entity or OneWorld accounts can share the **Stripe Payment Page** link from an open sales order by email, PDF or another channel. New orders receive links automatically. For orders predating installation, run the one-time `Stripe Payment Page GUID Backfill` bundle, ID `581482` (L20, L42–48, L68). The customer uses the single-use Stripe Checkout link to pay the full total in a Stripe-supported order currency, with methods based on currency and region. Closed or cancelled orders cannot be paid through the page (L9, L17–18, L42–48, L72). The free flow ends when Stripe creates the payment. With payment sync, the connector attaches a customer deposit to the sales order and reconciles payouts in NetSuite (L22–26, L34–37, L64). If **Stripe Authorize Only** is checked, a supported method receives a full-amount hold and the business must capture separately to collect funds (L54–60).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “NetSuite sales order payment page” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

For an open NetSuite sales order, check **Stripe Authorize Only** before the customer opens the Stripe Connector payment link if you want a full-amount hold without immediate collection. Most cards support this option, while bank-based methods such as ACH generally do not (L48, L52–54, L60, L116). After customer authorization, verify the code in **Stripe Associated Charge ID**. Capture through the Payment Linker add-on by creating an invoice from the sales order, or capture manually in the Stripe Dashboard (L58, L116). Card authorizations expire after 7 days. Without timely capture, the hold is released and the customer is not charged. Payment Linker can bill a saved payment method for the full amount if authorization fails (L60). Before saving a method for future or off-session charges, obtain the customer’s explicit agreement and disclose storage and use in Checkout and your terms of service (L78–82).

Approved in the independent source review.

## S4968 · Stripe Tax for QuickBooks Online

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-use-stripe-apps-quickbooks.md` → `raw/stripe-use-stripe-apps-quickbooks-2026-12-29.md`.

**For “Stripe Tax for QuickBooks Online”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 guide covers users with Stripe Tax for QuickBooks Online private-preview access. Enter your email address to request access (lines 13–22). You need QuickBooks Online sales tax enabled, Stripe Dashboard permission to write tax transactions and manage API keys, and Stripe Tax configured with your origin address and registrations. Enter a business name for every QuickBooks customer and a shipping or billing address for each customer you invoice. No QuickBooks tax agency is required (lines 11–34). Mark all products taxable, authorize the QuickBooks account through Stripe Dashboard Tax overview, verify the Stripe account and create the connection (lines 36–51). For invoices and refund receipts, select Automatic Calculation, save without sending, wait a few seconds, refresh and verify the tax. Stripe Tax writes tax back to each line item and records the transaction when you email the document from QuickBooks. Saving alone does not record an invoice transaction. Create refund receipts only through the Refund quick action on an invoice already emailed from QuickBooks and preserve its reference note exactly (lines 9, 53–64, 66–88).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Stripe Tax for QuickBooks Online” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Stripe Tax for QuickBooks Online private preview, users with a configured connection must email the original invoice from QuickBooks before creating a refund receipt. Use only that invoice’s Refund quick action. Leave the original-invoice reference note exactly as QuickBooks created it. Editing it, adding text or removing it prevents Stripe Tax from matching and recording the refund (lines 11, 25–34, 46–51, 76–84). Select Automatic Calculation on the refund receipt, save without sending, wait a few seconds, refresh and confirm the tax is correct. Email the receipt from QuickBooks to record the tax transaction in Stripe (lines 60–64, 85–88).

Approved in the independent source review.

## S4969 · Stripe Tax for Rillet

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-tax.md` → `wiki/sources/source-stripe-use-stripe-apps-rillet.md` → `raw/stripe-use-stripe-apps-rillet-2026-12-29.md`.

**For “Stripe Tax for Rillet”, who can use the documented flow, what must they do and what result should they expect?**

The December 29, 2026 Stripe Tax for Rillet guide covers organizations with private preview access. You can request access by email. You need Dashboard permission to write tax transactions and create API keys, Rillet Organization settings access to create a key and webhook, configured Stripe Tax origin and registrations, and a shipping or billing address for each invoiced customer (L11–22, L31–39). Test in matching sandboxes first, configuring sandbox tax settings separately. In Dashboard Tax overview, add Rillet, supply a writable Rillet API key, register the generated webhook URL in Rillet for Invoice Created, Updated, Deleted and Payment updated events, return the signing token to the Dashboard and create the connection. Use matching live environments for live setup (L41–62, L101–111). Stripe Tax adds tax to each tax-exclusive line item shortly after invoice creation or update. Refresh and confirm tax before sending or paying. Only full payment in Rillet creates a tax transaction for reporting. Sending or partial payment does not (L7–9, L85–99). Invoices with more than 100 line items and invoices predating connection are outside the supported flow (L128–129).

Approved in the independent source review.

**What is a consequential limit, exception or failure case in “Stripe Tax for Rillet” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

In the December 29, 2026 Stripe Tax for Rillet private preview, sending or paying an invoice before tax appears prevents correct calculation and reporting. Refresh the Rillet invoice and confirm tax appears first. Sending or recording a partial payment does not create a Stripe Tax transaction. Full payment in Rillet is required (L11, L93–99, L126–127). The Dashboard checks only that you entered a key, so ensure the Rillet key has write access. If you cancel and restart setup, register the newly generated webhook URL (L51–62). If neither shipping nor billing address is available, Stripe Tax skips the invoice and reports an error (L89). Open the Rillet connection on the Dashboard Connectors page. For Needs attention, correct the affected invoice, customer or key in Rillet. The error clears after successful processing. Failed means Stripe Tax could not write tax or could not report calculated tax as a transaction (L113–120). Invoices with more than 100 line items are unsupported, and Stripe Tax does not backfill invoices from before connection (L128–129).

Approved in the independent source review.

## S5012 · Handle duplicate snapshot and thin events

Route through `wiki/index.md` → `wiki/stripe-index.md` → `wiki/concepts/stripe-thin-events.md` → `wiki/sources/source-stripe-webhooks-thin-event-idempotency.md` → `raw/stripe-webhooks-thin-event-idempotency-2026-12-29.md`.

**For “Handle duplicate snapshot and thin events”, who can use the documented flow, what must they do and what result should they expect?**

Developers migrating Stripe webhooks from snapshot to thin events can use this pattern when Stripe may deliver both formats for the same logical event. Verify signatures and allow traffic only from Stripe’s IP addresses. Have both handlers save keys in the same store. The snapshot handler uses `event.id`. The thin handler retrieves the complete event and uses `snapshot_event`, or `event.id` if no snapshot corresponds. The first handler to save the key processes the event. A handler that finds the key returns `200` without repeating the work. If processing fails after insertion, delete the key before returning an error. The JavaScript thin handler illustrates API version `2026-09-30.endive` (December 29, 2026 capture, lines 9–17, 30–45, 48, 59, 75–101 and 109–151).

PASS · Q1 covers the shared idempotency key for developers migrating Stripe webhooks from snapshot to thin events. Both handlers verify signatures and share a store that rejects duplicate inserts. Traffic is restricted to Stripe’s IP addresses. The snapshot handler uses `event.id`. The thin handler retrieves the complete event and uses `snapshot_event`, falling back to `event.id` when unpaired. The first successful insert permits processing. A duplicate receives `200` without repeated processing. The thin JavaScript example uses API version `2026-09-30.endive`. The December 29 capture supports these claims at lines 9–17, 19–45, 59, 75–101 and 109–151.

**What is a consequential limit, exception or failure case in “Handle duplicate snapshot and thin events” and how should the reader handle it? If none is documented, explain a concrete prerequisite and its practical consequence.**

During a Stripe snapshot-to-thin webhook migration, a saved key can cause a retry to skip an event whose processing failed. Whichever handler inserted the key must delete it before returning an error if subsequent processing fails. This lets Stripe’s retry attempt processing again. A handler that merely finds an existing key returns `200` without processing the event or releasing that key. The snapshot handler uses `event.id`, while the thin handler uses the retrieved complete event’s `snapshot_event` or falls back to `event.id` when there is no corresponding snapshot event (December 29, 2026 capture, lines 9–15, 48–57, 81–101 and 128–151).

PASS · Q2 covers recovery when processing fails after a handler inserts the shared key. That handler must delete its inserted key before returning an error so Stripe’s retry can attempt processing again. A handler finding an existing key returns `200` without releasing it. The December 29 capture establishes the key selection and failure consequence at lines 9–15 and 48–57. Both handler examples distinguish duplicate detection from cleanup of an inserted key at lines 81–101 and 128–151.
