---
title: "Stripe — Collect referral fees with shared payment tokens"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-shared-payment-tokens]
canonical_url: "https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens/referral-fees"
raw_files:
  - "stripe-agentic-commerce-concepts-shared-payment-tokens-referral-fees-2026-12-29.md"
---

## December 29, 2026 · Collect referral fees with shared payment tokens

Stripe’s December 29, 2026 private preview guide explains how agents and marketplaces can add percentage-based referral fees to shared payment tokens. Stripe calculates fees on amounts captured through Stripe and invoices the agreed seller or platform separately, preserving the buyer’s payment amount and the proceeds from that payment.

- Request preview access for both the issuing and consuming accounts. No Connect relationship is required. Agree on the rate and payer before issuance. On the issuing account, create or reuse a `Customer` or customer-configured `Account` representing the fee payer. Stripe neither infers the invoice recipient from the seller profile nor verifies that the recipient represents the consuming account.
- Set `referral_fee_details[referral_fee_percent]` from 0 through 50 with up to two decimal places and supply exactly one of `referral_fee_details[customer]` or `referral_fee_details[customer_account]`. Omit `referral_fee_details` to leave terms off the token. A 0% rate retains the terms and still prevents resolution into credentials for processing outside Stripe.
- Before creating or confirming a payment, the seller or Connect platform should retrieve the granted token and compare `referral_fee_details.rate.percentage` with the agreement. Request a replacement for a mismatch. Confirm the payer with the issuer because only the issued token exposes the billing selection.
- Stripe rounds each capture’s fee to the currency’s smallest unit. Refunds and disputes do not reverse fees. During private preview, the issuer and payer must arrange any agreed reimbursement directly outside the fee flow.
- Sellers and Connect platforms can match `referral_fee` entries in the Fees API to charges using `incurred_by.id`. For Connect, the credentials used to create the `PaymentIntent` determine where Stripe records the fee. When available, follow `fee_batch` to `FeeBatch.collection_records[].payable_invoice`, which holds the invoice number rather than its API ID.
- Issuers should track collection on the monthly invoice in the issuing account. Stripe attempts payment using the billing customer’s default payment method and emails that customer if payment fails. Token usage details do not record assessed or collected fees.

Evidence — [[raw/stripe-agentic-commerce-concepts-shared-payment-tokens-referral-fees-2026-12-29|Collect referral fees with shared payment tokens, December 29]] · December 29, 2026 capture, lines 9–15 for private preview access and scope, 17–23 for payer selection, 25–41 for issuance and zero-rate terms, 43–64 for seller or Connect platform checks and processing restrictions, 66–75 for capture calculations, reversals, reconciliation and collection, and 77–82 for Connect credential examples and invoice ownership.

## Related

[[stripe]] · [[stripe-shared-payment-tokens]]

## Raw Sources

- [[raw/stripe-agentic-commerce-concepts-shared-payment-tokens-referral-fees-2026-12-29|December 29, 2026 · Collect referral fees with shared payment tokens]]

