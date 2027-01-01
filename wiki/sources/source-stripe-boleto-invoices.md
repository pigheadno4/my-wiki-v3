---
title: "Stripe: Use Boleto with Invoices"
type: source
date_ingested: 2026-05-07
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/boleto/set-up-invoices"
raw_files:
  - "stripe-payments-boleto-set-up-invoices-2026-12-29.md"
  - "stripe-payments-boleto-set-up-invoices-2026-11-07.md"
  - "stripe-boleto-invoices-2025.md"
tags: [stripe, vouchers, boleto, brazil, brl, invoices, send-invoice, charge-automatically, auto-advance]
---

## December 29, 2026 · Use Boleto with invoices

Stripe’s Boleto invoice guide now explicitly sets `pending_invoice_items_behavior=include` for both collection methods. Even with `charge_automatically`, the customer must pay the voucher for payment to succeed.

- Enable Boleto for your integration. In Subscriptions and emails settings, enable the Stripe-hosted confirmation link. Use `send_invoice` when the customer has no preferred method or required details are missing. The customer re-enters their full name, address and tax ID each period. Set `days_until_due` for the invoice. The voucher expires independently, by default after three days (lines 9–23, 316).
- For `charge_automatically`, the customer must have chosen Boleto. With their full name, address and tax ID available, attach the Boleto PaymentMethod and make it their default. The example uses a Brazilian address. The invoice has no due date. Stripe emails a payment link (lines 21–23, 73, 150–215, 294–306).
- With `include`, Stripe adds up to 250 pending items and carries the remainder to the next invoice. Check pending items before creation. With `auto_advance=false`, the draft remains editable until finalized. Sending finalizes it immediately and can make some fields legally unalterable. Stripe sends no sandbox emails (lines 312–318, 364–371, 422–424).

On 2026-11-07, Stripe described automatic item inclusion, omitted `pending_invoice_items_behavior` from all four invoice requests and showed `auto_advance=true` only in the automatic collection requests. The prose estimated a few hours to finalization (lines 316–322, 335–361, 384–406). On 2026-12-29, all four requests explicitly set `pending_invoice_items_behavior=include` and `auto_advance=true`. The guide ties the unchanged 250-item limit and carryover to explicit inclusion and estimates about one hour to finalization (lines 312–318, 331–361, 384–408). These examples clarify what to send without establishing a changed API default. The Accounts v2 note also adds Global Payouts alongside Connect to its general availability wording. Other Stripe users remain in public preview and must specify a preview version. The sample header moves from `2026-10-28.preview` to `2026-12-16.preview` (2026-11-07 lines 79–85, 100, 131, 201 and 2026-12-29 lines 75–81, 96, 127, 197).

Evidence — [[raw/stripe-payments-boleto-set-up-invoices-2026-12-29|Use Boleto with invoices, December 29]] · 2026-12-29, Decide the collection method, lines 15–23. Create and send an invoice, lines 292–306. Create an invoice, lines 310–318, 320–362 and 373–409.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Guide to Boleto invoice collection, including one-off invoices and invoice periods associated with subscriptions. Both `send_invoice` and `charge_automatically` are documented, but even the latter requires the customer to pay the Boleto voucher; Stripe emails a payment link. The 2026-11-07 capture adds concrete customer-configured Accounts v2 branches alongside Customers v1. See [[stripe]] and [[stripe-vouchers]]. (New raw lines 5-27, 77-218, 296-310; old raw lines 4-34, 80-185, 271-284.)

## Prerequisites and collection choices

