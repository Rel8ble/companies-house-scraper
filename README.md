# Companies House Scraper - UK Company Data & New Companies

This **Companies House scraper** searches the official UK company register and returns clean JSON, CSV or Excel: company number, name, status, type, **incorporation date**, registered office address, **postcode**, **SIC codes with descriptions** and the Companies House URL. Search by **company name words**, **SIC code** (industry), **town or postcode**, status, company type and incorporation date (for example *every company incorporated in the last 7 days*), or look up company numbers. Turn on details for accounts and confirmation statement due dates, overdue flags, "proposal to strike off" notes and previous names.

Use it as a **UK company data** source for lead generation and research, or as an unofficial **Companies House search API** with **no API key**, no browser and no login, for **$1.50 per 1,000 companies** with no start fee. Companies House exports at most 5,000 companies per search; **deep search** splits bigger searches by incorporation date and merges them without duplicates. In local tests (19 October) it returned **all 82,142** active companies with "consulting" in the name in 80 seconds, and **all 14,875** companies incorporated in the last 7 days in 16 seconds.

**Company-level data only.** This actor does not collect officers, directors, secretaries or persons with significant control (PSC). See [Personal data](#personal-data).

> **Store page:** [Companies House Scraper - UK Company Data & New Companies](https://apify.com/rel8ble/companies-house-scraper) on Apify. I built and maintain this actor; it is a paid tool that runs on your own Apify account (Apify's free plan includes monthly credit). This repo holds free, copy-paste examples for calling it from Python and Node.

## What it extracts

One dataset item per company:

- **Company**: `companyNumber`, `companyName`, `companyUrl`.
- **Status and type**: `status` (`active`, `dissolved`, `liquidation` ...), `statusLabel`, `companyType` (`ltd`, `plc`, `llp` ...), `companyTypeLabel`, `companySubtype` (e.g. community interest company).
- **Dates**: `incorporationDate`, `dissolutionDate`.
- **Registered office**: `registeredOfficeAddress`, `postalCode`, `country` (England, Wales, Scotland, Northern Ireland or United Kingdom).
- **Nature of business**: `sicCodes` and `sicDescriptions` ("10710 - Manufacture of bread; ...").
- **With details on** (one extra request per company, no extra charge): full comma-separated address, `statusDetail` ("Active proposal to strike off"), `previousNames` with dates, `accountsNextMadeUpTo`, `accountsNextDueBy`, `accountsLastMadeUpTo`, `accountsOverdue`, `confirmationStatementNextDate`, `confirmationStatementNextDueBy`, `confirmationStatementLastDate`, `confirmationStatementOverdue`, and for overseas companies `overseasIncorporatedIn`, `overseasRegistrationNumber`, `overseasLegalForm`.
- **Where it came from**: `sourceSearch`, `detailsScraped`, `scrapedAt`.

## Sample output

Real rows from `sample-output.json` (a cloud run of the actor), trimmed to a few columns. The full rows are in [`sample-output.json`](sample-output.json).

| companyNumber | companyName | status | companyType | country | detailsScraped |
|---|---|---|---|---|---|
| SP002714 | DUNBAR COMMUNITY BAKERY LIMITED | active | registered-society-non-jurisdictional |  | false |
| 12488363 | JAPANESE BAKERY LONDON LTD | active | ltd | England | false |
| SC548639 | BHAILE CRAFT BAKERY LTD | active | ltd | Scotland | false |
| 15719667 | BLACK RABBIT BAKERY LTD | active | ltd | England | false |
| 10623950 | WILL'S BAKERY LTD | active | ltd | England | false |

## Run it

Get an API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations) and replace `<YOUR_APIFY_TOKEN>` (or set `APIFY_TOKEN`). Both scripts are in [`examples/`](examples/).

### Python

```bash
pip install apify-client
python examples/run.py
```

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/companies-house-scraper").call(run_input={
    "incorporatedInLastDays": 7,
    "maxResults": 0
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

### Node.js

```bash
npm install apify-client
node examples/run.mjs
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/companies-house-scraper').call({
    "incorporatedInLastDays": 7,
    "maxResults": 0
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

### One HTTP call (curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/rel8ble~companies-house-scraper/run-sync-get-dataset-items?token=<YOUR_APIFY_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"incorporatedInLastDays":7,"maxResults":0}'
```

All input fields are documented on the [Store page](https://apify.com/rel8ble/companies-house-scraper) (Input tab). It also runs from the Apify console with no code, on a schedule, and from Make, Zapier, n8n or an AI agent via the [Apify MCP server](https://mcp.apify.com?tools=rel8ble/companies-house-scraper).

## Pricing

**$1.50 per 1,000 companies** (pay per result; one result = one company saved). **No start fee**, and details (accounts and confirmation statement dates, previous names) cost nothing extra. Duplicates, searches with no results, company numbers that do not exist and failed requests are never charged. Apify platform usage is included in that price (no proxy is needed).

## Use cases

- **New company leads**: accountants, banks, insurers, web designers and suppliers get every company incorporated yesterday or this week, filtered by SIC code and area.
- **B2B prospect lists by industry and town**: all active software companies (SIC 62012) in Leeds, all bakeries in Scotland, all LLPs in EC2A.
- **Insolvency and distress leads**: companies in liquidation, administration or with "proposal to strike off", plus overdue accounts and confirmation statements (with details).
- **Market sizing**: count companies per SIC code, region or incorporation year straight from the register.
- **KYC, supplier checks and CRM enrichment**: look up company numbers to add status, registered address and SIC codes to your records.
- **AI agents**: "find active UK software companies incorporated this month in Leeds" maps straight onto the input fields.
- **Scheduled monitoring**: run it daily with `incorporatedInLastDays: 1` and deduplicate on `companyNumber` for each day's new companies, or re-check a list of company numbers weekly and compare `status`.

## FAQ

### Is there an official Companies House API?

Yes, Companies House has a free REST API that needs an API key and has rate limits; its advanced search also stops at 5,000 results. This actor needs no key, goes past the 5,000 limit with deep search and returns ready-to-use rows (with SIC descriptions and postcodes) you can export to CSV or Excel.

### How much does a typical job cost?

$1.50 per 1,000 companies, nothing per run. A daily feed of every new UK company (about 2,500-3,000 a day) is about $4.10 a day or about $124 a month; one SIC code in one city (a few hundred companies) is under $0.75; looking up 500 company numbers for a CRM is about $0.75.

### How do I get newly incorporated companies every day?

Schedule the actor daily with `incorporatedInLastDays: 1` (add `sicCodes` or `locations` to target an industry or area) and deduplicate on `companyNumber`.

### Does it get directors or shareholders?

No, by design. Only company-level data is collected.

### Can I get dissolved or insolvent companies?

Yes: set `status` to `["dissolved"]`, or `["liquidation", "administration", "receivership"]`. Empty `status` = every status.

### Does robots.txt allow this?

The service at find-and-update.company-information.service.gov.uk publishes no robots.txt restrictions (it answers 404). The actor uses the same public search pages and CSV export a visitor uses, spaces requests politely and reads company overview pages only.

**Something is wrong or a field is missing.**
Open an issue on the Issues tab of the actor page with the run ID. It reaches the developer directly.

## Limits

- **5,000 companies per single search** is Companies House's own export limit. Deep search goes past it by searching narrower incorporation-date ranges; in testing it reached 100% of the register's count in all three large searches tried (14,875, 82,142 and 124,751 companies). Companies with no incorporation date on file (a few registered societies) can be missed by a split search. `RUN_SUMMARY` shows the register's count, what was saved and the coverage percent for every search.
- **One SIC code per search.** Companies House filters one SIC code at a time, so several codes run as several searches and are merged without duplicates.
- **Address search is the register's own**: it matches the full registered office address, including the county and second address line, which the search export leaves out. So a "Manchester" search also returns, for example, Altrincham companies in Greater Manchester.
- **Search address format**: without details, `registeredOfficeAddress` is the export's one-line, space-separated form (street, town, country, postcode); details give the full comma-separated address.
- **Registered office, not trading address**: many small companies use their accountant's or a formation agent's address.
- **No phone numbers, e-mails or websites**: Companies House does not publish them.
- **Speed**: search data comes in up to 5,000 companies per request (about 1,000 companies a second). Details add one page per company, about 3-4 companies a second, because requests are spaced politely (at most 4 a second) on a public service.
- **maxResults** counts across all searches in the run; company numbers given directly are always looked up and do not use it up.

## More scrapers

This is one of 150+ scrapers in the [rel8ble catalog](https://github.com/Rel8ble/rel8ble-scrapers-mcp) (leads, trade-fair exhibitors, company registers, B2B suppliers, e-commerce, jobs, real estate). All of them: [apify.com/rel8ble](https://apify.com/rel8ble).

## License

The example code in this repo is MIT licensed. The actor itself is a hosted Apify service, used under Apify's terms.
