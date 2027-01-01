---
title: "November 2026 Connect network cost passthrough"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/network-cost-passthrough-platforms"
raw_files:
  - "stripe-connect-supported-embedded-components-network-cost-passthrough-report-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-network-cost-passthrough-report-2026-11-07.md"
  - "stripe-connect-network-cost-passthrough-platforms-2026-11-07.md"
tags: [stripe, connect, reporting, pricing]
---

## December 29, 2026 · Network cost passthrough report

Stripe Connect platforms can embed plan-level and transaction-level views of network costs passed through to connected accounts. The December 29, 2026 guide adds a private-preview Account Sessions v2 setup alongside v1 for this private-preview report.

Request access to the report by email. The guide directs v1 users to the Stripe beta SDK because regular SDKs do not yet include the component. Account Sessions v2 has a separate preview access request. Its creation link specifies `2026-11-18.preview`, while the sample POST to `/v2/core/account_sessions` uses `2026-12-16.preview`.

For either route, set `components.network_cost_passthrough_report.enabled` to `true` when creating the connected account’s session. After initializing ConnectJS, create `network-cost-passthrough-report` and append it to the page. The component takes no additional parameters.

On November 7, 2026, the guide showed only a beta Ruby SDK example using `client.v1.account_sessions.create` before the rendering instructions (lines 11–30). On December 29, 2026, it labels that example v1 and adds a private-preview v2 session creation request (lines 11–52). The report views, rendering code, lack of additional parameters and report preview request remain unchanged (November 7, lines 7–9 and 32–59, December 29, lines 7–9 and 54–81). The addition documents another setup route without requiring migration or establishing general availability.

Evidence — [[raw/stripe-connect-supported-embedded-components-network-cost-passthrough-report-2026-12-29|Network cost passthrough report, December 29]] · December 29, 2026, lines 7–9 for report views, 11–30 for Account Sessions v1, 32–52 for private-preview v2, 54–67 for rendering and parameters, and 69–81 for report preview access.

Related — [[stripe]] · [[stripe-connect-embedded-components]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect network cost passthrough

[[stripe|Stripe]] describes IC++ for platforms that control pricing when the connected account is merchant of record. Enablement goes through the account team. Stripe first charges the platform, then recovers network costs from the connected account to the platform, including adjustments, refunds, disputes and non-transactional scheme fees. The guide describes recovery within a few hours and excludes Stripe's own fees, such as Radar and Card Account Updater. See [eligibility and costs, lines 9–21](../../raw/stripe-connect-network-cost-passthrough-platforms-2026-11-07.md#L9-L21).

### Manage the pricing scheme

Create a connected-account `network_costs` Pricing Config Scheme with `enabled=true` or `false`, optionally setting `starts_at`. Enablement applies from its start, including when it begins mid-month. Applications can inspect `current_scheme` and `next_scheme` on the pricing configuration or query `current_at` for a timestamp. The guide documents HTTP 400 for creating a second scheduled scheme, deleting a past scheme and querying a timestamp before the Account was created. A scheduled scheme is immutable and can be replaced by deletion and recreation. Disable an active setting with a new disabled scheme. Dashboard controls provide a separate account-level route.

Adjust card-payment application fees separately in the platform's pricing engine or pricing tool. The guide recommends a dedicated rule limited to accounts with Network cost passthrough enabled. See [scheme operations, lines 23–182](../../raw/stripe-connect-network-cost-passthrough-platforms-2026-11-07.md#L23-L182) and [application fees, lines 184–207](../../raw/stripe-connect-network-cost-passthrough-platforms-2026-11-07.md#L184-L207).

### Report and reconcile network costs

Use monthly connected-account Report Runs with `connect_card_payments_fees.plan_level.1` for plan aggregates or `connect_card_payments_fees.transaction_level.1` for individual transaction costs. When pending, match `reporting.report_run.succeeded` to the Run ID and retrieve `result.url`. The sample event's `api_version` is `2025-07-30.preview; network_costs_private_preview=v1`. The request examples do not pin that as a universal request header. Sigma, Stripe Data Pipeline, the embedded reporting component and connected-account Dashboard provide other access routes.

The Activity and Payout reports use `platform_fee_transfer` for network-cost transfers, while transfers before March 2026 used `charge` or `transfer`. For the Activity join, match its `charge_id` to transactional `platform_transfer_id` for a charge, or its `transfer_id` to `platform_transfer_id` for a refund or cost adjustment. Align Activity `activity_at` with transactional `fee_incurred`. The example rows show fields such as `fee_incurred_at`, `interchange_fee`, `discount_fee` and `total_amount`; the later schema lists `fee_incurred`, `interchange_or_discount_fee` and `billing_amount`. Use the schema and the actual export when reconciling.

Recovered costs can exceed the Activity report’s charged network costs for the account because the platform proportionally recovers unattributed non-transactional scheme fees that the report omits from its charged-cost totals. See [report types and category, lines 209–237](../../raw/stripe-connect-network-cost-passthrough-platforms-2026-11-07.md#L209-L237), [example transaction rows, lines 437–499](../../raw/stripe-connect-network-cost-passthrough-platforms-2026-11-07.md#L437-L499) and [schema and reconciliation, lines 528–594](../../raw/stripe-connect-network-cost-passthrough-platforms-2026-11-07.md#L528-L594).

- [[source-stripe-connect-saas-tasks-app-fees#November 2026 Connect SaaS application fees]] — Connect SaaS application fees, fee-payer context and network cost reporting.

- [[source-stripe-data-access-data-in-warehouse-data-warehouses#November 2026 Data Pipeline cloud data warehouses]] — Data Pipeline warehouse sharing, delivery and provider-specific setup.

#### November 2026 Connect embedded network cost passthrough report

This embedded component gives plan-level and transaction-level views of network costs passed through to connected accounts. The November capture calls it private preview and says the regular Stripe SDKs do not yet include it. Its beta Ruby example enables `components.network_cost_passthrough_report.enabled` in a connected account’s [[source-stripe-api-account-sessions-object#Client secret and component permissions|Account Session]] with `2023-10-16; embedded_connect_beta=v2;`. That example is for the embedded session, separate from the Report Run examples above. [Report views and preview session](../../raw/stripe-connect-supported-embedded-components-network-cost-passthrough-report-2026-11-07.md#L5-L28)

After initializing ConnectJS, create and mount `network-cost-passthrough-report`. The component has no additional parameters. The registration form requests private-preview access. The capture supplies no observed report output, account eligibility determination or pricing outcome. [Client and access request](../../raw/stripe-connect-supported-embedded-components-network-cost-passthrough-report-2026-11-07.md#L30-L59)

## Related Pages

- [[stripe-connect-transfers#Related routes]]
- [[stripe-financial-reporting#Related routes]]
- [[source-stripe-api-reporting-report-run]]
- [[source-stripe-connect-merchant-of-record#November 2026 Connect merchant of record]]
- [[source-stripe-connect-margin-reports#November 2026 Connect Margin Reports]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-network-cost-passthrough-report-2026-12-29|December 29, 2026 · Network cost passthrough report]]

- [[raw/stripe-connect-network-cost-passthrough-platforms-2026-11-07|Network cost passthrough]]
- [[raw/stripe-connect-supported-embedded-components-network-cost-passthrough-report-2026-11-07|Connect embedded network cost passthrough report]]
