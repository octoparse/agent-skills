# Lead generation

Cloud templates in the Template Gallery cover global maps, search contact finders, and national business directories. Answer two questions in order before picking a template:

1. **What kind of lead?** Local business, B2B company, or enriching a list the user already has.
2. **Which market?** Decides whether a global template or a national directory is better.

Answer question 1 first. "Restaurant leads in Munich" belongs to local discovery, and Germany then narrows the choice to `Gelbe Seiten` instead of `Google Maps`.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Pick the track

| The user wants | Track |
|---|---|
| Restaurants, clinics, salons, gyms, local stores, "businesses in <city>" | Local discovery |
| Companies, suppliers, agencies, outreach targets, "companies that do X" | B2B discovery |
| Emails or phones for names or URLs they already have | Enrichment |

Mixed requests usually combine discovery and enrichment. Name the primary track first, then chain.

## Step 2. Match the market

Global templates work in many countries with generic fields. National directories return richer local contact data and are usually free.

Prefer a national directory when the user names one country. Prefer a global template when the request spans multiple countries or names none.

| Market | Go-to sources |
|---|---|
| Global / English | Google Maps, Yellow Pages, Google Search, Contact Details |
| Germany | Gelbe Seiten, Das Telefonbuch, Golocal, wlw, North Data |
| France + CH/BE | Pagesjaunes, Kompass, Local.ch, Pagesdor, Pappers |
| Japan | Google Maps JP, iTown Page, IPROS, Hot Pepper Beauty |
| Spain + LatAm | Yellow Pages Latin, Todo Está En Madrid |
| Italy | Pagine Gialle, Pagine Bianche, Europages |
| Korea | Not covered in Template Gallery; see Cloud Agent or Korean e-commerce and social |

Korea has no preset lead-generation templates. State that plainly instead of forcing a neighbouring-market template. Offer Octoparse Cloud Agent (`../cloud-agent.md`) for a specific Korean public directory (without enabling a paid `country` proxy unless the user explicitly approves extra proxy traffic charges), or the Korean e-commerce and social templates that do exist.

## Local discovery

### Global

| id | Template | Pricing / Acct | Yields |
|---|---|---|---|
| 686 <!-- id:686 --> | Google Maps Leads Scraper | $0.4/1k | 58 fields; multi-keyword or search URLs, phone, website, hours, rating |
| 1577 <!-- id:1577 --> | Google Maps Scraper | **STANDARD** ($2/1k) | 45 fields; grid-split single-location coverage, phone, website, hours, coords |
| 1074 <!-- id:1074 --> | Google Maps Listings Scraper (by URLs) | FREE | 17 fields; when the user already has map URLs |
| 7 <!-- id:7 --> | Yellow Pages Scraper | FREE | US business directory; phone, address, category |
| 1875 <!-- id:1875 --> | Superpages Details Page Scraper | FREE | US directory; phone, website |
| 1918 <!-- id:1918 --> | BBB Listing Scraper | FREE | US; phone plus accreditation signal |

686 (`Google Maps Leads Scraper`) is the default starting point for local business discovery because it accepts multiple keywords or search URLs in one run, returns 58 fields, and costs $0.4 per 1,000 rows (drawing from Free or Basic monthly rows).

Use 1577 (`Google Maps Scraper`) when the user needs grid-split deep coverage of a dense city. Flag two points before running 1577: it requires a `STANDARD` account and costs $2 per 1,000 rows (charged from credits; quote the live `pricing` from `get_template`).

**One location per task on 1577.** "Dentists in New York, Boston, and Chicago" requires three tasks on 1577, not one (or pass multiple search queries into 686). 1577 splits a location into a grid of search points to widen coverage, so raw output can contain duplicate businesses (Octoparse billing filters unique records, so duplicates in raw rows do not automatically mean paying twice). Give 1577 a city or district rather than a street address; overly precise locations cause redundant oversplitting.

