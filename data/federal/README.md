# Federal recovery money tracker: data

This folder rebuilds, from public Energy Bureau filings, what LUMA and PREPA were budgeted and approved in federal recovery money for the grid, what they spent or were reimbursed, and where each project stands. The findings note is `reports/Federal money tracker.md`; every figure it prints has a row in `audit/claims.csv` (FED rows).

## Run it

```
python3 data/federal/build_tracker.py     # needs matplotlib for the charts
```

It writes `prepa_projects.csv`, `luma_programs.csv`, `luma_portfolios.csv`, `summary.json` and the two charts in `reports/figures/`.

## Outputs

| File | One row per | Key columns |
|---|---|---|
| `prepa_projects.csv` | PREPA federally funded project | FEMA id, fund, cost estimate (Feb. and Aug. 2026), FEMA approved amount, status, reimbursed (Feb. and Aug. 2026), work stage, expected completion (Feb. and Aug. 2026), months slipped, notes |
| `luma_programs.csv` | LUMA federally funded program | fiscal 2026 budget, spent through March 31 and June 30, 2026, unspent, share spent |
| `luma_portfolios.csv` | LUMA portfolio | budget and spending, fiscal 2025 and fiscal 2026 |

## Sources and how each file was transcribed

The container that built this could not download the PDFs directly, so each table was read from the PDF's text layer through a web reader and typed into the CSVs in `transcribed/`. The check on every transcription is arithmetic: the rows must add up to the totals the filer printed.

| File in `transcribed/` | Source | Check |
|---|---|---|
| `prepa_table_2026-02-27.csv` | [PREPA, Federal Funding and Grid Modernization Report, Feb. 2026](https://energia.pr.gov/wp-content/uploads/sites/7/2026/03/20260303-MI20210004-Federal-Funding-and-Grid-Modernization-Report-Feb-2026.pdf), filed March 3, 2026 | Cost estimate, net amount, reimbursed and net reimbursed columns match the printed totals to the cent |
| `prepa_table_2026-08-31.csv` | [PREPA, Federal Funding Report for August 2026](https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260901-MI20210004-Motion-PREPAs-Federal-Funding-Report-for-August-2026.pdf), filed Sept. 1, 2026 | All five money columns match the printed totals within $2 (the August table rounds to whole dollars) |
| `luma_federal_capital_fy2026.csv` | [LUMA, Q4 FY2026 quarterly report](https://energia.pr.gov/wp-content/uploads/sites/7/2026/08/20260814-MI20200019-Motion-to-Submit-Quarterly-Report-for-the-Fourth-Quarterly-of-Fiscal-Year-2026.pdf) (full year) and [Q3 FY2026 report](https://energia.pr.gov/wp-content/uploads/sites/7/2026/05/20260515-MI20210004-Motion-to-Submit-Quarterly-Report-for-the-Third-Quarter-of-Fiscal-Year-2026.pdf) (nine months) | Portfolio rows sum to the printed subtotal within $0.1 million; programs under 5% of a portfolio are not itemized in the filing and appear as a residual row |
| `luma_federal_capital_fy2025_portfolios.csv` | [LUMA annual report, fiscal 2025](https://energia.pr.gov/wp-content/uploads/sites/7/2025/10/20251028-MI20210004-Motion-Subm-Luma-Annual-Report.pdf), printed p. 29 | Portfolios sum to the printed subtotal |
| `luma_faast_pipeline.csv`, `luma_new_obligations.csv` | LUMA quarterly federal funding reports for the quarters ended [Dec. 31, 2025](https://energia.pr.gov/wp-content/uploads/sites/7/2026/02/20260217-MI20210002-Motion-Quarterly-Report-Federal-Funding-Activities-2Q-FY2026.pdf), [March 31, 2026](https://energia.pr.gov/wp-content/uploads/sites/7/2026/05/20260515-MI20210002-Motion-Submitting-Quarterly-Report-on-Federal-Funding-Activities-for-the-Third-Quarter-of-Fiscal-Year-2026.pdf) and [June 30, 2026](https://energia.pr.gov/wp-content/uploads/sites/7/2026/08/20260814-MI20210002-Motion-Submitting-Quarterly-Report-on-Federal-Funding-Activities-for-the-Fourth-Quarter-of-Fiscal-Year-2026.pdf) | Obligated project counts match the narrative of each report |

## Known problems in the filings

- LUMA's FAASt status tables print total project counts of 2821 and 3171; the rows add to 282 and 317. A footnote marker appears to have merged into the number.
- LUMA's table for Dec. 31, 2025 mixes units ($1.9 labeled millions under a billions header). We use its counts, not its dollars.
- LUMA's "FEMA Obligated T&D Projects" tables do not add across (Section 428 plus 406 does not equal the federal share). We do not use them.
- LUMA's federally funded line "includes capital, general, and administrative charges" per its footnote, though the table is titled capital.
- LUMA's fiscal 2026 figures are preliminary and unaudited.
- PREPA's August 2026 table lists a completion date of March 2025 for the early warning system, which is already past; we keep it as printed.
- PREPA's column headers are fragmented in the text layer. We read the date beside the net amount as the Energy Bureau approval date and the "Approval Amount" column as FEMA's approval. Both readings are flagged in the ledger.

## Not yet reached

FEMA's OpenFEMA project data, the COR3 transparency portal and HUD's DRGR reports all refused automated requests. A public records request to COR3 for disbursements by FEMA project number would let this tracker match LUMA's programs to FEMA's own payment records.
