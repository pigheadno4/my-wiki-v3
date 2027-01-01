<!-- Source URL: https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/outbound-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Moving money using OutboundPayment v2 objects

Learn how to create outbound payments to move money out of financial accounts to third parties.

> #### Legacy integration
> 
> The v1 version of Treasury for platforms is a legacy integration that doesn’t support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Don’t build a new v1 integration.

`OutboundPayment` objects move funds from your financial account to third-party recipients through ACH, wire transfer, or paper checks. For example, create an `OutboundPayment` to pay a vendor’s external US bank account. They can also move funds instantly to another financial account associated with the same platform using the `stripe` network.

The typical transfer time for outbound payments can range from minutes (when using the Stripe network), same day, to 1-2 business days (when using the ACH network). For more information, see the [Money movement timelines](https://docs.stripe.com/treasury/connect/legacy/v1/money-movement/timelines.md#outboundpayment-and-outboundtransfer-transactions) guide.

## Create an OutboundPayment 

## Collect required fields

First, get your FinancialAccount ID using the [FinancialAccount API](https://docs.stripe.com/api/treasury/financial_accounts.md). You can also view your available funds.

```curl
curl https://api.stripe.com/v1/treasury/financial_accounts \
  -u "<<YOUR_SECRET_KEY>>:"
```

For paper checks, [request paper check capabilities](https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/outbound-payments.md#send-a-paper-check) on the money manager account and the recipient account before checking their capability statuses.

Then, use the [Accounts v2 API](https://docs.stripe.com/api/v2/core/accounts.md) to retrieve the recipient account’s `recipient` configuration and verify that the `status` of the desired payout method capability is set to `active`. This ensures you have all the required information to complete a payout. Otherwise, your payout might fail. Learn more about [managing recipients](https://docs.stripe.com/treasury/connect/legacy/v1/using-v2-with-v1/manage-external-recipients.md).

```curl
curl -X POST https://api.stripe.com/v2/core/accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "contact_email": "jenny.rosen@example.com",
    "display_name": "Jenny Rosen",
    "identity": {
        "country": "us",
        "entity_type": "individual"
    },
    "configuration": {
        "recipient": {
            "capabilities": {
                "bank_accounts": {
                    "local": {
                        "requested": true
                    }
                }
            }
        }
    },
    "include": [
        "identity",
        "configuration.recipient",
        "requirements"
    ]
  }'
```

```json
{
  "id": "{{CONNECTED_ACCOUNT_ID}}",
  "object": "v2.core.account",
  "applied_configurations": [
    "recipient"
  ],
  "configuration": {
    "customer": null,
    "merchant": null,
    "recipient": {
      "capabilities": {
        "bank_accounts": {
          "local": {
            "requested": true,
            "status": "active",
            "status_details": []
          },
          "wire": null,
          "instant": null
        },
        "cards": null,
        "stripe_balance": null,
        "paper_checks": null
      },
      "default_outbound_destination": null
    }
  },
  "contact_email": "jenny.rosen@example.com",
  "created": "2025-03-29T16:19:53.000Z",
  "dashboard": null,
  "identity": {
    "attestations": {
      "directorship_declaration": null,
      "ownership_declaration": null,
      "persons_provided": {
        "directors": null,
        "executives": null,
        "owners": null,
        "ownership_exemption_reason": null
      },
      "terms_of_service": {
        "account": null
      }
    },
    "business_details": null,
    "country": "us",
    "entity_type": "individual",
    "individual": null
  },
  "defaults": null,
  "display_name": "Jenny Rosen",
  "metadata": {},
  "requirements": {
    "collector": "stripe",
    "entries": [],
    "summary": null
  }
}
```

You can optionally use the Payout Methods v2 API with the recipient ID to inspect available payout methods. The response contains a list of `PayoutMethod` objects that a recipient owns. Use the [Accounts v2 API](https://docs.stripe.com/api/v2/core/accounts/update.md) to set a `PayoutMethod` as the default outbound destination with `configuration.recipient.default_outbound_destination`.

The Stripe-Context header in this request must be the `Account` ID of the connected account + forward slash + the `Account` ID of the recipient (for example, `acct_111a/acct_111b`).

```curl
curl https://api.stripe.com/v2/money_management/payout_methods \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}"
```

## Submit a payout

Use the [Outbound Payments API](https://docs.stripe.com/api/v2/money-management/outbound-payments.md) to send a payout to a recipient. You must provide the following parameters to create a payout:

| Required information | API parameter |
| --- | --- |
| Financial account ID | `from.financial_account` |
| From currency | `from.currency` |
| Recipient ID | `to.recipient` |
| (Optional) Payout method | `to.payout_method` |
| Amount in minor units (for example, 100 = 1 USD) | `amount.value` |
| Currency | `amount.currency` |

If you omit `to.payout_method`, Stripe uses the recipient’s [default payout method](https://docs.stripe.com/global-payouts/recipient-creation.md?dashboard-or-api=api#set-a-default-payout-method-for-a-recipient) for the payout’s currency.

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "from": {
        "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
        "currency": "usd"
    },
    "to": {
        "recipient": "{{ACCOUNT_ID}}",
        "payout_method": "{{PAYOUT_METHOD_ID}}"
    },
    "amount": {
        "value": 1999,
        "currency": "usd"
    },
    "description": "Streamer earnings"
  }'
```

### Submit an RTP payout 

To send a payout using an instant bank transfer through RTP, set `to.payout_method_options.bank_account.preferred_networks` to `rtp` when you create an OutboundPayment. The recipient must have an active `bank_accounts.rtp` capability, and their bank must support instant bank transfers through RTP.

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "from": {
        "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
        "currency": "usd"
    },
    "to": {
        "recipient": "{{ACCOUNT_ID}}",
        "payout_method": "{{PAYOUT_METHOD_ID}}",
        "payout_method_options": {
            "bank_account": {
                "preferred_networks": [
                    "rtp"
                ]
            }
        }
    },
    "amount": {
        "value": 1999,
        "currency": "usd"
    },
    "description": "Streamer earnings"
  }'
```

RTP payouts typically arrive within seconds to minutes and are only available for domestic US bank accounts. You can’t check in advance whether a recipient’s bank supports RTP.

## Inspect payout status

Call the [Outbound Payments API](https://docs.stripe.com/api/v2/money-management/outbound-payments/retrieve.md) to inspect a payout, including its status. Specify the OutboundPayment ID in the request.

```curl
curl https://api.stripe.com/v2/money_management/outbound_payments/{{OUTBOUND_PAYMENT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

Learn more about [managing payouts](https://docs.stripe.com/global-payouts/manage-payouts.md).

### Possible payout statuses

The following table describes the possible payout statuses.

| Status | Description |
| --- | --- |
| processing | The starting state of the payout. Funds allocate to a pending transaction and remain part of the current `outbound_pending` balance. If the value of the cancelable parameters is set to `true`, you can cancel the payout. |
| failed | The payout failed. Stripe voids the pending transaction and returns the funds to you. |
| canceled | The payout was canceled before it posted. Stripe voids the pending transaction and returns the funds to you. |
| posted | The payout posts and funds leave the FinancialAccount. Posted doesn’t guarantee that your recipient has received money, because their bank might delay the release of funds. If a payout is posted but the recipient hasn’t received money, instruct them to wait several business days or to inquire with their bank. |
| returned | The payout failed to arrive at the destination. Stripe returns the funds to you in a separate transaction (`returned_details[transaction]`).  To see the return reason, on the [Global Payouts](https://dashboard.stripe.com/global-payouts/payouts) page, click the payout in the list view and see the return reason listed in the **Timeline** section.  You can also view return reasons in [OutboundPayments](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?api-version=preview#v2_create_outbound_payments-response-status_details-returned). Payouts are typically returned within 2-3 business days, but might take longer depending on the recipient country. |

### Track status of paper checks

Paper checks have additional information such as tracking details to help you know its location at any time. These fields populate under `tracking_details.check_send`.

| Field | Description |
| --- | --- |
| `tracking_number` | The tracking number from the carrier. |
| `carrier` | The carrier delivering the check. |
| `tracking_status` | The status of the delivery of the check: `delivered`, `mailed`, or `in_transit`. |
| `current_postal_code` | The postal code where the check is currently at. |
| `check_number` | The number printed on the check. |
| `mailing_address` | The destination of the check. |
| `updated_at` | The last time `tracking_details.check_send` was updated. |

## Send a paper check  (Private preview)

To send a paper check, request the required capabilities, save the check destination as a payout method, then create an outbound payment.

1. **Request paper check capabilities**

   Use [Update Account](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=preview) to request paper check capabilities on the money manager account and the recipient account before creating a check payout method. Set the following parameter to `true` on each account:

| Account                                                                                                                   | Request parameter                                                                   |
| ------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| The `Account` with the `money_manager` configuration that owns the financial account you use in `from.financial_account`. | `configuration.money_manager.capabilities.outbound_payments.paper_checks.requested` |
| The `Account` with the `recipient` configuration that you use in `to.recipient`.                                          | `configuration.recipient.capabilities.paper_checks.requested`                       |

   Include `requirements` and `configuration.money_manager` in the `include` array when updating the money manager account. For the recipient account, include `requirements` and `configuration.recipient`. These values populate the requirements and capability statuses in each response.

   A capability can take time to activate. Collect and submit the information listed in each account’s `requirements` using the Accounts v2 API. The recipient’s identity requirements are separate from the `payee_name` and `mailing_address` you provide when saving the check destination.

2. **Save the check destination**

   Create a reusable payout method with an [OutboundSetupIntent](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create.md?api-version=preview). Set `payout_method_data.type` to `check_send` and `usage_intent` to `payment`. Provide the name printed on the check in `payout_method_data.check_send.payee_name`, up to 35 characters, and the US mailing address in `payout_method_data.check_send.mailing_address`.

   For a recipient of a connected account, set the `Stripe-Context` header to `{{CONNECTED_ACCOUNT_ID}}/{{RECIPIENT_ACCOUNT_ID}}`. For a recipient of your platform, use `{{RECIPIENT_ACCOUNT_ID}}` alone. Store your API key securely. See [best practices for managing secret keys](https://docs.stripe.com/keys-best-practices.md).

   ```curl
   curl -X POST https://api.stripe.com/v2/money_management/outbound_setup_intents \
     -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
     -H "Stripe-Version: 2026-12-16.preview" \
     -H "Stripe-Context: {{CONTEXT}}" \
     --json '{
       "payout_method_data": {
           "type": "check_send",
           "check_send": {
               "payee_name": "Jenny Rosen",
               "mailing_address": {
                   "line1": "27 Fredrick Ave",
                   "city": "Brothers",
                   "state": "OR",
                   "postal_code": "97712",
                   "country": "US"
               }
           }
       },
       "usage_intent": "payment"
     }'
   ```

   After successful creation, the `OutboundSetupIntent` has status `succeeded`. Save the response’s `payout_method.id` (`chksend_...`) to use as `to.payout_method` for each check sent to that destination. A recipient can have multiple check payout methods.

3. **Send the check**

   Before sending a check, [retrieve each account](https://docs.stripe.com/api/v2/core/accounts/retrieve.md?api-version=preview) with the same `include` values used when requesting capabilities. Confirm that both of these capability statuses are `active`:

   - Money manager: `configuration.money_manager.capabilities.outbound_payments.paper_checks.status`
   - Recipient: `configuration.recipient.capabilities.paper_checks.status`

   If either capability isn’t `active`, review that account’s `requirements` and the capability’s `status_details`. Don’t send the check until both capabilities are `active`.

   Set `to.payout_method` to the saved `chksend_...` ID and provide a sender signature, up to 30 characters, in `to.payout_method_options.check_send.signature`. You can also provide a memo, up to 100 characters, in `to.payout_method_options.check_send.memo`. Stripe prints both on the check. Set `to.payout_method_options.check_send.shipping_speed` to `standard` or `priority`. The default is `standard`.

   For a connected account’s payment, set `Stripe-Context` to the connected account ID alone. Omit the header to send from your platform’s financial account.

   ```curl
   curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
     -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
     -H "Stripe-Version: 2026-12-16.preview" \
     -H "Stripe-Context: {{CONTEXT}}" \
     --json '{
       "from": {
           "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
           "currency": "usd"
       },
       "to": {
           "recipient": "{{RECIPIENT_ACCOUNT_ID}}",
           "payout_method": "chksend_...",
           "payout_method_options": {
               "check_send": {
                   "signature": "Jenny Rosen",
                   "memo": "Streamer earnings",
                   "shipping_speed": "standard"
               }
           }
       },
       "amount": {
           "value": 1999,
           "currency": "usd"
       },
       "description": "Streamer earnings"
     }'
   ```

### Add attachments to a paper check 

You can include a PDF attachment with a paper check, such as an invoice or receipt. Stripe supports PDF files only. The maximum page count depends on the shipping speed: 5 pages for standard shipping and 50 pages for priority shipping.

Upload the file with the [Files API](https://docs.stripe.com/api/files.md) and set `purpose` to `check_send_attachment`. For a connected account’s payment, include the `Stripe-Account` header with the ID of the connected account that owns the sending financial account. Omit the header for your platform’s payment.

```bash
curl https://files.stripe.com/v1/files \
  -u "{{SECRET_KEY}}:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -F purpose=check_send_attachment \
  -F "file=@/path/to/document.pdf"
```

Pass the returned file ID in `to.payout_method_options.check_send.attachment_file` when you create the outbound payment.

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Context: {{CONTEXT}}" \
  --json '{
    "from": {
        "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
        "currency": "usd"
    },
    "to": {
        "recipient": "{{RECIPIENT_ACCOUNT_ID}}",
        "payout_method": "chksend_...",
        "payout_method_options": {
            "check_send": {
                "signature": "Jenny Rosen",
                "memo": "Streamer earnings",
                "shipping_speed": "standard",
                "attachment_file": "{{FILE_ID}}"
            }
        }
    },
    "amount": {
        "value": 1999,
        "currency": "usd"
    },
    "description": "Streamer earnings"
  }'
```

## Statement descriptors

A statement descriptor is the text that appears on your recipient’s bank statement for the payout. By default, a payout recipient sees [your account’s statement descriptor](https://docs.stripe.com/get-started/account/statement-descriptors.md#static).

### Customize statement descriptors

You can customize the descriptor for each payout when you create it.

#### Dashboard

When creating a payout in the Dashboard, enter a custom statement descriptor in the **Statement descriptor** field.

#### API

When creating an OutboundPayment, set `statement_descriptor` to the text you want the recipient to see.

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "from": {
        "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
        "currency": "usd"
    },
    "to": {
        "recipient": "{{ACCOUNT_ID}}",
        "payout_method": "{{PAYOUT_METHOD_ID}}"
    },
    "amount": {
        "value": 1999,
        "currency": "usd"
    },
    "description": "Streamer earnings",
    "statement_descriptor": "Payment for streaming"
  }'
```

## Payout amounts

A payout must meet the limits for your sending country and currency, and the limits for the currency your recipient receives. For example, if you’re a US business sending USD to a recipient in South Africa who receives ZAR, the payout must be at least 0.01 USD and at least 100 ZAR. A 3 USD payout fails because it converts to about 55.63 ZAR, which is below the ZAR minimum.

In the following tables, amounts in parentheses are in [minor units](https://docs.stripe.com/currencies.md#minor-units), which you use in API requests. For example, enter 1 USD as `100`. Country codes use ISO 3166-1 alpha-2.

### Sending limits by sender country

Select your business’s country to see the minimum and maximum amounts for each sending currency and payout method.

#### Sending country - United States

| Sending currency | Payout method | Minimum amount | Maximum amount |
| --- | --- | --- | --- |
| USD | Wire | 0.01 USD (`1`) | 10,000,000 USD (`1000000000`) |
| USD | Standard | 0.01 USD (`1`) | 1,000,000 USD (`100000000`) |
| USD | Instant (RTP) | 0.01 USD (`1`) | 1,000,000 USD (`100000000`) |
| USD | Instant (cards) | 0.01 USD (`1`) | 9,999 USD (`999900`) |
| USD | Paper checks (Private preview) | 0.01 USD (`1`) | 1,000,000 USD (`100000000`) |

#### Sending country - United Kingdom

| Sending currency | Payout method | Minimum amount | Maximum amount |
| --- | --- | --- | --- |
| GBP | Standard | 0.01 GBP (`1`) | 1,000,000 GBP (`100000000`) |
| GBP | Instant (cards) | 0.01 GBP (`1`) | 9,999 GBP (`999900`) |
| EUR | Standard | 0.01 EUR (`1`) | 1,000,000 EUR (`100000000`) |
| USD | Standard | 0.01 USD (`1`) | 1,000,000 USD (`100000000`) |

### Maximum receiving amounts by recipient currency

The following maximum amounts apply based on the currency your recipient receives.

If your recipient currency isn’t listed, no maximum receiving limit applies. Payouts are still subject to the applicable sending limits above.

| Recipient country | Country code | Currency | Maximum amount |
| --- | --- | --- | --- |
| Bangladesh | `BD` | BDT | 100,000.00 BDT (`10000000`) |
| Benin | `BJ` | XOF | 50,000,000 XOF (`50000000`) |
| Chile | `CL` | CLP | 500,000,000 CLP (`500000000`) |
| Côte d’Ivoire | `CI` | XOF | 50,000,000 XOF (`50000000`) |
| India | `IN` | INR | 10,000,000.00 INR (`1000000000`) |
| Indonesia | `ID` | IDR | 1,000,000,000.00 IDR (`100000000000`) |
| Israel | `IL` | ILS | 1,000,000.00 ILS (`100000000`) |
| Kenya | `KE` | KES | 1,000,000.00 KES (`100000000`) |
| Morocco | `MA` | MAD | 9,999,999.99 MAD (`999999999`) |
| Niger | `NE` | XOF | 50,000,000 XOF (`50000000`) |
| Norway | `NO` | NOK | 10,000,000.00 NOK (`1000000000`) |
| Peru | `PE` | PEN | 310,000.00 PEN (`31000000`) |
| Romania | `RO` | RON | 50,000.00 RON (`5000000`) |
| Senegal | `SN` | XOF | 50,000,000 XOF (`50000000`) |
| South Africa | `ZA` | ZAR | 5,000,000.00 ZAR (`500000000`) |
| Sweden | `SE` | SEK | 10,000,000.00 SEK (`1000000000`) |
| Tunisia | `TN` | TND | 100,000.000 TND (`100000000`) |
| Uruguay | `UY` | UYU | 99,999,999,999.99 UYU (`9999999999999`) |

### Minimum receiving amounts by recipient currency

The following minimum amounts apply based on the currency your recipient receives. Sending limits still apply when a minimum receiving amount isn’t listed.

| Recipient country | Country code | Currency | Minimum amount |
| --- | --- | --- | --- |
| Albania | `AL` | ALL | 3000.00 ALL (`300000`) |
| Algeria | `DZ` | DZD | 1.00 DZD (`100`) |
| Angola | `AO` | AOA | 23,000.00 AOA (`2300000`) |
| Antigua and Barbuda | `AG` | XCD | 0.04 XCD (`4`) |
| Armenia | `AM` | AMD | 12100.00 AMD (`1210000`) |
| Australia | `AU` | AUD | 0.01 AUD (`1`) |
| Austria | `AT` | EUR | 0.01 EUR (`1`) |
| Azerbaijan | `AZ` | AZN | 50.00 AZN (`5000`) |
| Bahrain | `BH` | BHD | 0.005 BHD (`5`) |
| Bahamas | `BS` | BSD | 25 BSD (`2500`) |
| Bangladesh | `BD` | BDT | 20.00 BDT (`2000`) |
| Belgium | `BE` | EUR | 0.01 EUR (`1`) |
| Benin | `BJ` | XOF | 1 XOF (`1`) |
| Bhutan | `BT` | BTN | 2500.00 BTN (`250000`) |
| Bolivia | `BO` | BOB | 300.00 BOB (`30000`) |
| Bosnia and Herzegovina | `BA` | BAM | 50 BAM (`5000`) |
| Botswana | `BW` | BWP | 1.00 BWP (`100`) |
| Brunei | `BN` | BND | 1.00 BND (`100`) |
| Bulgaria | `BG` | EUR | 0.01 EUR (`1`) |
| Canada | `CA` | CAD | 0.01 CAD (`1`) |
| Chile | `CL` | CLP | API minimum: 500 CLP (`500`). Wire payouts require at least 25,000 CLP (`25000`). |
| Costa Rica | `CR` | CRC | 7 CRC (`700`) |
| Côte d’Ivoire | `CI` | XOF | 1 XOF (`1`) |
| Croatia | `HR` | EUR | 0.01 EUR (`1`) |
| Cyprus | `CY` | EUR | 0.01 EUR (`1`) |
| Czech Republic | `CZ` | EUR | 0.01 EUR (`1`) |
| Denmark | `DK` | DKK | 0.01 DKK (`1`) |
| Ecuador | `EC` | USD | 1 USD (`100`) |
| El Salvador | `SV` | USD | 30 USD (`3000`) |
| Estonia | `EE` | EUR | 0.01 EUR (`1`) |
| Ethiopia | `ET` | ETB | 1 ETB (`100`) |
| Finland | `FI` | EUR | 0.01 EUR (`1`) |
| France | `FR` | EUR | 0.01 EUR (`1`) |
| Gabon | `GA` | XAF | 1 XAF (`1`) |
| Gambia | `GM` | GMD | 1900.00 GMD (`190000`) |
| Germany | `DE` | EUR | 0.01 EUR (`1`) |
| Ghana | `GH` | GHS | API minimum: 11.00 GHS (`1100`). Wire payouts require at least 300.00 GHS (`30000`). |
| Greece | `GR` | EUR | 0.01 EUR (`1`) |
| Guatemala | `GT` | GTQ | 1.00 GTQ (`100`) |
| Guyana | `GY` | GYD | 6300.00 GYD (`630000`) |
| Honduras | `HN` | HNL | 700.00 HNL (`70000`) |
| Hong Kong | `HK` | HKD | 20.00 HKD (`2000`) |
| Hungary | `HU` | HUF | 0.01 HUF (`1`) |
| Iceland | `IS` | EUR | 0.01 EUR (`1`) |
| Indonesia | `ID` | IDR | 0.01 IDR (`1`) |
| Ireland | `IE` | EUR | 0.01 EUR (`1`) |
| Israel | `IL` | ILS | 0.01 ILS (`1`) |
| Italy | `IT` | EUR | 0.01 EUR (`1`) |
| Jamaica | `JM` | JMD | 0 JMD (`0`) |
| Jordan | `JO` | JOD | 0.010 JOD (`10`) |
| Kenya | `KE` | KES | 20 KES (`2000`) |
| Kuwait | `KW` | KWD | 1.000 KWD (`1000`) |
| Laos | `LA` | LAK | API minimum: 516,000.00 LAK (`51600000`). Wire payouts require at least 575,000.00 LAK (`57500000`). |
| Latvia | `LV` | EUR | 0.01 EUR (`1`) |
| Liechtenstein | `LI` | EUR | 0.01 EUR (`1`) |
| Lithuania | `LT` | EUR | 0.01 EUR (`1`) |
| Luxembourg | `LU` | EUR | 0.01 EUR (`1`) |
| Macao | `MO` | MOP | 200.00 MOP (`20000`) |
| Madagascar | `MG` | MGA | 132,300 MGA (`132300`) |
| Malaysia | `MY` | MYR | 133.00 MYR (`13300`) |
| Malta | `MT` | EUR | 0.01 EUR (`1`) |
| Mauritius | `MU` | MUR | 0.01 MUR (`1`) |
| Mexico | `MX` | MXN | 0.01 MXN (`1`) |
| Morocco | `MA` | MAD | 0.01 MAD (`1`) |
| Moldova | `MD` | MDL | 500.00 MDL (`50000`) |
| Mongolia | `MN` | MNT | 105000 MNT (`10500000`) |
| Mozambique | `MZ` | MZN | 1600.00 MZN (`160000`) |
| Namibia | `NA` | NAD | 500 NAD (`50000`) |
| Netherlands | `NL` | EUR | 0.01 EUR (`1`) |
| New Zealand | `NZ` | NZD | 0.01 NZD (`1`) |
| Nicaragua | `NI` | NIO | 1,000.00 NIO (`100000`) |
| Nigeria | `NG` | NGN | 20.00 NGN (`2000`) |
| North Macedonia | `MK` | MKD | 1500.00 MKD (`150000`) |
| Norway | `NO` | NOK | 0.01 NOK (`1`) |
| Oman | `OM` | OMR | 0.005 OMR (`5`) |
| Pakistan | `PK` | PKR | 4 PKR (`400`) |
| Panama | `PA` | USD | 50 USD (`5000`) |
| Paraguay | `PY` | PYG | 143,000 PYG (`143000`) |
| Peru | `PE` | PEN | 0.05 PEN (`5`) |
| Philippines | `PH` | PHP | 0.01 PHP (`1`) |
| Poland | `PL` | PLN | 0.01 PLN (`1`) |
| Portugal | `PT` | EUR | 0.01 EUR (`1`) |
| Qatar | `QA` | QAR | 1.00 QAR (`100`) |
| Romania | `RO` | RON | 0.01 RON (`1`) |
| Rwanda | `RW` | RWF | 100 RWF (`100`) |
| Saint Lucia | `LC` | XCD | 0.04 XCD (`4`) |
| Senegal | `SN` | XOF | 1 XOF (`1`) |
| Serbia | `RS` | RSD | 3000 RSD (`300000`) |
| Singapore | `SG` | SGD | 0.01 SGD (`1`) |
| Slovakia | `SK` | EUR | 0.01 EUR (`1`) |
| Slovenia | `SI` | EUR | 0.01 EUR (`1`) |
| South Africa | `ZA` | ZAR | 100 ZAR (`10000`) |
| Spain | `ES` | EUR | 0.01 EUR (`1`) |
| Sri Lanka | `LK` | LKR | 1.00 LKR (`100`) |
| Sweden | `SE` | SEK | 0.01 SEK (`1`) |
| Switzerland | `CH` | EUR | 0.01 EUR (`1`) |
| Taiwan | `TW` | TWD | 800.00 TWD (`80000`) |
| Tanzania | `TZ` | TZS | 35.00 TZS (`3500`) |
| Thailand | `TH` | THB | 600.00 THB (`60000`) |
| Trinidad and Tobago | `TT` | TTD | 0.10 TTD (`10`) |
| Tunisia | `TN` | TND | 0.001 TND (`1`) |
| Turkey | `TR` | TRY | 5 TRY (`500`) |
| United Arab Emirates | `AE` | AED | 5.00 AED (`500`) |
| United Kingdom | `GB` | GBP | 0.01 GBP (`1`) |
| United States | `US` | USD | 0.01 USD (`1`) |
| Uruguay | `UY` | UYU | 0.60 UYU (`60`) |
| Uzbekistan | `UZ` | UZS | 343000 UZS (`34300000`) |
| Vietnam | `VN` | VND | 81125 VND (`81125`) |

## NACHA payroll compliance

When sending funds for payroll purposes to recipients in the US with ACH, NACHA rules require the originator to explicitly identify the payouts as such. When you create an OutboundPayment, set `to.payout_method_options.bank_account.preferred_networks` to `ach` and `to.payout_method_options.bank_account.preferred_network_options.ach.transaction_purpose` to `payroll` to ensure compliance with this requirement.

## Payout timing

| Recipient location | Payout method | Capability | Expected arrival time |
| --- | --- | --- | --- |
| United States | Standard | `bank_accounts.local` | Typically 2-3 business days |
| United States | Wire | `bank_accounts.wire` | Typically 1 business day |
| United States | Instant | `cards` | Immediate |
| United States | Paper checks (Private preview) | `paper_checks` | Shipping options: 1–2 business days or 3–5 business days. Recipients have 90 calendar days to deposit the check. After the check is deposited, funds move within about 2 hours. |
| Outside of the United States ([available countries](https://docs.stripe.com/global-payouts/recipient-requirements.md#requirements)) | Standard | Varies by country | Typically 1-7 days (varies by country) |

### Wire transfer routing numbers

Some banks might use a separate wire transfer routing number that differs from ACH. Consequently, you might receive an error during wire creation if the routing number on the payment method doesn’t support wire transfers. If you receive this error, you need to add a new payment method with your bank’s wire routing number.

### RTP routing requirements

Real-Time Payments (RTP) use the same routing numbers as ACH transfers. However, not all banks support RTP. If you receive an error during RTP payout creation, the recipient’s bank might not support RTP, and you should use ACH (`bank_accounts.local`) or wire (`bank_accounts.wire`) instead.

## Create an OutboundPayment to a financial account 

To move money between financial accounts, call [POST /v2/money_management/outbound_payments](https://docs.stripe.com/api/v2/money-management/outbound-payments/create.md?api-version=preview&rds=1) on the origin account and specify the destination account in the `destination_payment_method_data` parameter. Both financial accounts must be associated with the same platform, but can’t be associated with the same connected account. To transfer money between financial accounts associated with the same connected account, use an [OutboundTransfer](https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/out-of/outbound-transfers.md).

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_payments \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "from": {
        "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
        "currency": "usd"
    },
    "to": {
        "recipient": "{{ACCOUNT_ID}}"
    },
    "amount": {
        "value": 1999,
        "currency": "usd"
    },
    "description": "Streamer earnings"
  }'
```

The body of your request must be `x-www-form-urlencoded`, but the following JSON defines the data you can send.

#### JSON (commented)

```json
{
  // The source FinancialAccount. Funds are pulled from this account.
  "financial_account": "{{SOURCE_FINANCIAL_ACCOUNT_ID}}",
  // The amount to send.
  "amount": 1000,
  "currency": "usd",
  // The destination payment method. This parameter is the only way to
  // send an OutboundPayment through the `stripe` network.
  "destination_payment_method_data": {
    "type": "financial_account",
    "financial_account": "{{DESTINATION_FINANCIAL_ACCOUNT_ID}}"
  },
  // Optional. The Customer represents the recipient of the OutboundPayment.
  "customer": null | "{{CUSTOMER_ID}}",
  // An internal description for the OutboundPayment.
  "description": null | "Testing",
  // A descriptor for the OutboundPayment to send to the `stripe` network.
  // Maximum 500 characters.
  "statement_descriptor": "Test outbound payment to FA",
  "end_user_details": {
    // When making requests on behalf of a user, set `end_user_details.present=true`
    // and pass the user's IP address.
    // If the request is on behalf of yourself (initiating transfers out of your
    // FinancialAccounts), `end_user_details.present` should be set to `false`
    "present": true | false,
    // You are required to collect the IP address of the creator of this transfer for
    // risk and compliance reasons. This will be used to help determine if this transfer
    // is authorized or should be blocked.
    "ip_address": "127.0.0.1"
  },
  // We will not support updating OutboundPayments after creation. As such, the
  // metadata can only be set at creation time.
  "metadata": null | {{Hash}},
}
```

## Cancel an OutboundPayment 

Use [POST /v2/money_management/outbound_payments/{{OUTBOUND_PAYMENT_ID}}/cancel](https://docs.stripe.com/api/v2/money-management/outbound-payments/cancel.md?api-version=preview&rds=1) to cancel the `OutboundPayment` with the associated ID. The `OutboundPayment` object includes a `cancelable` parameter with a Boolean value to indicate whether you can cancel the transfer. After an `OutboundPayment` submits to the network, the `cancelable` value becomes `false` and you receive an error from this endpoint for that transfer.

```curl
curl -X POST https://api.stripe.com/v2/money_management/outbound_payments/{{OUTBOUND_PAYMENT_ID}}/cancel \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}"
```

If successful, the response returns the `OutboundPayment` object with the `status` value set to `canceled`.

```json
{
  "id": "{{OUTBOUND_PAYMENT_ID}}",
  "object": "outbound_payment",
  "livemode": false,
  "created": 123456,
  "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
  "amount": 1000,
  "currency": "usd",
  ...
  "status": "canceled",
  "status_transitions": {
    "processing_at": null,
    "canceled_at": 123456,
    "failed_at": null,
    "posted_at": null,
    "returned_at": null
  },
  ...
}
```

## Test OutboundPayments 

To confirm your integration works, you can simulate sending payouts in a sandbox.

### Sandboxes

In the Stripe Dashboard, use a sandbox to test functionality without affecting your live integration. Learn more about working in [Sandboxes](https://docs.stripe.com/sandboxes.md).

1. Create a [sandbox environment](https://docs.stripe.com/sandboxes/dashboard/manage.md#create-a-sandbox) and switch to it.
2. [Enable Issuing and Treasury](https://dashboard.stripe.com/setup/treasury/activate) for platforms on the sandbox in the Dashboard.
3. In the sandbox, [create a connected account](https://dashboard.stripe.com/test/connect/accounts/overview) to start testing.

### Use sandbox API key

Use your sandbox’s secret key to test your integration. Keys associated with a sandbox can only operate on objects in that sandbox.

1. Open the [**API keys**](https://dashboard.stripe.com/apikeys) page for your sandbox.
2. Copy a sandbox secret key.

Sandbox secret keys work with the `/v2/money_management/` APIs, but full-access keys don’t work in live mode. For live requests, [create a secret key with limited permissions](https://dashboard.stripe.com/apikeys/create) and grant these permissions:

- **Money Management Financial Accounts: Read**
- **Money Management Payout Methods: Write**
- **Money Management Outbound Payments: Write**

## Create recipient and send money

After enabling OutboundPayments on your sandbox and funding the sandbox financial account, you can create recipients and send money to them. Use test payout credentials to test different scenarios in your sandboxes. You can’t use these test accounts in live mode.

### Test bank account numbers

If you’re in a sandbox, you can use `SM11AA` as the verification code.

The column names in these tables use each country’s local terms. When you create a payout method with the [Outbound Setup Intents API](https://docs.stripe.com/api/v2/money-management/outbound-setup-intents/create.md), pass each value in the matching `payout_method_data.bank_account` field:

| Column | API field |
| --- | --- |
| Account number, Account, or IBAN | `account_number` |
| Routing number, Sort code, Bank code, or Transit number | `routing_number` |
| Branch number, Branch code, or Institution number | `branch_number` |

#### Recipient country - Albania

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAALTXXXX` | `AL35202111090000000001234567` | Payout succeeds. |
| `AAAAALTXXXX` | `AL45203212081330011330011330` | Payout fails with a `no_account` code. |
| `AAAAALTXXXX` | `AL31203212081330021330021330` | Payout fails with an `account_closed` code. |
| `AAAAALTXXXX` | `AL17203212081330031330031330` | Payout fails with a `insufficient_funds` code. |
| `AAAAALTXXXX` | `AL03203212081330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `AAAAALTXXXX` | `AL86203212081330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Algeria

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAADZDZXXX` | `00001234567890123456` | Payout succeeds. |
| `AAAADZDZXXX` | `00001001001111111116` | Payout fails with a `no_account` code. |
| `AAAADZDZXXX` | `00001001001111111113` | Payout fails with an `account_closed` code. |
| `AAAADZDZXXX` | `00001001002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAADZDZXXX` | `00001001003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAADZDZXXX` | `00001001004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Antigua and Barbuda

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAAGAGXYZ` | `005555555558` | Payout succeeds. |
| `AAAAAGAGXYZ` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAAGAGXYZ` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAAGAGXYZ` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAAGAGXYZ` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAAGAGXYZ` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Armenia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAAMNNXXX` | `00001234567` | Payout succeeds. |
| `AAAAAMNNXXX` | `11111111116` | Payout fails with a `no_account` code. |
| `AAAAAMNNXXX` | `11111111113` | Payout fails with an `account_closed` code. |
| `AAAAAMNNXXX` | `22222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAAMNNXXX` | `33333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAAMNNXXX` | `44444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Australia

| Routing number | Account number | Behavior |
| --- | --- | --- |
| `110000` | `000123456` | Payout succeeds. |
| `110000` | `111111116` | Payout fails with a `no_account` code. |
| `110000` | `111111113` | Payout fails with an `account_closed` code. |
| `110000` | `222222227` | Payout fails with a `insufficient_funds` code. |
| `110000` | `333333335` | Payout fails with a `debit_not_authorized` code. |
| `110000` | `444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Austria

| IBAN | Behavior |
| --- | --- |
| `AT891400013300013300` | Payout succeeds. |
| `AT841400013300113300` | Payout fails with a `no_account` code. |
| `AT791400013300213300` | Payout fails with an `account_closed` code. |
| `AT741400013300313300` | Payout fails with a `insufficient_funds` code. |
| `AT691400013300413300` | Payout fails with a `debit_not_authorized` code. |
| `AT641400013300513300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - The Bahamas

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAABSNSXXX` | `0001234` | Payout succeeds. |
| `AAAABSNSXXX` | `1111116` | Payout fails with a `no_account` code. |
| `AAAABSNSXXX` | `1111113` | Payout fails with an `account_closed` code. |
| `AAAABSNSXXX` | `2222227` | Payout fails with a `insufficient_funds` code. |
| `AAAABSNSXXX` | `3333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAABSNSXXX` | `4444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bahrain

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAABHBMXYZ` | `BH29BMAG1299123456BH00` | Payout succeeds. |
| `AAAABHBMXYZ` | `BH32ALSA13300113300113` | Payout fails with a `no_account` code. |
| `AAAABHBMXYZ` | `BH92ALSA13300213300213` | Payout fails with an `account_closed` code. |
| `AAAABHBMXYZ` | `BH55ALSA13300313300313` | Payout fails with a `insufficient_funds` code. |
| `AAAABHBMXYZ` | `BH18ALSA13300413300413` | Payout fails with a `debit_not_authorized` code. |
| `AAAABHBMXYZ` | `BH78ALSA13300513300513` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bangladesh

Use these details for payouts in BDT.

| Routing number | Account number | Behavior |
| --- | --- | --- |
| `110000000` | `0000123456789` | Payout succeeds. |
| `110000000` | `0000000011116` | Payout fails with a `no_account` code. |
| `110000000` | `0000000011113` | Payout fails with an `account_closed` code. |
| `110000000` | `0000000022227` | Payout fails with a `insufficient_funds` code. |
| `110000000` | `0000000033335` | Payout fails with a `debit_not_authorized` code. |
| `110000000` | `0000000044440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Belgium

| IBAN | Behavior |
| --- | --- |
| `BE62510007547061` | Payout succeeds. |
| `BE37510133000133` | Payout fails with a `no_account` code. |
| `BE91510013002013` | Payout fails with an `account_closed` code. |
| `BE57510013003013` | Payout fails with a `insufficient_funds` code. |
| `BE23510013004013` | Payout fails with a `debit_not_authorized` code. |
| `BE86510013005013` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Benin

| IBAN | Behavior |
| --- | --- |
| `BJ66BJ0610100100144390000769` | Payout succeeds. |
| `BJ54BJ0610130010130010130010` | Payout fails with a `no_account` code. |
| `BJ43BJ0610130020130020130020` | Payout fails with an `account_closed` code. |
| `BJ32BJ0610130030130030130030` | Payout fails with a `insufficient_funds` code. |
| `BJ21BJ0610130040130040130040` | Payout fails with a `debit_not_authorized` code. |
| `BJ10BJ0610130050130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bhutan

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAABTBTXXX` | `0000123456789` | Payout succeeds. |
| `AAAABTBTXXX` | `0000000011116` | Payout fails with a `no_account` code. |
| `AAAABTBTXXX` | `0000000011113` | Payout fails with an `account_closed` code. |
| `AAAABTBTXXX` | `0000000022227` | Payout fails with a `insufficient_funds` code. |
| `AAAABTBTXXX` | `0000000033335` | Payout fails with a `debit_not_authorized` code. |
| `AAAABTBTXXX` | `0000000044440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bolivia

Use these details for local bank payouts in BOB.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `999` | `000123000001` | Payout succeeds. |
| `999` | `000123000002` | Payout fails with a `no_account` code. |
| `999` | `000123000003` | Payout fails with an `account_closed` code. |
| `999` | `000123000004` | Payout fails with a `insufficient_funds` code. |
| `999` | `000123000005` | Payout fails with a `debit_not_authorized` code. |
| `999` | `000123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bosnia and Herzegovina

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAABABAXXX` | `BA095520001234567812` | Payout succeeds. |
| `AAAABABAXXX` | `BA235520000130010130` | Payout fails with a `no_account` code. |
| `AAAABABAXXX` | `BA715520000130020130` | Payout fails with an `account_closed` code. |
| `AAAABABAXXX` | `BA225520000130030130` | Payout fails with a `insufficient_funds` code. |
| `AAAABABAXXX` | `BA705520000130040130` | Payout fails with a `debit_not_authorized` code. |
| `AAAABABAXXX` | `BA215520000130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Botswana

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAABWBWXXX` | `012345678912` | Payout succeeds. |
| `AAAABWBWXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAABWBWXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAABWBWXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAABWBWXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAABWBWXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Brunei

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAABNBBXXX` | `0000123456789` | Payout succeeds. |
| `AAAABNBBXXX` | `0000000011116` | Payout fails with a `no_account` code. |
| `AAAABNBBXXX` | `0000000011113` | Payout fails with an `account_closed` code. |
| `AAAABNBBXXX` | `0000000022227` | Payout fails with a `insufficient_funds` code. |
| `AAAABNBBXXX` | `0000000033335` | Payout fails with a `debit_not_authorized` code. |
| `AAAABNBBXXX` | `0000000044440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Bulgaria

| IBAN | Behavior |
| --- | --- |
| `BG80BNBG96611020345678` | Payout succeeds. |
| `BG53BNBG96610130010130` | Payout fails with a `no_account` code. |
| `BG04BNBG96610130020130` | Payout fails with an `account_closed` code. |
| `BG52BNBG96610130030130` | Payout fails with a `insufficient_funds` code. |
| `BG03BNBG96610130040130` | Payout fails with a `debit_not_authorized` code. |
| `BG51BNBG96610130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Canada

| Transit number | Institution number | Account number | Behavior |
| --- | --- | --- | --- |
| `11000` | `000` | `000123456789` | Payout succeeds. |
| `11000` | `000` | `000111111116` | Payout fails with a `no_account` code. |
| `11000` | `000` | `000111111113` | Payout fails with an `account_closed` code. |
| `11000` | `000` | `000222222227` | Payout fails with a `insufficient_funds` code. |
| `11000` | `000` | `000333333335` | Payout fails with a `debit_not_authorized` code. |
| `11000` | `000` | `000444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Chile

Use these details for local bank payouts in CLP.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `999` | `000123000001` | Payout succeeds. |
| `999` | `000123000002` | Payout fails with a `no_account` code. |
| `999` | `000123000003` | Payout fails with an `account_closed` code. |
| `999` | `000123000004` | Payout fails with a `insufficient_funds` code. |
| `999` | `000123000005` | Payout fails with a `debit_not_authorized` code. |
| `999` | `000123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Costa Rica

| IBAN | Behavior |
| --- | --- |
| `CR04010212367856709123` | Payout succeeds. |
| `CR52011700000000123145` | Payout fails with a `no_account` code. |
| `CR25011700000000123146` | Payout fails with an `account_closed` code. |
| `CR95011700000000123147` | Payout fails with an `insufficient_funds` code. |
| `CR68011700000000123148` | Payout fails with a `debit_not_authorized` code. |
| `CR41011700000000123149` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Côte d'Ivoire

| IBAN | Behavior |
| --- | --- |
| `CI93CI0080111301134291200589` | Payout succeeds. |
| `CI36CI0080130010130010130010` | Payout fails with a `no_account` code. |
| `CI25CI0080130020130020130020` | Payout fails with an `account_closed` code. |
| `CI14CI0080130030130030130030` | Payout fails with a `insufficient_funds` code. |
| `CI03CI0080130040130040130040` | Payout fails with a `debit_not_authorized` code. |
| `CI89CI0080130050130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Croatia

| IBAN | Behavior |
| --- | --- |
| `HR7624020064583467589` | Payout succeeds. |
| `HR2725000096983499248` | Payout fails with a `no_account` code. |
| `HR5724020060130020130` | Payout fails with an `account_closed` code. |
| `HR7424020060002222227` | Payout fails with a `insufficient_funds` code. |
| `HR5624020060130040130` | Payout fails with a `debit_not_authorized` code. |
| `HR0724020060130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Cyprus

| IBAN | Behavior |
| --- | --- |
| `CY17002001280000001200527600` | Payout succeeds. |
| `CY82002001280130010130010130` | Payout fails with a `no_account` code. |
| `CY68002001280130020130020130` | Payout fails with an `account_closed` code. |
| `CY54002001280130030130030130` | Payout fails with a `insufficient_funds` code. |
| `CY40002001280130040130040130` | Payout fails with a `debit_not_authorized` code. |
| `CY26002001280130050130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Czech Republic

| IBAN | Behavior |
| --- | --- |
| `CZ6508000000192000145399` | Payout succeeds. |
| `CZ7608000000190130010130` | Payout fails with a `no_account` code. |
| `CZ2708000000190130020130` | Payout fails with an `account_closed` code. |
| `CZ7508000000190130030130` | Payout fails with a `insufficient_funds` code. |
| `CZ2608000000190130040130` | Payout fails with a `debit_not_authorized` code. |
| `CZ7408000000190130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Denmark

| IBAN | Behavior |
| --- | --- |
| `DK5000400440116243` | Payout succeeds. |
| `DK8003450003179681` | Payout fails with a `no_account` code. |
| `DK4000400130020130` | Payout fails with an `account_closed` code. |
| `DK8800400130030130` | Payout fails with a `insufficient_funds` code. |
| `DK3900400130040130` | Payout fails with a `debit_not_authorized` code. |
| `DK8700400130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Dominican Republic

| Bank code | Branch code | Account number | Behavior |
| --- | --- | --- | --- |
| `999` | `001` | `000123456789` | Payout succeeds. |
| `999` | `001` | `001111111116` | Payout fails with a `no_account` code. |
| `999` | `001` | `001111111113` | Payout fails with an `account_closed` code. |
| `999` | `001` | `002222222227` | Payout fails with an `insufficient_funds` code. |
| `999` | `001` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `999` | `001` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Ecuador

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `AAAAECE1XXX` | `000123456789` | Payout succeeds. |
| `AAAAECE1XXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAECE1XXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAECE1XXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAECE1XXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAECE1XXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Egypt

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAEGCCXXX` | `EG800002000156789012345180002` | Payout succeeds. |
| `AAAAEGCCXXX` | `EG020002000100000000000123101` | Payout fails with a `no_account` code. |
| `AAAAEGCCXXX` | `EG720002000100000000000123102` | Payout fails with an `account_closed` code. |
| `AAAAEGCCXXX` | `EG450002000100000000000123103` | Payout fails with an `insufficient_funds` code. |
| `AAAAEGCCXXX` | `EG180002000100000000000123104` | Payout fails with a `debit_not_authorized` code. |
| `AAAAEGCCXXX` | `EG880002000100000000000123105` | Payout fails with an `invalid_currency` code. |

#### Recipient country - El Salvador

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAASVS1XXX` | `SV44BCIE12345678901234567890` | Payout succeeds. |
| `AAAASVS1XXX` | `SV59BCIE01300101300101300101` | Payout fails with a `no_account` code. |
| `AAAASVS1XXX` | `SV46BCIE01300201300201300201` | Payout fails with an `account_closed` code. |
| `AAAASVS1XXX` | `SV33BCIE01300301300301300301` | Payout fails with a `insufficient_funds` code. |
| `AAAASVS1XXX` | `SV20BCIE01300401300401300401` | Payout fails with a `debit_not_authorized` code. |
| `AAAASVS1XXX` | `SV07BCIE01300501300501300501` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Estonia

| IBAN | Behavior |
| --- | --- |
| `EE382200221020145685` | Payout succeeds. |
| `EE762200221020145680` | Payout fails with a `no_account` code. |
| `EE532200013002013002` | Payout fails with an `account_closed` code. |
| `EE672200000002222227` | Payout fails with a `insufficient_funds` code. |
| `EE932200013004013004` | Payout fails with a `debit_not_authorized` code. |
| `EE162200013005013005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Ethiopia

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `AAAAETETXXX` | `0000000012345` | Payout succeeds. |
| `AAAAETETXXX` | `0011111111112` | Payout fails with a `no_account` code. |
| `AAAAETETXXX` | `0022222222223` | Payout fails with an `account_closed` code. |
| `AAAAETETXXX` | `0033333333334` | Payout fails with a `insufficient_funds` code. |
| `AAAAETETXXX` | `0044444444445` | Payout fails with a `debit_not_authorized` code. |
| `AAAAETETXXX` | `0055555555556` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Finland

| IBAN | Behavior |
| --- | --- |
| `FI2112345600000785` | Payout succeeds. |
| `FI9112345600000786` | Payout fails with a `no_account` code. |
| `FI1012345601300201` | Payout fails with an `account_closed` code. |
| `FI6712345602222227` | Payout fails with a `insufficient_funds` code. |
| `FI4212345601300401` | Payout fails with a `debit_not_authorized` code. |
| `FI5812345601300501` | Payout fails with an `invalid_currency` code. |

#### Recipient country - France

| IBAN | Behavior |
| --- | --- |
| `FR1420041010050500013M02606` | Payout succeeds. |
| `FR8420041010050500013M02607` | Payout fails with a `no_account` code. |
| `FR2720041010050130020130020` | Payout fails with an `account_closed` code. |
| `FR9720041010050000002222227` | Payout fails with a `insufficient_funds` code. |
| `FR3920041010050130040130040` | Payout fails with a `debit_not_authorized` code. |
| `FR4520041010050130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Gabon

Use these details for payouts in XAF.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `AAAAGAGAXXX` | `00001234567890123000001` | Payout succeeds. |
| `AAAAGAGAXXX` | `00001234567890123000002` | Payout fails with a `no_account` code. |
| `AAAAGAGAXXX` | `00001234567890123000003` | Payout fails with an `account_closed` code. |
| `AAAAGAGAXXX` | `00001234567890123000004` | Payout fails with a `insufficient_funds` code. |
| `AAAAGAGAXXX` | `00001234567890123000005` | Payout fails with a `debit_not_authorized` code. |
| `AAAAGAGAXXX` | `00001234567890123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Gambia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAGMGMXYZ` | `000123000456000789` | Payout succeeds. |
| `AAAAGMGMXYZ` | `001000111000111116` | Payout fails with a `no_account` code. |
| `AAAAGMGMXYZ` | `001000111000111113` | Payout fails with an `account_closed` code. |
| `AAAAGMGMXYZ` | `002000222000222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAGMGMXYZ` | `003000333000333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAGMGMXYZ` | `004000444000444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Germany

| IBAN | Behavior |
| --- | --- |
| `DE89370400440532013000` | Payout succeeds. |
| `DE97370400440130010130` | Payout fails with a `no_account` code. |
| `DE48370400440130020130` | Payout fails with an `account_closed` code. |
| `DE96370400440130030130` | Payout fails with a `insufficient_funds` code. |
| `DE47370400440130040130` | Payout fails with a `debit_not_authorized` code. |
| `DE95370400440130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Ghana

Use these details for wire payouts in GHS.

| Sort code | Account number | Behavior |
| --- | --- | --- |
| `022112` | `000000170001` | Payout succeeds. |
| `022112` | `000000170002` | Payout fails with a `no_account` code. |
| `022112` | `000000170003` | Payout fails with an `account_closed` code. |
| `022112` | `000000170004` | Payout fails with a `insufficient_funds` code. |
| `022112` | `000000170005` | Payout fails with a `debit_not_authorized` code. |
| `022112` | `000000170006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Greece

| IBAN | Behavior |
| --- | --- |
| `GR1601101250000000012300695` | Payout succeeds. |
| `GR3301101250130010130010130` | Payout fails with a `no_account` code. |
| `GR1901101250130020130020130` | Payout fails with an `account_closed` code. |
| `GR0501101250130030130030130` | Payout fails with a `insufficient_funds` code. |
| `GR8801101250130040130040130` | Payout fails with a `debit_not_authorized` code. |
| `GR7401101250130050130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Guatemala

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAGTGCXYZ` | `GT82TRAJ01020000001210029690` | Payout succeeds. |
| `AAAAGTGCXYZ` | `GT49TRAJ01000000000000123121` | Payout fails with a `no_account` code. |
| `AAAAGTGCXYZ` | `GT22TRAJ01000000000000123122` | Payout fails with an `account_closed` code. |
| `AAAAGTGCXYZ` | `GT92TRAJ01000000000000123123` | Payout fails with a `insufficient_funds` code. |
| `AAAAGTGCXYZ` | `GT65TRAJ01000000000000123124` | Payout fails with a `debit_not_authorized` code. |
| `AAAAGTGCXYZ` | `GT38TRAJ01000000000000123125` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Guyana

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `AAAAGYGGXYZ` | `00000000` | `000123456789` | Payout succeeds. |
| `AAAAGYGGXYZ` | `00000000` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAGYGGXYZ` | `00000000` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAGYGGXYZ` | `00000000` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAGYGGXYZ` | `00000000` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAGYGGXYZ` | `00000000` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Honduras

Use these details for payouts in HNL.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `BCCHHTTEXXX` | `006789000001` | Payout succeeds. |
| `BCCHHTTEXXX` | `006789000002` | Payout fails with a `no_account` code. |
| `BCCHHTTEXXX` | `006789000003` | Payout fails with an `account_closed` code. |
| `BCCHHTTEXXX` | `006789000004` | Payout fails with a `insufficient_funds` code. |
| `BCCHHTTEXXX` | `006789000005` | Payout fails with a `debit_not_authorized` code. |
| `BCCHHTTEXXX` | `006789000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Hong Kong

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `110` | `000` | `000123-456` | Payout succeeds. |
| `110` | `000` | `111111-116` | Payout fails with a `no_account` code. |
| `110` | `000` | `111111-113` | Payout fails with an `account_closed` code. |
| `110` | `000` | `222222-227` | Payout fails with a `insufficient_funds` code. |
| `110` | `000` | `333333-335` | Payout fails with a `debit_not_authorized` code. |
| `110` | `000` | `444444-440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Hungary

| IBAN | Behavior |
| --- | --- |
| `HU42117730161111101800000000` | Payout succeeds. |
| `HU38117730101300101300101300` | Payout fails with a `no_account` code. |
| `HU92117730101300201300201300` | Payout fails with an `account_closed` code. |
| `HU49117730101300301300301300` | Payout fails with a `insufficient_funds` code. |
| `HU06117730101300401300401300` | Payout fails with a `debit_not_authorized` code. |
| `HU60117730101300501300501300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Iceland

| IBAN | Behavior |
| --- | --- |
| `IS140159260076545510730339` | Payout succeeds. |
| `IS210159260130010130010130` | Payout fails with a `no_account` code. |
| `IS070159260130020130020130` | Payout fails with an `account_closed` code. |
| `IS900159260130030130030130` | Payout fails with a `insufficient_funds` code. |
| `IS760159260130040130040130` | Payout fails with a `debit_not_authorized` code. |
| `IS620159260130050130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - India

| Routing number | Account | Behavior |
| --- | --- | --- |
| `HDFC0000261` | `000123456789` | Payout succeeds. |
| `HDFC0000261` | `001111111116` | Payout fails with a `no_account` code. |
| `HDFC0000261` | `001111111113` | Payout fails with an `account_closed` code. |
| `HDFC0000261` | `002222222227` | Payout fails with an `insufficient_funds` code. |
| `HDFC0000261` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `HDFC0000261` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Indonesia

| Routing number | Account | Behavior |
| --- | --- | --- |
| `000` | `000123456789` | Payout succeeds. |
| `000` | `001111111116` | Payout fails with a `no_account` code. |
| `000` | `001111111113` | Payout fails with an `account_closed` code. |
| `000` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `000` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `000` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Ireland

| IBAN | Behavior |
| --- | --- |
| `IE29AIBK93115212345678` | Payout succeeds. |
| `IE02AIBK93115212345679` | Payout fails with a `no_account` code. |
| `IE50AIBK93115201300201` | Payout fails with an `account_closed` code. |
| `IE10AIBK93115202222227` | Payout fails with a `insufficient_funds` code. |
| `IE82AIBK93115201300401` | Payout fails with a `debit_not_authorized` code. |
| `IE98AIBK93115201300501` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Israel

| IBAN | Behavior |
| --- | --- |
| `IL620108000000099999999` | Payout succeeds. |
| `IL090108000130010130010` | Payout fails with a `no_account` code. |
| `IL150108000130020130020` | Payout fails with an `account_closed` code. |
| `IL210108000130030130030` | Payout fails with a `insufficient_funds` code. |
| `IL270108000130040130040` | Payout fails with a `debit_not_authorized` code. |
| `IL330108000130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Italy

| IBAN | Behavior |
| --- | --- |
| `IT40S0542811101000000123456` | Payout succeeds. |
| `IT60X0542811101000000123456` | Payout fails with a `no_account` code. |
| `IT47X0542811101013002013002` | Payout fails with an `account_closed` code. |
| `IT67X0542811101013003013003` | Payout fails with a `insufficient_funds` code. |
| `IT87X0542811101013004013004` | Payout fails with a `debit_not_authorized` code. |
| `IT10X0542811101013005013005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Jamaica

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `111` | `00000` | `000123456789` | Payout succeeds. |
| `111` | `00000` | `001111111116` | Payout fails with a `no_account` code. |
| `111` | `00000` | `001111111113` | Payout fails with an `account_closed` code. |
| `111` | `00000` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `111` | `00000` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `111` | `00000` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Japan

| Bank code | Branch code | Account number | Behavior |
| --- | --- | --- | --- |
| `1100` | `000` | `0001234` | Payout succeeds. |
| `1100` | `000` | `1111116` | Payout fails with a `no_account` code. |
| `1100` | `000` | `1111113` | Payout fails with an `account_closed` code. |
| `1100` | `000` | `2222227` | Payout fails with an `insufficient_funds` code. |
| `1100` | `000` | `3333335` | Payout fails with a `debit_not_authorized` code. |
| `1100` | `000` | `4444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Jordan

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAJOJOXXX` | `JO32ABCJ0010123456789012345678` | Payout succeeds. |
| `AAAAJOJOXXX` | `JO94CBJO0010000000000131000302` | Payout fails with a `no_account` code. |
| `AAAAJOJOXXX` | `JO67CBJO0010000000000131000303` | Payout fails with an `account_closed` code. |
| `AAAAJOJOXXX` | `JO60CBJO0010000000000131001302` | Payout fails with a `insufficient_funds` code. |
| `AAAAJOJOXXX` | `JO24CBJO0010000000000131000301` | Payout fails with a `debit_not_authorized` code. |
| `AAAAJOJOXXX` | `JO51CBJO0010000000000131000300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Kenya

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `TESTKENAXXX` | `000123456789` | Payout succeeds. |
| `TESTKENAXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `TESTKENAXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `TESTKENAXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `TESTKENAXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `TESTKENAXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Kuwait

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAKWKWXYZ` | `KW81CBKU0000000000001234560101` | Payout succeeds. |
| `AAAAKWKWXYZ` | `KW47CBKU1330011330011330011330` | Payout fails with a `no_account` code. |
| `AAAAKWKWXYZ` | `KW08CBKU1330021330021330021330` | Payout fails with an `account_closed` code. |
| `AAAAKWKWXYZ` | `KW66CBKU1330031330031330031330` | Payout fails with a `insufficient_funds` code. |
| `AAAAKWKWXYZ` | `KW27CBKU1330041330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `AAAAKWKWXYZ` | `KW85CBKU1330051330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Laos

Use these details for wire payouts in LAK.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAALALAXXX` | `000123456789` | Payout succeeds. |
| `AAAALALAXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAALALAXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAALALAXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAALALAXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAALALAXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Latvia

| IBAN | Behavior |
| --- | --- |
| `LV37HABA1230011230011` | Payout succeeds. |
| `LV43HABA1230021230021` | Payout fails with a `no_account` code. |
| `LV49HABA1230031230031` | Payout fails with an `account_closed` code. |
| `LV55HABA1230041230041` | Payout fails with an `insufficient_funds` code. |
| `LV61HABA1230051230051` | Payout fails with a `debit_not_authorized` code. |
| `LV67HABA1230061230061` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Liechtenstein

| IBAN | Behavior |
| --- | --- |
| `LI0508800636123378777` | Payout succeeds. |
| `LI1208800143823175626` | Payout fails with a `no_account` code. |
| `LI1008800013002013002` | Payout fails with an `account_closed` code. |
| `LI2408800000002222227` | Payout fails with a `insufficient_funds` code. |
| `LI5008800013004013004` | Payout fails with a `debit_not_authorized` code. |
| `LI7008800013005013005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Lithuania

| IBAN | Behavior |
| --- | --- |
| `LT121000011101001000` | Payout succeeds. |
| `LT821000011101001001` | Payout fails with a `no_account` code. |
| `LT561000001300201300` | Payout fails with an `account_closed` code. |
| `LT591000000002222227` | Payout fails with a `insufficient_funds` code. |
| `LT461000001300401300` | Payout fails with a `debit_not_authorized` code. |
| `LT411000001300501300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Luxembourg

| IBAN | Behavior |
| --- | --- |
| `LU280019400644750000` | Payout succeeds. |
| `LU980019400644750001` | Payout fails with a `no_account` code. |
| `LU200010130020130020` | Payout fails with an `account_closed` code. |
| `LU900010000002222227` | Payout fails with a `insufficient_funds` code. |
| `LU320010130040130040` | Payout fails with a `debit_not_authorized` code. |
| `LU380010130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Macao

Use these details for payouts in MOP.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMOMXXXX` | `0000000001234567897` | Payout succeeds. |
| `AAAAMOMXXXX` | `0000000111111111117` | Payout fails with a `no_account` code. |
| `AAAAMOMXXXX` | `0000000111111111133` | Payout fails with an `account_closed` code. |
| `AAAAMOMXXXX` | `0000000222222222224` | Payout fails with a `insufficient_funds` code. |
| `AAAAMOMXXXX` | `0000000333333333331` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMOMXXXX` | `0000000444444444448` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Madagascar

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAMGMGXXX` | `MG4800005000011234567890123` | Payout succeeds. |
| `AAAAMGMGXXX` | `MG0200005000011330011330011` | Payout fails with a `no_account` code. |
| `AAAAMGMGXXX` | `MG0800005000011330021330021` | Payout fails with an `account_closed` code. |
| `AAAAMGMGXXX` | `MG1400005000011330031330031` | Payout fails with a `insufficient_funds` code. |
| `AAAAMGMGXXX` | `MG2000005000011330041330041` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMGMGXXX` | `MG2600005000011330051330051` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Malaysia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `TESTMYKLXXX` | `000123456000` | Payout succeeds. |
| `TESTMYKLXXX` | `111111111116` | Payout fails with a `no_account` code. |
| `TESTMYKLXXX` | `111111111113` | Payout fails with an `account_closed` code. |
| `TESTMYKLXXX` | `222222222227` | Payout fails with a `insufficient_funds` code. |
| `TESTMYKLXXX` | `333333333335` | Payout fails with a `debit_not_authorized` code. |
| `TESTMYKLXXX` | `444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Malta

| IBAN | Behavior |
| --- | --- |
| `MT84MALT011000012345MTLCAST001S` | Payout succeeds. |
| `MT41MALT01100013001013001013001` | Payout fails with a `no_account` code. |
| `MT69MALT01100013002013002013002` | Payout fails with an `account_closed` code. |
| `MT97MALT01100013003013003013003` | Payout fails with a `insufficient_funds` code. |
| `MT28MALT01100013004013004013004` | Payout fails with a `debit_not_authorized` code. |
| `MT56MALT01100013005013005013005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Mauritius

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMUMUXYZ` | `MU84BOMM0101000000000133001MUR` | Payout succeeds. |
| `AAAAMUMUXYZ` | `MU34BOMM0101000000000133002MUR` | Payout fails with a `no_account` code. |
| `AAAAMUMUXYZ` | `MU81BOMM0101000000000133003MUR` | Payout fails with an `account_closed` code. |
| `AAAAMUMUXYZ` | `MU31BOMM0101000000000133004MUR` | Payout fails with a `insufficient_funds` code. |
| `AAAAMUMUXYZ` | `MU78BOMM0101000000000133005MUR` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMUMUXYZ` | `MU28BOMM0101000000000133006MUR` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Mexico

| Account number | Behavior |
| --- | --- |
| `012001123456789014` | Payout succeeds. |
| `012001222222222224` | Payout fails with a `no_account` code. |
| `012003987654321094` | Payout fails with an `account_closed` code. |
| `012456777777777777` | Payout fails with a `insufficient_funds` code. |
| `012999202312010012` | Payout fails with a `debit_not_authorized` code. |
| `012123555555555556` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Moldova

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMDMDXXX` | `MD07AG123456789012345678` | Payout succeeds. |
| `AAAAMDMDXXX` | `MD26BE133001133001133001` | Payout fails with a `no_account` code. |
| `AAAAMDMDXXX` | `MD54BE133002133002133002` | Payout fails with an `account_closed` code. |
| `AAAAMDMDXXX` | `MD82BE133003133003133003` | Payout fails with a `insufficient_funds` code. |
| `AAAAMDMDXXX` | `MD13BE133004133004133004` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMDMDXXX` | `MD41BE133005133005133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Monaco

| IBAN | Behavior |
| --- | --- |
| `MC5810096180790123456789085` | Payout succeeds. |
| `MC2912448610881330011330011` | Payout fails with a `no_account` code. |
| `MC3512448610881330021330021` | Payout fails with an `account_closed` code. |
| `MC4112448610881330031330031` | Payout fails with an `insufficient_funds` code. |
| `MC4712448610881330041330041` | Payout fails with a `debit_not_authorized` code. |
| `MC5312448610881330051330051` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Mongolia

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `AAAAMNUBXXX` | `0002222001` | Payout succeeds. |
| `AAAAMNUBXXX` | `0002222002` | Payout fails with a `no_account` code. |
| `AAAAMNUBXXX` | `0002222003` | Payout fails with an `account_closed` code. |
| `AAAAMNUBXXX` | `0002222004` | Payout fails with a `insufficient_funds` code. |
| `AAAAMNUBXXX` | `0002222005` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMNUBXXX` | `0002222006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Morocco

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAMAMAXXX` | `MA64011519000001205000534921` | Payout succeeds. |
| `AAAAMAMAXXX` | `MA87005133001133001133001133` | Payout fails with a `no_account` code. |
| `AAAAMAMAXXX` | `MA54005133002133002133002133` | Payout fails with an `account_closed` code. |
| `AAAAMAMAXXX` | `MA21005133003133003133003133` | Payout fails with a `insufficient_funds` code. |
| `AAAAMAMAXXX` | `MA85005133004133004133004133` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMAMAXXX` | `MA52005133005133005133005133` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Mozambique

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMZMXXXX` | `001234567890123456789` | Payout succeeds. |
| `AAAAMZMXXXX` | `000000111111111111116` | Payout fails with a `no_account` code. |
| `AAAAMZMXXXX` | `000000111111111111113` | Payout fails with an `account_closed` code. |
| `AAAAMZMXXXX` | `000000222222222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAMZMXXXX` | `000000333333333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMZMXXXX` | `000000444444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Namibia

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `AAAANANXXYZ` | `000123456789` | Payout succeeds. |
| `AAAANANXXYZ` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAANANXXYZ` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAANANXXYZ` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAANANXXYZ` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAANANXXYZ` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Netherlands

| IBAN | Behavior |
| --- | --- |
| `NL39RABO0300065264` | Payout succeeds. |
| `NL91ABNA0417164300` | Payout fails with a `no_account` code. |
| `NL10RABO0130020130` | Payout fails with an `account_closed` code. |
| `NL03RABO1330011330` | Payout fails with a `insufficient_funds` code. |
| `NL09RABO0130040130` | Payout fails with a `debit_not_authorized` code. |
| `NL57RABO0130050130` | Payout fails with an `invalid_currency` code. |

#### Recipient country - New Zealand

| Account number | Behavior |
| --- | --- |
| `1100000000000010` | Payout succeeds. |
| `1100001111111016` | Payout fails with a `no_account` code. |
| `1100001111111013` | Payout fails with an `account_closed` code. |
| `1100002222222027` | Payout fails with a `insufficient_funds` code. |
| `1100003333333035` | Payout fails with a `debit_not_authorized` code. |
| `1100004444444040` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Nicaragua

Use these details for payouts in NIO.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `BBBONXXX` | `0012340001` | Payout succeeds. |
| `BBBONXXX` | `0012340002` | Payout fails with a `no_account` code. |
| `BBBONXXX` | `0012340003` | Payout fails with an `account_closed` code. |
| `BBBONXXX` | `0012340004` | Payout fails with a `insufficient_funds` code. |
| `BBBONXXX` | `0012340005` | Payout fails with a `debit_not_authorized` code. |
| `BBBONXXX` | `0012340006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Nigeria

Use these details for wire payouts in NGN.

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAANGLAXXX` | `0000170001` | Payout succeeds. |
| `AAAANGLAXXX` | `0000170002` | Payout fails with a `no_account` code. |
| `AAAANGLAXXX` | `0000170003` | Payout fails with an `account_closed` code. |
| `AAAANGLAXXX` | `0000170004` | Payout fails with a `insufficient_funds` code. |
| `AAAANGLAXXX` | `0000170005` | Payout fails with a `debit_not_authorized` code. |
| `AAAANGLAXXX` | `0000170006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - North Macedonia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAMK2XXXX` | `MK49250120000058907` | Payout succeeds. |
| `AAAAMK2XXXX` | `MK61320133001133001` | Payout fails with a `no_account` code. |
| `AAAAMK2XXXX` | `MK81320133002133002` | Payout fails with an `account_closed` code. |
| `AAAAMK2XXXX` | `MK04320133003133003` | Payout fails with a `insufficient_funds` code. |
| `AAAAMK2XXXX` | `MK24320133004133004` | Payout fails with a `debit_not_authorized` code. |
| `AAAAMK2XXXX` | `MK44320133005133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Norway

| IBAN | Behavior |
| --- | --- |
| `NO9386011117947` | Payout succeeds. |
| `NO6686011117948` | Payout fails with a `no_account` code. |
| `NO9286010130020` | Payout fails with an `account_closed` code. |
| `NO2631081330011` | Payout fails with a `insufficient_funds` code. |
| `NO3786010130040` | Payout fails with a `debit_not_authorized` code. |
| `NO5886010130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Oman

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAOMOMXXX` | `000123456789` | Payout succeeds. |
| `AAAAOMOMXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAOMOMXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAOMOMXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAOMOMXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAOMOMXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Pakistan

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAPKKAXXX` | `PK36SCBL0000001123456702` | Payout succeeds. |
| `AAAAPKKAXXX` | `PK66SCBL0000000000123121` | Payout fails with a `no_account` code. |
| `AAAAPKKAXXX` | `PK39SCBL0000000000123122` | Payout fails with an `account_closed` code. |
| `AAAAPKKAXXX` | `PK12SCBL0000000000123123` | Payout fails with an `insufficient_funds` code. |
| `AAAAPKKAXXX` | `PK82SCBL0000000000123124` | Payout fails with a `debit_not_authorized` code. |
| `AAAAPKKAXXX` | `PK55SCBL0000000000123125` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Panama

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAAPAPAXXX` | `000123456789` | Payout succeeds. |
| `AAAAPAPAXXX` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAAPAPAXXX` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAAPAPAXXX` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAAPAPAXXX` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAAPAPAXXX` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Paraguay

Use these details for local bank payouts in PYG.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `0` | `0567890123000001` | Payout succeeds. |
| `0` | `0567890123000002` | Payout fails with a `no_account` code. |
| `0` | `0567890123000003` | Payout fails with an `account_closed` code. |
| `0` | `0567890123000004` | Payout fails with a `insufficient_funds` code. |
| `0` | `0567890123000005` | Payout fails with a `debit_not_authorized` code. |
| `0` | `0567890123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Peru

| Account number | Behavior |
| --- | --- |
| `99934500012345670024` | Payout succeeds. |
| `99934500012345670122` | Payout fails with a `no_account` code. |
| `99934500012345670220` | Payout fails with an `account_closed` code. |
| `99934500012345670328` | Payout fails with a `insufficient_funds` code. |
| `99934500012345670426` | Payout fails with a `debit_not_authorized` code. |
| `99934500012345670523` | Payout fails with an `invalid_currency` code. |

#### Recipient country - The Philippines

| SWIFT / BIC code | Account | Behavior |
| --- | --- | --- |
| `BCDEFGHI123` | `01567890123456789` | Payout succeeds. |
| `BCDEFGHI123` | `45111111111111116` | Payout fails with a `no_account` code. |
| `BCDEFGHI123` | `45111111111111113` | Payout fails with an `account_closed` code. |
| `BCDEFGHI123` | `45222222222222227` | Payout fails with a `insufficient_funds` code. |
| `BCDEFGHI123` | `45333333333333335` | Payout fails with a `debit_not_authorized` code. |
| `BCDEFGHI123` | `45444444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Poland

| IBAN | Behavior |
| --- | --- |
| `PL42167010431330001330001330` | Payout succeeds. |
| `PL28167010431330011330011330` | Payout fails with a `no_account` code. |
| `PL14167010431330021330021330` | Payout fails with an `account_closed` code. |
| `PL97167010431330031330031330` | Payout fails with a `insufficient_funds` code. |
| `PL83167010431330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `PL69167010431330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Portugal

| IBAN | Behavior |
| --- | --- |
| `PT03003203471330001330001` | Payout succeeds. |
| `PT09003203471330011330011` | Payout fails with a `no_account` code. |
| `PT15003203471330021330021` | Payout fails with an `account_closed` code. |
| `PT21003203471330031330031` | Payout fails with a `insufficient_funds` code. |
| `PT27003203471330041330041` | Payout fails with a `debit_not_authorized` code. |
| `PT33003203471330051330051` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Qatar

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAAQAQAXXX` | `QA87CITI123456789012345678901` | Payout succeeds. |
| `AAAAQAQAXXX` | `QA13BNPA133001133001133001133` | Payout fails with a `no_account` code. |
| `AAAAQAQAXXX` | `QA77BNPA133002133002133002133` | Payout fails with an `account_closed` code. |
| `AAAAQAQAXXX` | `QA44BNPA133003133003133003133` | Payout fails with a `insufficient_funds` code. |
| `AAAAQAQAXXX` | `QA11BNPA133004133004133004133` | Payout fails with a `debit_not_authorized` code. |
| `AAAAQAQAXXX` | `QA75BNPA133005133005133005133` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Romania

| IBAN | Behavior |
| --- | --- |
| `RO15BACX1330001330001330` | Payout succeeds. |
| `RO98BACX1330011330011330` | Payout fails with a `no_account` code. |
| `RO84BACX1330021330021330` | Payout fails with an `account_closed` code. |
| `RO70BACX1330031330031330` | Payout fails with a `insufficient_funds` code. |
| `RO56BACX1330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `RO42BACX1330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Rwanda

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAARWRWXXX` | `000123456789` | Payout succeeds. |
| `AAAARWRWXXX` | `111111111116` | Payout fails with a `no_account` code. |
| `AAAARWRWXXX` | `111111111113` | Payout fails with an `account_closed` code. |
| `AAAARWRWXXX` | `222222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAARWRWXXX` | `333333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAARWRWXXX` | `444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Saint Lucia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAALCLCXYZ` | `000123456789` | Payout succeeds. |
| `AAAALCLCXYZ` | `001111111116` | Payout fails with a `no_account` code. |
| `AAAALCLCXYZ` | `001111111113` | Payout fails with an `account_closed` code. |
| `AAAALCLCXYZ` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAALCLCXYZ` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAALCLCXYZ` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - San Marino

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `AAAASMSMXXX` | `SM82X0326209800000000000001` | Payout succeeds. |
| `AAAASMSMXXX` | `SM55X0326209800000000000002` | Payout fails with a `no_account` code. |
| `AAAASMSMXXX` | `SM28X0326209800000000000003` | Payout fails with an `account_closed` code. |
| `AAAASMSMXXX` | `SM98X0326209800000000000004` | Payout fails with an `insufficient_funds` code. |
| `AAAASMSMXXX` | `SM71X0326209800000000000005` | Payout fails with a `debit_not_authorized` code. |
| `AAAASMSMXXX` | `SM44X0326209800000000000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Senegal

| IBAN | Behavior |
| --- | --- |
| `SN08SN0100152000048500003035` | Payout succeeds. |
| `SN44SN0100130010130010130010` | Payout fails with a `no_account` code. |
| `SN33SN0100130020130020130020` | Payout fails with an `account_closed` code. |
| `SN22SN0100130030130030130030` | Payout fails with a `insufficient_funds` code. |
| `SN11SN0100130040130040130040` | Payout fails with a `debit_not_authorized` code. |
| `SN97SN0100130050130050130050` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Serbia

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `TESTSERBXXX` | `RS35105008123123123173` | Payout succeeds. |
| `TESTSERBXXX` | `RS36105013001013001013` | Payout fails with a `no_account` code. |
| `TESTSERBXXX` | `RS54105013002013002013` | Payout fails with an `account_closed` code. |
| `TESTSERBXXX` | `RS72105013003013003013` | Payout fails with a `insufficient_funds` code. |
| `TESTSERBXXX` | `RS90105013004013004013` | Payout fails with a `debit_not_authorized` code. |
| `TESTSERBXXX` | `RS11105013005013005013` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Singapore

| Bank code | Branch code | Account number | Behavior |
| --- | --- | --- | --- |
| `1100` | `000` | `000123456` | Payout succeeds. |
| `1100` | `000` | `111111116` | Payout fails with a `no_account` code. |
| `1100` | `000` | `111111113` | Payout fails with an `account_closed` code. |
| `1100` | `000` | `222222227` | Payout fails with a `insufficient_funds` code. |
| `1100` | `000` | `333333335` | Payout fails with a `debit_not_authorized` code. |
| `1100` | `000` | `444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Slovakia

| IBAN | Behavior |
| --- | --- |
| `SK6383501330001330001330` | Payout succeeds. |
| `SK4983501330011330011330` | Payout fails with a `no_account` code. |
| `SK3583501330021330021330` | Payout fails with an `account_closed` code. |
| `SK2183501330031330031330` | Payout fails with a `insufficient_funds` code. |
| `SK0783501330041330041330` | Payout fails with a `debit_not_authorized` code. |
| `SK9083501330051330051330` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Slovenia

| IBAN | Behavior |
| --- | --- |
| `SI15290000000133000` | Payout succeeds. |
| `SI85290000000133001` | Payout fails with a `no_account` code. |
| `SI58290000000133002` | Payout fails with an `account_closed` code. |
| `SI31290000000133003` | Payout fails with a `insufficient_funds` code. |
| `SI04290000000133004` | Payout fails with a `debit_not_authorized` code. |
| `SI74290000000133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - South Africa

| SWIFT / BIC code | IBAN | Behavior |
| --- | --- | --- |
| `ZAZAZAZAXXX` | `000001234` | Payout succeeds. |
| `ZAZAZAZAXXX` | `000011116` | Payout fails with a `no_account` code. |
| `ZAZAZAZAXXX` | `000011113` | Payout fails with an `account_closed` code. |
| `ZAZAZAZAXXX` | `000022227` | Payout fails with a `insufficient_funds` code. |
| `ZAZAZAZAXXX` | `000033335` | Payout fails with a `debit_not_authorized` code. |
| `ZAZAZAZAXXX` | `000044440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Spain

| IBAN | Behavior |
| --- | --- |
| `ES5720590700133000133000` | Payout succeeds. |
| `ES7720590700133001133001` | Payout fails with a `no_account` code. |
| `ES9720590700133002133002` | Payout fails with an `account_closed` code. |
| `ES2020590700133003133003` | Payout fails with a `insufficient_funds` code. |
| `ES4020590700133004133004` | Payout fails with a `debit_not_authorized` code. |
| `ES6020590700133005133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Sri Lanka

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `AAAALKLXXXX` | `7010999` | `0000012345` | Payout succeeds. |
| `AAAALKLXXXX` | `7010999` | `0011111112` | Payout fails with a `no_account` code. |
| `AAAALKLXXXX` | `7010999` | `0022222223` | Payout fails with an `account_closed` code. |
| `AAAALKLXXXX` | `7010999` | `0033333334` | Payout fails with a `insufficient_funds` code. |
| `AAAALKLXXXX` | `7010999` | `0044444445` | Payout fails with a `debit_not_authorized` code. |
| `AAAALKLXXXX` | `7010999` | `0055555556` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Sweden

| IBAN | Behavior |
| --- | --- |
| `SE3550000000054910000003` | Payout succeeds. |
| `SE0850000000054910000004` | Payout fails with a `no_account` code. |
| `SE6750001300201300201300` | Payout fails with an `account_closed` code. |
| `SE0550013300113300113300` | Payout fails with a `insufficient_funds` code. |
| `SE7850001300401300401300` | Payout fails with a `debit_not_authorized` code. |
| `SE3550001300501300501300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Switzerland

| IBAN | Behavior |
| --- | --- |
| `CH7308827000000133000` | Payout succeeds. |
| `CH4608827000000133001` | Payout fails with a `no_account` code. |
| `CH1908827000000133002` | Payout fails with an `account_closed` code. |
| `CH8908827000000133003` | Payout fails with a `insufficient_funds` code. |
| `CH6208827000000133004` | Payout fails with a `debit_not_authorized` code. |
| `CH3508827000000133005` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Taiwan

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAATWTXXXX` | `0001234567` | Payout succeeds. |
| `AAAATWTXXXX` | `1111111116` | Payout fails with a `no_account` code. |
| `AAAATWTXXXX` | `1111111113` | Payout fails with an `account_closed` code. |
| `AAAATWTXXXX` | `2222222227` | Payout fails with a `insufficient_funds` code. |
| `AAAATWTXXXX` | `3333333335` | Payout fails with a `debit_not_authorized` code. |
| `AAAATWTXXXX` | `4444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Tanzania

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAATZTXXXX` | `0000123456789` | Payout succeeds. |
| `AAAATZTXXXX` | `1111111111166` | Payout fails with a `no_account` code. |
| `AAAATZTXXXX` | `111111111133` | Payout fails with an `account_closed` code. |
| `AAAATZTXXXX` | `2222222222278` | Payout fails with a `insufficient_funds` code. |
| `AAAATZTXXXX` | `33333333333569` | Payout fails with a `debit_not_authorized` code. |
| `AAAATZTXXXX` | `4444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Thailand

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `999` | `0001` | `000123456789` | Payout succeeds. |
| `999` | `0001` | `001111111116` | Payout fails with a `no_account` code. |
| `999` | `0001` | `001111111113` | Payout fails with an `account_closed` code. |
| `999` | `0001` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `999` | `0001` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `999` | `0001` | `004444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Trinidad and Tobago

| Routing number | Branch number | Account number | Behavior |
| --- | --- | --- | --- |
| `999` | `00001` | `00567890123456789` | Payout succeeds. |
| `999` | `00001` | `00111111111111116` | Payout fails with a `no_account` code. |
| `999` | `00001` | `00111111111111113` | Payout fails with an `account_closed` code. |
| `999` | `00001` | `00222222222222227` | Payout fails with a `insufficient_funds` code. |
| `999` | `00001` | `00333333333333335` | Payout fails with a `debit_not_authorized` code. |
| `999` | `00001` | `00444444444444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Tunisia

| IBAN | Behavior |
| --- | --- |
| `TN5904018104004942712345` | Payout succeeds. |
| `TN9604018013001013001013` | Payout fails with a `no_account` code. |
| `TN1704018013002013002013` | Payout fails with an `account_closed` code. |
| `TN3504018013003013003013` | Payout fails with a `insufficient_funds` code. |
| `TN5304018013004013004013` | Payout fails with a `debit_not_authorized` code. |
| `TN7104018013005013005013` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Turkey

| SWIFT / BIC code | Account number | Behavior |
| --- | --- | --- |
| `AAAATRISXXX` | `TR560020813300013300013300` | Payout succeeds. |
| `AAAATRISXXX` | `TR130020813300113300113300` | Payout fails with a `no_account` code. |
| `AAAATRISXXX` | `TR670020813300213300213300` | Payout fails with an `account_closed` code. |
| `AAAATRISXXX` | `TR240020813300313300313300` | Payout fails with a `insufficient_funds` code. |
| `AAAATRISXXX` | `TR780020813300413300413300` | Payout fails with a `debit_not_authorized` code. |
| `AAAATRISXXX` | `TR350020813300513300513300` | Payout fails with an `invalid_currency` code. |

#### Recipient country - United Arab Emirates

| IBAN | Behavior |
| --- | --- |
| `AE070331234567890123456` | Payout succeeds. |
| `AE620260000000000121111` | Payout fails with a `no_account` code. |
| `AE350260000000000121112` | Payout fails with an `account_closed` code. |
| `AE080260000000000121113` | Payout fails with a `insufficient_funds` code. |
| `AE780260000000000121114` | Payout fails with a `debit_not_authorized` code. |
| `AE510260000000000121115` | Payout fails with an `invalid_currency` code. |

#### Recipient country - United Kingdom

| Sort code | Account number | Behavior |
| --- | --- | --- |
| `108800` | `00012345` | Payout succeeds. |
| `108800` | `11111116` | Payout fails with a `no_account` code. |
| `108800` | `11111113` | Payout fails with an `account_closed` code. |
| `108800` | `22222227` | Payout fails with a `insufficient_funds` code. |
| `108800` | `33333335` | Payout fails with a `debit_not_authorized` code. |
| `108800` | `44444440` | Payout fails with an `invalid_currency` code. |

#### Recipient country - United States

| Routing number | Account number | Behavior |
| --- | --- | --- |
| `110000000` | `000123456789` | Creates a US bank account with local, instant, and wire outbound flows enabled (ACH, RTP, and Fedwire). `OutboundPayments` or `OutboundTransfers` to this account succeed, and PayoutIntents to this account succeed. Use the routing number listed here as the `fedwire_routing_number` to test wire payouts. |
| `110000000` | `000111111113` | `OutboundPayments` or `OutboundTransfers` to this account transition to `returned`. PayoutIntents to this account transition to `requires_action`, with `next_action.type` set to `handle_failure`. |
| `110000000` | `000111111112` | `OutboundPayments` or `OutboundTransfers` to this account transition to `failed`. PayoutIntents to this account transition to `requires_action`, with `next_action.type` set to `handle_failure`. |
| `110000000` | `000414141416` | Creates a US bank account that fails with an error code `blocked_payout_method`. |
| `110000000` | `007123456789` | Creates a US bank account with local and instant outbound flows enabled (ACH and RTP). `OutboundPayments` or `OutboundTransfers` to this account succeed, and PayoutIntents to this account succeed. |
| `110000000` | `000666666662` | Creates a US bank account with local and instant outbound flows enabled (ACH and RTP). `OutboundPayments` or `OutboundTransfers` to this account remain in `processing` state, and PayoutIntents to this account remain in `processing` state. |
| `110000000` | `000888888883` | Creates a US bank account that doesn’t support instant `OutboundPayments`. Instant `OutboundPayments` to this account fail with `delivery_option_not_supported`. This account also doesn’t support RTP, so PayoutIntents with `preferred_networks: ["rtp"]` to this account fail with `preferred_networks_not_available`. |

#### Recipient country - Uruguay

Use these details for payouts in UYU.

| Bank code | Account number | Behavior |
| --- | --- | --- |
| `999` | `000123000001` | Payout succeeds. |
| `999` | `000123000002` | Payout fails with a `no_account` code. |
| `999` | `000123000003` | Payout fails with an `account_closed` code. |
| `999` | `000123000004` | Payout fails with a `insufficient_funds` code. |
| `999` | `000123000005` | Payout fails with a `debit_not_authorized` code. |
| `999` | `000123000006` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Uzbekistan

| SWIFT / BIC code | Branch code | Account number | Behavior |
| --- | --- | --- | --- |
| `AAAAUZUZXXX` | `00000` | `99934500012345670024` | Payout succeeds. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670122` | Payout fails with a `no_account` code. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670220` | Payout fails with an `account_closed` code. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670328` | Payout fails with an `insufficient_funds` code. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670426` | Payout fails with a `debit_not_authorized` code. |
| `AAAAUZUZXXX` | `00000` | `99934500012345670523` | Payout fails with an `invalid_currency` code. |

#### Recipient country - Vietnam

| Routing number | Account number | Behavior |
| --- | --- | --- |
| `01101100` | `000123456789` | Payout succeeds. |
| `01101100` | `001111111116` | Payout fails with a `no_account` code. |
| `01101100` | `001111111113` | Payout fails with an `account_closed` code. |
| `01101100` | `002222222227` | Payout fails with a `insufficient_funds` code. |
| `01101100` | `003333333335` | Payout fails with a `debit_not_authorized` code. |
| `01101100` | `004444444440` | Payout fails with an `invalid_currency` code. |

### Test check signatures

Use the following test signature values in the `to.payout_method_options.check_send.signature` field to simulate different check send outcomes in your sandbox. In a sandbox, all other signature values result in an error.

| Signature | Behavior |
| --- | --- |
| `check_send_success` | OutboundPayment succeeds. |
| `check_send_expired` | OutboundPayment fails with failure reason `check_expired`. |
| `check_send_undeliverable` | OutboundPayment fails with failure reason `check_undeliverable`. |
