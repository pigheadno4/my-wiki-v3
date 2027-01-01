<!-- Source URL: https://docs.stripe.com/treasury/connect/moving-money/received-debits -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Received debits

Authorize and manage third-party-initiated debits.

You can authorize third parties to debit funds from a financial account. Any transaction initiated after this authorization generates a [ReceivedDebit](https://docs.stripe.com/api/v2/money-management/received-debits/object.md?api-version=preview) object on the financial account, detailing how funds were sent and from what account, where possible. Stripe supports the following types of externally-initiated debits:

| Debit type | Description |
| --- | --- |
| Card spending | Spending money on a card through [Stripe Issuing](https://docs.stripe.com/issuing/purchases/transactions.md#transactions) |
| ACH debit (US)1 | Pulling money from a financial account into an external account using the US ACH network |
| Bacs Direct Debit (UK)2 | Pulling money from a financial account into an external account using the UK Bacs Direct Debit scheme |
| SEPA Direct Debit (EU)3 | Pulling money from a financial account into an external account using the SEPA Direct Debit scheme |
| Top-up | Pulling money from a platform’s financial account into that platform’s Stripe payments balance using [top-ups](https://docs.stripe.com/treasury/connect/moving-money/fund-a-financial-account.md#transfer-to-other-balance). |

1  Available in the US only. [Request access](https://docs.stripe.com/treasury/connect/prebuilt-embedded-finance.md)

2  Available in the UK only. [Contact support to request access](https://support.stripe.com/contact)

3  Available in Eurozone countries only. [Contact support to request access](https://support.stripe.com/contact)

## Enable received debits

Receiving ACH, Bacs, or SEPA Direct Debits requires the `money_manager.capabilities.received_debits.bank_accounts` capability. You can request this capability when [creating](https://docs.stripe.com/api/v2/core/accounts/create.md?api-version=preview) or [updating](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=preview) a connected account, then complete any requirements that Stripe returns. For details, see [money_manager capabilities](https://docs.stripe.com/treasury/connect/account-management/connected-accounts.md#how-capabilities-work).

## Configure ACH debit settings  (Public preview)
Available in: US
Use `flow_settings.received_debits.ach` on a `storage` financial account to configure external ACH debits. You can enable or disable debits, require a matching active spending mandate, and set a financial account-level limit for each debit. Stripe enables ACH debits by default.

[Update the financial account](https://docs.stripe.com/api/v2/money-management/financial-accounts/update.md?api-version=preview) to configure the settings. This example requires a mandate for each originator and sets a default per-debit limit of 1,000 USD:

```curl
curl -X POST https://api.stripe.com/v2/money_management/financial_accounts/{{FINANCIAL_ACCOUNT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "flow_settings": {
        "received_debits": {
            "ach": {
                "mandate_behavior": "required",
                "transaction_limit": {
                    "value": 100000,
                    "currency": "usd"
                }
            }
        }
    }
  }'
```

The response includes the updated `flow_settings`. ACH settings appear only when the financial account has requested USD. Omitted settings keep their current values. Set `transaction_limit` to `null` to clear the financial account-level limit without changing `enabled` or `mandate_behavior`.

### Enable or disable ACH debits 

Set `flow_settings.received_debits.ach.enabled` to `false` to block external ACH debits on the financial account, including debits from originators with active mandates. Stripe records these debits as failed with `status_details.failed.reason=debits_disabled`.

Retrieval and update responses include the effective `enabled` value, which defaults to `true`. Set it to `true` to permit ACH debits subject to eligibility, mandate requirements, and transaction limits. Changing enablement leaves existing mandates and other settings unchanged.

Stripe checks active capabilities and financial-account eligibility first, then ACH enablement, mandate requirements, and the applicable transaction limit.

### Choose mandate requirements

Set `mandate_behavior` to one of these values:

- `optional` (default): Allow ACH debits without a matching active mandate, subject to the applicable transaction limit. If a mandate matches, its transaction limit still applies.
- `required`: Reject ACH debits without a matching active mandate with the `no_mandate` failure reason. Create mandates for every expected originator before selecting this setting to avoid missed payments.

Creating or canceling a mandate doesn’t change `mandate_behavior`. With `required`, canceling the last active mandate leaves the account rejecting all ACH debits. With `optional`, debits from that originator can still proceed without a mandate.

### Set transaction limits

Stripe applies a default limit of 50,000 USD per debit. You can set a USD limit of up to 500,000 USD on the financial account or an individual ACH spending mandate. Specify `value` as an integer in cents.

Stripe selects the applicable limit in this order:

1. The matching active mandate’s `bank_transfer.ach.transaction_limit`, if set. This overrides the financial account’s limit and can be higher or lower.
2. The financial account’s `flow_settings.received_debits.ach.transaction_limit`, if set.
3. Stripe’s default limit, if neither has a configured limit.

A debit above a configured limit fails with `status_details.failed.reason=transaction_limit_exceeded`. A debit above the Stripe default limit fails with `stripe_rejected`.

## Manage mandates
Available in: GB, US, AT, BE, BG, HR, CY, EE, FI, FR, DE, GR, IE, IT, LV, LT, LU, MT, NL, PT, SK, SI, ES
A [SpendingMandate](https://docs.stripe.com/api/v2/money-management/spending-mandates/object.md?api-version=preview) authorizes a counterparty to pull money from a financial account. You create ACH mandates for originators identified by their ACH Company IDs. Bacs and SEPA mandates originate from the scheme. You can retrieve, list, and cancel mandates for either network, but only create and update ACH mandates.

### Create an ACH mandate 

Ask the originator for the ACH Company ID it uses to submit debits, then create a mandate for that Company ID and the financial address it debits. The Company ID must contain exactly 10 alphanumeric characters, including any leading zeros. You can have only one active mandate for the same Company ID and financial address. The `account_holder_name` is a display name, not the value Stripe uses to match incoming debits.

This example authorizes RocketRides to collect up to 1,500 USD per debit:

```curl
curl -X POST https://api.stripe.com/v2/money_management/spending_mandates \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
    "type": "bank_transfer",
    "bank_transfer": {
        "network": "ach",
        "financial_address": "{{FINANCIAL_ADDRESS_ID}}",
        "account_holder_name": "RocketRides",
        "ach": {
            "originator_company_id": "1234567890",
            "transaction_limit": {
                "value": 150000,
                "currency": "usd"
            }
        }
    }
  }'
```

The response is a `SpendingMandate` with `status=active` and `currency=usd`. Stripe sends the `v2.money_management.spending_mandate.created` event.

### Update an ACH mandate

While an ACH mandate is `active`, you can update `bank_transfer.account_holder_name`, `bank_transfer.ach.originator_company_id`, or `bank_transfer.ach.transaction_limit`. Its financial account, financial address, type, and network are immutable.

This example changes the per-debit limit to 2,000 USD:

```curl
curl -X POST https://api.stripe.com/v2/money_management/spending_mandates/{{SPENDING_MANDATE_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "bank_transfer": {
        "ach": {
            "transaction_limit": {
                "value": 200000,
                "currency": "usd"
            }
        }
    }
  }'
```

The response includes the updated mandate. Omitted properties stay unchanged. Set `bank_transfer.ach.transaction_limit` to `null` to remove the override and use the next applicable limit.

### Receive a Bacs or SEPA mandate  (Private preview)

For Bacs, Stripe creates a `SpendingMandate` when a third party establishes authorization to debit a UK financial account. The third party can then initiate debits against that mandate.

For SEPA, Stripe creates a `SpendingMandate` when it receives the first collection for that mandate.

For both networks, Stripe sends the `v2.money_management.spending_mandate.created` webhook event when it creates the mandate.

An incoming Bacs or SEPA debit generates a [ReceivedDebit](https://docs.stripe.com/api/v2/money-management/received-debits/object.md?api-version=preview) with `scheduled` status and the `v2.money_management.received_debit.scheduled` event. The `settles_at` property indicates when Stripe expects the debit to arrive. After the debit arrives, it transitions to either `succeeded` or `failed`.

`status_transitions.activated_at`, `pending_cancellation`, and `expired` apply to both Bacs and SEPA mandates. The `canceled_by_beneficiary` cancellation reason applies only to Bacs.

### Retrieve a mandate

Retrieve a mandate using the ID from its creation response or webhook event to review its authorization details.

```curl
curl https://api.stripe.com/v2/money_management/spending_mandates/{{SPENDING_MANDATE_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

ACH mandates include `bank_transfer.ach.originator_company_id` and an optional `bank_transfer.ach.transaction_limit`.

### Cancel a mandate

Cancel an active mandate when you no longer want to use its authorization:

```curl
curl -X POST https://api.stripe.com/v2/money_management/spending_mandates/{{SPENDING_MANDATE_ID}}/cancel \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

Cancellation behaves differently for each network:

- **ACH**: The mandate transitions directly to `canceled` with `status_details.canceled.reason=user_action`. Future unmatched debits follow the account’s [mandate requirements](https://docs.stripe.com/treasury/connect/moving-money/received-debits.md#choose-mandate-requirements).
- **Bacs and SEPA**: The response shows `pending_cancellation`. Canceling the mandate prevents future debits and rejects associated debits that are still cancelable. For Bacs, the mandate transitions to `canceled` after the scheme confirms cancellation. For SEPA, it transitions to `canceled` when Stripe completes cancellation. You can’t cancel an individual scheduled Bacs or SEPA debit without canceling its mandate.

Stripe sends `v2.money_management.spending_mandate.canceled` when the mandate reaches `canceled`. A canceled mandate can’t be updated or reactivated. Create a mandate to authorize an ACH originator again.

For Bacs, if a capability required for received debits becomes inactive or is unrequested, Stripe delays automatic mandate cancellation for 30 days. After the delay, Stripe only cancels the mandates if the capability remains inactive.

### List mandates

List mandates to review the originators authorized on a financial account. Use `financial_account` and the `statuses` array to filter results.

```curl
curl -G https://api.stripe.com/v2/money_management/spending_mandates \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  -d "financial_account={{FINANCIAL_ACCOUNT_ID}}" \
  -d "statuses[0]=active"
```

## Monitor received debits
Available in: GB, US, AT, BE, BG, HR, CY, EE, FI, FR, DE, GR, IE, IT, LV, LT, LU, MT, NL, PT, SK, SI, ES
Review received debits as they occur and dispute them if necessary. Listen for [events](https://docs.stripe.com/treasury/connect/moving-money/received-debits.md#webhooks) related to received debit activity and handle them accordingly.

### Retrieve a received debit

[Retrieve a received debit](https://docs.stripe.com/api/v2/money-management/received-debits/retrieve.md?api-version=preview) by its ID to review details such as the `amount`, `status`, and `type` of transfer.

For bank transfers, use `bank_transfer.originating_bank_account.type` to select the `aba`, `sort_code`, or `iban` credential object. Read the payment network from `bank_transfer.network`.

```curl
curl https://api.stripe.com/v2/money_management/received_debits/{{RECEIVED_DEBIT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

```json
{
  "id": "{{RECEIVED_DEBIT_ID}}",
  "object": "v2.money_management.received_debit",
  "amount": {
    "value": 5000,
    "currency": "usd"
  },
  "bank_transfer": {
    "financial_address": "{{FINANCIAL_ADDRESS_ID}}",
    "network": "ach",
    "statement_descriptor": "Some statement descriptor",
    "spending_mandate": "{{SPENDING_MANDATE_ID}}",
    "originating_bank_account": {
      "type": "aba",
      "aba": {
        "account_holder_name": "Jenny Rosen",
        "bank_name": "US BANK NAME",
        "routing_number": "110000000"
      }
    },
    "network_details": {
      "ach": {
        "standard_entry_class_code": "ppd"
      }
    }
  },
  "created": "2026-05-28T08:21:19.751Z",
  "description": "Some description",
  "dispute_details": {
    "debit_dispute": null
  },
  "disputed": false,
  "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
  "receipt_url": "https://payments.stripe.com/transaction_receipt/session_123",
  "status": "succeeded",
  "status_details": null,
  "status_transitions": {
    "canceled_at": null,
    "failed_at": null,
    "succeeded_at": "2026-05-28T08:21:19.751Z"
  },
  "type": "bank_transfer",
  "livemode": false
}
```

### List received debits

[List received debits](https://docs.stripe.com/api/v2/money-management/received-debits/list.md?api-version=preview) to review debit transactions for a financial account. Use parameters in the request to limit responses or filter results by created date. Filter by `spending_mandate` to review debits associated with a mandate.

```curl
curl https://api.stripe.com/v2/money_management/received_debits \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

## Dispute a received debit

Use a `Dispute` to challenge a received debit that has succeeded, or to request a refund for it. Each dispute covers the debit’s full amount, and you can create only one dispute for a debit.

> The Disputes API doesn’t support Bacs GBP direct debits. To dispute one, [contact support](https://support.stripe.com/contact). Bacs disputes use the legacy Debit Disputes API, so you can track them by [retrieving](https://docs.stripe.com/api/v2/money-management/debit-disputes/retrieve.md?api-version=preview) or [listing](https://docs.stripe.com/api/v2/money-management/debit-disputes/list.md?api-version=preview) `DebitDisputes` and by listening for `debit_dispute` events.

### Dispute requirements by debit type

Each type of debit has its own deadline, accepted reasons, and explanation requirement.

#### ACH

For ACH debits, the requirements depend on the debit’s standard entry class (SEC) code, which you can find in the `ReceivedDebit` object’s `bank_transfer.network_details.ach.standard_entry_class_code` property.

| SEC code | Can dispute until | Reasons | Explanation |
| --- | --- | --- | --- |
| PPD, TEL, WEB, or POS (consumer) | 9:45 pm ET on the last US business day on or before the 60th calendar day after the debit succeeds | `unauthorized`, `authorization_revoked`, `duplicate`, `incorrect_amount`, `incorrect_date`, `other` | Required |
| CCD or CTX | Any time in live mode. Before 9:45 pm ET on the first US business day after the debit succeeds, it’s an early return. After that, it’s a late claim, which has no deadline but takes longer to resolve. In sandboxes, create disputes before this cutoff. Sandboxes don’t support late claims. | All six | Required |
| CIE or IAT | 9:45 pm ET on the first US business day after the debit succeeds | All six | Required |

#### Bacs

| Disputes API support | How to dispute |
| --- | --- |
| Not supported | [Contact support](https://support.stripe.com/contact). |

#### SEPA

| Can dispute until | Reasons | Explanation |
| --- | --- | --- |
| 22:00 UTC on the 56th day after the debit’s collection date. After that, [contact support](https://support.stripe.com/contact) for unauthorized debits, up to 13 months after the collection date. | `other` only | Not accepted |

### Create a dispute

[Create a dispute](https://docs.stripe.com/api/v2/money-management/disputes/create.md?api-version=preview) with the received debit as its `target`, using a `reason` and `explanation` for ACH debits or the `other` reason without an `explanation` for SEPA debits.

```curl
curl -X POST https://api.stripe.com/v2/money_management/disputes \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "target": {
        "type": "received_debit",
        "received_debit": "{{RECEIVED_DEBIT_ID}}"
    },
    "reason": "unauthorized",
    "explanation": "We did not authorize this debit and do not recognize the debiting party.",
    "metadata": {
        "support_case": "case_8812"
    }
  }'
```

### Retrieve a dispute 

[Retrieve a dispute](https://docs.stripe.com/api/v2/money-management/disputes/retrieve.md?api-version=preview) by its ID to check its status.

```curl
curl https://api.stripe.com/v2/money_management/disputes/dsp_test_61PIoWE2jZr8NqQmM16PITSVZ3SQ2qpWK2k4kS9loYxZ \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

### List disputes 

[List disputes](https://docs.stripe.com/api/v2/money-management/disputes/list.md?api-version=preview) to review disputes for a financial account, with optional `financial_account`, `target`, and `statuses` filters.

```curl
curl -G https://api.stripe.com/v2/money_management/disputes \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  -d "financial_account={{FINANCIAL_ACCOUNT_ID}}" \
  -d "target={{RECEIVED_DEBIT_ID}}" \
  -d "statuses[0]=under_review" \
  -d "statuses[1]=won"
```

When a dispute is won, Stripe records the credit to the financial account as a [DisputeAdjustment](https://docs.stripe.com/api/v2/money-management/dispute-adjustments/object.md?api-version=preview), which you can [retrieve](https://docs.stripe.com/api/v2/money-management/dispute-adjustments/retrieve.md?api-version=preview) or [list](https://docs.stripe.com/api/v2/money-management/dispute-adjustments/list.md?api-version=preview).

## Test received debits 

`ReceivedDebit` objects represent real direct debits initiated by a third party against a financial address. Because third parties initiate them, you can’t create them through the API in live mode.

Use the [debit test helper](https://docs.stripe.com/api/v2/money-management/financial-addresses/debit.md?api-version=preview) to simulate a `ReceivedDebit` in a sandbox so you can verify that your integration handles incoming debits correctly. You can trigger a failed debit by making sure the financial account has an insufficient balance for the test payment.

For ACH, set `network_details.ach.originator_company_id` to simulate a specific originator. The Company ID must contain exactly 10 alphanumeric characters. If you omit network details, the helper uses `1234567890`.

If you simulate a Bacs GBP or SEPA EUR debit, the helper also creates a `SpendingMandate`. The simulated debit remains `scheduled` for approximately five minutes before transitioning to `succeeded`. While it’s `scheduled`, its `settles_at` property indicates the expected settlement time.

In a sandbox, Bacs mandate cancellation due to inactive or unrequested capabilities uses a five-minute delay instead of 30 days.

```curl
curl -X POST https://api.stripe.com/v2/money_management/test_helpers/financial_addresses/{{FINANCIAL_ADDRESS_ID}}/debit \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "amount": {
        "value": 1000,
        "currency": "usd"
    },
    "statement_descriptor": "my descriptor",
    "network": "ach",
    "network_details": {
        "ach": {
            "originator_company_id": "1234567890"
        }
    }
  }'
```

A successful response confirms the simulation was accepted:

```json
{
  "object": "v2.money_management.financial_address_debit_simulation",
  "status": "accepted",
  "livemode": false
}
```

## Webhooks

Listen for the following `v2.money_management` events to track mandates, received debits, and associated disputes. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing incoming events.

| Event | Description |
| --- | --- |
| `financial_account.updated` | Financial account change. |
| `spending_mandate.created` | An ACH mandate is created through the API, or Stripe receives a mandate from the scheme. |
| `spending_mandate.updated` | A mandate’s properties or status change. |
| `spending_mandate.pending_cancellation` | A Bacs mandate is awaiting cancellation at the scheme. |
| `spending_mandate.canceled` | A mandate is canceled. |
| `spending_mandate.expired` | A mandate expires because of inactivity. |
| `received_debit.scheduled` | A received debit is scheduled, but hasn’t debited the financial account yet. |
| `received_debit.pending` | A received debit related to Issuing card spend is pending, but hasn’t debited the financial account yet. |
| `received_debit.succeeded` | A received debit succeeds. |
| `received_debit.returned` | A received debit is returned after it succeeds. |
| `received_debit.failed` | A received debit fails. |
| `received_debit.canceled` | A received debit related to Issuing card spend is canceled. |
| `received_debit.updated` | A received debit is updated. |
| `dispute.created` | A dispute is created with a status of `under_review`. |
| `dispute.updated` | A dispute is updated, including when its status becomes `won` or `lost`. |
| `dispute.won` | A dispute is won after the credit posts and a `DisputeAdjustment` exists. Stripe also sends `dispute.updated`. |
| `dispute.lost` | A dispute is lost. Stripe also sends `dispute.updated`. |
| `dispute_adjustment.created` | Stripe creates an adjustment to record funds credited to the financial account. |
| `debit_dispute.submitted` | A Bacs debit dispute is submitted. |
| `debit_dispute.succeeded` | A Bacs debit dispute succeeds. |
| `debit_dispute.failed` | A Bacs debit dispute fails. |
