# What a strong CNE paper does, and how our report will do it

Dec. 1, 2026. Working plan for turning the op ed "LUMA se va, ¿ahora qué hacemos?" into a full policy report. This file is a plan, not a published document, so it is not covered by the claims ledger. The scorecard at the end is filled in after the report is drafted and audited.

## The reports we studied

We read seven papers by the Center for a New Economy, all by Sergio M. Marxuach, its policy director. Three were read for the earlier comparison (`internal/Comparison with CNE.md`); four were added for this plan.

| Report | Date | Type | What it does best |
|---|---|---|---|
| Restructuring the Puerto Rico Electricity Sector | August 2005 | Research paper, about 46 pages | History, eight numbered tables, growth rates and peer benchmarks against U.S. public utilities |
| Darkness Visible | June 2010 | Research paper, about 41 pages | Verdict first summary, financial ratios over seven years against the APPA median |
| Another Look at the PREPA LUMA Agreement | September 2022 | Policy brief, 11 pages | Clause by clause reading of the contract, three named scenarios, cost per customer |
| Analysis of PR100 Summary Report | March 2024 | Policy brief, 18 pages | Reproducible arithmetic, named decision owner, list of missing information |
| Let's Get Going | May 2024 | Policy brief, at least 27 pages | Tradeoffs stated as choices, rates in cents per kWh, page cites to the primary study |
| Connecting the Dots | October 2024 | Policy brief, at least 19 pages | Whole system overview, contract reading, savings against fees |
| PREPA Title III: Threading the Needle | March 2026 | Policy brief, seven pages | Turns a debt settlement into cents per kWh with a stated financing assumption |

