# eBay and GameStop merger research

A source library for independent research. It contains official eBay filing PDFs and a link-only index to GameStop filings. It also holds one dated analysis built on those filings.

## Analysis

- [GameStop–eBay merger analysis](gme-ebay-merger-analysis.md) (December 30, 2026): deal terms, analyst targets, standalone value, share-sale dilution and merger scenarios. Estimates, not investment advice.
- [GameStop insider buying](gme-insider-buying.md) (December 30, 2026): every insider purchase found since January 2025, with 2026 sales for context. Data: [gme_insider_transactions.csv](gme_insider_transactions.csv).
- [deal_model.py](deal_model.py): the model behind it. Run `python3 deal_model.py`; no packages needed.

## Reports

- [eBay annual Form 10-K reports, FY2015–FY2025](ebay_annual_reports_2015-2025.zip): 11 PDFs linked from eBay Investor Relations.
- [eBay quarterly Form 10-Q reports, 2026 Q1–Q3](ebay_quarterly_reports_2026_Q1-Q3.zip): all three 2026 quarterly reports available as of December 30, 2026.
- [eBay filing index](ebay_files_manifest.csv): source links, filing dates, file sizes and SHA-256 hashes for the eBay reports in the archives.
- [GameStop annual and quarterly report index](gamestop_reports_index.md): 11 annual Form 10-K reports for FY2015–FY2025 and all three 2026 Form 10-Q reports, each linked to its official SEC filing document. These GameStop reports are links only, not copies stored in this repository. The [CSV index](gamestop_reports_link_index.csv) includes accession numbers and filing-index URLs.

## GameStop download note

GameStop's Investor Relations page links to SEC EDGAR for its annual and quarterly reports. During this repo build, direct SEC archive downloads returned HTTP 403 in the file-fetch environment, so the GameStop reports could not be copied into the repo. The index preserves the official filing links.

## Sources

- eBay Annual Reports: https://investors.ebayinc.com/financial-information/annual-reports/default.aspx
- eBay SEC Filings: https://investors.ebayinc.com/financial-information/sec-filings/
- GameStop Investor Relations page supplied for this project: https://investor.gamestop.com/overview/default.aspx
- SEC EDGAR company submissions: https://data.sec.gov/submissions/CIK0001065088.json (eBay), https://data.sec.gov/submissions/CIK0001326380.json (GameStop)

The eBay archives contain original PDFs without edits. Per-file source URLs, filing dates where available, sizes and SHA-256 hashes are in the archive manifests. GameStop rows include filing dates, period ends, accession numbers and official SEC document links.
