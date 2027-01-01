---
title: "Stripe — Install the Salesforce Billing Extension"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/salesforce-billing-extension/install"
raw_files:
  - "stripe-use-stripe-apps-salesforce-billing-extension-install-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 installation guide covered the Stripe Extension Package for Salesforce Billing. It required the Stripe app for Salesforce Platform, Salesforce CPQ and Salesforce Billing before installing the extension. The guide specified installation for all users for CPQ and Billing and for admins only for the extension.

## Key takeaways and detail locators

- The guide linked to separate installation instructions for the Stripe app for Salesforce Platform. For CPQ, it required applying the `Salesforce CPQ License` permission and assigning the license to the user installing the package. L11–L19
- For both Salesforce CPQ and Salesforce Billing, the guide directed installers to select each package’s most recent release on Salesforce Quote-to-Cash, use the **Sandbox** or **Production** link matching the target environment and select **Install for All Users**. CPQ also required **Grant Access** to approve access to and from third-party websites. L20–L22, L30–L31
- After installing CPQ, the installer opened **Configure** under **Installed Packages** and selected **Authorize new calculation service** under **Pricing and Calculation**. To enable multiple orders, the installer also selected **Allow Multiple Orders** on the **Order** tab and set `Default Order Start Date` to `Quote Start Date`. The installer then saved the configuration. L23–L26
- The guide directed installers to verify Salesforce Billing in **Setup** > **Apps** > **Packaging** > **Installed Packages**. Once the prerequisites were installed, the installer selected the `Stripe Extension Package for Salesforce Billing` from **Extensions** in the app wizard, chose **Install for Admins Only** and approved third-party access with **Grant Access**. L32–L40
- The guide described a confirmation email upon completion and directed installers to verify the extension in **Installed Packages**. It linked to a separate configuration guide for the next steps. L41–L46

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-salesforce-billing-extension-install-2026-11-07|use-stripe-apps/salesforce-billing-extension/install · 2026-11-07]]
