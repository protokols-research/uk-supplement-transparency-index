# UK Supplement Transparency Index

**What can a shopper check before buying a supplement online?** On 9 December 2026 we reviewed 100 UK-facing product listings, one per brand. Six listings mentioned testing without giving us enough evidence to verify a result. One met the full laboratory check.

| Evidence sought | Confirmed | Partial | Unconfirmed |
| --- | ---: | ---: | ---: |
| Product or lot laboratory results | 1 | 6 | 93 |
| Full ingredient quantities | 4 | 75 | 21 |
| Geographic origin of named ingredients | 10 | 10 | 80 |
| Independently verifiable manufacturing details | 0 | 6 | 94 |
| Certificate verifiable with its issuer | 2 | 9 | 89 |
| Explicit cost per serving | 3 | 0 | 97 |

Each row covers the same 100 listings. The rows overlap. Adding the confirmed counts would count some listings more than once if they met several checks.

**Why the source matters.** Retailers hosted 91 of the pages and brands hosted nine. A manufacturer may publish more evidence elsewhere. An unconfirmed result means we could not establish the disclosure from the material we reviewed. It says nothing about whether a product was tested, safe or effective.

[Aggregate CSV](disclosures.csv) · [Selection and assessment rules](METHODOLOGY.md) · [Blank audit sheet](worksheet.csv)

## Repeat the audit

Use a local copy of the worksheet. Record one anonymous ID per listing and one decision per column using the three labels above. Run `python3 summarise.py /path/to/completed.csv` to print totals. Run `python3 summarise.py` to check the published table. Python 3.10 or later is sufficient.

Keep individual observations private. Only publish the counts. The aggregate table supports checking the arithmetic. It cannot be used to reconstruct individual decisions.

## Citation

> Protokols Research (2026). UK Supplement Transparency Index, first disclosure audit, 9 December 2026. https://github.com/protokols-research/uk-supplement-transparency-index

[Protokols](https://www.protokols.co.uk/) sells supplements and funded this audit. For corrections, open an issue with the criterion and edition. Please omit product names, listing links and commercial records.
