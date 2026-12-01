"""Ledger rows for reports/Federal money tracker.md. Run to (re)write them into audit/claims.csv."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DOC = "reports/Federal money tracker.md"
D = "2026-12-01"
V, VC = "verified", "verified_caveat"
P, O, OP = "primary", "own_calc", "opinion"
L4Q = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/08/20260814-MI20200019-Motion-to-Submit-Quarterly-Report-for-the-Fourth-Quarterly-of-Fiscal-Year-2026.pdf"
L3Q = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/05/20260515-MI20210004-Motion-to-Submit-Quarterly-Report-for-the-Third-Quarter-of-Fiscal-Year-2026.pdf"
LAR = "https://energia.pr.gov/wp-content/uploads/sites/7/2025/10/20251028-MI20210004-Motion-Subm-Luma-Annual-Report.pdf"
F4 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/08/20260814-MI20210002-Motion-Submitting-Quarterly-Report-on-Federal-Funding-Activities-for-the-Fourth-Quarter-of-Fiscal-Year-2026.pdf"
F3 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/05/20260515-MI20210002-Motion-Submitting-Quarterly-Report-on-Federal-Funding-Activities-for-the-Third-Quarter-of-Fiscal-Year-2026.pdf"
F2 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/02/20260217-MI20210002-Motion-Quarterly-Report-Federal-Funding-Activities-2Q-FY2026.pdf"
PFEB = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/03/20260303-MI20210004-Federal-Funding-and-Grid-Modernization-Report-Feb-2026.pdf"
PAUG = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260901-MI20210004-Motion-PREPAs-Federal-Funding-Report-for-August-2026.pdf"
GAO = "https://files.gao.gov/reports/GAO-26-107772/index.html"
DATA = "data/federal/README.md; data/federal/build_tracker.py; data/federal/summary.json"
TR = "Transcribed from the PDF text layer; column sums match the printed totals (data/federal/README.md)."

R = [
("01", "Header: first edition Dec. 1, 2026; rows FED-01 to FED-30.", "1;2026;01;30", "", V, OP, DOC, "Header", "", "", "", ""),
("02", "LUMA's federally funded budget for fiscal 2026 (year ended June 30, 2026) was $1,207.2 million; it spent $581.9 million.", "1,207.2;30;2026;581.9;14", L4Q, VC, P, L4Q, "Table 'T&D Capital Expenditures, Federally Funded, Preliminary Results', total row; filed Aug. 14, 2026", DATA, "Preliminary and unaudited per LUMA; the text says so.", "", ""),
("03", "Share of fiscal 2026 federal budget spent: 48%.", "48", L4Q, V, O, L4Q, "Total row", DATA, "", "100*581.9/1207.2", "48.2"),
("04", "Fiscal 2025: same federally funded budget of $1,207.2 million, spent $684.1 million, 57%.", "2025;684.1;57", LAR, V, P, LAR, "'Summary of FY2025 Spending', printed p. 19; federally funded capital table, printed p. 29", DATA, "", "100*684.1/1207.2", "56.7"),
("05", "Two years: budgeted $2,414.4 million, spent $1,266.0 million.", "2,414.4;1,266.0", "", V, O, DATA, "Sum of FED-02 and FED-04", DATA, "", "1207.2*2", "2414.4"),
("06", "Two year spending sum.", "", "", V, O, DATA, "", DATA, "", "581.9+684.1", "1266.0"),
("07", "Four large programs below a quarter of budget in fiscal 2026: distribution line rebuild 12%, vegetation 20%, grid automation 24%, microgrid and batteries 4%; together $429.3 million budgeted, $69.0 million spent.", "12;20;24;4;429.3;69.0", L4Q, V, O, L4Q, "Portfolio program tables, FY2026 budget and YTD actual: 111.1/13.0; 158.2/32.3; 90.0/21.2; 70.0/2.5", DATA, "", "111.1+158.2+90.0+70.0", "429.3"),
("08", "Spending of the four programs sums to $69.0 million.", "", "", V, O, DATA, "", DATA, "", "13.0+32.3+21.2+2.5", "69.0"),
("09", "Pole and conductor repair and substation work ran over budget; LUMA attributes shortfalls to FEMA obligations and slow procurement for federally funded work.", "", L3Q, V, P, L3Q, "Q3 FY2026 report pp. 21, 23, 27; Q4 report federal funding factors", DATA, "", "", ""),
("10", "PREPA manages 25 federally funded projects with cost estimates totaling about $3.87 billion; at Aug. 31, 2026 FEMA had approved five, 19 awaited approval and one was denied.", "25;3.87;31;2026;19", PAUG, VC, P, PAUG, "Table 'PREB Approved Projects Federal Approval & Funding', Aug. 31, 2026", DATA, TR + " Status groups are ours: approved means a dollar amount in the approval column.", "", ""),
("11", "PREPA's table dates the approval of 18 of the 19 waiting projects to 2021.", "18;19;2021", PAUG, VC, P, PAUG, "Date column beside the amount net of cost share", DATA, "We read the date column as the Energy Bureau approval date (the table lists 'PREB Approved Projects'); the column header is fragmented in the text layer.", "", ""),
("12", "PREPA reimbursed $88.0 million, about 2.3% of estimated cost.", "88.0;2.3", PAUG, V, O, PAUG, "Totals row: 88,021,453 reimbursed; 3,870,792,803 cost estimate", DATA, "", "100*88021453/3870792803", "2.27"),
("13", "Feb. 27 to Aug. 31, 2026: expected completion pushed back for 17 of 21 projects with dates in both reports, by 14 months on average.", "27;31;2026;17;21;14", PFEB + ";" + PAUG, V, O, PAUG, "Anticipated date of completion, both reports", DATA, "Computed in build_tracker.py (prepa_slip_*).", "", ""),
("14", "$1,111,422,980.66 in Guajataca Dam mitigation costs approved by FEMA, PREPA and COR3 but not yet obligated.", "1.1;1,111,422,980.66", PAUG, V, P, PAUG, "Note F", DATA, "", "", ""),
("15", "FEMA's hazard mitigation money for the grid can expire in September 2027; our reading is that the Guajataca mitigation falls under it.", "2027;26;107772", GAO, VC, P, GAO, "Table 2 note a: 'before they expire in September 2027'", "Same as AL-82", "The link between the Guajataca money and the deadline is our reading, labeled as such in the text.", "", ""),
("16", "Every transition of the last five years runs through the federal machinery; a messy handover adds months.", "", "", V, OP, DOC, "Why this matters", "", "", "", ""),
("17", "Table 1: LUMA federally funded spending by portfolio, fiscal 2025 and 2026, with shares.", "351.6;249.8;71;223.9;64;273.9;139.4;51;112.6;41;278.6;78.9;28;74.8;27;119.0;116.0;97;112.1;94;113.8;87.1;77;33.1;29;28.9;12.3;43;12.8;44;17.7;0.6;3;0.8;5;23.7;1", LAR + ";" + L4Q, V, P, LAR, "FY2025 annual report p. 29; Q4 FY2026 report federal capital table", DATA, "Shares computed in data/federal/luma_portfolios.csv.", "", ""),
("18", "Fiscal 2026 includes $11.7 million for the priority stabilization plan with no federal budget line.", "11.7", L4Q, V, P, L4Q, "Federal capital table, PSP row", DATA, "", "", ""),
("19", "Chart and text: LUMA quotes on obligation delays and procurement, and that fiscal 2026 budget assumptions 'no longer align with the active projects'; chart covers programs of $50 million or more.", "50;15", L3Q, V, P, L3Q, "Q3 FY2026 report pp. 17, 23, 27", DATA, "", "", ""),
("20", "Fiscal 2025 underspent by $523.1 million and the fiscal 2026 federal budget repeats it portfolio by portfolio.", "523.1", LAR, V, P, LAR, "Printed p. 29 variance; compare FED-17", DATA, "", "1207.2-684.1", "523.1"),
("21", "Table 2: LUMA FEMA fixed cost pipeline by stage, Dec. 31, 2025, March 31, 2026, June 30, 2026, and new obligations per quarter.", "31;2025;2026;30;204;211;222;27;40;51;43;14;20;11;240.65;461.73;131.5", F4 + ";" + F3 + ";" + F2, VC, P, F4, "Sections 2.1.1 and 1.4 of each report", DATA, "Printed count totals (2821, 3171) are typos for 282 and 317; Dec. 31, 2025 dollar units are inconsistent and not used.", "", ""),
("22", "About 15 projects a quarter over three quarters.", "15", "", V, O, DATA, "", DATA, "", "(14+20+11)/3", "15"),
("23", "At June 30, 2026, 43 scopes worth an estimated $1.7 billion awaited obligation; the Energy Bureau authorized 101 projects worth about $1.5 billion on June 18, 2026.", "1.7;101;1.5;18", F4, V, P, F4, "Section 2.1.1; narrative on Attachment A", DATA, "", "", ""),
("24", "Table 3: PREPA projects by group, Aug. 31, 2026 (cost estimate, FEMA approved, reimbursed).", "3;1.80;14.6;567.0;558.0;2.6;100.0;58.2;2;13.0;4.0;1.07;8.6;320.8;2.47", PAUG, VC, O, PAUG, "Rows 15, 18, 19, 24 and 25, the 19 unapproved rows, row 23", DATA, TR + " Groupings are ours.", "", ""),
("25", "PREPA's printed totals match ours within $2.", "2", PAUG, V, O, DATA, "Totals row", DATA, "", "", ""),
("26", "Of $26.5 million added in reimbursements from February to August, $19.9 million was the early warning system and $5.4 million Guajataca Dam.", "26.5;19.9;5.4", PFEB + ";" + PAUG, V, O, DATA, "Reimbursed expenses, rows 15 and 19", DATA, "", "88021453-61522458.05", "26498995"),
("27", "Toro Negro moved from September 2026 to October 2029, Río Blanco from September 2026 to September 2029; two projects show earlier dates.", "2026;2029", PFEB + ";" + PAUG, V, P, PAUG, "Rows 21, 22, 19, 24", DATA, "", "", ""),
("28", "PREPA notes: land appraisals (T), geotechnical studies (O, P, Q), federal design partner 'reduced resources' (M), DSOWs with FEMA (R), environmental review; FEMA denied the turbine appeal June 15, 2025 and PREPA seeks DOE money (C); six dredging projects await confirmation of added mitigation (S).", "15;2025", PAUG, V, P, PAUG, "Notes C, M, O, P, Q, R, S, T; February notes H, J, N on EHP", DATA, "", "", ""),
("29", "Measured versus estimated; OpenFEMA, COR3 portal and HUD DRGR were not reached; 262 obligated LUMA projects.", "262;2027", "", V, OP, DOC, "Methods and gaps", DATA, "", "", ""),
("30", "Recommendations: project level federal budget, monthly COR3 disbursements, obligate before September 2027.", "", "", V, OP, DOC, "What should change", "", "", "", ""),
]


def rows():
    out = []
    for (n, claim, nums, urls, status, kind, best, loc, ev, fix, calc, exp) in R:
        if n == "10":
            claim = "PREPA manages 25 federally funded projects with cost estimates totaling about $3.87 billion; at Aug. 31, 2026 four show FEMA 'Approved', a fifth (Guajataca Dam) 'Phase I Approved', 19 awaited approval and one was denied."
            fix = (fix + " " if fix else "") + "Third audit Dec. 1, 2026: 'approved five' overstated; row 15 reads 'Phase I Approved'. Text now says four plus the first phase of a fifth."
        out.append({"id": f"FED-{n}", "doc": DOC, "line": "", "claim": claim, "numbers": nums,
                    "doc_urls": urls, "status": status, "source_kind": kind, "best_source": best,
                    "locator": loc, "evidence_note": ev, "fix": fix, "checked_on": D, "calc": calc, "expected": exp})
    return out


if __name__ == "__main__":
    led = ROOT / "audit" / "claims.csv"
    with led.open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f); fields = rd.fieldnames; keep = [r for r in rd if r["doc"] != DOC]
    with led.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n"); w.writeheader(); w.writerows(keep + rows())
    print(f"wrote {len(R)} rows for {DOC}")
