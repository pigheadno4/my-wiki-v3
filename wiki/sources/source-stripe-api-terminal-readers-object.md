---
title: "November 2026 Terminal Reader Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/readers/object"
raw_files:
  - "stripe-api-terminal-readers-object-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-05-27-terminal-reader-action-failures-error-details-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-05-27-verifone-third-party-device-types-2026-11-07.md"
  - "stripe-changelog-clover-2026-02-25-stripe-reader-s710-2026-11-07.md"
  - "stripe-changelog-basil-2025-06-30-terminal-server-support-cards-payments-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-terminal-reader-s700-2026-11-07.md"
  - "stripe-api-terminal-readers-object-2026-11-07.md"
tags: [stripe, stripe-terminal, readers, api]
---

## December 29, 2026 · The Reader object

When reading a Stripe `terminal.reader`, interpret nullable `last_reported_at` in Unix seconds and nullable `last_seen_at` in Unix milliseconds. Both describe when the reader last reported to Stripe’s backend.

- Nullable `action` describes the reader’s most recent action. Nullable `deployment_details` describes its last deployment, `device_deploy_group` identifies its group and supports expansion, and `software` describes software versions. The latter two fields are also nullable.
- Network `status` can be `online` or `offline` and is null for mobile readers. Stripe advises against using it in flows that may block taking payments.

The 2026-11-07 reference documented `last_seen_at` in milliseconds, described `livemode=false` for test mode and listed no deployment fields, `software` object or devkit types (lines 35–103, 111–130). The 2026-12-29 reference retains `last_seen_at`, adds `last_reported_at` in seconds, explicitly includes sandbox objects among all non-live objects with `livemode=false`, and lists `deployment_details`, `device_deploy_group`, `software` and five additional `device_type` values (lines 35–45, 89–122, 130–137, 148–155).

Evidence — [[raw/stripe-api-terminal-readers-object-2026-12-29|The Reader object, December 29]] · Attributes, lines 35–45 for action and deployment, 47–122 for device types, 130–140 for timestamps, mode and location, and 148–155 for software and network status.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Reader action and Location

