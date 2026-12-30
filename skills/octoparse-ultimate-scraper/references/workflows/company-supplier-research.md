# Company and supplier research

Vetting companies rather than contacting them: registry data, financials, filings, supplier catalogues, and service-provider directories.

**Boundary with `lead-generation.md`.** Use `lead-generation.md` when the goal is an outreach list with emails and phones. Use this guide when the goal is evaluating or shortlisting companies. The same directory can serve both; the difference is which fields matter.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Registries and company data

Registries provide legally filed company data: registration numbers, officers, financials, and filings. Preset template coverage is limited to Europe and Japan; there is no US or UK registry template.

| id | Template | Market | Acct |
|---|---|---|---|
| 1034 <!-- id:1034 --> | North Data Scraper | Germany | FREE |
| 2143 <!-- id:2143 --> | Pappers.fr Entreprise Info Scraper (avancé) | France | FREE |
| 1611 <!-- id:1611 --> | Societe.com Recherche Scraper | France | FREE |
| 1036 <!-- id:1036 --> | Societe.com Info Scraper | France | FREE |
| 2186 <!-- id:2186 --> | Verif annuaire des entreprises (liste) | France | FREE |
| 2189 <!-- id:2189 --> | Verif annuaire des entreprises (détail) | France | FREE |
| 1311 <!-- id:1311 --> | Baseconnect Company Info Scraper | Japan | FREE |

France has three independent registry sources (Pappers, Societe, Verif), Germany has North Data, and Japan has Baseconnect.

Societe and Verif split search/list from detail. Run the list template first, then run detail only on the shortlist.

## Supplier and B2B catalogues

| id | Template | Market | Acct |
|---|---|---|---|
| 2059 <!-- id:2059 --> | b2bMAP Suppliers Scraper | global | FREE |
| 895 <!-- id:895 --> | wlw.de Lead Scraper | Germany | FREE |
| 1762 <!-- id:1762 --> | Wlw.de Detail Scraper (stable) | Germany | FREE |
| 1680 <!-- id:1680 --> | Marktplatz Mittelstand Leads Scraper | Germany | FREE |
| 1053 <!-- id:1053 --> | Kompass Leads Scraper | Germany | **STANDARD** |
| 2195 <!-- id:2195 --> | Kompass annuaire des entreprises (liste) | France | FREE |
| 2171 <!-- id:2171 --> | Kompass annuaire des entreprises (détail) | France | FREE |
| 1199 <!-- id:1199 --> | Kompass Data Scraper | global | FREE |
| 1633 <!-- id:1633 --> | Europages Listing Scraper | France | FREE |
| 2048 <!-- id:2048 --> | Europages Listing Scraper (for Italy) | Italy | FREE |
| 2178 <!-- id:2178 --> | IPROS Company Search Results Scraper | Japan | FREE |
| 2184 <!-- id:2184 --> | IPROS Product Search Results Scraper | Japan | FREE |
| 2191 <!-- id:2191 --> | MISUMI Product Listing Scraper | Japan | **STANDARD** |

Kompass has four templates with wide price differences for overlapping data. Global 1199 is free while German 1053 is the most expensive template in this guide, with the two French templates in between. Check 1199 first.

Japan's industrial sourcing is covered by IPROS (2178 by company, 2184 by product) and MISUMI (2191 for parts catalogues).

## Service providers and software vendors

| id | Template | Market | Acct |
|---|---|---|---|
| 858 <!-- id:858 --> | Clutch Scraper (Company Listing) | global | **STANDARD** |
| 772 <!-- id:772 --> | GoodFirms Scraper (Company Directory) | global | FREE |
| 886 <!-- id:886 --> | GoodFirms Scraper (Software Directory) | global | **STANDARD** |
| 887 <!-- id:887 --> | GoodFirms Scraper (Service Directory) | global | **STANDARD** |
| 2006 <!-- id:2006 --> | LinkedIn Company Profile Scraper | global | **STANDARD** |
| 1773 <!-- id:1773 --> | LinkedIn Posts Scraper | global | FREE |

Clutch and GoodFirms return ratings and service categories that registries omit.

2006 and 1773 have placeholder slugs (`aaaaaaaaa` and `cccccc`); look them up with `get_template(templateId=...)`. LinkedIn templates are fragile; expect partial results.

## Typical sequence

Vetting usually runs in three narrowing passes:
1. **Discover.** Run a supplier catalogue or service directory to gather candidate companies.
2. **Verify.** Run a registry template on the shortlist to check filings, size, and status.
3. **Contact.** Run 1386 (`Contact Details Scraper`, see `lead-generation.md`) only on companies that pass step 2.

## Do not

- Expect preset US or UK registry templates. Template coverage is Germany, France, and Japan only. For US, UK, or other public registries (such as Companies House or SEC), state the template gap instead of substituting a directory listing, and offer Octoparse Cloud Agent (`../cloud-agent.md`) to target the public registry site.
- Treat Yellow Pages directories (`Gelbe Seiten`, `Pagesjaunes`, `Yellow Pages`) as filed company data. They belong in `lead-generation.md`.
- Pick 1053 (`Kompass Leads Scraper`) before checking whether free 1199 (`Kompass Data Scraper`) covers the need.
- Use consumer directories (Tabelog, Guru Navi, Hot Pepper, Just Eat, Craigslist) for B2B research.
- Rely on LinkedIn templates for time-critical workflows.

## Report

Give the user which companies were found, which facts came from an official registry versus a self-reported directory listing, and any template coverage gaps for their target markets.
