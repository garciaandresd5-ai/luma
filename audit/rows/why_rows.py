"""Ledger rows for reports/Why the money sits.md. Run to (re)write them into audit/claims.csv."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DOC = "reports/Why the money sits.md"
D = "2026-12-01"
V, VC = "verified", "verified_caveat"
P, S, O, OP = "primary", "secondary", "own_calc", "opinion"
EV = "research/federal-money/federal_spending_causes.md"
GAO = "https://files.gao.gov/reports/GAO-26-107772/index.html"
OMA = "https://docs.pr.gov/files/P3-PublicaPrivadas/Projects/Projects/TD%20-%20LUMA/OM%20Agreement/executed-consolidated-om-agreement-td.pdf"
L4Q = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/08/20260814-MI20200019-Motion-to-Submit-Quarterly-Report-for-the-Fourth-Quarterly-of-Fiscal-Year-2026.pdf"
EDJ = "https://eldiariony.com/2026/07/23/cor3-dice-que-informe-de-la-gao-sobre-fondos-federales-para-la-red-electrica-no-contempla-avance-de-proyectos-este-ano/"
EDF = "https://eldiariony.com/2026/02/07/aee-debera-restituir-a-luma-energy-cientos-de-millones-en-fondos-federales-de-fema-que-habian-sido-paralizados/"
PREB227 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/02/20260227-MI20210002-Resolution-and-Order.pdf"
PRP = "https://puertoricoposts.com/53264/"
ESN = "https://esnoticiapr.com/atribuyen-desaceleracion-en-desembolsos-de-reconstruccion-a-restricciones-de-fema/"
END = "https://www.elnuevodia.com/noticias/gobierno/notas/son-super-alto-riesgo-luma-energy-se-expone-a-devolver-sobre-333-millones-en-adelantos-federales/"
P731 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/08/20260731-MI20210004-Motion-for-Reconsideration-of-the-July-13-2026-Resolution-and-Order.pdf"
BRIEF = "https://energia.pr.gov/wp-content/uploads/sites/7/2023/05/20230511-LUMAs-Brief-in-support-of-the-Request-For-Approval-of-the-Proposed-Annex-IX-to-the-TD-OMA-LUMAS-Performance-Metrics-Targets.pdf"
PAUG = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260901-MI20210004-Motion-PREPAs-Federal-Funding-Report-for-August-2026.pdf"
DATA = "data/federal/luma_underspend_by_cause.csv; data/federal/build_tracker.py"
NEWS = "News report of an official's statement; the statement is attributed in the text."

R = [
("01", "Header and section headings Cause 1 to Cause 5: Dec. 1, 2026; rows WHY-01 to WHY-30.", "1;2026;01;30;2;3;4;5", "", V, OP, DOC, "Header", "", "", "", ""),
("02", "Short answer: obligation delays account for $339.0 million and the cut and reshuffled project list for $253.1 million of LUMA's unspent federal budget, by LUMA's own explanations; PREPA says LUMA waits on more than $1 billion in reimbursements; fiscal 2026.", "2026;339.0;253.1;1", L4Q, VC, O, L4Q, "Program variance explanations, pp. 18 to 31", DATA + "; " + EV, "Grouping by cause is ours, built from LUMA's per program explanations; labeled in text. The $1 billion is PREPA's claim (WHY-17).", "", ""),
("03", "COR3 is the recipient and passes FEMA money to PREPA; PREPA remains applicant for FEMA reimbursement (contract Sec. 1.2(i)); GAO: COR3 may 'disburse payments as reimbursements, meaning funds are disbursed once PREPA has expended the money and requested reimbursement.' (Second audit Dec. 1, 2026: the earlier 'initial funding' quote was not found in GAO pp. 1 to 28 and was replaced.)", "1.2;26;107772", GAO + ";" + OMA, V, P, GAO, "GAO letter and 'PREPA's financial condition'; OMA Sec. 1.2(i) p. 33", EV, "", "", ""),
("04", "COR3 interim director, July 2026: federal disbursements are not automatic once funds are obligated.", "23", EDJ, VC, S, EDJ, "El Diario NY, July 23, 2026, quoting María L. Marín Colón", EV, NEWS, "", ""),
("05", "Obligation delay programs (streetlights, meters, vegetation, automation, pole replacements) left $339.0 million unspent, 53% of the gross unspent by underspending programs.", "339.0;53", L4Q, V, O, DATA, "LUMA Q4 FY2026 program tables and variance text", DATA, "", "100*339.0/645.5", "52.5"),
("06", "GAO: as of July 2025 all 14 FEMA EHP staff for the grid were temporary; turnover 3% in 2021 to 19% in 2024; hiring freeze; eight positions short; EHP review can add 'months or years'.", "2025;14;3;2021;19;2024", GAO, V, P, GAO, "'Federal and local agency staff capacity and turnover'; 'Project review processes'; Agency comments", EV, "", "", ""),
("07", "DHS secretary review of grant awards over $100,000 from June 2025, submitted weekly, rescinded April 2026; FEMA did not approve some vegetation cost estimates; 'back and forth between LUMA Energy and FEMA'.", "2025;100,000;2026", GAO, V, P, GAO, "'Project review processes'; Figure 7 note g; 'Vegetation clearing and management'", EV, "", "", ""),
("08", "August 2025 consolidated FAASt list cut active T&D projects from 571 to 282 (LUMA's words).", "2025;571;282", L4Q, V, P, L4Q, "Federal Funding Factors, p. 16", EV, "", "", ""),
("09", "Energy Bureau counted 289 inactive projects with about $402 million incurred (reported Feb. 7, 2026).", "289;402;7;2026", EDF, VC, S, EDF, "El Diario NY, Feb. 7, 2026, citing the Bureau's Feb. 5, 2026 order", EV, "Secondary report of the Bureau's figures; the Feb. 5 order itself not read.", "", ""),
("10", "Feb. 27, 2026 Bureau order: about $600 million reserve 'is not justified', would constrain reconstruction; expects 'more than $1 billion' restored after reconciliation.", "27;2026;600;1", PREB227, V, P, PREB227, "p. 4", EV, "", "", ""),
("11", "Bureau authorized 101 projects, about $1.5 billion, on June 18, 2026; by June 30 most not reactivated in FEMA's grants system.", "101;1.5;18;2026;30", L4Q, V, P, L4Q, "Federal Funding Factors", EV, "", "", ""),
("12", "Programs citing paused engineering pending prioritization left $253.1 million unspent, 39%.", "253.1;39", L4Q, V, O, DATA, "LUMA Q4 FY2026 variance text", DATA, "", "100*253.1/645.5", "39.2"),
("13", "LUMA told legislators in September 2025 that PREPA's priority tiers led FEMA to pull 224 LUMA projects worth about $6.6 billion from review.", "2025;224;6.6;23", PRP, VC, S, PRP, "Puerto Rico Posts, Sept. 23, 2025, hearing report", EV, "LUMA's claim as reported; attributed in text.", "", ""),
("14", "PREPA in bankruptcy since 2017 cannot easily borrow (GAO); COR3 used to advance 25% of obligated funds, FEMA ruled funds could not sit in accounts, COR3 recovered about $800 million in 2025 and 2026.", "2017;25;800;2025;2026;17", GAO + ";" + ESN, VC, S, ESN, "GAO 'PREPA's financial condition'; Es Noticia PR, Sept. 17, 2026 quoting COR3", EV, NEWS, "", ""),
("15", "Dec. 2025: COR3 director said LUMA could have to return more than $333 million in unreconciled advances after returning more than $141 million.", "2025;333;141;23", END, VC, S, END, "El Nuevo Día, Dec. 23, 2025, lead and photo caption", EV, NEWS + " Body text beyond the lead not read.", "", ""),
("16", "LUMA reports a $96.3 million shortfall in PREPA deposits Feb. to Oct. 2025; vegetation work halted for cash; GAO: LUMA halted federally funded vegetation clearing in San Juan without funding; PREPA July 2026: 'Stated simply: there is insufficient cash'.", "96.3;2025;2026;31", L4Q + ";" + P731, V, P, L4Q, "LUMA Q4 report p. 5 and p. 11; GAO vegetation section; PREPA motion p. 10", EV, "", "", ""),
("17", "PREPA says LUMA must ensure timely reimbursement of over $1 billion in federal funds for expenditures paid with operational funds.", "1", P731, VC, P, P731, "p. 13", EV, "PREPA's assertion, unverified; labeled as a claim in text.", "", ""),
("18", "Pattern: equipment replacement programs spent their budgets, new construction did not (see tracker).", "", "", V, OP, "reports/Federal money tracker.md", "Chart and Table 1", "Same as FED-07", "", "", ""),
("19", "Sept. 2025: COR3 director said LUMA used only 14% of about $2.4 billion obligated, documentation 'deficiente'; LUMA said reconciliations with COR3 are slow.", "2025;14;2.4", PRP, VC, S, PRP, "Hearing report", EV, NEWS, "", ""),
("20", "July 2026: COR3 counted about $666 million reimbursed to LUMA since 2021, about 6% of roughly $11 billion, against about 36% for Genera.", "2026;666;2021;6;11;36", EDJ, VC, S, EDJ, "El Diario NY, July 23, 2026", EV, NEWS, "", ""),
("21", "Genera reimbursed at six times LUMA's rate.", "", EDJ, V, O, EDJ, "36 / 6", EV, "", "36/6", "6"),
("22", "Contract Sec. 3.2: 'The only compensation payable by Owner to Operator' is the service fee; during bankruptcy the fee is fixed at $115 million a year in 2020 dollars (supplemental agreement Sec. 3.3).", "3.2;115;2020;3.3", OMA, V, P, OMA, "OMA p. 36; supplemental agreement Sec. 3.3", "Same as MODEL-IN-05", "", "", ""),
("23", "Federally funded capital is one of ten key performance metrics; default if three metrics miss minimums for three consecutive contract years (Sec. 14.1(k)).", "11;2023", BRIEF, VC, P, BRIEF, "LUMA brief pp. 11 and 19", EV, "LUMA's brief, not the Bureau's final decision of Jan. 26, 2024, which we could not read; text says so.", "", ""),
("24", "LUMA's pay is the same at 48% or 100% federal spending; PREPA has no fee at stake.", "48;100", "", V, OP, DOC, "Cause 5 inference", "Follows from WHY-22 and FED-03", "", "", ""),
("25", "Smaller causes: substation equipment 'can take several years' (GAO); control center $15.0 million in a historic preservation dispute, 'PREPA refused to sign the MOA' (LUMA); asset data $21.8 million no longer eligible; PREPA's notes on appraisals, geotechnical studies, 'reduced resources'.", "15.0;21.8", GAO + ";" + PAUG, V, P, L4Q, "GAO substations; LUMA Q4 pp. 24, 25, 28; PREPA Aug. 2026 notes M, O, T", EV, "", "", ""),
("26", "Table 1: unspent by cause 339.0 (53%), 253.1 (39%), 21.8 (3%), 16.6 (3%), 15.0 (2%), total 645.5; net unspent $625.3 million.", "1;339.0;53;253.1;39;21.8;3;16.6;15.0;2;645.5;625.3", L4Q, V, O, DATA, "luma_underspend_by_cause.csv", DATA, "", "339.0+253.1+21.8+16.6+15.0", "645.5"),
("27", "FEMA obligations and the reshuffled list explain over 90% of the shortfall.", "90", "", V, O, DATA, "", DATA, "", "100*(339.0+253.1)/645.5", "91.7"),
("28", "Comparison of cash amounts: about $800 million in advances pulled back; more than $1 billion PREPA says is awaiting reimbursement.", "800;1", ESN + ";" + P731, VC, S, ESN, "See WHY-14, WHY-17", EV, "Both figures are parties' statements, attributed in text.", "", ""),
("29", "Recommendations: revolving fund financed by tax exempt borrowing; one owner of the project list; operator pay tied to reimbursed dollars; ask FEMA for permanent reviewers and categorical exclusions (GAO recommended, FEMA agreed).", "", GAO, V, OP, GAO, "GAO recommendations 1 and 2 and DHS response", "Tax exemption: same as AL row on 48 U.S.C. 745", "", "", ""),
("30", "Judgment that cash is the cause a new owner can most directly fix, and that the three causes feed each other.", "", "", V, OP, DOC, "Which causes matter most", "", "", "", ""),
]


def rows():
    out = []
    for (n, claim, nums, urls, status, kind, best, loc, ev, fix, calc, exp) in R:
        if n == "03":
            claim = "COR3 is the recipient and passes FEMA money to PREPA; PREPA remains applicant for FEMA reimbursement (contract Sec. 1.2(i)); GAO describes COR3's payments as reimbursements made after PREPA spends the money (paraphrase)."
            fix = (fix + " " if fix else "") + "Third audit Dec. 1, 2026: GAO quotation removed because it could not be confirmed verbatim; paraphrase kept. See AL-122."
        out.append({"id": f"WHY-{n}", "doc": DOC, "line": "", "claim": claim, "numbers": nums,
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
