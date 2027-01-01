---
title: "Stripe: Set Up Usage-Based Alerts"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/alerts"
raw_files:
  - "stripe-api-billing-alert-archive-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-alerts-2026-12-29.md"
  - "stripe-changelog-acacia-2024-09-30-adds-billing-alert-resources-endpoints-2026-11-07.md"
  - "stripe-api-billing-alert-create-2026-11-07.md"
  - "stripe-api-billing-alert-activate-2026-11-07.md"
  - "stripe-api-billing-alert-archive-2026-11-07.md"
  - "stripe-billing-subscriptions-usage-based-alerts-2026-11-07.md"
  - "stripe-usage-based-billing-alerts-setup-2025.md"
tags: [stripe, billing, usage-based, meters, alerts, webhooks, monitoring]
---

## December 29, 2026 · Archive a billing alert

Archiving a Stripe billing alert removes it from the list view and list results. API callers can still retrieve the archived alert, but they cannot reactivate it. Archival is irreversible.

Send `POST /v1/billing/alerts/{id}/archive` with the required string alert ID. Stripe returns the alert with its updated status. The `2026-12-16.endive` example shows a one-time usage-threshold alert with `status` set to `archived`.

On November 7, 2026, Stripe described archival as removing the alert from the list view and APIs (line 7). On December 29, 2026, Stripe narrowed that wording to the list view and list results and explicitly confirmed that archived alerts remain retrievable and cannot be reactivated (line 7). Both captures describe archival as irreversible and retain the required ID and updated-status response (lines 41–46 in both). The cURL example adds a trailing colon to the secret-key argument and changes the example API version from `2026-10-28.endive` to `2026-12-16.endive` (lines 16–18 in both). These edits do not establish a runtime change or a new minimum API version.

Evidence — [[raw/stripe-api-billing-alert-archive-2026-12-29|Archive a billing alert, December 29]] · Archive a billing alert, line 7. Request, lines 13–19. Response, lines 21–37. Parameters and Returns, lines 39–46.

## December 29, 2026 · Set up usage-based alerts

Stripe sends `billing.alert.triggered` when a matching customer meets the configured meter usage threshold, at most once per customer for a one-time alert. Your application verifies the webhook signature and can then notify the customer or update their access.

- Create a meter first. The Dashboard defaults to **Any customer** and offers **Specific customer**. The API example filters for one customer and uses `usage_threshold[gte]=100` for 100 API calls.
- Stripe evaluates the alert when you report usage after creation, including previously reported usage. The limit is 25 alerts per meter and customer combination. Alerts do not work with test clocks.

On November 7, 2026, the Ruby example allowed unsigned parsing with an empty secret and the development command used `stripe listen --forward-to` (lines 67–113, 120–128). On December 29, 2026, the example verifies every request, the event table explains how to handle the alert, and local forwarding uses `--all-snapshot` with Stripe CLI v1.51.0 or later (lines 67–71, 90–119, 123–133). Both guides already directed applications to verify signatures.

Evidence — [[raw/stripe-billing-subscriptions-usage-based-alerts-2026-12-29|Set up usage-based alerts, December 29]] · Before you begin and Create usage alerts, lines 25–61. Listen for webhooks, lines 63–133. Limitations, lines 135–141.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 guide describes **usage alerts** that notify an application when meter usage reaches a configured threshold. It separately mentions **billing thresholds** that can trigger invoices. A meter must exist before an alert is created. The May 2026 capture covers the same core usage-alert flow; the new capture adds invitations to request preview or early access to other features.

## Preview invitations

The November page invites readers to request **Usage Analytics API preview** access for customer-facing analytics dashboards and **early access** to spend and credit balance alerts. Its registration cURL is documentation for requesting access, not proof that any account received access, that these alert types are generally available, or that they use the usage-alert endpoint. No registration was performed in this update. The May capture only mentioned Usage Analytics.

## Create a usage alert

The guide names a `One-time per-customer usage alert`: it fires at most once for each customer that meets its configured usage level. Its example threshold is **100 API calls**, and the API example uses `usage_threshold[gte]=100`; that number and a customer ID are sample values, not universal requirements. The prose alternates between “reaches” and “exceeds,” so the example's explicit `gte` comparator is the precise boundary for that request.

- **Dashboard:** The alert form defaults to **Any customer**; choose **Specific customer** to limit it to one customer. This is a Dashboard setting.
- **API:** The November cURL and May Node examples both create a `usage_threshold` alert with a customer filter, meter ID, `gte=100`, and `recurrence=one_time`. Neither capture shows the all-customer API request shape or establishes that omitting `usage_threshold.filters` produces one.

```js
// May 2026 Node example, abbreviated; customer-filtered only
stripe.billing.alerts.create({
  title: 'Sample alert',
  alert_type: 'usage_threshold',
  usage_threshold: {
    filters: [{ type: 'customer', customer: CUSTOMER_ID }],
    meter: METER_ID,
    gte: 100,
    recurrence: 'one_time',
  },
})
```

