---
title: "Stripe — Set up the no-code customer portal"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/customer-portal"
raw_files:
  - "stripe-no-code-customer-portal-2026-11-07.md"
tags: [stripe, subscriptions-invoices]
---

## Overview

The November 7, 2026 guide explains how to activate, configure and share a Stripe-hosted portal where customers can manage billing information, subscriptions and invoices. A Stripe account is required, but a website is optional. Connect platforms using indirect charges with `on_behalf_of` must use the API-based portal.

## Key takeaways and detail locators

- **Dashboard product setup** (`## Create a product`). The walkthrough covers creating a product in the Product catalog, entering its name and choosing optional settings. A product statement descriptor overrides account descriptors for recurring payments.
- **Activation and access** (`## Set up the customer portal`). Click **Activate link** under **Ways to get started** on the portal configuration page, select configuration options and share the link on your site or directly with customers. Customers enter their email address, and Stripe emails them a link that opens their portal session.
- **Customer matching** (`## Set up the customer portal`). Set the customer's address with `contact_email` in Accounts v2 or `email` in Customers v1. When multiple customers share an address, Stripe selects the most recently created customer with that address and an active subscription. If the login email does not arrive, search the Dashboard for an existing customer with the entered address.
- **Email editing and prefill** (`## Set up the customer portal` and `## Optional: Prefill customer email`). Customers can edit the login field populated by the `prefilled_email` query parameter but cannot change their stored email address through the link. Stripe silently drops invalid email values and keeps the login link working. The guide recommends URL-encoding email addresses.
- **Connect restriction** (`#### Connect platform support`). The no-code portal does not support indirect charges with `on_behalf_of` set. Indirect charges include destination charges and separate charges and transfers. Platforms using that combination can only use the API-based portal.

## Related

- [[stripe]]
- [[stripe-subscriptions-invoices]]

## Raw Sources

- [[raw/stripe-no-code-customer-portal-2026-11-07|no-code/customer-portal · 2026-11-07]]
