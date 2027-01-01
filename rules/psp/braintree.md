# PSP: Braintree — documentation collection profile

> Read with [psp-collection.md](../psp-collection.md). The standalone `scripts/fetch_braintree.py` collector uses the Braintree catalogs. The September 16 collection is historical evidence. Full collection requires approval after the smoke sample.

## Scope and discovery

- English canonical documentation under `https://developer.paypal.com/braintree/` only; GitHub repositories follow a separate workflow.
- Reconcile `https://developer.paypal.com/braintree/llms.txt` with `https://developer.paypal.com/braintree/sitemap.xml` into one deduplicated inventory. Preserve which catalog(s) advertised each URL and report catalog-only and sitemap-only entries.
- Resolve relative links and remove fragments from page identity. Keep concrete SDK/platform/version paths distinct. Record out-of-scope entries rather than silently counting them as collected.
- Fetch and preserve both discovery inputs before collection. A failed discovery input must be reported as incomplete coverage, not an empty successful catalog.

## Markdown transport

The previously verified convention inserts `/md/` after `/braintree/`, rather than appending `.md`:

```text
/braintree/docs/start/overview
  -> /braintree/md/docs/start/overview
/braintree/articles/control-panel/overview
  -> /braintree/md/articles/control-panel/overview
```

Preserve the human-facing canonical URL separately from the Markdown fetch URL. Reconfirm these routes with a small live sample before implementing or running full collection; historical route success is not proof of current availability.

## Three-stage collection and path recovery

Use three routing stages. Record any transport retries separately from candidate selection.

1. **Initial collection:** fetch the concrete canonical targets in the reconciled inventory through the Markdown route.
2. **SDK discovery and Node.js.** The smoke sample checks the human-facing SDK menu when an unqualified guide or reference has no usable Markdown. A full run checks every unqualified guide, reference, Start and Deprecated page, including pages with valid base Markdown. If the page advertises Node.js, try the `/node/` Markdown variant first.
3. **Other SDK variants.** Fetch every other supported sibling advertised for this exact parent, even after Node.js succeeds. Store the menu group alongside each variant. A failed sibling stays in `failed_variants` even when the parent is recovered.

Only use links from the page's `sdk-picker__list` for SDK menu discovery. Accept the original HTML URL or a redirect to one of its SDK paths for discovery. Keep only same-parent Braintree links for the six supported server languages or a versioned JavaScript, iOS or Android client. Skip expansion of already qualified pages, articles, GraphQL and in-person documentation. An `overview` can have a picker. Never generate a matrix of platforms and versions across pages.

- The payment method nonce create reference lists `node`, `java`, `dotnet`, `php`, `python` and `ruby`.
- The PayPal overview lists JavaScript v3, iOS v7 and Android v5 as current, JavaScript v4 as pre-release, and JavaScript v2, iOS v6 and Android v4 as previous versions. These are December 26 examples. Use the live picker for each page.

In a full run, a failed Markdown parent can still have live SDK pages. When the guide or reference HTML returns 404, check previously saved same-parent SDK URLs for a working selector. Require the saved source URL to match the path and the live HTML to stay at that exact SDK URL. Record these checks under `picker.sdk_pages`. Collect the union of the verified menus. If a selector is absent and a same-parent SDK redirect matches the HTML canonical URL, the exact redirect destination can also be checked. Where no menu is available, record individually confirmed URLs under `confirmed_variants` and validate their Markdown again. These routes have no publisher release group.

If the HTML menu request returns 404 and no verified alternatives are available, the September fallback probes remain available only for unqualified, non-overview guides and references whose base Markdown failed. Try Node first, then iOS v7, JavaScript v3 and Android v5 only when Node fails. Record unusable original pickers in `picker_errors` even if another SDK page supplies the menu. An ordinary page with valid Markdown and no SDK selector needs no fallback. A rate limit, unrelated redirect or invalid menu does not authorize additional guesses.

Different SDK variants are distinct documents, not interchangeable fallback bodies. Each successful variant retains its full canonical path and gets its own raw file. Record the relationship from the failed logical parent to the recovered variants; never store Node, iOS, Android, or JavaScript content under the parent's identity. A recovered variant does not prove coverage of other SDK variants.

Keep network retry attempts separate from the three routing stages in logs. This recovered design does not prescribe an additional “three retries per candidate” multiplier.

## HTML fallback

