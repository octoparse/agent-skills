# Property and travel market

72 cloud templates cover real estate listings and travel inventory (sales, rentals, hotels, short-term rentals, and flights). Both are listing markets where users want prices, inventory, and availability by location.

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

| id | Template | Market | Acct | Fields |
|---|---|---|---|---|
| 1200 <!-- id:1200 --> | Suumo Used Apartment Detail Scraper | Japan | FREE | 34 |
| 40 <!-- id:40 --> | Suumo Detached House Details Scraper | Japan | FREE | 30 |
| 1731 <!-- id:1731 --> | Homes Detached House detail pages Scraper | Japan | FREE | 28 |
| 1987 <!-- id:1987 --> | Suumo Land Listings Scraper | Japan | FREE | 14 |
| 431 <!-- id:431 --> | Idealista Details Scraper | Spain | **STANDARD** | 20 |
| 1376 <!-- id:1376 --> | Idealista Real Estate Listing Scraper | Italy | **STANDARD** | 15 |
| 1379 <!-- id:1379 --> | Idealista Real Estate Detail Scraper | Italy | **STANDARD** | 15 |
| 1628 <!-- id:1628 --> | Trovacasa Scraper | Italy | FREE | 16 |
| 1574 <!-- id:1574 --> | Seloger biens à vendre Scraper | France | **STANDARD** | 17 |
| 2239 <!-- id:2239 --> | Leboncoin Immobilier Infos Scraper | France | FREE | 16 |
| 369 <!-- id:369 --> | Lamudi Post Details Scraper | LatAm | FREE | 15 |
| 385 <!-- id:385 --> | Metros Cúbicos Details Scraper | Mexico | FREE | 14 |
| 421 <!-- id:421 --> | Vivanuncios Post Details Scraper | Spain/MX | FREE | 16 |
| 1763 <!-- id:1763 --> | Zillow Details Scraper | US | FREE | 14 |
| 1559 <!-- id:1559 --> | Zillow Listing Scraper (by keyword) | US | FREE | n/a |
| 2156 <!-- id:2156 --> | Zillow Profile Scraper | US | **STANDARD** | 19 |

Japan's Suumo templates return the richest property schemas (up to 34 fields on used apartments, including building age, layout, and station distance).

Idealista Italy splits listing from detail, with detail costing several times more per line. Run listing wide and detail narrow.

2156 (`Zillow Profile Scraper`) collects real estate agents rather than properties. Use 1763 or 1559 for property listings.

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
| 205 <!-- id:205 --> | Trip.com Scraper | global | **STANDARD** |
| 1037 <!-- id:1037 --> | Booking.com Hotel Details Scraper | Germany | FREE |
| 1035 <!-- id:1035 --> | Booking Hotel Listing Scraper | Germany | FREE |
| 927 <!-- id:927 --> | Booking Hôtel Info Scraper | France | FREE |
| 1692 <!-- id:1692 --> | Booking Details Scraper for Spanish | Spain | FREE |
| 1691 <!-- id:1691 --> | Hoteles Details Scraper | Spain | **STANDARD** |
| 1310 <!-- id:1310 --> | Jalan Hotel Listings Scraper | Japan | FREE |
| 1279 <!-- id:1279 --> | Tripadvisor Hotel Details Scraper | Japan | **STANDARD** |
| 1421 <!-- id:1421 --> | Agoda Hotel Scraper | Korea | FREE |

1550 (`Google Hotel Scraper`) is the default free starting point because it works globally without a plan gate and aggregates rates across booking sites.

Booking.com templates are split by locale (1037 and 1035 for Germany, 927 for France, 1692 for Spain). Pick the template matching the target market.

## Short-term rentals

| id | Template | Market | Acct |
|---|---|---|---|
| 120 <!-- id:120 --> | Airbnb Room Details Scraper | global | FREE |
| 2219 <!-- id:2219 --> | Airbnb Hotel Details Scraper (Japan) | Japan | **STANDARD** |

For Airbnb reviews instead of listings, see `review-reputation-analysis.md`.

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
