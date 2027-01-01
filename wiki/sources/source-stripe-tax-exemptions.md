---
title: "Stripe — Customer tax exemptions by jurisdiction and date"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/exemptions"
raw_files:
  - "stripe-tax-exemptions-2026-12-29.md"
  - "stripe-tax-exemptions-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Tax exemptions

Stripe Tax applies a customer’s active exemptions by transaction jurisdiction and date. A matching full exemption overrides custom rates and removes tax on covered items, while a California software multiple points of use (MPU) allocation can reduce the taxable amount.

- Activate Stripe Tax and set the customer’s tax status to **Taxable**. Global **Exempt** and **Reverse charge** take precedence. These exemptions do not affect third-party calculations. You must determine eligibility, check certificates and retain required documentation. Attaching a certificate does not change tax calculations.
- The Dashboard allows an immediate start. API creation requires a customer ID, two-letter `country`, applicable jurisdiction details and `effective_date` no earlier than today in UTC. Optional `expiration_date` must be on or after that date. Each customer can have 500 non-deleted exemptions per mode. Exact duplicates are rejected. Check California MPU allocation date restrictions separately. Dashboard deletion requires opening the exemption, selecting **Delete exemption**, confirming and saving the customer. Deletion is permanent.

On November 7, 2026, the guide described all exemptions as private preview, required external certificate management and treated matching locations and dates as duplicates. It described every matching exemption as zero tax with `customer_exempt` (L17–21, L42, L195, L220–224). On December 29, 2026, it described general Dashboard availability, private-preview Tax Exemptions and Tax Certificates APIs, California software certificate support and treatment-specific results. Matching locations and dates alone no longer establish duplication in the guide (L68–74, L199–205, L226, L252–254, L295–303). Both captures retained global tax status precedence and reassessment on each subscription invoice (November L197–210, L316, December L228–241, L355).

Evidence — [[raw/stripe-tax-exemptions-2026-12-29|Tax exemptions, December 29]] · December 29, 2026, L13–38, L44–74, L84–86, L116–148, L178–188, L197–226, L228–259, L295–303, L330–378.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described a private preview for managing customer exemptions by jurisdiction and date through the Dashboard or API. Interested users could register their interest, and Stripe would follow up to confirm whether they were eligible for the private preview. The exemptions affected only Stripe Tax calculations and did not apply to third-party providers such as Avalara or Anrok.

## Key takeaways and detail locators

- Merchants remained responsible for managing and tracking exemption certificates outside Stripe Tax, which offered no certificate upload, storage, validation or tracking. The preview required Stripe Tax activation and a customer tax status of **Taxable** for scoped exemptions to take effect. Global **Exempt** and **Reverse charge** settings took precedence everywhere. (L13–34, L197–210, L222)
- Stripe Tax matched active exemptions against the jurisdiction where tax was owed. A match produced zero tax and `customer_exempt`, overriding custom rates. Uncovered jurisdictions received normal tax treatment. Partial reductions, exemption categories and jurisdiction-specific reverse charges were unsupported. (L38–43, L212–224)
- A US exemption covered one entire state, including home rule jurisdictions. City-only and county-only exemptions were unsupported. Canadian `gst_hst` covered all provinces and omitted `state`. Provincial exemptions required `pst` for BC or SK, `rst` for MB or `qst` for QC, each covering only that tax in that province. Other countries used country-wide exemptions. (L45–51, L103–119, L172–186, L220)
- The Dashboard allowed an immediate start by leaving the start date blank. API creation required a customer ID, two-letter country code and `effective_date`, plus the applicable US state or Canadian tax details. The effective date had to be today or later in UTC. An optional `expiration_date` could equal or follow the effective date. Omitting it left the exemption open-ended. (L55–75, L103–129)
- Each customer could have up to 500 non-deleted exemptions per mode. Overlapping periods were allowed, but identical locations and start and end dates were rejected as duplicates. Deletion was permanent and reinstatement required a new entry. Deleted records remained retrievable by ID with `deleted: true` and disappeared from list results. (L130–131, L143–165, L188–195)
- The standalone Tax Calculations API loaded exemptions from `customer` without additional exemption parameters. The example reported the reason at `line_items.data[].tax_breakdown[].taxability_reason`. Shipping or billing address contributed to the transaction’s tax location, so results could differ for the same customer. (L228–264, L291)
- Invoices, Subscriptions and Checkout Sessions required an existing Customer ID in `customer` and enabled `automatic_tax`. Inline `customer_details` or `customer_email` could not substitute for that reference. Stripe reassessed exemptions on each subscription invoice. If coverage expired between cycles, normal taxation resumed for that jurisdiction on the next invoice. (L293–316)
- Invoices and subscription-generated invoices exposed `customer_exempt` at `lines.data[].taxes[].taxability_reason`. The Checkout example used `mode=payment`. Its reason appeared at `line_items.data[].taxes[].taxability_reason` when the Session was expanded with the query parameter `?expand[]=line_items.data.taxes`. (L318–335)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-exemptions-2026-12-29|December 29, 2026 · Tax exemptions]]

- [[raw/stripe-tax-exemptions-2026-11-07|tax/exemptions · 2026-11-07]]
