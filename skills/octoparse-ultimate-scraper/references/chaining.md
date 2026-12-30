# Chaining templates

Feeding one template's output into another template's input. Read this before proposing any multi-template workflow.

Many jobs use two passes: discovery finds entities, and a second pass enriches them. Invalid chains waste quota because the upstream pass bills whether or not the downstream template accepts its output.

## The rule

A chain is valid only when the upstream template outputs the exact URL type or field type that the downstream template requires.

Two fields that both contain the word `URL`, `link`, `page`, `address`, `contact`, or `details` do not prove compatibility. Shared search-style inputs do not make two templates a chain either.

## URL types are not interchangeable

Treat a mismatch between these URL types as a broken chain unless the downstream template's live schema states otherwise:

| Type | Points at | Valid input for | Usually invalid as |
|---|---|---|---|
| Search result URL | a search or map results page | `by URL` search-result templates | place detail, website, review |
| Listing page URL | many entities (category, marketplace search) | listing templates | detail templates, review templates |
| Place details URL | one business or place | place detail scrapers, review scrapers that take place URLs | business website |
| Business website URL | a company's own external site | contact and email enrichment | place detail, marketplace detail |
| Product listing URL | a category or search page | listing templates | product detail templates |
| Product detail URL | one product | detail templates | listing templates |
| Review page URL | a review tab or page | review templates | detail templates |
| Profile URL | one account | profile and post templates | search templates |

The most common broken chain feeds a place details URL into a contact enrichment template that expects a business website URL. Google Maps returns both in separate columns: `Page_URL` is the place page, and `Website` is the company site. Only `Website` works with `contact-details-scraper`.

## Match record granularity

Both templates must also agree on what one row represents: a list of businesses, a single place, a single product, a business website, or a review. A listing template emitting one row per business cannot feed a template expecting one row per review without an intermediate pass.

## Verify before promising

Run three checks in order:

1. **Check that the upstream column is populated.** Several directory templates expose a website column that is empty for most rows. Test a small upstream sample before promising a chain.
2. **Read the column name from exported rows, not from a schema.** `outputSchema` under-reports and uses different casing than `get_data`. See `gotchas.md`.
3. **Confirm the downstream input type from `get_template(templateId=...)`.** Check the field's `label`, which usually states the expected URL type outright ("Google Maps Listing Page URLs", "Website URL", "Detail page URLs").

When evidence is thin, label the chain as inferred rather than verified.

## Pairs that are not chains

- **Templates with a built-in detail stage.** 21 templates already run a listing-to-detail pass internally against an unpublished worker. Chaining a detail template after one of them re-collects the same pages and bills twice. See the full list in `gotchas.md`.
- **Templates that only share an input shape.** `Google Search Scraper` (15) and `Google Search Email Finder (Premium)` (2150) both accept a search query. They are alternatives, not a pipeline; 15's output does not feed 2150.
- **Multi-market templates.** `Amazon Scraper` (1153) covers 21 marketplaces through one `site` picker. Running 21 single-country templates in sequence duplicates work.

## Verified chain patterns

- Any template yielding a business website URL feeds `Website` into `contact-details-scraper` (1386), which is free and attaches to most discovery passes.
- A listing template feeds product URLs into a product detail template.
- A supplier directory feeds company names or links into a registry template, and surviving rows feed `Website` into 1386.
- A discovery template feeds place URLs into a reviews template.

Order passes by cost: run the cheap wide pass first, filter the rows, then run the expensive detail pass on the shortlist. Detail templates often cost an order of magnitude more per line than listing templates (for example Stepstone, Kompass France, and Idealista Italy). Read live `pricing` on both templates before running.

If no downstream template fits the upstream site, or if a custom two-stage workflow crosses sites outside the Template Gallery, use Octoparse Cloud Agent (`create_agent_scraper` or `create_agent_data_task`, see `references/cloud-agent.md`) instead of forcing an invalid chain.
