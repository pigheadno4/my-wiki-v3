# Braintree HTML recovery · 26 December 2026

**99 distinct articles are ready for review.** The previews cover 98 of the 104 failed SDK links and the Hosted Fields tutorial. They would address 15 of the 63 unresolved catalog entries. The [page index](index.md) links each candidate. The [URL audit](audit.csv) covers all 167 failure records across 166 unique URLs.

The original Braintree collection remains unchanged. These previews were derived from PayPal’s HTML. They have separate provenance from the publisher’s Markdown exports. No usage of the authenticated GraphQL Explorer was required.

## Catalog outcomes

| Outcome | Entries | Evidence |
| --- | ---: | --- |
| Direct articles | 2 | [JavaScript v3 Setup](previews/docs/guides/client-sdk/setup/javascript/v3.md) also appears in the SDK list. [Hosted Fields Tutorial](previews/docs/start/tutorial-hosted-fields-node.md) is the one additional article. |
| Recovered through SDKs | 13 | The parent redirects to a specific language. All six server languages were verified for each of these parents. |
| Moved FX pages | 2 | The redirects supplied a new [overview](related-markdown/docs/guides/fxaaS/overview.md) and [reference](related-markdown/docs/guides/fxaas/reference.md). Their Markdown slugs match the destination URLs. |
| GraphQL tools | 2 | [Reference index](graphql-reference.csv) and [Explorer public page](graphql-explorer.md). |
| HTTP 404 with catalog children | 20 | [Child links](section-children.csv) show the 19 sections with previously collected documents and the report section with an HTML recovery. |
| HTTP 404 with related PayPal guides | 1 | The navigation lists nine more specific guides. |
| HTTP 404 with similar paths | 2 | At Most Once and Clone Transaction have plausible alternatives in the existing collection. The original URLs gave no redirect establishing equivalence. |
| HTTP 404 without a verified replacement | 21 | See the [catalog table](index.md#original-catalog-urls). |

Only the first two categories count toward document recovery. With those 15 included, coverage would rise from 729 to **744 of 792 catalog entries**. The remaining 48 include 44 original pages that returned 404, the two moved FX pages and the two GraphQL tools.

## SDK outcomes

| Earlier Markdown result | Checked | Article in HTML | HTML 404 | Title only |
| --- | ---: | ---: | ---: | ---: |
| HTTP 404 | 36 | 32 | 4 | 0 |
| Heading only | 56 | 54 | 0 | 2 |
| Empty list | 12 | 12 | 0 | 0 |
| **Total** | **104** | **98** | **4** | **2** |

Each of the 78 failed server-language variants has a matching article. Of the 26 client variants, 20 do. Adding the 98 previews would raise advertised SDK coverage from 1,515 to **1,613 of 1,619**. Both URL spellings were checked for all six remaining gaps.

- The iOS v7 pages for [3RI](https://developer.paypal.com/braintree/docs/guides/3d-secure/3ri/ios/v7/), [Authentication Insight](https://developer.paypal.com/braintree/docs/guides/3d-secure/authentication-insight/ios/v7/) and [Rules Manager](https://developer.paypal.com/braintree/docs/guides/3d-secure/rules-manager/ios/v7/) returned 404, as did [App Switch for JavaScript v4](https://developer.paypal.com/braintree/docs/guides/paypal/features/app-switch/javascript/v4/).
- [SEPA Direct Debit configuration for Android v5](https://developer.paypal.com/braintree/docs/guides/sepa-direct-debit/configuration/android/v5/) and [UnionPay client-side for JavaScript v2](https://developer.paypal.com/braintree/docs/guides/unionpay/client-side/javascript/v2/) returned a title and selector without an article body.

## Why the HTML helps

On pages such as [Address for Node.js](previews/docs/reference/response/address/node.md) and [Transaction Update Details for Java](previews/docs/reference/request/transaction/update-details/java.md), the page model refers to components that render fields and descriptions. The original Markdown exports omit those fields. The HTTP response already contains the rendered rows. Code samples can also have alternatives that require selecting a browser tab.

Every recovered article matched the final URL, HTML canonical URL and embedded document slug. Each SDK page also matched the active language or version and included its own menu link. We checked 828 field rows, 35 tables and 200 visible examples against the article markup. Selecting the example tabs on 14 public pages exposed 66 additional examples in 65 tab groups, for **266 code examples** in total. The checks cover text and structure. Examples were not executed.

The [article manifest](articles.jsonl) records hashes and counts. The [article evidence](article-evidence.jsonl) contains the exact article fragments as text and browser-rendered code tabs. Previews normalize whitespace, resolve links and omit navigation and copy controls. An embedded third-party demo is linked. The previews do not reproduce the interactive experience. The [HTTP ledger](http.jsonl) includes both successful and unsuccessful requests.

## Separate materials

The [17 official Markdown files](related.csv) consist of nine GraphQL PayPal guides, two FX redirect destinations and six FX integration SDK pages linked from the new overview. Their downloaded content is preserved byte for byte under [related-markdown](related-markdown/). None was assigned to an old URL.

The GraphQL reference initially shows 100 entries. Its embedded index lists 762 types, 116 mutations and 27 queries. All 905 URLs matched existing Markdown source headers in the separate PayPal developer collection. The [cross-reference](graphql-reference.csv) includes those workspace paths and hashes. The Explorer is a sandbox sign-in experience. Only the public landing text and starter example were recorded.

## Review recommendation

Keep official Markdown as the first choice. Use the 99 previews as a separately identified HTML fallback after review, preserving the source URL, SDK identity and evidence hashes. Keep moved pages and section links distinct from direct recoveries. This investigation made no changes to the raw collection, collector, wiki or earlier reports.