The November 7, 2026 [[stripe|Stripe]] reference defines `terminal.reader`. The nullable `action` is the Reader’s most recent action. See the capture’s [linked action schema](https://docs.stripe.com/api/terminal/readers/object.md?query=action) for action-specific fields. The nullable `location` is the Reader’s Location ID and can be expanded (raw lines 27–39 and 117–118).

### September 2024 Acacia Terminal S700 reader type

The `2024-09-30.acacia` changelog adds `stripe_s700` as the `device_type` enum value on Terminal Reader objects and as a `device_type` filter in the List Readers request (Changelog raw lines 5–17 and 59–66).

Python and Node.js list both bindings. PHP and Go list the Reader object binding, and Java lists the List request binding. Ruby and .NET list no binding change. Package upgrade guidance appears separately (Changelog raw lines 19–55 and 70–143). See the [[source-stripe-terminal-setup-reader-s700-s710|S700/S710 reader setup guide]] for separate hardware and setup context. The enum addition establishes no regional availability or supported feature set.

- [[raw/stripe-changelog-basil-2025-05-28-simulated-s700-device-type-2026-11-07]] — 2025-05-28.basil reference. Simulated S700 Reader device_type on List and object.

### February 2026 Clover Terminal S710 reader type

The February 25, 2026 Clover changelog adds `stripe_s710` and `simulated_stripe_s710` as `device_type` values on the Terminal Reader object. Its REST enum row also lists them as List Readers filter values. The object and List labels in that row both point to the List anchor (changelog raw lines 9 and 25–27).

The same release adds a Terminal Configuration `stripe_s710` hash with `splashscreen`, configurable on Create and Update. The REST table lists `stripe_s710` and `cellular` on the Configuration object, Create and Update. The field list leaves cellular settings and availability unspecified. Use the [[source-stripe-terminal-splash-screen#Key Details|splash screen guide]] and [[source-stripe-terminal-configurations#API Operations (May 2026)|Terminal Configuration operations]] for separate operational context (changelog raw lines 11–23).

SDK tables have distinct object and list bindings. The direct REST upgrade specifies `Stripe-Version: 2026-02-25.clover`. See [[stripe-terminal#Reader Hardware|Terminal reader hardware]] for separately dated device coverage (changelog raw lines 29–100).

### May 2026 Dahlia Terminal Verifone third-party reader types

The May 27, 2026 Dahlia release adds Verifone V660p, UX700, P630 and M425 to the Terminal Reader object’s `device_type` and the List Readers filter. The four physical values are `verifone_v660p`, `verifone_ux700`, `verifone_p630` and `verifone_m425`. The same rows include `simulated_verifone_v660p`, `simulated_verifone_ux700`, `simulated_verifone_p630` and `simulated_verifone_m425` for testing.

The Terminal Configuration object, Create and Update get the four physical models’ configuration properties. The prose specifically documents third-party app deployment on V660p and UX700 via the existing Device Deploy Group and Device Asset Version APIs. The REST table leaves deployment inputs, detailed model configuration and Reader Create unspecified. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. See [[source-stripe-terminal-configurations#API Operations (May 2026)|Configuration API operations]] and [[source-stripe-terminal-apps-on-devices-deploy-api|Apps on Devices deployment]].

### June 2025 Basil Terminal server-driven card payments

The `2025-06-30.basil` changelog adds `collect_payment_method` and `confirm_payment_intent` Reader operations for server-driven Terminal card collection and confirmation. It lists both as Reader endpoints, fields under `Reader.action`, and enum values on `Reader.action.type`. The endpoint row links the Reader object, without giving the exact operation paths or any required request parameters. See [[source-stripe-terminal-collect-card-payment#Key Takeaways|Collect card payments]] for the implementation route and [[source-stripe-terminal-save-after-payment#SDK Notes|Save after payment]] for the separate dated Preview wording on that flow. (June raw lines 7–37.)

The release adds `terminal.reader.action_updated` as a Reader event type, as an `Event.type` value, and as an `enabled_events` value for Webhook Endpoint Create and Update. The changelog supplies no event payload or delivery timing. An action update alone does not establish payment success. Direct REST upgrades used `Stripe-Version: 2025-06-30.basil`. (June raw lines 36–42 and 160–169.)

### May 2026 Dahlia Terminal Reader failure error details

The May 27, 2026 Dahlia release adds `Reader.action.api_error` on the Terminal Reader object for server-driven integrations. On reader software 2.42 or later, a failed action caused by a Stripe API error can expose `type`, `code`, `message`, `decline_code`, `doc_url`, `request_log_url`, and `param`. Reader-originated failures such as customer cancellation return null. Older reader software always returns null, so check software version before using a null value to classify failure origin.

Use `type` or `code` for programmatic decisions. Stripe directs integrations to `type=card_error` to identify failures for cardholder display and `doc_url` for handling guidance. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. The changelog gives no retry or webhook delivery behavior. See [[source-stripe-terminal-collect-card-payment#Server-driven error codes|server-driven error handling]].

## Networking and last report

The nullable `last_seen_at` records when the Reader last reported to Stripe’s backend, in Unix milliseconds. The nullable `status` is the networking state, `online` or `offline`, and is null for mobile readers. Stripe advises against using it in flows that may block taking payments (raw lines 111–118 and 126–130).

The example shows a simulated non-live WisePOS E with `action=null` and `status=online`. See raw lines 41–103 for the device-type enum (example at raw lines 9–25).

- [[raw/stripe-changelog-clover-2025-10-29-terminal-reader-last-seen-2026-11-07]] — 2025-10-29.clover reference. Dated Terminal Reader last report time.

## Related Pages

- [[stripe-terminal#Fleet Management]] — fleet deployment and administration.
- [[source-stripe-terminal-monitor-readers]] — separate Dashboard monitoring and connection visibility.
- [[stripe-terminal-gift-cards#Action results]] — gift-card Reader-action examples.

## Raw Sources

- [[raw/stripe-api-terminal-readers-object-2026-12-29|December 29, 2026 · The Reader object]]

- [[raw/stripe-changelog-dahlia-2026-05-27-terminal-reader-action-failures-error-details-2026-11-07|May 2026 Terminal Reader action API error changelog]]
- [[raw/stripe-changelog-dahlia-2026-05-27-verifone-third-party-device-types-2026-11-07|May 2026 Verifone third-party reader types changelog]]
- [[raw/stripe-changelog-clover-2026-02-25-stripe-reader-s710-2026-11-07|February 25, 2026 Clover Terminal S710 reader support changelog]]
- [[raw/stripe-changelog-basil-2025-06-30-terminal-server-support-cards-payments-2026-11-07|June 30, 2025 Basil Terminal server-driven card payments changelog]]
- [[raw/stripe-changelog-acacia-2024-09-30-terminal-reader-s700-2026-11-07|Terminal Reader S700 device_type and list filter, API 2024-09-30.acacia]]
- [[raw/stripe-api-terminal-readers-object-2026-11-07|Terminal Reader object, captured 2026-11-07]]
