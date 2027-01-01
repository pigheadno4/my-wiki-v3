<!-- Source URL: https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens/referral-fees -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Collect referral fees with shared payment tokens

Add percentage-based referral fees to shared payment tokens and reconcile invoices.

> #### Request access to referral fees
> 
> Referral fees are available in private preview. Contact Stripe to request access for the token-issuing account and the seller or platform account that consumes the token.

Referral fees let agents and marketplaces monetize purchases they help arrange. The fee-paying business can be the seller or the seller’s platform, as agreed upon with the token issuer.

If you issue [shared payment tokens (SPTs)](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md?agent-seller=agent) as an agent or marketplace, you can add a percentage-based referral fee to each token. Stripe calculates the fee from the amount captured through Stripe and invoices it separately, preserving the buyer’s payment amount and the proceeds from that payment. The token issuer and the business paying the fee can use referral fees independently of a Connect relationship.

## Agree on the rate and who pays

Before you issue tokens with referral fees, agree on the fee percentage and which business pays it.

Create or reuse a `Customer` or an `Account` with a customer configuration on the Stripe account that issues the tokens. Use an object that represents the business responsible for paying the referral fee, instead of the buyer making the purchase.

The seller profile identifies who can use the token. The `Customer` or `Account` that you specify in the referral fee details identifies who receives the invoice. Stripe doesn’t infer the invoice recipient from the seller profile or validate whether the specified `Customer` or `Account` represents the account that consumes the token.

## Issue a token with a referral fee

When you [create an issued token](https://docs.stripe.com/api/shared-payment/issued-token/create.md), add the following parameters to your request:

- `referral_fee_details[referral_fee_percent]`: The agreed percentage from 0 through 50, with up to two decimal places. For example, `5` represents 5%.
- `referral_fee_details[customer]`: The `cus_` ID of the `Customer` to invoice. Alternatively, set `referral_fee_details[customer_account]` to the `acct_` ID of an `Account` with a customer configuration.

When you provide `referral_fee_details[referral_fee_percent]`, specify exactly one of `referral_fee_details[customer]` or `referral_fee_details[customer_account]`, including when the percentage is `0`.

To set a 5% referral fee, include the following form parameters in the token creation request alongside the payment method, seller details, and usage limits.

```text
referral_fee_details[referral_fee_percent]=5
referral_fee_details[customer]=cus_example
```

Read `referral_fee_details.referral_fee_percent` on the issued token to confirm the fee percentage. To issue a token without referral fee terms, omit `referral_fee_details`. To charge no referral fee while retaining referral fee terms, set `referral_fee_details[referral_fee_percent]` to `0`.

## Check the fee before accepting a token

If you’re a seller or Connect platform, [retrieve the granted token](https://docs.stripe.com/api/shared-payment/granted-token/retrieve.md) before you use it to create or confirm a payment. Read `referral_fee_details.rate.percentage` and compare it with your agreement with the issuer.

For example, a granted token with a 5% referral fee includes:

```json
{
  "referral_fee_details": {
    "rate": {
      "type": "percentage",
      "percentage": 5
    }
  }
}
```

The granted token doesn’t expose the `Customer` or `Account` that the issuer selected for billing. If you need to confirm which business pays the fee, coordinate with the token issuer. The issuer can retrieve the billing `Customer` or `Account` from the issued token’s `referral_fee_details`.

If the percentage doesn’t match your agreement, don’t use the token. Ask the issuer for a replacement with the correct terms. If the percentage matches, [process the payment with Stripe](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md?agent-seller=seller#use-a-shared-payment-token).

You can’t resolve an SPT with referral fee terms into credentials for processing outside Stripe, including when the percentage is `0`.

## Reconcile fees and invoices

Stripe applies the fee percentage to each captured amount and rounds the fee to the currency’s smallest unit. For example, a single 80.00 USD capture with a 5% fee incurs a 4.00 USD referral fee.

Refunding or disputing the buyer’s payment doesn’t reverse the referral fee. Referral fee reversals aren’t supported during private preview. The token issuer and the business paying the fee must arrange any agreed upon reimbursement directly, outside the referral fee flow.

- **Seller or Connect platform**: Use the Fees API to find entries with a `type` of `referral_fee`. Match `incurred_by.id` to the charge. When available, use `fee_batch` to identify the batch associated with the invoice. On the `FeeBatch`, `collection_records[].payable_invoice` contains the invoice number, not its API ID. The token’s usage details don’t record assessed or collected referral fees.
- **Token issuer**: Review the referral fee invoice in the account you used to issue the token. Stripe batches referral fees monthly and uses the Customer or Account specified on the token to identify the billing customer. Stripe attempts to collect payment automatically using the billing customer’s default payment method. If payment fails, Stripe emails the billing customer. Track collection using the invoice, not the token’s payment status.

For Connect payments, Stripe records the referral fee on the account whose credentials create the `PaymentIntent`.

For example:

- If a platform creates a direct charge with its API key on behalf of a connected account, the fee entry appears on the platform account.
- If the connected account creates the `PaymentIntent` with its own API key, the fee entry appears on the connected account.

In both cases, the `Customer` or `Account` that the issuer specifies on the token determines who receives the invoice.
