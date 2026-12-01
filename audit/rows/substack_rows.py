"""Ledger rows for the Substack version of the After LUMA report. Run to (re)write them into audit/claims.csv."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from after_luma_rows import *  # noqa: F401,F403  URL constants and status names
ROOT = Path(__file__).resolve().parents[2]
DOC = "oped/LUMA se va lo que dicen los números (Substack).md"
D = "2026-12-01"
R = [
("01", "LUMA spent 48% of its $1,207.2 million federal budget in fiscal 2026 (year ended June 2026), against 57% the year before with the same budget.", "48;2026;57;1,207.2", L4Q, VC, P, L4Q, "Federally funded capital table", "Same as AL-90, FED-02 to FED-04", "Fiscal 2026 figures preliminary and unaudited.", "", ""),
("02", "Line rebuilds, vegetation, automation and batteries had $429.3 million and spent $69 million; LUMA blames FEMA obligations and slow federally funded procurement.", "429.3;69", "", V, O, "reports/Federal money tracker.md", "Table 1 and chart", "Same as AL-91, FED-07 to FED-09", "", "", ""),
("03", "FEMA, PREPA and COR3 (the 3 in COR3 is part of the name) approved $1,100 million ($1,111,422,980.66) for Guajataca Dam mitigation that FEMA has not obligated; the author reads it as expiring in September 2027, which only FEMA can confirm; GAO says grid mitigation money can expire then.", "1,100;2027;3", PAUG + ";" + GAO, VC, P, PAUG, "Note F; GAO-26-107772", "Same as AL-93, FED-14, FED-15", "Deadline link is the author's reading, labeled 'a mi entender'.", "", ""),
("04", "The trust saves about $4.60 a month on 800 kWh; losing $1,000 million federal costs $3.26 a month for 30 years, about 70% of the trust's savings.", "4.60;800;1,000;3.26;30;70", "", V, O, CM, "Tables 2 and 6", "Same as OPED-30, OPED-33, AL-69", "", "", ""),
("05", "Bond contract (1974): no sale or transfer while bonds are outstanding except as allowed; a public entity can take system property if it assumes PREPA's obligations; at the request of holders of a quarter of the bonds the trustee must seek a receiver.", "1974", TA, VC, P, TA, "Secs. 712(a), 712(c), 804, printed pp. 97 to 105", "Same as AL-86, AL-87", "Sec. 712(c) is conditioned on the 1947 bonds being paid; simplified here; full caveat in the report.", "", ""),
("06", "The Supreme Court voided LUMA's extension on Nov. 25 (2026).", "25", SC, V, P, SC, "Opinion", "Same as OPED-01", "", "", ""),
("07", "PREPA manages 25 federally funded projects, mostly dams, reservoirs and canals; FEMA had approved five as of Aug. 31; in six months PREPA pushed back 17 of 21 dated completions by 14 months on average.", "25;31;17;21;14;2026", PAUG, VC, P, PAUG, "PREB Approved Projects table", "Same as AL-92, FED-10 to FED-13", "Transcribed from the PDF text layer; totals match.", "", ""),
("08", "FEMA's PAPPG v2 judges legal responsibility by ownership at the time of the incident and requires specific disposition instructions for FEMA improved property.", "", "", V, P, "FEMA PAPPG version 2, April 2017, pp. 21, 22, 31", "pp. 21, 22, 31", "Same as AL-89", "", "", ""),
("09", "California created a standby (Golden State Energy) in 2020 in case PG&E failed; Long Island lacked one and extended its operator five more years.", "2020", PUC + ";" + APPA2, VC, P, PUC, "PUC 3430; APPA Sept. 25, 2025", "Same as OPED-42, OPED-43", "Golden State Energy is a nonprofit public benefit corporation that takes over only if PG&E loses its license or enters receivership.", "", ""),
("10", "LUMA's budget identical to the prior year's after underspending by more than $500 million ($523.1 million in fiscal 2025).", "500", LAR, V, O, LAR, "FY2025 variance 523.1", "Same as AL-96, FED-20", "", "1207.2-684.1", "523.1"),
("11", "Rate October to December 33.86 cents vs U.S. 18.3 (AP citing EIA); 2025 outages 36 hours outside major events vs about two in the U.S.; an 800 kWh bill takes about 13% of median household income; high burden above 6%.", "33.86;18.3;2025;36;800;13;6", AP + ";" + EIA26, VC, S, EIA26, "AP Oct. 2, 2026; EIA Aug. 10, 2026; ACEEE pp. ii, iii; Census", "Same as AL-04, AL-06, AL-08, AL-13, AL-14", "AP is secondary for the rate; burden uses 2019 to 2023 income in 2023 dollars.", "", ""),
("12", "Load shedding comes from the plants and about half the rate is fuel (more than 17 of 33.86 cents).", "", PREB930, V, P, PREB930, "Energy Bureau order Sept. 30, 2026", "Same as AL-15, AL-25", "", "", ""),
("13", "Parties froze the rate from 1989 to 2015 and paid with debt; LUMA claims about $1,300 million to leave; bondholders can seek a receiver.", "1989;2015;1,300", "", V, P, P2023, "Energy Bureau June 30, 2023; San Juan Daily Star", "Same as OPED-09, OPED-11, OPED-36", "", "", ""),
("14", "Six key points, numbering and closing; 'what I do not know' and calls to action are the author's opinion.", "", "", V, OP, DOC, "Structure", "", "", "", ""),
]

def rows():
    return [{"id": f"SUB-{n}", "doc": DOC, "line": "", "claim": c, "numbers": nums, "doc_urls": urls,
             "status": st, "source_kind": k, "best_source": b, "locator": loc, "evidence_note": ev,
             "fix": fx, "checked_on": D, "calc": calc, "expected": exp}
            for (n, c, nums, urls, st, k, b, loc, ev, fx, calc, exp) in R]

if __name__ == "__main__":
    led = ROOT / "audit" / "claims.csv"
    with led.open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f); fields = rd.fieldnames; keep = [r for r in rd if r["doc"] != DOC]
    with led.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n"); w.writeheader(); w.writerows(keep + rows())
    print(f"wrote {len(R)} rows for {DOC}")
