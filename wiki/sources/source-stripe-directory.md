---
title: "Stripe Directory"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/directory"
raw_files:
  - "stripe-directory-2026-11-07.md"
tags: [stripe, directory, stripe-cli, agentic-commerce, machine-payments]
---

## November 2026 Stripe service directory

The November 7 [[stripe]] preview guide uses the Stripe CLI Directory plugin for keyword discovery. The index spans published Stripe App Marketplace entries, Stripe Projects providers, mpp.dev machine-payment endpoints and the Stripe business network. Results can contain provider slugs, profile handles, app listings, provisioning targets and payment routes. The guide illustrates compact and JSON output and the `--mpp-supported` filter (raw lines 5–49, 51–70 and 201–209).

### Recipient selection and subsequent actions

When the user lacks an exact Stripe profile handle or network ID for a payment recipient, search first. Show a short list of relevant businesses and ask the user to choose the recipient. The optional starter prompt also describes falling back to other discovery methods after unsuccessful searches and securing explicit approval for side effects or paid operations (raw lines 72–100 and 102–156).

A result can identify a Projects provider for a separate provisioning request or a machine-payments endpoint for a separate payment flow. For machine payments, review the endpoint and price, choose the payment method and get explicit approval before paying. Results and commands in the guide are illustrative (raw lines 159–240).

### Business listings

The guide says publishing a public Stripe profile makes a company discoverable. A separate preview form collects an email address for follow-up about an agent-payable listing (raw lines 242–255).

## Related Pages

- [[source-stripe-agents-plugin#Related Pages|Stripe agent setup]]
- [[source-stripe-cli-projects#Service discovery|Stripe Projects service discovery]]
- [[source-stripe-cli-reference#Stripe pay|Separate Stripe network send and approval]]
- [[stripe-machine-payments#MPP Implementation (`mppx` library)|Machine Payments Protocol implementation]]
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-machine-payments|Buyer-side MPP payment approval]]
- [[source-stripe-agentic-commerce-monetize-mcp#Detail locators|Merchant-side MPP and directory onboarding]]

## Raw Sources

- [[raw/stripe-directory-2026-11-07|November 2026 capture]]
