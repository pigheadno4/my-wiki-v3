# M47 · answer and route audit

These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.

## M0001 · Archive a threshold notification

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-alerts-and-notifications.md` → `wiki/sources/metronome/source-metronome-api-reference-alerts-archive-a-threshold-notification.md` → `raw/metronome/api-reference/alerts/archive-a-threshold-notification-2026-12-29.md`.

**What happens if the same notification is archived again?**

Archiving an already archived threshold notification returns the same successful response, HTTP `200` with the notification’s UUID in `data.id`. The 2026-07-13 guide left repeat archival open (lines 23–27 and 157–173). The 2026-12-29 guide explicitly documents this outcome (lines 29–36, 164–165, 175–189 and 208–215).

PASS · Q1 concerns an already archived threshold notification. Archiving it again returns the same successful response, HTTP `200` with its UUID in `data.id`. The July 13 capture left repeat archival open (lines 23–27 and 157–173). The December 29 capture states the outcome explicitly (lines 36 and 164–165) and identifies the returned ID and success schema (lines 29, 175–189 and 208–215).

**What resource does this operation affect and what proves success?**

`POST /v1/alerts/archive` permanently disables the threshold notification configuration identified by the required UUID `id` in a supplied JSON payload. Evaluation stops immediately across all customers. HTTP `200` with the archived notification’s UUID in `data.id` confirms archive success. The response gives no separate confirmation of optional uniqueness-key release or individual customer evaluation states (2026-12-29, lines 19–35, 119–123, 167–189 and 194–215).

PASS · Q2 concerns one threshold notification configuration identified by the required UUID `id` in a supplied JSON payload. `POST /v1/alerts/archive` permanently disables it and immediately stops evaluation across all customers. HTTP `200` with the archived notification’s UUID in `data.id` confirms archive success. The response provides no separate confirmation of uniqueness-key release or per-customer evaluation states. The December 29 capture documents the effects and ID at lines 19 and 29–35, the operation and request at lines 119–123 and 167–174, and the response and schemas at lines 175–191 and 194–215.

## M0007 · API Authentication

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-security-principles.md` → `wiki/sources/metronome/source-metronome-api-reference-authentication.md` → `raw/metronome/api-reference/authentication-2026-12-29.md`.

**How can an existing Metronome customer avoid creating a separate account?**

If your company already has a Metronome account, keep using its Metronome API token and contact Metronome through the support portal before using a Stripe secret key. The first request with a Stripe secret key creates a Metronome account linked to that Stripe account. Metronome does not automatically connect existing accounts (2026-12-29, lines 124–130).

PASS · Q1 concerns the company’s existing Metronome account. Keep using its Metronome API token and contact Metronome through the support portal before using a Stripe secret key. The first request with a Stripe secret key creates a Metronome account linked to that Stripe account. Metronome does not automatically connect existing accounts. The December capture states this at lines 124–130.

**What credentials and authentication formats are described for each route?**

Both routes use the `Authorization` header with the `Bearer` scheme. For a Metronome API token, the Python, Node.js, Ruby and Go examples accept an explicit token or default to `METRONOME_BEARER_TOKEN`. Postman uses **Bearer Token** with `{{api_token}}` (2026-12-29, lines 19–21, 41–86 and 92–100). Stripe users can send `Authorization: Bearer $STRIPE_SECRET_KEY`. `sk_test_...` grants full Metronome sandbox API access and `sk_live_...` selects production. Metronome does not support `rk_test_...` or `rk_live_...`. Store the secret key in an environment variable or secrets manager because it grants full Stripe account access (2026-12-29, lines 132–149). If your company already has a Metronome account, contact Metronome support before using a Stripe secret key. The first request creates a linked account and Metronome does not connect existing accounts automatically (2026-12-29, lines 124–130). Accounts created with a Stripe key start with production access disabled. With a live key, product requests such as `POST /v1/ingest` return `403` until the account goes live through the Metronome app in the Stripe Dashboard. Production access can take up to 5 minutes to update after activation (2026-12-29, lines 159–165).

