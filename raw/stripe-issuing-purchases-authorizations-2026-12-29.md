<!-- Source URL: https://docs.stripe.com/issuing/purchases/authorizations -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Issuing authorizations

Learn how to use Issuing to handle authorization requests.

When a card is used to make a purchase, it generates an authorization request, which is approved or declined based on the following steps:

1. Stripe checks that the [balance used for Issuing](https://docs.stripe.com/issuing/funding/balance.md) has sufficient funds, that the card is active, and that your [spending controls](https://docs.stripe.com/issuing/controls/spending-controls.md) allow the authorization. Sometimes, Stripe [immediately approves or declines the authorization request](https://docs.stripe.com/issuing/purchases/authorizations.md#scenarios-without-a-real-time-authorization-request) at this stage.

2. Stripe sends an `issuing_authorization.request` event. If you don’t have a real-time authorization webhook, we approve the authorization without sending the `issuing_authorization.request`.

   > #### Listen for Stripe events
   > 
   > Set up a [real-time authorization webhook](https://docs.stripe.com/issuing/controls/real-time-authorizations.md) to listen for this event so you can synchronously approve/decline Authorizations.

3. You can [approve or decline](https://docs.stripe.com/issuing/controls/real-time-authorizations.md) the authorization by responding directly to the webhook event. If you don’t approve or decline the `issuing_authorization.request` within 2 seconds, Stripe uses your [webhook timeout settings](https://dashboard.stripe.com/settings/issuing) to approve or decline the authorization.

4. Stripe sends an `issuing_authorization.created` event, notifying you of the [Authorization](https://docs.stripe.com/api.md#issuing_authorization_object) creation and decision.

(See full diagram at https://docs.stripe.com/issuing/purchases/authorizations)

```text
[Cardholder] -- Attempt card purchase --> [Card network]
[Card network] -- Card network notifies Stripe --> [Stripe]
[Stripe] -- issuing_authorization.request: Request real-time decision --> [Server]
[Server] -- Approve or Decline --> [Stripe]
[Stripe] -- Return result to card network --> [Card network]
[Card network] -- Display result to cardholder --> [Cardholder]
[Stripe] -- issuing_authorization.created: Authorization created --> [Server]
```

## Scenarios without a real-time authorization request 

Sometimes, Stripe receives an authorization request from the card network and approves or declines it without sending you an `issuing_authorization.request` event:

- If Stripe decides that the authorization request can’t be approved (for example, because the card is inactive or your [spending controls](https://docs.stripe.com/issuing/controls/spending-controls.md) don’t allow it), we’ll decline it.
- If you don’t have a [real-time authorization webhook](https://docs.stripe.com/issuing/controls/real-time-authorizations.md) configured, and we don’t have a reason to decline the authorization request, we’ll approve it.

When this occurs, Stripe still sends an `issuing_authorization.created` event, notifying you of the [Authorization](https://docs.stripe.com/api.md#issuing_authorization_object) creation.  [Contact support](https://support.stripe.com/?contact=true) to enable this event for [card verifications](https://docs.stripe.com/issuing/purchases/authorizations.md?issuing-authorization-type=verification_authorization#handling-other-authorizations).

### Refunds

Many businesses send real-time authorization requests for refunds. Stripe has default logic in place to process these requests. If the business proceeds with sending the refund, you’ll see a [refund transaction](https://docs.stripe.com/issuing/purchases/transactions.md?issuing-capture-type=refunds#handling-other-transactions) object.

## Authorization updates

When Stripe receives an authorization request, we send an `issuing_authorization.created` [webhook](https://docs.stripe.com/webhooks.md) event. If you approve the authorization, we deduct the `amount` from your  Issuing balance  and hold it in reserve until the authorization is either captured, voided, or expired without capture. If you decline the authorization, the status is set to `closed` and we don’t place any holds.

When the authorization is captured, a [transaction](https://docs.stripe.com/issuing/purchases/transactions.md) is created and the `status` of the authorization is set to `closed`.

If the authorization request is voided, we send an `issuing_authorization.updated` [webhook](https://docs.stripe.com/webhooks.md) event with its `status` set to `reversed` and the `amount` as `0`. We add the voided amount back  to your Issuing balance, essentially undoing the balance impact of the original authorization.

Stripe can expire an authorization by releasing the hold on the balance of an authorization after a period of time. If the authorization request expires without capture, we send an `issuing_authorization.updated` [webhook](https://docs.stripe.com/webhooks.md) event with its `status` set to `expired` in API versions 2025-03-31.basil or later, or status set to `reversed` in API versions earlier than 2025-03-31.basil. The `amount` field represents any remaining amount authorized for possible late captures. We add the expired amount back to your Issuing balance, essentially undoing the balance impact of the original authorization.

This  table describes the sequence of operations on an authorization and the status associated with each operation:

| Operations on the authorization object | Status (on versions 2025-03-31.basil and newer) |
| --- | --- |
| Waiting for response to the real-time authorization request | Pending |
| The authorization is declined on the response associated with the real-time authorization request | Closed |
| The authorization is approved, but pending capture | Pending |
| The authorization is approved and then fully captured | Closed |
| The authorization is approved and then partially captured | Pending |
| The authorization is approved and then fully reversed | Reversed |
| The authorization is approved and then partially reversed | Pending |
| The authorization is approved and then expired by Stripe | Expired |
| The authorization is approved, partially captured, and then the balance is fully reversed | Closed |
| The authorization is approved, partially captured, and then expired by Stripe | Closed |
| The authorization is approved, partially reversed, and then the balance is fully captured | Closed |
| The authorization is approved, partially reversed, and then expired by Stripe | Expired |
| The authorization is approved, expired by Stripe, and then fully captured | Expired |
| The authorization is approved, expired by Stripe, and then partially captured | Expired |
| The authorization is approved, expired by Stripe, and then fully reversed | Reversed |
| The authorization is approved, expired by Stripe, and then partially reversed | Expired |

## Purchases in different currencies 

Cards can be used for purchases in any currency that the card network supports. Stripe automatically converts the currency of the purchase into the card’s currency when holding funds, using the card network’s daily rate.

The `merchant_amount` represents the cost of the purchase in the local currency. The `amount` field represents the expected amount of the `Transaction` in the card’s currency and isn’t final until the `Authorization` has been captured.

## Handle other authorizations 

In addition to regular authorizations, there are a few other cases that you should be ready to handle.

#### Partial authorization

Some authorizations are partially authorized to limit spending. This allows you to authorize a specific lower amount and is useful when there aren’t sufficient funds to cover the full purchase.

Fueling stations in the US are a special example of this. Learn more about [fuel dispenser authorizations](https://docs.stripe.com/issuing/purchases/authorizations.md#fuel-dispenser-authorizations).

When an authorization is partially authorized, the `is_amount_controllable` field on the authorization request is set to `true`. You can specify the amount you want to approve by setting the `amount` in the webhook response body or the [approve](https://docs.stripe.com/api/issuing/authorizations/approve.md) call. The approved `amount` can’t be higher than the requested `pending_request.amount`. If you provide a higher amount, Stripe approves the requested amount.

If you partially approve a cashback authorization, you must approve the full cashback amount. You can’t set the approved `amount` lower than the `cashback_amount`.

(See full diagram at https://docs.stripe.com/issuing/purchases/authorizations)

```text
[Cardholder] -- Fuel purchase attempted --> [Network]
[Network] -- Card network notifies Stripe --> [Stripe]
[Stripe] -- issuing_authorization.request: Request real-time decision --> [Server]
[Server] -- Approve and set max amount --> [Stripe]
[Stripe] -- Return result to card network --> [Network]
[Cardholder] -- Fueling completes up to amount --> [Network]
[Network] -- Card network notifies Stripe --> [Stripe]
[Stripe] -- issuing_authorization.updated: Final amount updated --> [Server]
```

### Testing

To simulate the creation of a new partial authorization, you can use the [Authorization Create API](https://docs.stripe.com/api/issuing/authorizations/test_mode_create.md) in the Issuing test helpers.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "card={{CARD_ID}}" \
  -d amount=100 \
  -d "merchant_data[category]=automated_fuel_dispensers" \
  -d is_amount_controllable=true
```

#### Incremental authorization

Incremental authorizations are additional authorizations that come in after an original authorization. These are common in the hotel industry, for instance to cover room service or cleaning fees after checking out.

(See full diagram at https://docs.stripe.com/issuing/purchases/authorizations)

```text
[Business] -- Hotel places hold for 100 USD --> [Network]
[Network] -- Card network notifies Stripe --> [Stripe]
[Stripe] -- issuing_authorization.request: Request real-time decision --> [Server]
[Server] -- Approve or Decline --> [Stripe]
[Stripe] -- Return result to card network --> [Network]
[Business] -- 20 USD added for room service --> [Network]
[Network] -- Card network notifies Stripe --> [Stripe]
[Stripe] -- issuing_authorization.request: Request real-time decision --> [Server]
[Server] -- Approve or decline --> [Stripe]
[Stripe] -- Return result to card network --> [Network]
```

You can approve or decline incremental requests with the same [webhook integration](https://docs.stripe.com/issuing/controls/real-time-authorizations.md) as regular authorizations. When incremental authorizations occur, Stripe sends another `issuing_authorization.request` event for the original `Authorization` object so you can decide whether to approve the updated amount. This object has an updated `pending_request`, with `pending_request.amount` corresponding to the requested incremental amount.

(See full diagram at https://docs.stripe.com/issuing/purchases/authorizations)

```text
+-------------------+
| Authorization     |
+-------------------+
| ID: iauth_123     |
| approved: true    |
| amount: 10000     |
| currency: usd     |
| status: pending   |
| pending_request:  |
| request_history:  |
+-------------------+

+-----------------+
| Pending request |
+-----------------+
| amount: 2000    |
| currency: usd   |
+-----------------+

+------------------+
| Previous request |
+------------------+
| approved: true   |
| amount: 10000    |
| currency: usd    |
+------------------+

[Authorization.pending_request] -- has one --> [Pending request]
[Authorization.request_history] -- has many --> [Previous request]
```

The `approved` value is `true` because the original authorization remains approved, and the `status` is `pending` because it isn’t cleared yet. The top-level `amount` field corresponds to the original, approved amount for the authorization. In this example, if you approve the incremental amount, `authorization.amount` updates to 120 USD. If you decline the incremental amount, `approved` is still `true` because the original authorization request remains approved, and `authorization.amount` remains 100 USD.

Any approved incremental amount is deducted from your Issuing balance.

Approving an incremental authorization extends the expiration date.

You can see a history of requests for an authorization in the `request_history` of the `Authorization`.

### Testing

To simulate an increment in authorization, you can use the [Authorization Increment API](https://docs.stripe.com/api/issuing/authorizations/test_mode_increment.md) in the Issuing test helpers.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations/{{AUTHORIZATION_ID}}/increment \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d increment_amount=4242
```

#### Partial reversal

If a business decides to reduce the amount authorized, they can perform a partial reversal.

Partial reversals affect the original authorization and create `issuing_authorization.updated` events, where the original authorization’s `amount` and `merchant_amount` lowers. Surplus held funds release back to your available balance immediately.

### Testing

To simulate a partial reverse of an authorization, you can use the [Authorization Reverse API](https://docs.stripe.com/api/issuing/authorizations/test_mode_reverse.md) in the Issuing test helpers. If you don’t specify the `reverse_amount` parameter, the total amount reverses.

```curl
curl https://api.stripe.com/v1/test_helpers/issuing/authorizations/{{AUTHORIZATION_ID}}/reverse \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d reverse_amount=4242
```

#### Card verifications

A merchant can use a card verification (sometimes called an “Account Verification”, “Account Status Inquiry”, or “Zero Amount Authorization”) to ensure a card is valid without requesting any funds.

For example, a subscription service might use a card verification to validate a card used to sign up for a free trial.

By default, Stripe approves all card verifications that pass basic security checks.

[Contact support](https://support.stripe.com/?contact=true) to enable visibility for card verifications.

## Fuel dispenser authorizations

When a cardholder attempts a purchase at a fuel dispenser ([MCC 5542](https://docs.stripe.com/issuing/categories.md)), an `issuing_authorization.request` for 1 USD is sent (called a “status check”). The default amount held is 100 USD to cover the unknown purchase amount. When the cardholder finishes pumping fuel, an `issuing_authorization.updated` event is sent to reflect the amount of the purchase. Some fuel dispensers instead send a request for an estimated amount, such as 175 USD.

When a status check allows a [partial authorization](https://docs.stripe.com/issuing/purchases/authorizations.md?issuing-authorization-type=partial_authorization#handling-other-authorizations) by setting `is_amount_controllable` to `true`, you can respond with a lower approved amount, such as 50 USD, or a higher approved amount. If you respond with a higher amount, you might lose some dispute rights. For an estimated amount, you can approve the requested amount or less. If a fuel dispenser doesn’t allow partial authorizations, you must either approve the network default amount, and Stripe ignores any amount that you specify, or decline the entire authorization.

For [Commercial Fleet programs](https://docs.stripe.com/issuing/customize-your-program.md#card-product-type), Stripe receives some information in the Issuing Authorization [fleet](https://docs.stripe.com/api/issuing/authorizations/object.md#issuing_authorization_object-fleet) and [fuel](https://docs.stripe.com/api/issuing/authorizations/object.md#issuing_authorization_object-fuel) hashes after the fuel has been dispensed. As a result, some of these fields won’t be populated during the `issuing_authorization.request` webhook and will be sent later in the `issuing_authorization.updated` webhook.

## Recurring authorizations

Stripe permits recurring authorizations on expired cards. Cancel the card or deactivate the cardholder to decline all future recurring authorizations. Captures on previously approved authorizations always succeed.

## Use with Treasury for platforms 

Authorizations on cards that use funds stored in [FinancialAccounts](https://docs.stripe.com/api/treasury/financial_accounts.md) have a [treasury](https://docs.stripe.com/api/issuing/authorizations/object.md#issuing_authorization_object-treasury) field with references to related resources: [Transaction](https://docs.stripe.com/api/treasury/transactions.md), [ReceivedCredit](https://docs.stripe.com/api/treasury/received_credits.md), and [ReceivedDebit](https://docs.stripe.com/api/treasury/received_debits.md).

## Authorization outcomes 

When you or Stripe approve or decline an authorization, this field provides additional detail about the reason for the outcome. To find this, click the authorization in the Stripe Dashboard or look at the value in [request_history.reason](https://docs.stripe.com/api/issuing/authorizations/object.md#issuing_authorization_object-request_history-reason).

| Authorization outcome | Description | Next steps |
| --- | --- | --- |
| `account_disabled` | The authorization request was declined because your account is disabled. | If the account was disabled due to inactivity, [re-enable Issuing](https://docs.stripe.com/issuing/connect/inactive-accounts-management.md#effect-of-disabling-issuing-for-inactivity) on the connected account. For other questions, contact support-issuing@stripe.com. This replaces the deprecated `account_inactive` and `account_compliance_disabled` enums. |
| `card_active` | The authorization was approved according to your default Issuing settings. Authorization outcome wasn’t caused by a real-time authorization webhook or spending controls because neither were configured. | No action required. Authorization approved. |
| `card_canceled` | The authorization request was declined because the card was canceled. | You can’t undo this action. You need to issue a [new card](https://docs.stripe.com/issuing/choose-cards.md). Although the card is no longer active for new purchases, it can still receive refunds in several scenarios, because these are handled by the card issuer and often routed to your bank account or a replacement card. |
| `card_expired` | The authorization request was declined because the card expired. | Learn more about [replacing expired cards](https://docs.stripe.com/issuing/cards/replacements.md). |
| `card_inactive` | The authorization request was declined because the card was inactive. | Learn how to [activate the card](https://support.stripe.com/questions/issuing-active-inactive-status-of-cards). |
| `cardholder_blocked` | The authorization request was declined because the cardholder is blocked. | This status is non-reversible. You need to [create a new cardholder](https://docs.stripe.com/issuing/other/choose-cardholder.md). |
| `cardholder_inactive` | The authorization request was declined because the cardholder was inactive. | You can activate the cardholder in the Dashboard or using the API update endpoint. Learn more about [cardholder status](https://support.stripe.com/questions/issuing-active-inactive-status-of-cardholders). |
| `cardholder_verification_required` | The authorization wasn’t approved because the cardholder still required verification. | Learn more by querying the API and obtaining the `requirements` field of the `Cardholder` object, or by going to the Cardholder in the Dashboard and checking for any pending requirements. |
| `insecure_authorization_method` | The authorization request was declined because an insecure authorization method was used. | You can retry the authorization by inserting the chip into the terminal or entering the PIN at the point of sale. |
| `insufficient_funds` | The authorization request was declined because your account had insufficient funds. | Learn about [topping up your Issuing balance](https://docs.stripe.com/issuing/funding/balance.md#add-funds-using-the-dashboard). If you’re in the Consumer Issuing private preview, refer to [this guide](https://docs.stripe.com/treasury/add-funds.md) instead. |
| `network_fallback` | Stripe timed out or encountered an error when responding to the card network. | If you have a dedicated BIN and configured Stripe Autopilot, the card network approved or declined based on your STIP configuration. If the card network approved an authorization that Stripe declined, treat the authorization as approved. Stripe doesn’t hold the funds, but they might still be captured. |
| `not_allowed` | The charge isn’t allowed on the Stripe network, possibly because it is an ATM withdrawal or cash advance. | Confirm that if you’re a Commercial Issuing user, these aren’t Consumer transactions. |
| `pin_blocked` | The authorization request was declined because the card’s PIN is blocked. | Learn about [managing PINs](https://docs.stripe.com/issuing/cards/pin-management.md). For US cards, Stripe configures them to prefer signature verification. If a terminal requests a PIN, that behavior is determined by the terminal’s settings. Try again on a new Terminal device. |
| `spending_controls` | The authorization was declined because of your spending controls. | Learn about [updating your spending controls](https://docs.stripe.com/issuing/controls/spending-controls.md). Verify spending controls before processing a transaction when the existing controls match the transaction’s amount or category. The total spent at any given time includes both captures and authorizations. |
| `suspected_fraud` | The authorization was suspected to be fraud based on Stripe’s risk controls. | Consider implementing [Fraud Challenges](https://docs.stripe.com/issuing/controls/fraud-challenges.md) to avoid this. |
| `verification_failed` | The authorization failed required verification checks. | See `authorization.verification_data` for more information in your Dashboard. Possible values include Incorrect PIN, missing expiration date, mismatched expiration, invalid account number, or missing Strong Customer Authentication (when SCA is implemented on the cards). This replaces the deprecated `authentication_failed`, `incorrect_cvc`, and `incorrect_expiry` enums. |
| `webhook_approved` | The authorization was approved by the real-time authorization webhook. | No action required. Authorization approved. Learn more about [real-time authorizations](https://docs.stripe.com/issuing/controls/real-time-authorizations.md). |
| `webhook_declined` | The authorization was declined by the real-time authorization webhook. | Learn more about [real-time authorizations](https://docs.stripe.com/issuing/controls/real-time-authorizations.md). Some reasons include insufficient funds and exceeding approval amount limits. |
| `webhook_error` | The response sent through the real-time authorization webhook is invalid. | Learn more about [real-time authorizations](https://docs.stripe.com/issuing/controls/real-time-authorizations/quickstart.md). |
| `webhook_timeout` | The real-time authorization webhook timed out before Stripe received your authorization decision. | Stripe approved or declined the authorization based on what you configured in your Issuing default or Autopilot settings. Confirm your settings and try again. |

## Scenarios with no record of declined authorizations in the Dashboard or API

In some cases, an authorization made with an Issuing Card might be declined and neither you or your connected accounts will receive a webhook event or an authorization record (`iauth_`).

In these cases, make sure that you collect as much information as possible about the declined authorization before contacting [Stripe support](https://support.stripe.com/contact) for assistance.

We recommend including the following information:

- The time of the decline
- The cardholder (`ich_`) who made the purchase
- The card (`ic_`) used for the authorization
- The merchant involved in the authorization
- Any other circumstances surrounding the authorization

It’s possible that the authorization is declined before any related information is transmitted to Stripe. In these cases, the cardholder involved must directly contact the business to determine the cause of the decline because Stripe hasn’t received a record of the authorization request.

You might encounter additional instances of declines without an associated webhook event or authorization object that Stripe can assist with. To determine the classification of the decline, contact Stripe support with the information provided above. We can help to determine the most appropriate steps to investigate the declines.