### By market

| id | Template | Market | Pricing / Acct |
|---|---|---|---|
| 1059 <!-- id:1059 --> | Gelbe Seiten Scraper | Germany | FREE |
| 908 <!-- id:908 --> | Das Telefonbuch Lead Scraper | Germany | FREE |
| 1678 <!-- id:1678 --> | Golocal Leads Scraper | Germany | FREE |
| 1375 <!-- id:1375 --> | Pagesjaunes Business Info Scraper | France | $0.5/1k |
| 2196 <!-- id:2196 --> | Editus data scraper | Luxembourg | FREE |
| 2188 <!-- id:2188 --> | Pagesdor data scraper | Belgium | FREE |
| 2261 <!-- id:2261 --> | Local.ch lead Scraper | Switzerland | FREE |
| 459 <!-- id:459 --> | Google Maps Store Listing Scraper (Japan) | Japan | $0.25/1k |
| 1865 <!-- id:1865 --> | Google Maps advanced Scraper for Japan | Japan | **STANDARD** |
| 1677 <!-- id:1677 --> | Itown Page Listing scraper | Japan | **STANDARD** |
| 560 <!-- id:560 --> | Hot Pepper Beauty Scraper | Japan | FREE |
| 1398 <!-- id:1398 --> | Pagine Gialle Shop Detail Scraper | Italy | FREE |
| 1726 <!-- id:1726 --> | Pagine Bianche Shop List Scraper | Italy | FREE |
| 1352 <!-- id:1352 --> | Yellow Pages Latin Scraper (Details) | LatAm | **STANDARD** |
| 1741 <!-- id:1741 --> | Todo Está En Madrid Scraper by URL | Spain | FREE |
| 1108 <!-- id:1108 --> | Yellow Pages Details Scraper | Australia | FREE |
| 1118 <!-- id:1118 --> | Yellow Pages Canada (Details) | Canada | FREE |
| 1453 <!-- id:1453 --> | Fonecta Scraper | Finland | FREE |
| 1457 <!-- id:1457 --> | Krak Scraper | Denmark | FREE |
| 1458 <!-- id:1458 --> | Gulesider Scraper | Norway | FREE |
| 1392 <!-- id:1392 --> | Eniro Scraper | Sweden | FREE |

Yellow Pages directories usually ship separate Listing and Details templates (1087 and 1108 for Australia, 1112 and 1118 for Canada, 1339 and 1398 for Italy). Listing is broader and cheaper; Details carries contact fields. Start with Details for lead work.

Germany's `Gelbe Seiten` has four variants (1059, 1613, 1682, 1683) splitting on keyword vs. URL input. Start with 1059 unless the user needs URL-driven collection.

## B2B discovery

### Global

| id | Template | Pricing / Acct | Yields |
|---|---|---|---|
| 1714 <!-- id:1714 --> | Google Search Email Finder | $0.2/1k | Primary default for Google search plus contact emails |
| 2150 <!-- id:2150 --> | Google Search Email Finder (Premium) | $0.6/1k | Search and contact extraction in one pass |
| 15 <!-- id:15 --> | Google Search Scraper | $0.75/1k | SERP results, no contact data |
| 2059 <!-- id:2059 --> | b2bMAP Suppliers Scraper | FREE | Supplier directory |
| 2075 <!-- id:2075 --> | Social Media Finder | FREE | Social profiles from a name |

Use 1714 first when emails or phones are needed from Google Search (or 2150 as an alternative). Use 15 when contact details are not needed. 15 and 1714/2150 are alternatives, not a chain; 15's output does not feed 1714 or 2150.

### By market