PASS · Q2 concerns the credentials for Metronome API requests. Both routes use `Authorization: Bearer <credential>`. The Metronome SDK examples accept an explicit token or default to `METRONOME_BEARER_TOKEN`. Postman uses Bearer Token with `{{api_token}}` (December lines 19–21, 41–86 and 92–100). Stripe users can supply a secret key. `sk_test_...` gives full sandbox API access and `sk_live_...` selects production. Restricted keys are unsupported. Store the secret key outside code because it grants full Stripe account access (lines 132–149). Existing customers should contact support before first use (lines 124–130). Stripe-created accounts start with production access disabled. Live-key product requests such as `POST /v1/ingest` return `403` until go-live through the Metronome app in the Stripe Dashboard. Access can take up to five minutes to update after activation (lines 159–165).

## M0027 · List customer contracts (v1)

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-customers-and-contracts.md` → `wiki/sources/metronome/source-metronome-api-reference-contracts-list-customer-contracts-v1.md` → `raw/metronome/api-reference/contracts/list-customer-contracts-v1-2026-12-29.md`.

**How many contracts does the v1 list operation return at once?**

The December 29, 2026 reference documents up to 20 contracts per page for one customer on `POST /v1/contracts/list`. The optional integer `limit` accepts 1 through 20 (lines 19–24 and 168–173). The August 28, 2026 reference described retrieving all contracts for one customer without specifying a page size (lines 11 and 89–160).

PASS · Q1. The December 29, 2026 reference documents up to 20 contracts per page for one customer on `POST /v1/contracts/list`. The optional integer `limit` ranges from 1 through 20 and defaults to 20. December lines 19–24, 107–122 and 168–173 establish the operation and page size. August lines 11 and 89–160 describe retrieving all contracts and give no page size.

**How do you obtain the next page and what identifies the customer?**

For legacy `POST /v1/contracts/list`, supply the customer’s UUID in `customer_id`, the only required property of the JSON object. OpenAPI does not mark the enclosing `requestBody` as required. Pass the previous response’s non-null top-level `cursor` as `cursor` in the next JSON request for the same customer. A `null` cursor means there are no more contracts (December 29, 2026, lines 107–139, 174–178 and 182–202). The August 28, 2026 schema used the same customer UUID selector and documented no cursor (lines 105–160).

PASS · Q2. For legacy `POST /v1/contracts/list`, identify the customer by UUID in `customer_id`. It is the only required property of the JSON object. OpenAPI leaves `requestBody` itself unmarked for requiredness. Send the previous response’s non-null top-level `cursor` as `cursor` in the next JSON request for the same customer. Stop when `cursor` is null. December lines 107–139, 174–178 and 182–202 establish the customer selector, request cursor and stopping condition. August lines 105–160 show the same customer selector and omit pagination fields.

## M0028 · List customer contracts (v2)

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-customers-and-contracts.md` → `wiki/sources/metronome/source-metronome-api-reference-contracts-list-customer-contracts-v2.md` → `raw/metronome/api-reference/contracts/list-customer-contracts-v2-2026-12-29.md`.

**How do you traverse all v2 contract pages?**

The 2026-12-29 reference documents bearer-authenticated `POST /v2/contracts/list`. Send the customer’s UUID as `customer_id` in the JSON body and omit `cursor` on the first request. The optional `limit` ranges from 1 to 20 contracts per page and defaults to 20. Collect each page’s `data` array. Whenever the response includes a non-null `cursor`, pass that value as `cursor` in the next JSON request with the same customer and filters. Stop when there is no non-null cursor. A null cursor means there are no more contracts (lines 29, 42–45, 112–116, 146–157, 185–218 and 3480–3483). Embedded commits and credits have separate limits. If a contract’s `has_more.commits` or `has_more.credits` is true, retrieve the full corresponding list through `/contracts/customerCommits/list` or `/contracts/customerCredits/list`, respectively (lines 387–396 and 927–947).