What none of the seven does well, and where we can beat them: none has a methods section, only two have anything like an executive summary, none puts dates on its recommendations, citations range from numbered footnotes (2005) to almost none (2026), and at least three contain figures that do not reproduce from their own inputs (2005 Table 2, 2024 PR100 brief's 66% to 83% rate rise, 2026 settlement range).

## The rubric: 14 elements of CNE at its best

Each element names where CNE does it, how our report will do it, the material we already have, and the test we will apply before calling it met.

**1. The verdict comes first.** *Darkness Visible* opens with bold one line findings, each followed by evidence. Ours: a one page executive summary of six to eight claim headers in bold, each with the number that backs it. Test: a reader who stops after page one knows the problem, the proposal, its cost, the main risk and the first three actions.

**2. A clear question tied to a real decision.** The 2022 LUMA brief asks what happens next and by when. Ours: state the decision (who owns and runs the grid after LUMA) and the hard dates (Nov. 25, 2027 transition deadline, September 2027 FEMA mitigation deadline, Title III). Test: the decision and its clock are in the first two paragraphs of the body.

**3. Long memory.** The 2005 and 2010 papers trace PREPA's history and say what has and has not changed. Ours: a short history of the three groups that have run the grid (parties, contractors, creditors), each with dated evidence. Material: `prepa_independence_history.md`, op ed, governance note. Test: at least five dated events from 1941 to 2026, each ledgered.

**4. A data profile of the system in tables.** The 2005 paper has eight numbered tables. Ours: numbered tables for price and bill makeup, reliability, generation adequacy, federal money and household burden. Material: EIA, PREB rate order, GAO, Census. Test: at least five numbered tables in the body, each with source lines.

**5. Peer benchmarks.** 2005 and 2010 benchmark PREPA against the APPA median. Ours: Puerto Rico's outage hours and frequency against the U.S. and five states from EIA's 2025 data, and a governance and credit comparison with island and public peers (Guam, Long Island, Kauai, Golden State Energy). Test: one reliability benchmark table and one peer governance table.

**6. Close reading of the governing documents.** The 2022 brief reads the LUMA contract section by section. Ours: a section on what the LUMA contract and the Supreme Court ruling say about the exit, and a section on what the 1974 Trust Agreement and PROMESA say about the transfer. Test: each clause we rely on is quoted or paraphrased with its section number in a footnote and a ledger row pointing to the primary text.

**7. Named options judged against stated criteria.** The 2022 brief's three scenarios; the PR100 briefs' scenario labels. Ours: five options (new private operator, return to PREPA, sale, a cooperative or municipal split, and the public trust) scored against seven tests (bankruptcy, Oversight Board and law, federal money, politics, rates, reliability, clock). Material: governance note scorecard. Test: one scorecard table, with the scoring labeled as our judgment.

**8. Everything priced on the bill.** *Threading the Needle* turns a settlement into cents per kWh; the 2022 brief into dollars per customer. Ours: every option and risk in cents per kWh and dollars a month on an 800 kWh bill, plus share of median household income. Material: cost model, Title III table. Test: every dollar figure over $100 million that matters to the choice has a bill translation next to it.

**9. Financing stated, not assumed.** *Threading the Needle* states 35 years at 4.5% to 5%. Ours: how the trust pays its setup (rates, bonds at three rates, appropriation) and what a public grid owner's credit looks like, using Guam's investment grade ratings as a peer. Test: a financing table with stated terms.

**10. Arithmetic anyone can rerun, with sensitivity.** The PR100 brief's numbers reproduce; the 2005 Tables 3 and 4 growth rates reproduce. Ours: every own calculation in the ledger's `calc` column, model tables generated by code, a sensitivity table, and a range rather than a point where inputs are uncertain. Test: `audit/check.py --strict` passes, and the model tables match the code.

**11. Tradeoffs and the other side, stated fairly.** "Not all of our electric power troubles can be blamed on LUMA" (2022). Ours: a section of objections to the trust, answered or conceded, including that PREPA is cheaper on paper and that the savings are small. Test: at least five named objections, at least two conceded in part.

**12. Limits and data gaps, named.** The PR100 brief ends with a list of what is still needed. Ours: a section on what we do not know, with each gap and who could close it. Test: every open question names the document or agency that would settle it.

**13. Recommendations with owners.** "We strongly recommend that the PREB be in charge" (2024). Ours, going further than CNE: numbered recommendations, each with the actor responsible and a date. Test: every recommendation has an actor and a deadline in a timeline table.

**14. Pincites to primary sources.** The 2024 briefs cite page numbers in the DOE study about 50 times. Ours: links to primary documents with page or section in footnotes, and the ledger row for every claim. Test: no number or link without a ledger row; primary sources preferred where we have read them.

## Two things we add that CNE does not have

**A methods section.** None of the seven papers has one. Ours says what the cost model includes and leaves out, how the benchmark is built, and what counts as our judgment.

**An audit trail.** Every claim in `audit/claims.csv`, the strict check as the publish gate, and a short audit summary that scores the report against this rubric.

## Map from rubric to report sections

| Report section | Rubric elements |
|---|---|
| Executive summary | 1 |
| 1. The decision and the clock | 2 |
| 2. The system in numbers | 4, 5, 8 |
| 3. Why the grid keeps failing: three sets of hands | 3, 6 |
| 4. What LUMA's exit costs: reading the contract | 6, 8 |
| 5. The options | 7 |
| 6. The proposal: a public trust for the grid | 5, 6 |
| 7. What it costs and how to pay for it | 8, 9, 10 |
| 8. Federal money: the bigger risk | 8, 12 |
| 9. The bankruptcy route | 6, 8 |
| 10. Objections and what would change our view | 11 |
| 11. Recommendations and timeline | 13 |
| 12. What we do not know | 12 |
| Methods and sources | 10, 14 |

## Data to pull from the web

| Data | Source | Status |
|---|---|---|
| Outage hours and frequency, Puerto Rico 2021 to 2025 | EIA Today in Energy, Aug. 10, 2026 and Aug. 13, 2025 | Pulled |
| U.S. and state SAIDI and SAIFI, 2024 and 2025 | EIA Electric Power Annual, tables 11.1 and 11.3 | Pulled |
| How LUMA measures reliability and what it excludes | PREB order of April 2, 2026 | Pulled |
| Rooftop solar and batteries | EIA Today in Energy, April 2, 2026 | Pulled |
| Median household income | Census, May 28, 2025 | Pulled |
| Federal money obligated and spent | GAO-26-107772; LUMA FY2025 annual report | Pulled (GAO in ledger; LUMA new) |
| Rate, fuel charge, bill | PREB orders; Primera Hora | In ledger |
| Peer credit and governance | Guam Power Authority; Long Island | Guam pulled; LIPA in ledger |
| LUMA contract exit clauses | Executed O&M agreement | Being read |
| Monthly SAIDI values for LUMA | PREB docket MI-2019-0007 Excel exhibits | Not in PDFs; use EIA |
| Utility level cost per customer | EIA-861 files | Not reachable from this environment; noted as a gap |

## Asked of the library

FEMA's PAPPG version 2, Moody's or S&P reports on Long Island and Guam, and the full 1974 Trust Agreement.

## Audit loop

After each section: run `audit/check.py`, fix coverage, then reread the section against its rubric elements and the style rules (AP style, no em dashes, no hyphens in prose, sentence case headings, one through nine spelled out, % symbol, dates). After the full draft: run `--strict`, then score every element and write the scorecard below.

## Scorecard

Filled in after the audit. See `internal/Audit summary.md`.