Both collection modes prefer valid official Markdown. For an exact `/docs/` inventory or menu URL, a missing or empty export can fall back to the public HTML article. Use `--no-html-fallback` for a Markdown-only run that still reads SDK menus. Guessed historical probes, network errors, rate limits, access errors and identity mismatches cannot trigger an article conversion.

The final HTML URL, canonical link and embedded document slug must match the requested URL. A qualified page must also identify its own SDK in the menu and show the correct active language or version. A parent redirect can identify a child for discovery, but never supplies content under the parent URL. GraphQL tools and unrelated redirects remain separate.

The converter retains article text, API fields, tables, links and code examples. It omits navigation, copy controls and scripts. It stores generated Markdown with an explicit HTML fallback header. Never save the site shell as raw. The attempt record retains the original Markdown response, the rejection reason, HTML status, final URL, hashes, SDK and content counts. Read `source_format`, `state` and `html` together because the original Markdown request may still show HTTP 404.

Only articles with alternate example tabs need Node.js and Playwright. The helper uses the local `playwright` package or the dependency bundled with `playwright-cli` on PATH. It starts a fresh headless Chrome session and verifies the default example before accepting alternate tabs. Set `BRAINTREE_CHROME_CHANNEL=chromium` to use an installed Playwright Chromium build. Missing tabs, a changed default example or a missing browser dependency leave the document unresolved.

## Raw storage, validation, and reporting

- Preserve documentation paths beneath `raw/braintree/`, excluding the host and leading `/braintree/`; retain SDK/version segments. Store dated files, for example `raw/braintree/docs/start/overview-YYYY-MM-DD.md`.
- PayPal spells the FX overview directory `fxaaS` and the integration and reference directory `fxaas`. Store both under `docs/guides/fxaaS/` on every filesystem. Preserve the exact source URL in each file and reject two distinct sources claiming the same file.
- Store discovery snapshots separately beneath `raw/braintree/_discovery/`; inventories, attempt records, failure lists, and summaries belong in `tracking/collections/braintree/`.
- Before accepting raw, verify HTTP success, expected document identity, and non-empty Markdown/plain-text content. Reject HTML shells, headings alone, empty lists, access-denied/not-found wrappers, and unrelated redirects even when HTTP status is 200. A short SDK availability notice with matching document slug and substantive text can be a complete response.
- Accepted raw is immutable. Compare content hashes; unchanged content produces no new version. Retain all changed versions and never overwrite an existing same-date snapshot.
- Record original target, candidate canonical URL, actual fetch URL, routing stage, HTTP attempt/result, local path, and content hash. Record parent-to-variant recovery explicitly.
- Summarize original inventory coverage separately from additional SDK documents. Every selected original target must be accounted for as collected/unchanged, recovered through listed variants, or failed. Keep unresolved candidates in the failure list; do not report complete corpus coverage merely because the run exited successfully.

## Execution boundary

Current commands (run serially, one collector process per provider):

```bash
python3 scripts/fetch_braintree.py discover
python3 scripts/fetch_braintree.py collect --inventory tracking/collections/braintree/inventories/<id>/inventory.json --smoke
# Only after full-collection approval:
python3 scripts/fetch_braintree.py collect --inventory tracking/collections/braintree/inventories/<id>/inventory.json --all
```

Discovery retains `in-person` and GraphQL alongside `docs` and `articles`. Literal `$` placeholder routes are recorded as excluded. Historical/deprecated pages are not silently excluded. The five smoke targets are Control Panel overview, Start overview, payment method nonce creation, PayPal overview and GraphQL guides. Markdown attempts are in `attempts.jsonl`. Each applicable parent in `results.jsonl` records the HTML request, response identity, hash and menu options in `picker`. The canonical validator rejects ambiguous queries and unsafe paths for explicit review.

Each catalog run stores its selected target list, inventory hash, attempt ledger, parent results, and summary. Hashes of the inventory and discovery snapshots are checked before collection. Review `failed`, `failed_variants`, `picker_errors` and `html_recovered` in the summary. No automated resume/retry command is implemented yet. Successful variants are individually named. A recovered parent does not establish complete cross-SDK coverage. Incomplete interrupted runs retain their ledgers for review.

Implement only the minimum provider-specific collector needed for this policy; reuse existing versioning/reporting helpers where practical. Do not refactor unrelated PSP collectors.

Before full collection, run a small sample covering direct Markdown, Node recovery, other applicable SDK variants, and failure reporting. Confirm unchanged detection and report results for approval. Collection ends at raw files plus collection records; it never starts ingestion or edits company, source, concept, or wiki index pages.