PASS · Q1 covers the pages of one customer’s contract list. Send a bearer-authenticated POST to /v2/contracts/list with the customer’s UUID in customer_id. Start without a cursor. The optional limit ranges from 1 to 20 and defaults to 20. Collect each data array and pass each non-null response cursor as cursor in the next JSON body for the same customer and filters. Stop when no non-null cursor is returned. December lines 29, 42–45, 112–116, 146–157, 185–218 and 3480–3483 support this traversal. Each contract’s has_more flags separately indicate whether to fetch full commit or credit lists through /contracts/customerCommits/list or /contracts/customerCredits/list. December lines 387–396 and 927–947 support those routes.

**What order and filtering rules govern the list?**

The 2026-12-29 reference describes `POST /v2/contracts/list` as listing one customer’s contracts in chronological order, up to 20 per page. The JSON schema requires a UUID in `customer_id`. Use at most one of the two optional RFC 3339 time filters. `starting_at` includes contracts that started on or after the timestamp. `covering_date` selects contracts active at the supplied time. Pass the current time to find contracts active now. Set `include_archived` to `true` to include archived contracts (lines 19–29, 112–119 and 146–190).

PASS · Q2 covers ordering and selection for one customer’s contracts. The reference describes chronological order and a maximum of 20 contracts per page. The JSON schema requires customer_id as a UUID. Use at most one RFC 3339 time filter. starting_at includes contracts that started on or after the timestamp. covering_date selects contracts active at the supplied time, including the current time for contracts active now. Set include_archived to true to include archived contracts. December lines 19–29, 112–119 and 146–190 support these rules.

## M0080 · Preview events

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-invoicing.md` → `wiki/sources/metronome/source-metronome-api-reference-invoices-preview-events.md` → `raw/metronome/api-reference/invoices/preview-events-2026-12-29.md`.

**How many events can the preview operation accept now versus before?**

The December 29, 2026 invoice preview schema allows 1 to 500 events per request (lines 205–219), up from 1 to 100 on August 28, 2026 (lines 191–205). The July 13, 2026 schema also specified 1 to 100 events (lines 191–205).

PASS · Q1. The December 29, 2026 schema for POST /v1/customers/{customer_id}/previewEvents specifies 1 to 500 events per preview request. Both earlier captures specify 1 to 100. The minimum stayed at one. See December 29 lines 205–219, August 28 lines 191–205 and July 13 lines 191–205.

**What does preview do and how is this limit scoped?**

The December 29, 2026 reference describes `POST /v1/customers/{customer_id}/previewEvents` as generating draft invoices from the customer's current contract configuration and proposed usage events before processing. It excludes customers on contracts with SQL billable metrics (lines 102–113). The 1 to 500 range applies to the `events` array supplied for one customer's invoice preview in either mode. The default `replace` mode ignores historical usage, while `merge` includes existing usage in the calculation (lines 196–231). Event ingestion has a separate scope.

PASS · Q2. The December 29 reference says POST /v1/customers/{customer_id}/previewEvents generates draft invoices using the customer's current contract configuration and proposed usage events before processing. Customers on contracts with SQL billable metrics are unsupported. The 1 to 500 limit applies to the supplied events array for one customer's preview in both modes. The default replace mode ignores historical usage. Merge combines the supplied events with existing usage. This schema establishes a preview limit only. Event ingestion is a separate operation. See December 29 lines 102–121 and 196–231.

## M0133 · Get usage data with paginated groupings

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-billable-metrics.md` → `wiki/sources/metronome/source-metronome-api-reference-usage-get-usage-data-with-paginated-groupings.md` → `raw/metronome/api-reference/usage/get-usage-data-with-paginated-groupings-2026-12-29.md`.

**How is the aggregate filter-value limit computed?**

For `POST /v1/usage/groups`, sum the number of entries in every `group_filters` array in one request. The 2026-12-29 reference allows up to 200 total. For example, 120 region values and 80 team values use the full allowance. Compound grouping requires both `group_key` and `group_filters`. Each filter key must appear in `group_key`. Within `group_filters`, an omitted dimension key or an empty array contributes zero entries and includes every value for that dimension (2026-12-29 lines 26–36, 50 and 473–488). The 2026-07-13 reference described the same grouping and filtering rules without specifying a combined cap (lines 18–28 and 458–470).

