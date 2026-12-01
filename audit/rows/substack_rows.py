"""Ledger rows for the short Substack version of the op ed. Run to (re)write them into audit/claims.csv."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from after_luma_rows import *  # noqa: F401,F403  URL constants and status names
NEJM = "https://www.nejm.org/doi/full/10.1056/NEJMsa1803972"
ROOT = Path(__file__).resolve().parents[2]
DOC = "substack/LUMA se va ahora qué hacemos (versión corta).md"
OLD = "substack/LUMA se va lo que dicen los números (Substack).md"
D = "2026-12-01"
R = [
("01", "Speech framing (LUMA leaves, what now; three doors already walked; a fourth door): the problem is who decides, not the contractor's name; three groups each did what suited them; the answer is a public trust with a protected board, a short private contract and a standby public operator; order matters; a closing paragraph anticipates the question of how and promises the answers in part two. Framing, analogies and the 'what to do' list are the author's opinion. The numbers 1 to 6 are the list markers of the ordered steps.", "1;2;4;5;6", "", V, OP, DOC, "Structure", "Same as OPED-55, AL-94, AL-96", "", "", ""),
("02", "The trust saves about $4.60 a month on an 800 kWh bill, about 1.7% of the rate; a return to PREPA is a little cheaper on paper because it skips the independent board and elections.", "4.60;800;1.7", "", V, O, CM, "Tables 2 and 6", "Same as OPED-29, OPED-30", "", "", ""),
("03", "LUMA spent 48% of its $1,207.2 million federal budget in fiscal 2026 (year ended June 2026), against 57% the year before with the same budget.", "48;2026;57;1,207.2", L4Q, VC, P, L4Q, "Federally funded capital table", "Same as AL-90, FED-02 to FED-04", "Fiscal 2026 figures preliminary and unaudited.", "", ""),
("04", "FEMA, PREPA and COR3 (the 3 in COR3 is part of the name) approved $1,100 million ($1,111,422,980.66) for Guajataca Dam mitigation that FEMA has not obligated; the author reads it as expiring in September 2027, which only FEMA can confirm; GAO says grid mitigation money can expire then.", "1,100;2027;3", PAUG + ";" + GAO, VC, P, PAUG, "Note F; GAO-26-107772", "Same as AL-93, FED-14, FED-15", "Deadline link is the author's reading, labeled 'a mi entender'.", "", ""),
("05", "Bond contract (1974): a public entity can take system property only if it assumes PREPA's obligations to bondholders; at the request of holders of a quarter of the bonds the trustee must seek a receiver.", "1974", TA, VC, P, TA, "Secs. 712(c), 804", "Same as AL-86, AL-87", "Sec. 712(c) is conditioned on the 1947 bonds being paid; simplified here; full caveat in the report.", "", ""),
("06", "The Supreme Court voided LUMA's extension, five to four, on Nov. 25, 2026; one year for the transition.", "25;2026", SC, V, P, SC, "Opinion", "Same as OPED-01, OPED-02", "", "", ""),
("07", "Rate October to December 33.86 cents vs U.S. 18.3 (AP citing EIA); 2025 outages 36 hours outside major events vs about two in the U.S.", "33.86;18.3;2025;36", AP + ";" + EIA26, VC, S, EIA26, "AP Oct. 2, 2026; EIA Aug. 10, 2026; Census", "Same as AL-04, AL-06, AL-08", "AP is secondary for the rate.", "", ""),
("10", "Base rate frozen 1989 to 2015 and paid with debt; Legislature rewrote the board by law in 2014, 2016 and 2019; the independent board resigned en bloc in 2018.", "1989;2015;2014;2016;2019;2018", P2023 + ";" + L2019 + ";" + TELE, V, P, P2023, "Energy Bureau June 30, 2023; Act 17 of 2019; Telemundo July 12, 2018", "Same as OPED-11, OPED-12, OPED-13", "", "", ""),
("11", "LUMA claims about $1,300 million to leave; in December 2025 the Oversight Board knew of no company seeking to replace LUMA; PREPA in bankruptcy since 2017.", "1,300;2025;2017", SJ13 + ";" + SJFB, V, S, SJ13, "San Juan Daily Star", "Same as OPED-09, OPED-28, OPED-37", "", "", ""),
("12", "Puerto Rico's public trust fund form was used for the Children's Trust in 1999, run by the governor; Golden State Energy's board design; TVA board without removal protection lost quorum in 2025.", "1999;2025", A173 + ";" + SB350 + ";" + TVA, VC, P, A173, "Act 173 of 1999; SB 350; WBIR", "Same as OPED-22, OPED-44, OPED-51, OPED-52", "Golden State Energy board design is phased in; the 1999 trust was run by officials the governor named.", "", ""),
("13", "Long Island raised its operator's pay at risk from $10 million to $40 million a year after Isaias in 2020; California created a standby (Golden State Energy) in 2020 in case PG&E failed; Long Island lacked one and extended its operator five more years.", "10;40;2020", APPA1 + ";" + PUC + ";" + APPA2, VC, P, PUC, "APPA; PUC 3430", "Same as OPED-41, OPED-42, OPED-43", "Golden State Energy takes over only if PG&E loses its license or enters receivership.", "", ""),
("14", "FEMA's María guide lets projects pass to another public entity, not a private nonprofit; FEMA judges responsibility by ownership at the time of the storm; in 2025 FEMA denied the Port of Ponce because its transfer was incomplete when María hit.", "2025", F428 + ";" + PONCE, V, P, F428, "FEMA DR 4339 guide; FEMA appeal; PAPPG v2 pp. 21, 22", "Same as OPED-49, AL-89", "", "", ""),
("15", "Each $1,000 million of federal money lost and paid with debt adds about $3.26 a month on 800 kWh for 30 years, about 70% of the trust's savings; the middle case assumes no loss.", "1,000;3.26;30;70", "", V, O, CM, "Tables 2 and 6", "Same as OPED-33, AL-69, AL-95", "", "", ""),
("17", "Maine voters rejected a customer owned utility in 2023 after opposing committees raised $39.9 million against $1.2 million in favor.", "2023;39.9;1.2", BALL, V, S, BALL, "Ballotpedia", "Same as OPED-47", "", "", ""),
]


AUD2 = "Second audit Dec. 1, 2026: "
PATCH2 = {
 "05": dict(claim="Bond contract (1974) restricts sale of the system; our reading is that outside a plan a public entity could take it only by assuming PREPA's obligations to bondholders (712(c) waives the coverage test for such a transferee); holders of a quarter of the bonds can have the trustee seek a receiver.", fix="712(c) is a coverage waiver, not the only route; the piece now marks the conclusion as the author's reading."),
 "10": dict(claim="Base rate unchanged from 1989 until a rate review began in 2015, and the difference was paid with debt; Legislature rewrote the board by law in 2014, 2016 and 2019; five of seven board members resigned together in 2018.", fix="'Renunciaron en pleno' was wrong: five of seven resigned (Telemundo body). 'Se congeló de 1989 a 2015' matched to the order's wording."),
 "11": dict(claim="LUMA estimates that voiding its extension would cost about $1,300 million; in December 2025 the Oversight Board knew of no company seeking to replace LUMA; PREPA in bankruptcy since 2017.", fix="Was 'reclama $1,300 millones por irse'; the figure is LUMA's estimate of the cost of voiding the extension."),
 "12": dict(claim="Puerto Rico's public trust fund form was used for the Children's Trust in 1999, run by the governor; Golden State Energy's law moves its board toward six customer elected seats of nine; in 2025 the president left the TVA board without a quorum.", urls=A173 + ";" + SB350 + ";" + WFAE, fix="Staggered terms, removal only for cause and terms longer than the governor's were not found in SB 350; the piece no longer attributes them to Golden State Energy. WBIR blocked; replaced with WFAE."),
 "13": dict(claim="Long Island raised its operator's pay at risk from $10 million to $40 million a year after Isaias in 2020; California authorized a standby public successor (Golden State Energy) by law in 2020 in case PG&E failed; that Long Island lacked a ready one is the author's reading; it extended its operator five more years.", fix="'Creó' changed to 'autorizó por ley'; Long Island point labeled as the author's reading."),
 "14": dict(claim="FEMA's María guide lets projects pass from one eligible public entity to another, not to a private nonprofit; FEMA judges responsibility by ownership at the time of the storm; in 2025 FEMA refused to move the Municipality of Ponce's damaged projects to the Ponce Port Authority because the transfer was incomplete when María hit.", fix="Was 'le negó fondos a la Autoridad de los Puertos' and 'solo dejan pasar a otro ente público'; corrected."),
 "17": dict(claim="Maine voters rejected a customer owned utility by more than two to one in 2023 after opposing committees raised nearly $40 million against about $1.2 million in favor.", numbers="2023;40;1.2", st="verified_caveat", fix="Final totals could not be re-read (Ballotpedia blocked); softened."),
}

AUD3 = "Third audit Dec. 1, 2026: "
PATCH3 = {
 "04": dict(fix="'Puede vencer en septiembre de 2027' changed to 'vence en septiembre de 2027 si no se obliga antes', matching GAO and the report."),
}

def rows():
    out = []
    for (n, c, nums, urls, st, k, b, loc, ev, fx, calc, exp) in R:
        pt = PATCH2.get(n, {})
        c = pt.get("claim", c); nums = pt.get("numbers", nums); urls = pt.get("urls", urls); st = pt.get("st", st)
        if "fix" in pt: fx = (fx + " " if fx else "") + AUD2 + pt["fix"]
        p3 = PATCH3.get(n, {})
        c = p3.get("claim", c); nums = p3.get("numbers", nums); urls = p3.get("urls", urls)
        if "fix" in p3: fx = (fx + " " if fx else "") + AUD3 + p3["fix"]
        out.append({"id": f"SUB-{n}", "doc": DOC, "line": "", "claim": c, "numbers": nums, "doc_urls": urls,
             "status": st, "source_kind": k, "best_source": b, "locator": loc, "evidence_note": ev,
             "fix": fx, "checked_on": D, "calc": calc, "expected": exp})
    return out

if __name__ == "__main__":
    led = ROOT / "audit" / "claims.csv"
    with led.open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f); fields = rd.fieldnames; keep = [r for r in rd if r["doc"] not in (DOC, OLD)]
    with led.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n"); w.writeheader(); w.writerows(keep + rows())
    print(f"wrote {len(R)} rows for {DOC}")
