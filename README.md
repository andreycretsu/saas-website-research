# SaaS website research data (2026)

Open data from four studies of how B2B SaaS companies let buyers see, price, sign up for and learn their product. Collected in November 2026 by [Cueston](https://cueston.com), an AI demo and user onboarding platform for SaaS. We sell in this market, so the methods and limits are written out below and the data is here to check.

| File | What it covers | Rows | Write-up |
| --- | --- | --- | --- |
| `data/saas-after-hours-2026.csv` | What a visitor can do on a B2B SaaS homepage without a human | 500 sites, 461 analysed | [After-hours buyer study](https://cueston.com/blog/saas-website-after-hours-buyer-study) |
| `data/saas-pricing-pages-2026.csv` | What SaaS pricing pages show | 461 sites, 237 pricing pages read | [Pricing page study](https://cueston.com/blog/saas-pricing-page-study) |
| `data/saas-signup-flows-2026.csv` | Where the "Get started" button leads and what the first sign-up screen asks | 194 sites, 169 loaded, 104 forms read | [Sign-up study](https://cueston.com/blog/saas-signup-ux-get-started-promise) |
| `data/saas-onboarding-demo-tools-2026.csv` | Which product tour and interactive demo tools SaaS companies use | 26 tools across 1,125 companies | [Onboarding and demo tools study](https://cueston.com/blog/saas-onboarding-demo-tools-study) |

## Main findings

**Seeing the product (461 homepages, 13 November 2026)**

- 51% give a visitor no way to try the product: no sign-up and no interactive demo.
- 70% have a "book a demo" or "talk to sales" button. 47% have a self-serve sign-up or trial.
- 33% offer nothing a visitor can do immediately.
- 3.5% use an interactive demo tool, and 1.5% run an AI agent.

**Pricing (237 pricing pages, 14 November 2026)**

- 71% show at least one price.
- 43% charge by usage and 29% per seat.
- 41% have a free plan. 18% state a trial length, most often 14 days.
- The median stated annual discount is 20%.

**Signing up (169 start buttons, 14 November 2026)**

- 62% of start buttons led to a sign-up form, and 19% to a demo or sales form.
- The median first screen asks for 2 fields.
- 55% of the 104 forms offer Google sign-in, and 9% offer Microsoft.

**Onboarding and demo tools (1,125 companies found using one)**

- Pendo was found at 338 companies, Storylane at 206, Navattic at 158 and Appcues at 97.
- 63% use a product tour tool, 45% an interactive demo tool and 9% use both. These three shares come from the company list, which isn't published, so they can't be recomputed from the CSV.

Run `python3 reproduce.py` to recompute the other figures from the CSV files. It needs no packages.

## How the data was collected

**Homepages, pricing pages and sign-up flows.** We took a random sample of 500 active companies with at least 5 people, tagged B2B or SaaS in the [Y Combinator directory](https://www.ycombinator.com/companies) and opened each homepage in headless Chrome. The pricing study followed links labelled "Pricing" or "Plans": of the 459 homepages that loaded, 246 had one and 237 of those pages loaded. The write-up's shares of all homepages use 450 sites, leaving out the 9 whose pricing page didn't load. The sign-up study followed the first self-serve button and stopped at the form; no accounts were created.

**Onboarding and demo tools.** We matched the scripts on company websites against each vendor's script address, and added public records such as vendor customer pages and published subprocessor lists. The file is aggregate, one row per tool.

## Limits

- The first three files cover Y Combinator companies, so they lean towards younger, US-based startups. Companies listed with fewer than 5 people are not included.
- Text matching was in English. Tools that load only after a click, a form or cookie consent are missed.
- The tools file is **not** a random sample. Every company is in it because we found a tool, so its percentages are shares of that list, not adoption rates across SaaS.
- Pendo's count includes 186 companies that name it in a subprocessor list, which makes it easier to find than most tools.
- This is a snapshot from November 2026. Websites and prices change.

## Columns

Yes/no columns are empty when the page wasn't read.

- **After-hours:** `in_analysis` (homepage loaded), `demo_cta`, `self_serve_cta`, `pricing_link`, `demo_page_has_form` are yes/no. `live_chat`, `ai_agent`, `interactive_demo`, `scheduler` and `video` hold the name of the tool detected, or are empty.
- **Pricing:** `shows_price` means at least one price with a period or unit. `trial_days` and `annual_discount_pct` are filled only when the page states them.
- **Sign-up:** `destination` is where the button led. `first_screen_fields` counts visible fields on the first screen. Sign-in columns are yes/no.
- **Tools:** `companies` is the number found using the tool. `script_seen_by_scan`, `named_on_vendor_customer_page` and `named_in_subprocessor_list` show the kind of evidence; a company can have more than one.

## Licence and citation

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use it, chart it and quote it, with a link to the write-up you used or to this repository.

> Cretsu, A. (2026). SaaS website research data (2026) [Data set]. Cueston. https://doi.org/10.5281/zenodo.25661947

Found a mistake? Open an issue.

## Corrections

- **28 December 2026:** six rows in `saas-signup-flows-2026.csv` had the wrong destination: Heyfood, Lumina, Matidor.com, Dripos, Text Blaze and Peakflo. Vaibhav Singhal of Needle found the first three. They are dated in the new `corrected_on` column. The share of start buttons that open a sales form went from 18% to 19%.