PASS · Q1 covers the group_filters object in the POST /v1/usage/groups request. Add the lengths of every value array across all dimensions. The documented maximum is 200 entries per request. An omitted dimension or an empty array contributes zero entries and includes all values for that dimension. December 29 lines 50 and 473–488 establish the counting rule. July 13 lines 42–45 and 458–470 describe filtering without a combined cap.

**What enforcement caveat and pagination options apply?**

The 2026-12-29 guide says `POST /v1/usage/groups` requests exceeding 200 values across all `group_filters` arrays are rejected when the limit is enforced. The capture leaves enforcement timing unspecified. Optional query `limit` accepts 1–100 results per page. With two or more keys in `group_key`, the documented default and maximum page size are both 100. When the HTTP `200` response contains a non-null top-level `next_page` cursor beside `data`, pass it as the `next_page` query parameter to request the next page (2026-12-29 lines 50–52, 265–277 and 321–336). The 2026-07-13 guide already documented the compound limit and cursor options without the aggregate filter enforcement caveat (lines 42–44, 250–261 and 305–320).

PASS · Q2 covers enforcement of the group_filters limit and pagination of POST /v1/usage/groups results. Requests above 200 entries are rejected when the limit is enforced. The December capture gives no enforcement schedule. Optional query limit accepts 1–100 results per page. For compound grouping with two or more keys, 100 is both the default and maximum page size. Pass a non-null next_page cursor from the top level of the HTTP 200 response beside data as the next_page query parameter. December 29 lines 50–52, 265–277 and 321–336 support these details. July 13 lines 42–44, 250–261 and 305–320 already document the compound limit and cursor options.

