---
title: "Stripe — Treasury disclosure component"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/disclosure-component"
raw_files:
  - "stripe-treasury-connect-disclosure-component-2026-11-07.md"
tags: [stripe, financial-account-disclosures]
---

## Overview

The November 7, 2026 website guide described how to embed Treasury disclosures on pages that mention Treasury using HTML and JavaScript or React. Stripe said it updated the disclosure content to reflect legislation and banking partner changes without requiring further website code changes (L7–L11, L34–L44, L79–L93).

## Key takeaways and detail locators

- The guide directed businesses to contact [Treasury support](mailto:treasury-support@stripe.com) for enablement. It did not confirm eligibility for any particular account (L9–L11).
- Both integration paths required Stripe.js. The HTML and JavaScript example loaded `https://js.stripe.com/endive/stripe.js` in the page head, created a `treasury-disclosure` container and initialized Stripe.js with a publishable key. It awaited `stripe.createTreasuryDisclosure(options)`, logged a returned error or appended the returned HTML element on success (L18–L54).
- The React example installed `@stripe/react-stripe-js` and `@stripe/stripe-js` without specifying package versions. It passed the result of `loadStripe` with a publishable key to `TreasuryDisclosure` through the `stripe` prop (L69–L93). The guide described optional `onLoad` and `onError` callbacks for successful loading and loading failure respectively. Neither had a default handler (L104–L109).
- In both examples, the optional `businessName` defaulted to the business name shown on Stripe. The optional `learnMoreLink` supplied a supplemental link and defaulted to none (L56–L63, L87–L103).
- Both paths rendered `<div>`, `<p>` and `<a>` elements. The guide suggested styling them through the container ID in HTML or a wrapper ID or class in React (L65–L67, L111–L113).

## Related

- [[stripe]]
- [[stripe-financial-account-disclosures]]

## Raw Sources

- [[raw/stripe-treasury-connect-disclosure-component-2026-11-07|treasury/connect/disclosure-component · 2026-11-07]]
