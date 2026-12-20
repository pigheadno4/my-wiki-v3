---
title: "Stripe Terminal for POS and PMS partners"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/extensibility/terminal-for-pos-partners"
raw_files:
  - "stripe-extensibility-terminal-for-pos-partners-2026-11-07.md"
tags: [stripe, terminal, pos, offline, refunds, connect]
---

## November 2026 Terminal for POS and PMS partners

The November 7 [[stripe]] guide covers the partner POS or PMS app, backend, reader and [[stripe-terminal|Terminal SDK]]. Its offline matrix includes iOS, Android, React Native, Java and .NET, and excludes JavaScript and server-driven integration. Tap to Pay is scoped to iOS, Android and React Native. Reader selection has an internal documentation conflict. Prose lists Java as smart-reader-only, but the table marks Java as supporting WisePad 3 and Stripe M2 and marks .NET as unsupported for those two readers (raw lines 11–41 and 266–274).

### Reader and payment integration

Register each reader to its Location. Return a fresh connection token per SDK provider request. The guide allows creating online PaymentIntents on client or server, and requires client-side creation for offline payments. After a decline, collect the payment method again before confirming. Canceling a pre-capture PaymentIntent and canceling an in-progress reader action are separate operations (raw lines 57–74 and 116–175).

### Offline setup, forwarding and testing

The partner guide requires a prior valid-token connection to the **same reader** within **24 hours** on the **same local network** and that the reader stays on that network while offline. Its separate software requirement is an update within 30 days or an online connection before offline processing. Keep the guide's timing scope distinct from the existing [[source-stripe-terminal-offline-collect-card-payments#Prerequisites to connect offline|offline prerequisite summary's 30-day same-reader-type and Location route]] (partner raw lines 206–214).

Enable offline mode on a Configuration and use the relevant client behavior. The SDK stores encrypted transactions locally and forwards them after connectivity returns. The offline PaymentIntent starts with `id=null`. The guide states a USD 10,000 limit, excludes magstripe swipe offline and excludes offline tap in SCA-regulated markets. It recommends tracking pending counts and amounts and using a local transaction ID in metadata to reconcile forwarded payments (raw lines 206–264 and 352–354).

The partner test instructions exclude simulated readers for offline mode and describe a physical reader and hotspot test. Separately, the iOS 6.0.0 release removes account gating for its simulated offline mode and retains rejection for live-mode readers. See the [[stripe-terminal#iOS 6.0.0 migration boundary|iOS 6 migration notes]] and [[source-github-stripe-terminal-ios#`StripeTerminal@6.0.0` Additive Full Ingest|exact iOS 6.0.0 SDK evidence]] (partner raw lines 302–319 and iOS 6 release notes lines 51–58).

### Refund handling

The guide's linked refund flow uses the PaymentIntent or latest Charge, excludes Interac and says initially `succeeded` refunds may later fail asynchronously. Listen for `refund.failed` or use the guide's bounded fallback polling schedule. Interac requires the original card in person. Unlinked refunds require gated access (raw lines 177–204).

In the partner guide's direct-charge paragraph, merchant balance funds the refund. The paragraph says zero balance causes a failure unless account debits are enabled. The general Connect charge guide separately describes insufficient connected-account funds for a direct-charge refund as a `pending` case. Keep these scoped statements visible together (partner raw lines 364–372 and Connect charges raw lines 138–151).

## Related Pages

- [[stripe-terminal#Integration Paths|Terminal integration paths]]
- [[source-stripe-terminal-offline-collect-card-payments#Prerequisites to connect offline|Terminal offline prerequisites]]
- [[source-stripe-terminal-refunds#Refunds (post-capture)|Terminal refund integration]]
- [[source-stripe-connect-charges#Refunds and disputes|General Connect refund and debit guidance]]

## Raw Sources

- [[raw/stripe-extensibility-terminal-for-pos-partners-2026-11-07|November 2026 capture]]