## M0134 · Ingest events

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-event-ingestion.md` → `wiki/sources/metronome/source-metronome-api-reference-usage-ingest-events.md` → `raw/metronome/api-reference/usage/ingest-events-2026-12-29.md`.

**Which two string lengths are limited and to what value?**

The December 29, 2026 `POST /v1/ingest` schema requires `customer_id` and `event_type` to be 1–1,024 characters each. The `transaction_id` range remains 1–128 characters (lines 278–297). On July 13, 2026, the schema specified only a one-character minimum for `customer_id` and `event_type` and already limited `transaction_id` to 1–128 characters (lines 272–281).

PASS · Q1. For each `Event` in `POST /v1/ingest`, `customer_id` and `event_type` each require 1–1,024 characters. The `transaction_id` idempotency key remains limited to 1–128 characters. December 29 lines 278–297 show the required fields and ranges. July 13 lines 272–281 show the same `transaction_id` range and only a one-character minimum for the other two strings.

**Which other ingestion limits are separate from string length?**

The December 29, 2026 `POST /v1/ingest` schema allows 1–100 events per JSON array (lines 255–263). Historical events can be backdated up to 34 days and immediately affect live customer spend. Metronome detects and ignores duplicates within a separate 34-day window (lines 29–31, 52–53). The reference describes throughput of 100,000 events per second without pre-aggregation or rollups, with room to scale higher. It gives no account rate limit (line 19).

PASS · Q2. For `POST /v1/ingest`, the JSON array holds 1–100 events per request. Historical events can be backdated up to 34 days and immediately affect live customer spend. Metronome detects and ignores duplicates within a separate 34-day window. The reference describes capacity of 100,000 events per second without pre-aggregation or rollups, with room to scale higher. It specifies no per-account rate limit. December 29 lines 255–263 establish batch size, lines 29–31 and 52–53 cover the two windows, and line 19 describes throughput.

## M0143 · Spend trackers

Route through `wiki/index.md` → `wiki/metronome-index.md` → `wiki/concepts/metronome/metronome-spend-trackers.md` → `wiki/sources/metronome/source-metronome-guides-customers-billing-manage-customers-spend-trackers.md` → `raw/metronome/guides/customers-billing/manage-customers/spend-trackers-2026-12-29.md`.

**What field names does the spend tracker guide use for discounts?**

The December 29, 2026 public-beta guide uses `spend_tracker_attributes.counts_as_discounted` for manual commits and `prepaid_balance_threshold_configuration.discount_configuration` for threshold billing. Its `POST /v1/contracts/create` example nests `payment_fraction` and `cap` under `discount_configuration`, with `spend_tracker_alias` and `amount` inside `cap` (lines 21–23, 35, 40 and 62–74). The July 13 and August 28, 2026 guides used `spend_tracker_attributes.count_as_discounted` and `prepaid_balance_threshold_configuration.discount_config`, with `fraction` and `cap` inside `discount_config` (both captures, lines 27, 32 and 54–66). The December 29, 2026 Create a contract request schema matches the December guide. It requires `counts_as_discounted` when `commits[].spend_tracker_attributes` is supplied and `payment_fraction` when `discount_configuration` is supplied. The optional `cap` requires both `spend_tracker_alias` and `amount`. The cited definitions omit the earlier spellings, so acceptance of those names as aliases remains unverified for `POST /v1/contracts/create` (schema lines 78, 468–471, 555–556, 1038–1046, 1485–1493, 1520–1524, 2717–2726, 3045–3064 and 4524–4535).

PASS · Q1 covers discount fields for manual commits and prepaid balance threshold recharges. The December 29 guide uses `spend_tracker_attributes.counts_as_discounted` and `prepaid_balance_threshold_configuration.discount_configuration`. The latter contains `payment_fraction` and an optional `cap` with `spend_tracker_alias` and `amount` (lines 35, 40 and 62–74). The July 13 and August 28 guides used `count_as_discounted`, `discount_config` and `fraction` (both at lines 27 and 54–66). The December 29 `POST /v1/contracts/create` schema confirms the current names and conditional requirements. Acceptance of the earlier names as aliases remains unverified (lines 468–471, 555–556, 1038–1046, 1485–1493, 1520–1524, 2717–2726, 3045–3064 and 4524–4535).

**What behavior do those settings control and what is the scope?**

The December 29, 2026 public-beta guide limits spend trackers to commit purchases. Each tracker sums manual purchases, threshold recharges or both over its reset period and can filter by discount status (lines 21–23 and 29–35). For `POST /v1/contracts/create`, setting `commits[].spend_tracker_attributes.counts_as_discounted` to `true` marks the manual commit for inclusion in `DISCOUNTED_ONLY` trackers. Those optional attributes are immutable after creation (December 29 Create a contract schema, lines 468–471, 1038–1046 and 2717–2726). For threshold commits, `prepaid_balance_threshold_configuration.discount_configuration` determines discount status. Its `payment_fraction` of `0.90` means the customer pays 90% of the original amount, a 10% discount. In the example, discounted manual and threshold-recharge purchases both count toward `promo-cap` each billing period. Once accumulated spend reaches `20000`, new threshold commits receive no discount until the next billing period. The example leaves the ceiling’s unit and scale unspecified (guide lines 35, 48–58, 62–74 and 88, December 29 Create a contract schema, lines 1520–1524, 3045–3064 and 4524–4535). For a separate internal cap on payment-gated commits, the guide suggests checking the selected tracker’s `accumulated_spend.amount` for the current reset period before issuing the commit and enforcing the rule in your application (guide lines 92, 103–112 and 126).

PASS · Q2 covers which commit purchases count and when the prepaid threshold discount stops. The December 29 public-beta guide limits eligible spend to commit purchases. A tracker sums manual purchases, threshold recharges or both over its reset period and can filter by discount status (lines 21–23 and 29–35). On contract creation, the optional manual commit attributes are immutable after creation. Setting `counts_as_discounted` to true marks the commit for `DISCOUNTED_ONLY` trackers (schema lines 1038–1046 and 2717–2726). The threshold configuration determines discount status, and `payment_fraction` of 0.90 means the customer pays 90% of the original amount. In the example, discounted purchases from both sources count toward `promo-cap`. At 20000 in qualifying spend, new threshold commits lose the discount until the next billing period. The example leaves the cap’s unit and scale unspecified (guide lines 35, 48–58, 62–74 and 88, schema lines 3045–3064 and 4524–4535). For a separate payment-gated commit cap, the guide suggests checking current-period accumulated spend before issuing the commit and enforcing the rule in the application (lines 92, 103–112 and 126).
