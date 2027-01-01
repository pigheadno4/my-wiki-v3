<!-- Source URL: https://docs.stripe.com/connect/funds-segregation -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Funds segregation for separate charges and transfers

Track funds that are designated for transfer to connected accounts.

Funds segregation lets you allocate funds from [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md) to a holding state on your platform account before transferring them to connected accounts. Funds in this state don’t appear in your platform balance. You can transfer them to a connected account, collect application fees from them, or move them to your platform balance with a [Balance Transfer](https://docs.stripe.com/connect/funds-segregation.md#transfer-allocated-funds-to-your-platform-account-balance).

You can view the allocated balance from a specific payment, which lets you track the complete flow of those funds.

Allocating funds prevents them from being used for any other purpose, such as:

- Platform-level automatic payouts
- Unrelated refunds and chargebacks
- Stripe fees
- Other debits from your platform’s payments balance

Funds segregation is available in private preview. To request access, contact your Stripe representative or [Stripe sales](https://stripe.com/contact/sales).

#### Available in

- BE
- CH
- DE
- DK
- ES
- FR
- GB
- NL
- SE
- US

## Prerequisites and limitations

Before implementing funds segregation, review these requirements and limitations:

### Requirements

- Your platform must be responsible for negative balances on connected accounts.
- You must include the preview header `allocated_funds_preview=v1` in any API request relevant to the allocated funds, such as payment and transfer.
- If you use a Stripe SDK, use the latest [private preview version](https://docs.stripe.com/sdks/versioning.md?lang=node#private-preview-release-channel) that has the `alpha` or `a` suffix. This makes sure the SDK includes the API fields required for funds segregation.

### Limitations

- The Stripe Dashboard doesn’t identify allocated funds. Any balances and transactions in the Dashboard might combine allocated and other funds.
- When funds segregation is enabled, Stripe treats all transaction fees, including for transactions that don’t use funds segregation, as [standalone fees](https://docs.stripe.com/standalone-fees.md) rather than inline (real-time) fees. That means the entire amount of each transaction appears in your balance, and Stripe debits any fees later. It doesn’t affect fee rates or amounts, only their timing.
- You can only view the details of allocated funds by expanding individual `Charge` objects.
- Don’t use the `automatic_payment_methods` parameter. Allocated funds can only be derived from payments made with Visa, Mastercard, Discover, American Express, and Swish payment methods.
- Don’t use the `on_behalf_of` parameter when creating the [PaymentIntent](https://docs.stripe.com/api/payment_intents/create.md).
- You can’t use funds segregation with [overcapture](https://docs.stripe.com/payments/overcapture.md), [multicapture](https://docs.stripe.com/payments/multicapture.md), or [incremental authorization](https://docs.stripe.com/payments/incremental-authorization.md).
- You can’t use funds segregation with *cross-border payouts* (Lets Connect platforms in certain regions transfer funds to a connected account in a different region using the account's local currency) to connected accounts under a [recipient service agreement](https://stripe.com/connect-account/legal/recipient). For those accounts, use [Global Payouts](https://docs.stripe.com/global-payouts.md).

## Create payments with allocated funds

To use funds segregation, create a [PaymentIntent](https://docs.stripe.com/api/payment_intents/create.md) with `allocated_funds` set to `enabled: true`. At payment capture, Stripe allocates the funds.

You can track the flow of the allocated funds by specifying a unique [transfer_group](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-transfer_group) value.

After successful capture, the full amount becomes available (subject to payment method settlement timing) as allocated funds that you can transfer to a connected account.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; allocated_funds_preview=v1" \
  -d "allocated_funds[enabled]=true" \
  -d amount=10000 \
  -d currency=eur \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d transfer_group=ORDER100 \
  -d confirm=true \
  -d capture_method=automatic
```

## View allocated funds for a specific payment

To see the balance of allocated funds from a specific payment, expand the `allocated_funds.balance` property of the charge:

```curl
curl -G https://api.stripe.com/v1/payment_intents/{{PAYMENT_INTENT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; allocated_funds_preview=v1" \
  -d "expand[]=latest_charge.allocated_funds.balance"
```

```json
{
  "id": "{{PaymentIntent ID}}",
  "object": "payment_intent",
  "latest_charge": {
    "id": "{{Charge ID}}",
    "object": "charge",
    "allocated_funds": {
      "enabled": true,
      "balance": {
        "available": 0,
        "pending": 10000,
        "currency": "eur"
      }
    }
  }
}
```

## Transfer allocated funds

When you transfer allocated funds, you must set the [source_transaction](https://docs.stripe.com/api/transfers/create.md#create_transfer-source_transaction) parameter to the ID of the associated charge and the [destination](https://docs.stripe.com/api/transfers/create.md#create_transfer-destination) parameter to the ID of the associated connected account.

If you specify an application fee amount, that amount is debited from the allocated funds and credited to your platform’s payments balance. The create transfer response includes details about the application fee.

```curl
curl https://api.stripe.com/v1/transfers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; allocated_funds_preview=v1" \
  -d "destination={{Connected Account ID}}" \
  -d "source_transaction={{Charge ID}}" \
  -d amount=3800 \
  -d currency=eur \
  -d application_fee_amount=200
```

You don’t need to transfer the full payment amount in a single transfer or to a single connected account. You can split allocated funds across multiple transfers, as long as the total doesn’t exceed the original payment amount.

The transfer response includes details about the application fee when specified:

```json
{
  "id": "{{Transfer ID}}",
  "object": "transfer",
  "amount": 3800,
  "currency": "eur",
  "destination": "{{Connected Account ID}}",
  "source_transaction": "{{Charge ID}}",
  "application_fee_amount": 200,
  "application_fee": {
    "id": "{{Application Fee ID}}",
    "object": "application_fee",
    "amount": 200,
    "currency": "eur",
    "fee_source": {
      "type": "transfer",
      "transfer": "{{Transfer ID}}"
    }
  }
}
```

Collecting application fees on transfers directly moves funds from the allocated funds to the platform account balance. This avoids unnecessary foreign exchange (FX) conversions when the platform’s currency and the connected account’s currency are different, because the application fee never leaves the platform account.

## Handle refunds and disputes

Refunds and disputes for payments with allocated funds draw from those allocated funds before using funds from your platform account balance. Stripe only debits from your platform account balance if the associated payment’s remaining allocated funds can’t cover the refund or dispute.

For example, if you transferred 60 EUR from a 100 EUR payment and then process a 100 EUR refund:

- 40 EUR comes from remaining allocated funds.
- 60 EUR comes from your platform’s account balance.

Dispute fees are always debited from your platform account balance, and don’t affect allocated funds.

You can use [Transfer Reversals](https://docs.stripe.com/api/transfer_reversals/create.md) to return funds from a connected account to the allocated funds balance before processing a refund or while awaiting the outcome of a dispute:

```curl
curl https://api.stripe.com/v1/transfers/{{TRANSFER_ID}}/reversals \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=6000 \
  -d refund_application_fee=true
```

Transfer reversals always move funds into an allocated state if the payment was originally allocated.

If you set the `refund_application_fee` parameter to true, Stripe also debits the application fee amount from your platform’s payments balance and returns it to the allocated state.

If you reverse a transfer of allocated funds that are involved in a dispute, they remain allocated regardless of the dispute’s outcome. You can’t recover dispute fees from them.

If the dispute is won, you can transfer the allocated funds back to your connected account. If the dispute is lost, you can use a [Balance Transfer](https://docs.stripe.com/connect/funds-segregation.md#transfer-allocated-funds-to-your-platform-account-balance) to move the allocated funds to your platform account balance, or contact Stripe to request that we unallocate them.

## Transfer allocated funds to your platform account balance

You can use [Balance Transfers](https://docs.stripe.com/api/balance_transfers/create.md) to transfer funds from your allocated funds to your platform account balance. Use them for clearing a hanging balance or collecting a platform fee at a time other than immediately at the time of the charge or transfer. The selected currency must match the currency that the charge was settled in.

For example, a hanging allocated funds balance can occur if a customer dispute was first refunded from your platform account balance, and you later reversed the transfer from the seller. In this scenario, the clawed-back funds are in your allocated funds, but since the customer has already been refunded, you would likely want to move these allocated funds to your platform account balance.

```curl
curl https://api.stripe.com/v1/balance_transfers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview; allocated_funds_preview=v1" \
  -d amount=6000 \
  -d currency=eur \
  -d "destination_balance[type]=payments" \
  -d "source_balance[type]=allocated_funds" \
  -d "source_balance[allocated_funds][type]=charge" \
  -d "source_balance[allocated_funds][charge]={{Charge ID}}"
```