- Enable Boleto for the integration, then enable **Send a Stripe-hosted link for customers to confirm their payments when required** in Subscriptions and emails settings. The email setting was also in the 2026-05-07 capture. (New raw lines 9-13; old raw lines 16-20.)
- Use `send_invoice` when the customer has not chosen a preferred method or full name, address, and tax ID are missing. This flow can offer card or Boleto, and the customer re-enters those details for each invoice/service period; the customer default method is not used. The invoice has a due date. Boleto is generated after details are entered, and its own expiration defaults to three days, so it can fall before or after the invoice due date. (New raw lines 15-27; old raw lines 22-34.)
- Use `charge_automatically` after the customer has selected Boleto and the required name, Brazilian address, and tax ID are available. Attach a Boleto PaymentMethod and set it as the customer default. Its invoice creation example omits an explicit PaymentMethod because that default already exists; the omission does not remove the setup prerequisite. This branch's invoice has no due date, and the generated Boleto has a selected expiration date, default three days. The customer still must pay the voucher for payment to succeed. (New raw lines 21-27, 77, 154-218, 296-310, 373-406; old raw lines 28-34, 127-185, 271-284.)

## Customer identity and examples

The older guide discussed Accounts v2 availability but gave Customers v1 Node examples. The November guide adds curl examples for customer-configured Accounts v2 **and retains** Customers v1 examples. Its Accounts v2 note says generally available for Connect users and public preview for other Stripe users; preview participants specify the illustrated `2026-10-28.preview` version. That sample version and account setup do not prove access for a particular merchant. Check for an existing customer record before creating another. (New raw lines 29-33, 73-120; old raw lines 8-14, 80-124.)

- **Accounts v2 branch:** Create or use a customer-configured Account with `configuration.customer`; associate its ID with the business customer record. The Boleto PaymentMethod is still created at the v1 payment-method endpoint, attached using `customer_account`, and set as `configuration.customer.billing.default_payment_method` on the Account. Invoice items and invoices also use `customer_account` in the November examples. (New raw lines 87-111, 126-142, 154-182, 192-211, 324-343, 373-390.)
- **Customers v1 branch:** Create/use a Customer, attach the Boleto PaymentMethod with `customer`, and set `invoice_settings.default_payment_method`. Invoice items and invoices use `customer`. This path remains in both captures. The PaymentMethod example supplies Boleto tax ID and billing name, email and Brazilian address; the values are illustrative. (New raw lines 113-120, 144-169, 184-219, 345-361, 392-407; old raw lines 96-185, 299-365.)
- The guide's USD Product/Price illustration explains generic catalog and explicit currency handling; it does not demonstrate a successful Boleto invoice payment or automatically localized pricing. Prices and invoice items need the correct amount/currency for the customer region. (New raw lines 221-278; old raw lines 188-253.)

## Invoice and payment states

- For an emailed invoice, the examples set `collection_method=send_invoice`, allow card and Boleto in `payment_settings.payment_method_types`, and set `days_until_due`. For an automatically collected invoice, examples use `collection_method=charge_automatically` and `auto_advance=true`, relying on the attached default Boleto. The first is an invoice option; the second is not a true auto-debit for this voucher. (New raw lines 314-361, 373-407; old raw lines 289-327, 341-366.)
- In the guide's `auto_advance=true` example, Stripe automatically finalizes after a few hours, making the invoice ready for payment. A sandbox does not send emails, though the invoice can be checked in Dashboard. With `auto_advance=false`, a draft stays editable until finalized through Dashboard, sending, paying, or the finalize API. It is inaccurate to say manual finalization is the only route. (New raw lines 316-320, 364-371, 409-416; old raw lines 289-295, 329-339, 368-378.)
- **Sending an invoice finalizes it** and sends it to the customer email. The guide warns that many jurisdictions treat a finalized invoice as a legal document with some unalterable fields. Finalization alone does not guarantee an email, voucher redemption, or payment success; even `charge_automatically` still requires voucher payment. A sent invoice that was already paid does not mention that payment in its email. (New raw lines 296-310, 418-426; old raw lines 271-284, 380-391.)

## Raw Sources

- [[raw/stripe-payments-boleto-set-up-invoices-2026-12-29|December 29, 2026 · Use Boleto with invoices]]

- [[raw/stripe-payments-boleto-set-up-invoices-2026-11-07|Boleto invoice guide, 2026-11-07]] — full guide with Accounts v2 and Customers v1 branches.
- [[raw/stripe-boleto-invoices-2025|Boleto invoice guide, 2026-05-07]] — retained older guide with Customers v1 Node examples.