| id | Template | Market | Acct |
|---|---|---|---|
| 1034 <!-- id:1034 --> | North Data Scraper | Germany | FREE |
| 1053 <!-- id:1053 --> | Kompass Leads Scraper | Germany | **STANDARD** |
| 895 <!-- id:895 --> | wlw.de Lead Scraper | Germany | FREE |
| 1680 <!-- id:1680 --> | Marktplatz Mittelstand Leads Scraper | Germany | FREE |
| 2143 <!-- id:2143 --> | Pappers.fr Entreprise Info Scraper | France | FREE |
| 2171 <!-- id:2171 --> | Kompass annuaire (détail) | France | FREE |
| 2186 <!-- id:2186 --> | Verif annuaire des entreprises (liste) | France | FREE |
| 1611 <!-- id:1611 --> | Societe.com Recherche Scraper | France | FREE |
| 2178 <!-- id:2178 --> | IPROS Company Search Results Scraper | Japan | FREE |
| 2048 <!-- id:2048 --> | Europages Listing Scraper | Italy | FREE |

France's Kompass splits list (2195) from detail (2171), with detail costing several times more per line. Run the list pass first, then run detail only on shortlisted rows.

## Enrichment

| id | Template | Input | Acct |
|---|---|---|---|
| 1386 <!-- id:1386 --> | Contact Details Scraper | any website URL | FREE |
| 1853 <!-- id:1853 --> | Google Maps Email Finder (by URLs) | Google Maps URLs | FREE |
| 1576 <!-- id:1576 --> | Google Maps Email Finder | search term + location | **STANDARD** |

1386 is the default enrichment template. It is free, takes any website URL, crawls to a configurable depth, and returns emails, phones, and 11 social networks.

Pick by what the user already has:

| They have | Use |
|---|---|
| A search term only | 1576 (one step, STANDARD and billed) |
| Google Maps URLs | 1853 (free, one step) |
| Website URLs from any source | 1386 (free, deepest output) |

Verified chains that feed `Website` into 1386 (`Contact Details Scraper`): 686 (`Google Maps Leads Scraper`), 1577 (`Google Maps Scraper`), 1875 (`Superpages Details`), and 1059 / 908 (`Gelbe Seiten`, `Das Telefonbuch`). Confirm that the upstream template populates `Website` before promising the chain, because some directories leave it empty for most rows.

## End-to-end recipe: local business leads with verified emails

**When:** The user wants local leads in a city with business details plus email addresses and social links.

1. Run `686` (`Google Maps Leads Scraper`, or `1577` for dense grid-split coverage, or a national directory such as `1059` in Germany) to collect business names, phones, ratings, and `Website` URLs.
2. Inspect the exported rows from `get_data` and filter out rows without a `Website` value.
3. Pass the filtered `Website` URLs into `1386` (`Contact Details Scraper`, free) to extract emails, phones, and social profiles.
4. Merge the two tables on domain or website URL and export CSV or Excel for outreach.

## Do not

- Recommend `Zillow Details Scraper` (1763), `Idealo Price Comparison Scraper` (876), `AutoScout24 Spain Scraper` (1647), `Coppel` (1659), `Elektra` (1661), or `Falabella` (1104) for leads. They carry the `Lead Generation` tag but scrape real estate or e-commerce.
- Treat review templates as a lead source. Reviews enrich businesses already found.
- Chain a Google Maps detail template after 1577, 1859, or 1865. All three already collect detail pages internally.
- Rule out 1576 or 2150 because the catalog marks their email field unknown. Both extract contacts in an internal second stage; confirm via `get_template(templateId=...)`.
- Offer a `STANDARD` template (1577, 1053, 1352, 1677, 1865) to a free account without flagging the tier gate.

## Report

Give the user the chosen template or chain, why it fits their market, the fields returned, and the honest gaps:
- 686 and 1577 return no email; enrichment via 1386 (or one-step 1576) is a separate choice.
- Website enrichment covers only rows where the upstream website column is populated.
- National directories cover one country; multi-country requests need one run per market.
- Korea has no preset lead-generation templates; use Cloud Agent for specific Korean public directories or use Korean e-commerce and social templates.
