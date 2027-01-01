---
title: "Stripe — Set up the no-code customer portal"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/customer-portal"
raw_files:
  - "stripe-no-code-customer-portal-2026-12-29.md"
  - "stripe-no-code-customer-portal-2026-11-07.md"
tags: [stripe, subscriptions-invoices]
---

## December 29, 2026 · Set up the customer portal

Activate, configure and share a Stripe-hosted portal so customers can manage billing information, subscriptions and invoices. You need a Stripe account but no website. Connect platforms using indirect charges with `on_behalf_of` set must use the API-based portal.

- Choose whether customers can update payment methods, change plans or cancel subscriptions. Stripe emails a session link after customers enter their saved email address.
- Stripe matches `contact_email` for Accounts v2 or `email` for Customers v1. For duplicate addresses, it selects the most recently created matching customer with an active subscription. Customers can edit a `prefilled_email` login field but cannot change their saved address through the link.

November 7, 2026 described an optional Stripe Tax code and a product statement descriptor overriding account descriptors for recurring payments (lines 29–30). December 29, 2026 explains when to replace the preset tax code and says the product descriptor overrides the charge-type default unless an invoice descriptor is set (lines 34–35). The revised guide names portal permissions and directs readers to check or edit the customer profile. Email matching and the Connect restriction remain unchanged (November 7, lines 41–52 and 63, December 29, lines 18 and 40–51).

Evidence — [[raw/stripe-no-code-customer-portal-2026-12-29|Set up the customer portal, December 29]] · Lines 14–20 for eligibility, 34–35 for product settings, 38–51 for activation and login, and 58–62 for email prefill.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-no-code-customer-portal-2026-12-29|December 29, 2026 · Set up the customer portal]]

- [[raw/stripe-no-code-customer-portal-2026-11-07|no-code/customer-portal · 2026-11-07]]
