---
title: "Stripe — Migrate from SuiteSync to the Stripe Connector for NetSuite"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/migration/get-started"
raw_files:
  - "stripe-use-stripe-apps-netsuite-migration-get-started-2026-12-29.md"
  - "stripe-use-stripe-apps-netsuite-migration-get-started-2026-11-07.md"
tags: [stripe, netsuite]
---

## December 29, 2026 · Migrate from SuiteSync to the Stripe Connector for NetSuite

Migrate each SuiteSync account to the Stripe Connector for NetSuite before April 13, 2027 to continue syncing data or using payment links in NetSuite. Reimplement the live configuration using each account’s guide, test it and coordinate live cutover with Stripe.

- Use a general Stripe sandbox copied from the live account to keep SuiteSync testing active. Before enabling the connector in a legacy test mode sandbox, check SuiteSync Connection Settings and disable any active test integration. Never run both products in the same mode for the same Stripe account ID (L30–L36, L42–L59).
- Match bundle IDs and test customizations because many custom field IDs changed. For shared authentication bundle `178262`, select **SuiteSync** if listed under **Application name** when creating the NetSuite access token, otherwise select **Stripe Connector for NetSuite**. Existing production SuiteSync tokens depend on the original integration record through cutover (L72–L80, L110–L112, L145–L151).

On November 7, 2026, Stripe said users could select the SuiteSync integration record if the bundle or integration still bore that name (L108). On December 29, 2026, Stripe clarified that updating the bundle preserves the integration record’s original name and specified which **Application name** to select when creating the access token (L110–L112). Both captures retained the April 13, 2027 deadline and Stripe-coordinated cutover (November 7 L9–L13, L149–L153 and December 29 L9–L13, L153–L157).

Evidence — [[raw/stripe-use-stripe-apps-netsuite-migration-get-started-2026-12-29|Migrate from SuiteSync to the Stripe Connector for NetSuite, December 29]] · Install the Connector App, step 7, L106–L112

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide instructed existing SuiteSync users to migrate before April 13, 2027 to continue syncing data between Stripe and NetSuite or using payment links in NetSuite. It described how to reimplement each Stripe account’s live configuration in the Stripe Connector for NetSuite, test it and coordinate the live cutover with Stripe (L9–L13).

## Key takeaways and detail locators

- The migration was self-service for most users and could be performed by an internal team or an outside consultancy. Users had to sign in to each Stripe account separately and follow its unique guide to configure Dashboard settings and NetSuite bundles. The instructions assumed continued use of the same live account and excluded its legacy test configuration (L11–L19, L25–L26, L112–L117).
- The guide directed users to copy the live Stripe account into a general sandbox with a distinct account ID and connect it to a NetSuite sandbox. Users without a NetSuite sandbox were directed to contact Stripe for help testing against NetSuite production. Integrations dependent on legacy test mode could use it if the account retained access, despite the broader wording in the dashboard instructions (L30–L38, L52).
- SuiteSync and the connector could not run simultaneously in the same mode for the same Stripe account ID. Before enabling the connector in legacy test mode, users had to check SuiteSync Connection Settings and disable any active test integration. To keep that integration running, they could use a copied general sandbox, which SuiteSync did not support (L40–L59).
- Users installed the Marketplace app in the selected test environment, confirmed permissions and used the setup wizard for token-based authentication. With multiple NetSuite sandboxes, they had to select the intended account. Both products used authentication bundle `178262`, even under its former SuiteSync name. Production SuiteSync tokens depended on that bundle for continuity through cutover (L82–L110).
- The guide advised matching bundle IDs because similarly named SuiteSync-specific bundles did not support updated connector features. Many equivalent custom fields had new IDs. Stripe had limited visibility into some native features and installed components, and no visibility into customizations. Users were responsible for maintaining and testing scripts and custom features themselves or through a partner. Testing also covered Stripe record creation and syncing to NetSuite (L65–L80, L141–L147).
- Users could continue using SuiteSync until live cutover. They were instructed to select **Get migration support** in the app early enough for Stripe’s connector team to schedule a configuration review and manage cutover timing (L13, L149–L153).
- Stripe offered limited free guidance and technical support or a referral to a paid implementation partner. A personalized migration call and a deadline extension were optional requests submitted by email. The extension request provided for follow-up from Stripe without guaranteeing approval (L15, L119–L139, L155–L169).

## Related

- [[stripe]]
- [[stripe-netsuite]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-migration-get-started-2026-12-29|December 29, 2026 · Migrate from SuiteSync to the Stripe Connector for NetSuite]]

- [[raw/stripe-use-stripe-apps-netsuite-migration-get-started-2026-11-07|use-stripe-apps/netsuite/migration/get-started · 2026-11-07]]

## Related raw API references

- [[raw/stripe-use-stripe-apps-netsuite-migration-auto-pay-instructions-2026-11-07|use-stripe-apps/netsuite/migration/auto-pay-instructions · 2026-11-07]] — Log in to your Stripe account for personalized migration guidance from SuiteSync to the Stripe Connector for NetSuite if you have an active SuiteSync integration with Auto Pay workflows enabled.

- [[raw/stripe-use-stripe-apps-netsuite-migration-configure-app-2026-11-07|use-stripe-apps/netsuite/migration/configure-app · 2026-11-07]] — Log in to your Stripe account for personalized Stripe Connector for NetSuite migration guidance for an active SuiteSync integration.

- [[raw/stripe-use-stripe-apps-netsuite-migration-customer-payment-page-2026-11-07|use-stripe-apps/netsuite/migration/customer-payment-page · 2026-11-07]] — Log in to your Stripe account for personalized guidance on migrating from an active SuiteSync integration with the Customer Portal Link workflow enabled to the Customer Payment Page in the Stripe Connector for NetSuite.

- [[raw/stripe-use-stripe-apps-netsuite-migration-netsuite-initiated-refunds-2026-11-07|use-stripe-apps/netsuite/migration/netsuite-initiated-refunds · 2026-11-07]] — Log in to your Stripe account for personalized migration guidance for an active SuiteSync integration with NetSuite-Initiated Refunds enabled, moving to the Stripe Connector for NetSuite.

- [[raw/stripe-use-stripe-apps-netsuite-migration-paid-out-of-band-2026-11-07|use-stripe-apps/netsuite/migration/paid-out-of-band · 2026-11-07]] — Stripe account login for personalized migration guidance to the Stripe Connector for NetSuite for users with an active SuiteSync integration and the Paid Out of Band workflow enabled.

- [[raw/stripe-use-stripe-apps-netsuite-migration-payment-linker-instructions-2026-11-07|use-stripe-apps/netsuite/migration/payment-linker-instructions · 2026-11-07]] — Stripe account login for personalized migration instructions for SuiteSync eCommerce and third-party billing workflows in the Stripe Connector for NetSuite, for active SuiteSync integrations with Payment Linker workflows enabled.

- [[raw/stripe-use-stripe-apps-netsuite-migration-stripe-connector-add-ons-2026-11-07|use-stripe-apps/netsuite/migration/stripe-connector-add-ons · 2026-11-07]] — Log in to your Stripe account for personalized NetSuite migration guidance on installing and configuring the Stripe Connector Add-ons bundle if your active SuiteSync integration has workflows that require it.
