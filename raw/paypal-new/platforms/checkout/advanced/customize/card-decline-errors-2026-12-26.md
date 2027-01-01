<!-- Source URL: https://developer.paypal.com/platforms/checkout/advanced/customize/card-decline-errors.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Card decline errors
badges:
  - type: success
    text: ADVANCED
---

# Card decline errors (/platforms/checkout/advanced/customize/card-decline-errors)



Understand why a card payment gets declined by looking at the card decline values included in the Orders v2 API `processor_response` object for card transactions.

The following tables list possible AVS and CVV error response decline values and descriptions.

## AVS error response codes [#avs-error-response-codes]

#### Visa, Mastercard, Discover, American Express

| AVS code   | Meaning                                            | Matched details                              |
| ---------- | -------------------------------------------------- | -------------------------------------------- |
| `A`        | Address                                            | Address only (no ZIP code)                   |
| `B`        | International "A"                                  | Address only (no ZIP code)                   |
| `C`        | International "N"                                  | None. The transaction is declined.           |
| `D`        | International "X"                                  | Address and Postal Code                      |
| `E`        | Not allowed for MOTO (Internet/Phone) transactions | Not applicable. The transaction is declined. |
| `F`        | UK-specific "X"                                    | Address and Postal Code                      |
| `G`        | Global Unavailable                                 | Not applicable                               |
| `I`        | International Unavailable                          | Not applicable                               |
| `M`        | Address                                            | Address and Postal Code                      |
| `N`        | No                                                 | None. The transaction is declined.           |
| `P`        | Postal (International "Z")                         | Postal Code only (no Address)                |
| `R`        | Retry                                              | Not applicable                               |
| `S`        | Service not Supported                              | Not applicable                               |
| `U`        | Unavailable                                        | Not applicable                               |
| `W`        | Whole ZIP                                          | Nine-digit ZIP code (no Address)             |
| `X`        | Exact match                                        | Address and nine-digit ZIP code              |
| `Y`        | Yes                                                | Address and five-digit ZIP                   |
| `Z`        | ZIP                                                | Five-digit ZIP code (no Address)             |
| All others | Error                                              | Not applicable                               |

#### Maestro

| AVS code                                           | Meaning                                                                  | Matched details                    |
| -------------------------------------------------- | ------------------------------------------------------------------------ | ---------------------------------- |
| `0`                                                | All the address information matched.                                     | All information matched            |
| `1`                                                | None of the address information matched.                                 | None. The transaction is declined. |
| `2`                                                | Part of the address information matched.                                 | Partial                            |
| `3`                                                | The merchant did not provide AVS information. Not processed.             | Not applicable                     |
| `4`, `U`. Either a number or a letter is returned. | Address not checked, or acquirer had no response. Service not available. | Not applicable                     |
| `Null`                                             | No AVS response was obtained. Default value of field.                    | Not applicable                     |

## CVV error response codes [#cvv-error-response-codes]

#### Visa, Mastercard, Discover, American Express

| CVV2 code  | Meaning                                  | Matched details |
| ---------- | ---------------------------------------- | --------------- |
| `E`        | Error - Unrecognized or Unknown response | Not applicable  |
| `I`        | Invalid or Null                          | Not applicable  |
| `M`        | Match                                    | CVV2 / CSC      |
| `N`        | No match                                 | None            |
| `P`        | Not processed                            | Not applicable  |
| `S`        | Service not supported                    | Not applicable  |
| `U`        | Unknown - Issuer is not certified        | Not applicable  |
| `X`        | No response                              | Not applicable  |
| All others | Error                                    | Not applicable  |

#### Maestro

| CVV2 code                                          | Meaning                                                 | Matched details |
| -------------------------------------------------- | ------------------------------------------------------- | --------------- |
| `0`                                                | Matched                                                 | CVV2            |
| `1`                                                | No match                                                | None            |
| `2`                                                | The merchant has not implemented CVV2 code handling     | Not applicable  |
| `3`                                                | Merchant has indicated that CVV2 is not present on card | Not applicable  |
| `4`, `X`. Either a number or a letter is returned. | Service not available                                   | Not applicable  |
| All others                                         | Error                                                   | Not applicable  |

## See also [#see-also]

* [Orders v2 processor response object](/api/orders/v2#definition-processor_response)
* [Orders v2 error](/api/orders/v2/error-messages)
