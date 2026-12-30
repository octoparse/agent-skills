# Property and travel market

Cloud templates cover real estate listings and travel inventory (sales, rentals, hotels, short-term rentals, and flights). Both are listing markets where users want prices, inventory, and availability by location.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Pick the category

| The user wants | Section |
|---|---|
| Homes or land for sale | [Property for sale](#property-for-sale) |
| Rentals | [Rentals](#rentals) |
| Hotel rates or availability | [Hotels](#hotels) |
| Short-term rentals | [Short-term rentals](#short-term-rentals) |
| Flights | [Flights](#flights) |

Japan, France, Spain, and Italy have the deepest property coverage. German property is not covered by preset templates (Germany's template strength is directories and B2B registries; see `lead-generation.md` and `company-supplier-research.md`).

## Property for sale

| id | Template | Market | Pricing / Acct |
|---|---|---|---|
| 1196 <!-- id:1196 --> | Suumo Apartments Listings Scraper | Japan | FREE |
| 1731 <!-- id:1731 --> | Homes Detached House detail pages Scraper | Japan | FREE |
| 1987 <!-- id:1987 --> | Suumo Land Listings Scraper | Japan | FREE |
| 431 <!-- id:431 --> | Idealista Details Scraper | Spain | **STANDARD** |
| 1376 <!-- id:1376 --> | Idealista Real Estate Listing Scraper | Italy | **STANDARD** |
| 1379 <!-- id:1379 --> | Idealista Real Estate Detail Scraper | Italy | **STANDARD** |
| 1628 <!-- id:1628 --> | Trovacasa Scraper | Italy | FREE |
| 1574 <!-- id:1574 --> | Seloger biens à vendre Scraper | France | **STANDARD** |
| 2239 <!-- id:2239 --> | Leboncoin Immobilier Infos Scraper | France | FREE |
| 369 <!-- id:369 --> | Lamudi Post Details Scraper | LatAm | FREE |
| 385 <!-- id:385 --> | Metros Cúbicos Details Scraper | Mexico | FREE |
| 421 <!-- id:421 --> | Vivanuncios Post Details Scraper | Spain/MX | FREE |
| 766 <!-- id:766 --> | Zillow Listing Scraper (by URL) | US | $0.1/1k |
| 1763 <!-- id:1763 --> | Zillow Details Scraper | US | FREE |
| 1559 <!-- id:1559 --> | Zillow Listing Scraper (by keyword) | US | FREE |
| 1684 <!-- id:1684 --> | Realtor Scraper | US | $0.1/1k |
| 2156 <!-- id:2156 --> | Zillow Profile Scraper | US | **STANDARD** |

Japan's Suumo and Homes templates cover apartments, detached houses, and land listings with local building and station attributes. For US properties, start with 766 (`Zillow Listing Scraper (by URL)`), 1559, or 1684 (`Realtor Scraper`), then run 1763 (`Zillow Details Scraper`) on shortlisted URLs.

Idealista Italy splits listing from detail, with detail costing several times more per line. Run listing wide and detail narrow.

2156 (`Zillow Profile Scraper`) collects real estate agents rather than properties. Use 766, 1559, 1763, or 1684 for property listings.

## Rentals

| id | Template | Market | Acct |
|---|---|---|---|
| 1753 <!-- id:1753 --> | CHINTAI Real Estate Listing Scraper | Japan | FREE |
| 808 <!-- id:808 --> | Apamanshop Rental Listings Scraper | Japan | FREE |

Dedicated rental templates cover Japan only. For other markets, check whether the for-sale templates above accept rental listing URLs via `get_template(templateId=...)` before promising rental support.

1753 has a numeric slug (`1753`); look it up with `get_template(templateId=1753)`.

## Hotels

| id | Template | Market | Acct |
|---|---|---|---|
| 1550 <!-- id:1550 --> | Google Hotel Scraper | global | FREE |
| 1705 <!-- id:1705 --> | Google Hotel Scraper (by URLs) | global | FREE |
| 219 <!-- id:219 --> | Booking.com Hotel Listing Scraper | global / EN | FREE |
| 205 <!-- id:205 --> | Trip.com Scraper | global | **STANDARD** |
| 1037 <!-- id:1037 --> | Booking.com Hotel Details Scraper | Germany | FREE |
| 1035 <!-- id:1035 --> | Booking Hotel Listing Scraper | Germany | FREE |
| 927 <!-- id:927 --> | Booking Hôtel Info Scraper | France | FREE |
| 1692 <!-- id:1692 --> | Booking Details Scraper for Spanish | Spain | FREE |
| 1015 <!-- id:1015 --> | Booking Japan Listings Scraper | Japan | FREE |
| 1691 <!-- id:1691 --> | Hoteles Details Scraper | Spain | **STANDARD** |
| 1310 <!-- id:1310 --> | Jalan Hotel Listings Scraper | Japan | FREE |
| 1279 <!-- id:1279 --> | Tripadvisor Hotel Details Scraper | Japan | **STANDARD** |
| 1421 <!-- id:1421 --> | Agoda Hotel Scraper | Korea | FREE |

1550 (`Google Hotel Scraper`) is the default free starting point because it aggregates rates across booking sites globally. For Booking.com directly, start with 219 (`Booking.com Hotel Listing Scraper`) for English/global searches, or choose a locale-specific variant (1037/1035 Germany, 927 France, 1692 Spain, 1015 Japan).

## Short-term rentals

| id | Template | Market | Acct |
|---|---|---|---|
| 1282 <!-- id:1282 --> | Airbnb Scraper (by Keyword) | global | FREE |
| 120 <!-- id:120 --> | Airbnb Room Details Scraper | global | FREE |
| 2219 <!-- id:2219 --> | Airbnb Hotel Details Scraper (Japan) | Japan | **STANDARD** |

Run 1282 (`Airbnb Scraper (by Keyword)`) to discover listings in a destination, then pass shortlisted room URLs into 120 (`Airbnb Room Details Scraper`). For Airbnb reviews instead of listings, see `review-reputation-analysis.md`.

## Flights

| id | Template | Market | Acct |
|---|---|---|---|
| 1568 <!-- id:1568 --> | Check24 Flight Scraper | Germany | FREE |

Preset flight template coverage is Germany only. For any other market, state the template gap instead of substituting a travel aggregator, and offer Octoparse Cloud Agent (`../cloud-agent.md`) if the user names a specific public flight site.

## Do not

- Promise live availability or bookable rates. Runs capture prices at collection time, and travel rates change quickly.
- Promise preset German property templates or preset flight templates outside Germany. State the template gap and offer Cloud Agent for a specific portal.
- Use 2156 (`Zillow Profile Scraper`) for property listings; it returns agents.
- Run detail templates across a full listing result. Idealista Italy and Seloger charge far more per line for detail than for listing.
- Treat listing counts as unique market inventory. Portals syndicate and duplicate listings across sites.

## Report

Give the user which portals were covered, the listing count, the collection timestamp, and any template coverage gaps (German property, flights outside Germany, dedicated rental templates outside Japan).
