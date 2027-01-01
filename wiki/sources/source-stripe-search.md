---
title: "Stripe — API Search query language and limitations"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/search"
raw_files:
  - "stripe-search-2026-11-07.md"
tags: [stripe, api-operations]
---

## Overview

The November 7, 2026 guide described how to retrieve objects through supported Search API methods, construct queries using resource-specific fields and operators, and account for indexing delays and other operational limits. It covered Charges, Customers, Invoices, PaymentIntents, Prices, Products and Subscriptions.

## Key takeaways and detail locators

- Search required API version `2020-08-27` or later. A request could override the account version through the `Stripe-Version` header. The guide excluded businesses in India and documented a maximum of 20 reads per second across search endpoints, with separate limits for live mode and sandboxes. (L21–29, L43–49)
- Searchable data normally propagated in under a minute, with possible additional delays during outages. Stripe recommended List APIs for flows requiring immediate reads after writes. PaymentIntent searches could match a cached `requires_capture` status while returning the latest `succeeded` status. (L31–41)
- The test-clock omission applied to List API requests for all objects. Retrieving test-clock-generated objects required scoping the list to a parent such as a test clock, customer or subscription. Separately, rare pagination reordering could cause missing or duplicate records on a page. (L51–61)
- A query could contain up to 10 field–operator–value clauses. Spaces implied `AND`. Explicit `AND` and `OR` were case-insensitive and could not be mixed in one query. Parentheses were unsupported. A leading `-` negated a clause. (L127–147)
- All fields supported `:` for exact matching. Tokens matched case-insensitively. String exact matches required all query words in order and could include additional words. Strings also supported case-insensitive substring matching with `~` and a minimum of three characters. Numeric fields supported range comparisons. Unsupported operators returned an error. (L149–163, L186–202)
- String values required quotes, while numeric values allowed optional quotes. The guide allowed unquoted digits in `payment_method_details.card.last4:1234` but classified the Charge field as a token. Metadata searches used `metadata["key"]:"value"`, and `-metadata["key"]:null` tested for key presence. (L165–184, L217)
- Charge payment details used `card` for online charges, `interac_present` for Terminal Interac card-present charges and `card_present` for other Terminal card-present charges. The guide also described other payment methods for Terminal fields such as reader and location. (L217–229)
- For Charges, `disputed` accepted only `true` and `false`. The filter `refunded:"true"` selected fully refunded charges, `refunded:"false"` included both unrefunded and partially refunded charges, and `refunded:null` selected unrefunded charges. (L231–233)
- Request examples appear at L63–125. Field and type tables cover Charges (L206–225), Customers (L235–243), Invoices (L245–259), PaymentIntents (L261–270), Prices (L272–281), Products (L283–292) and Subscriptions (L294–301).

## Related

- [[stripe]]
- [[stripe-api-operations]]

## Raw Sources

- [[raw/stripe-search-2026-11-07|search · 2026-11-07]]
