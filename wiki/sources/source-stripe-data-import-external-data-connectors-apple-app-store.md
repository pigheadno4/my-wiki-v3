---
title: "November 2026 Stripe Apple App Store Financial Report Connector"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/import-external-data/connectors/apple-app-store"
raw_files:
  - "stripe-data-import-external-data-connectors-apple-app-store-2026-12-29.md"
  - "stripe-data-import-external-data-connectors-apple-app-store-2026-11-07.md"
tags: [stripe, data-management, apple-app-store, revenue-recognition]
---

## December 29, 2026 · Import data from the Apple App Store®

Stripe imports Apple App Store financial reports daily for Revenue Recognition. A successful sync confirms the import. Revenue Recognition then takes approximately 24 hours to process the data before you can expect to see revenue in reports.

- You must be an active Apple Developer with administrator access to App Store Connect and the Stripe Dashboard. You must have sold at least one auto-renewable subscription, which can have an introductory price. Obtain the required permissions and provide the necessary notices and consents. Wait for at least one Apple payment or financial report before setup.
- Create a Finance-role App Store Connect API key. Store the one-time `.p8` download securely and upload it to Stripe with the Key ID, Issuer ID and Vendor Number.
- Check the latest sync in Data management. If the Apple Developer Agreement expires or the latest version remains unaccepted, Stripe cannot sync and emails the business’s primary address. Renew or accept the agreement in App Store Connect. Follow the linked Apple import-to-revenue example to verify financial output and avoid overlapping manual imports.

November 7, 2026 described the daily fetch and connection monitoring without specifying when revenue would appear in reports (lines 51–60). December 29, 2026 retains those instructions and adds approximately 24 hours of Revenue Recognition processing after import, distinguishes sync success from report visibility and links to an example for verifying output and avoiding overlapping manual imports (lines 51–62).

Evidence — [[raw/stripe-data-import-external-data-connectors-apple-app-store-2026-12-29|Import data from the Apple App Store®, December 29]] · December 29, 2026, Maintain your Apple App Store connection, lines 53–58, and Data syncing requirements, lines 60–64. Prerequisites and setup appear in lines 11–49.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Apple App Store financial report connector

The November 7, 2026 [[stripe|Stripe]] guide describes importing Apple App Store financial reports daily for Stripe Revenue Recognition. It lists an active Apple Developer account with App Store Connect administrator access, Stripe Dashboard administrator access and a sale of at least one auto-renewable subscription, including an introductory-price subscription. The guide also calls for the requisite permissions, notices and consents. At least one payment or financial report must already appear in Apple's **Payments and Financial Reports** before setting up the connector. [Purpose and prerequisites](../../raw/stripe-data-import-external-data-connectors-apple-app-store-2026-11-07.md#L5-L21) · [Apple report requirement](../../raw/stripe-data-import-external-data-connectors-apple-app-store-2026-11-07.md#L34-L39)

### Set up the connector

Create an App Store Connect API key with the **Finance** role and store the one-time `.p8` download securely. Collect the Key ID and Issuer ID from App Store Connect and the Vendor Number from Payments and Financial Reports. In Stripe, open **Data management > Connectors** or **Revenue recognition > Data import**, add **Apple App Store**, and supply the `.p8` and the three identifiers. [Finance API key and identifiers](../../raw/stripe-data-import-external-data-connectors-apple-app-store-2026-11-07.md#L23-L39) · [Stripe connector setup](../../raw/stripe-data-import-external-data-connectors-apple-app-store-2026-11-07.md#L41-L49)

### Monitor sync and maintain Apple agreement status

The guide says Stripe fetches data once a day after establishing the connection. Data management shows the connection status and latest sync and lets you rename, reauthenticate or delete the connection. Stripe says syncing stops if the Apple Developer Agreement expires or the latest version is unaccepted. It sends notice to the business's primary email and directs administrators to accept or renew in App Store Connect. [Connection and agreement requirements](../../raw/stripe-data-import-external-data-connectors-apple-app-store-2026-11-07.md#L51-L62)

## Related Pages

- [[source-stripe-data-import-external-data-connectors-google-play#November 2026 Google Play Store external data connector|Google Play Store external data connector]]
- [[source-stripe-data-import-external-data-connectors-s3#November 2026 Data Management inbound Amazon S3 connector|Data Management inbound Amazon S3 connector]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-import-external-data-connectors-apple-app-store-2026-12-29|December 29, 2026 · Import data from the Apple App Store®]]

- [[raw/stripe-data-import-external-data-connectors-apple-app-store-2026-11-07|November 7, 2026 Stripe Apple App Store financial report connector]]