The November cURL renders the same customer-filtered example at `POST /v1/billing/alerts`; its language change does not establish a behavior change.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alerts-api-2026-11-07]] — 2024-09-30.acacia reference. Acacia Alert API versions and operations.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alerts-contextualizing-filters-2026-11-07]] — 2024-09-30.acacia reference. Acacia contextual Alert filter migration.

### Billing Alerts Create API reference (November 7, 2026)

The separate [Billing Alerts Create API reference](https://docs.stripe.com/api/billing/alert/create) shows `POST /v1/billing/alerts` with `Stripe-Version: 2026-10-28.endive`. The parameter table requires `alert_type` and `title`, sets a 256-character maximum for `title` and labels the `usage_threshold` configuration object optional. The documented alert type is `usage_threshold`. Its example passes a meter, `gte=10000` and `recurrence=one_time` without `usage_threshold.filters` and shows an active `billing.alert` in the response. The example documents that request shape. It leaves the customer scope when filters are omitted unspecified (Create raw lines 13–62).

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alerts-subscription-items-subscriptions-2026-11-07]] — 2024-09-30.acacia reference. Acacia subscription and subscription-item Alert applicability.

## Triggering, events, and verification

`billing.alert.triggered` is the usage-alert event. The page directs an application receiving webhooks to verify the event signature. The November Ruby example verifies only when `STRIPE_WEBHOOK_SECRET` is nonempty; its fallback parses unsigned JSON. That fallback is not proof of authenticated delivery and should not be copied as a secure production pattern. The sample's generic comment about checking PaymentIntent status does not define this alert event.

Stripe evaluates an alert when usage is **reported after alert creation**, and that evaluation includes usage reported before creation. The page does not say that historical usage fires an alert immediately at creation. The guide permits at most **25 alerts for each meter and customer combination** and says alerts currently do not work with **test clocks**.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alert-trigger-event-2026-11-07]] — 2024-09-30.acacia reference. Acacia billing.alert.triggered event envelope.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alert-webhook-listener-2026-11-07]] — 2024-09-30.acacia reference. Acacia billing.alert.triggered registration in WebhookEndpoint create and update.

## September 2024 Acacia Billing Alert resource and operations

The `2024-09-30.acacia` changelog adds the `Billing.Alert` resource and REST operations to create, retrieve, list, activate, deactivate and archive alerts. It describes these operations as managing usage-based billing alerts and links to a separate webhook listener guide. The release does not define the event payload, endpoint subscription, alert state transitions or archival behavior (Changelog raw lines 5–21 and 63–72). See the separate November activation and archival references below.

The SDK change tables use `all` for PHP listing, `New` and `Get` for Go create and retrieve, and `Get` for .NET retrieve. The Python Changes entry lists no binding change. The separate Upgrade guidance still lists Python `v11.0.0` (Changelog raw lines 23–61 and 87–94). See [[source-stripe-api-changelog#Named release families and preview companions|Stripe API changelog]] for the release map.

## Billing Alerts API activation (November 7, 2026)

The separately captured [Billing Alerts Activate API reference](https://docs.stripe.com/api/billing/alert/activate) documents `POST /v1/billing/alerts/{id}/activate` to reactivate an alert so it can trigger again. The alert ID is required, and the endpoint returns the alert with its updated status. The request example uses `Stripe-Version: 2026-10-28.endive`. Its sample `billing.alert` is a one-time usage-threshold alert with `status: active`. The example does not specify how activation changes the firing history of a one-time alert or which previous states are eligible (Activate raw lines 5–7, 13–46).

## Billing Alerts API archival (November 7, 2026)

The separately captured [Billing Alerts Archive API reference](https://docs.stripe.com/api/billing/alert/archive) documents `POST /v1/billing/alerts/{id}/archive`. It says archival removes the alert from the list view and APIs and is irreversible. This operation requires the alert ID and returns the alert with its updated status. The example uses `Stripe-Version: 2026-10-28.endive` and returns `status: archived`. The capture does not enumerate how individual read operations respond after archival (Archive raw lines 5–7 and 13–46).

## Related pages

- [[stripe-usage-based-billing]] — usage billing concept
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-api-billing-alert-archive-2026-12-29|December 29, 2026 · Archive a billing alert]]

- [[raw/stripe-billing-subscriptions-usage-based-alerts-2026-12-29|December 29, 2026 · Set up usage-based alerts]]

- [[raw/stripe-changelog-acacia-2024-09-30-adds-billing-alert-resources-endpoints-2026-11-07|Acacia Billing Alert resource and API operations, API 2024-09-30.acacia]]
- [[raw/stripe-api-billing-alert-create-2026-11-07|Billing Alerts Create API reference, captured 2026-11-07]]
- [[raw/stripe-api-billing-alert-activate-2026-11-07|Billing Alerts Activate API reference, captured 2026-11-07]]
- [[raw/stripe-api-billing-alert-archive-2026-11-07|Billing Alerts Archive API reference, captured 2026-11-07]]
- [[raw/stripe-billing-subscriptions-usage-based-alerts-2026-11-07|November 7 usage-alert guide]] — updated full documentation with preview invitations
- [[raw/stripe-usage-based-billing-alerts-setup-2025|May 5 usage-alert guide]] — earlier Node examples and retained alert behavior
