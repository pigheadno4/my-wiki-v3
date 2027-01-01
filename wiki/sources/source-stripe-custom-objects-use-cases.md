---
title: "Stripe Custom Object Use and Distribution"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/custom-objects/use-cases"
raw_files:
  - "stripe-custom-objects-use-cases-2026-11-07.md"
tags: [stripe, custom-objects, stripe-apps, distribution]
---

## November 2026 Stripe custom object use and distribution

The November 7 [[stripe|Stripe]] guide uses custom objects for separate business records with typed, validated fields, references, events, list and search endpoints. Check existing Stripe objects first. For a few string values attached to one object, the guide points to metadata and lists up to 50 keys and 500 characters per value. Keep high-volume logs, time series and bulk tables in a warehouse. The guide excludes sensitive information from intended storage. You can keep an existing system of record and copy only the needed fields into Stripe, or make custom objects the source of truth. Use one system to write each field to prevent drift. [When to use custom objects](../../raw/stripe-custom-objects-use-cases-2026-11-07.md#L9-L25)

### Illustrative models

| Model | Integration pattern |
| --- | --- |
| Devices and service sites | The provisioning system writes device records. A configured workflow can act on a referenced subscription when a device is returned. |
| Reservations and guest profiles | A booking engine writes reservations after a deposit. A workflow can act on the deposit when the reservation is canceled. |
| Shipments | The fulfillment integration updates a shipment linked to an invoice. An exception can trigger the team's notification workflow. |
| Customer requests | An internal tool creates records for requests, and a configured workflow can carry out a resolved action. |
| Country settings | The integration queries typed settings such as invoice text and currency when creating invoices. |
| App installation records | The app developer records installation and billing relationships through an app in their own account. |

[Example models](../../raw/stripe-custom-objects-use-cases-2026-11-07.md#L27-L67)

### Private-preview app distribution

For an app developer's business records, define the objects in a private app in the developer's own account. Its backend can read and write the records through the API, while its private UI can support internal operations. The guide says public apps lack custom object support in this private preview and directs developers to omit object definitions from the app they publish. [Distribution scope](../../raw/stripe-custom-objects-use-cases-2026-11-07.md#L62-L67)

## Related Pages

- [[stripe-apps#Application Model]]
- [[source-stripe-custom-objects#November 2026 Stripe custom objects overview]]
- [[source-stripe-custom-objects-apps-and-workflows#November 2026 Stripe custom objects in apps and workflows]]
- [[source-stripe-custom-objects-limitations#November 2026 Stripe custom object limits and limitations]]

## Raw Sources

- [[raw/stripe-custom-objects-use-cases-2026-11-07|Custom object use cases and private-app distribution]]
