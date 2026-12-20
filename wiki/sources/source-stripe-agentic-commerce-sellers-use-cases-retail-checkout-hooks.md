---
title: "Stripe — Customize agentic retail checkout with hooks"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/checkout/hooks"
raw_files:
  - "stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks-2026-11-07.md"
tags: [stripe, agentic-commerce, retail, checkout, hooks, shared-payment-tokens]
---

## Summary

This November 7, 2026 capture describes Stripe calling seller-hosted endpoints to intervene in agentic retail checkout. The availability table marks order approval, checkout customization, and product price and availability as Frontier. Handling every checkout event carries a separate US-only private preview and requires Stripe onboarding (raw lines 9–18 and 427–475).

## Optional hooks in Stripe-managed checkout

- **Order approval** uses `v1.delegated_checkout.finalize_checkout`. The endpoint returns HTTP 200 with `manual_approval_details.type` set to `approved` or `declined`. Stripe declines the payment after a four-second hook timeout. The response supports optional metadata and Connect-only application fee details. A non-2xx response leads to a 424 to the agent, which may retry. The guide requires endpoint idempotency (raw lines 20–143).
- **Checkout customization** uses `v1.delegated_checkout.customize_checkout` for dynamic tax and shipping. When enabled, a nonempty `allowed_payment_method_types` array sets the seller-declared values for that session, subject to downstream Stripe capability and presentment filtering. Omission or an empty array uses active or default configuration. The 424 and idempotency rules apply here as well (raw lines 145–157 and 264–313).
- **Product price and availability** uses `delegated_commerce.product_price_availability` and requests a SKU. The response's `merchant_id` must match request `context`. Return availability unless the product is deleted. Price is required except for an out-of-stock or deleted product. The schema supports sale dates and an optional `as_of` timestamp. The guide also describes a signed webhook test for order approval or customization using the Agentic Commerce Extension destination secret (raw lines 316–425).

- [[source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents#Checkout hooks, tax and fees]] — Separate Connect SaaS checkout-hooks workflow and context.

## Seller-hosted checkout lifecycle

The private preview requires HTTPS hooks and a Stripe account. Sellers who process payments themselves also need an account with their processor. Creation returns the current checkout, totals, and fulfillment options. Updates recalculate totals and confirm inventory, then mark the checkout `ready_for_payment` when the required information is present. Retrieval returns the current state with any updates (raw lines 427–475, 477–530, 637–657 and 819–835).

At confirmation the seller receives a scoped Stripe Shared Payment Token (SPT) in `payment_data.token`. For third-party processing, Stripe directs the seller to the separate SPT resolution guide for account configuration and PCI requirements. The seller resolves the token, processes payment, and reports the capture to Stripe against that token. The confirm response uses `in_progress` or `completed` with order ID and permalink, or returns an error. Those confirm response statuses are distinct from the create and update checkout status enum shown in the examples (raw lines 524–530, 651–657 and 764–817).

After onboarding endpoints, use Workbench Blueprints in a sandbox. The guide suggests `UpdateSession` with an invalid shipping address and `CompleteSession` with configured payment data. Agent onboarding in the Dashboard remains a separate step that the agent must accept (raw lines 837–848).

## Related Pages

- [[stripe]]
- [[stripe-agentic-commerce]]
- [[stripe-shared-payment-tokens]]
- [[source-stripe-agentic-commerce-for-sellers]] — May seller guide
- [[source-stripe-agentic-commerce-custom-integration]] — May custom integration guide
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout]] — November Stripe-managed retail checkout guide

## Raw Sources

- [[raw/stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks-2026-11-07|Retail checkout hooks documentation, captured 2026-11-07]]
