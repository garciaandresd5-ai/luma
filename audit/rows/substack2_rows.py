"""Ledger rows for part two of the Substack essay. Run to (re)write them into audit/claims.csv."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from how_rows import (TA, FRK, END, CW, BALLOT, CEE, RF, BET, BB, CPR, SC, COF, NCC, OMA, FOMB, MET12, GAO, S2174, U1123, CONST)  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DOC = "substack/LUMA se va, cómo se hace (segunda parte).md"
MEMO = "reports/How the trust gets built.md"
D = "2026-12-01"
V, VC = "verified", "verified_caveat"
P, S, O, OPN = "primary", "secondary", "own_calc", "opinion"

R = [
("01", "Speech framing for part two: the plan is possible through one door, the key is with the board, the clock runs against; three colors of honesty (settled, open, inference); closing appeal. Framing, the design and the verdict are the author's opinion. The numbers 1 to 3 are list markers.", "1;2;3", "", V, OPN, MEMO, "Structure", "Memo, The verdict in brief", "", "", ""),
("02", "Bondholders hold a lien on what the grid produces; their 1974 contract lets a public entity take the grid only with the debt.", "1974", "", VC, P, TA, "Sec. 712(c)", "Same as HOW-24, SUB-05", "Simplified; 712(c) is conditioned on the 1947 bonds being paid, see report.", "", ""),
("03", "In 2016 the U.S. Supreme Court held Puerto Rico's local restructuring law preempted.", "2016", FRK, V, P, FRK, "Syllabus", "Same as HOW-37", "", "", ""),
("04", "The bankruptcy law lets a plan transfer property to a new entity, even one created later, free of the old lien.", "", "", V, P, U1123, "11 U.S.C. 1123(a)(5)(B), (D)", "Same as HOW-02, HOW-31", "", "", ""),
("05", "Only the board can file the AEE's plan; the plan must be consistent with the fiscal plan; seven members; composition in litigation.", "", "", V, P, S2174, "48 U.S.C. 2172(a), 2174(b)(7)", "Same as HOW-03, HOW-30, HOW-35", "", "", ""),
("06", "On Nov. 26 the board said the grid must be run by a private operator.", "26", END, V, S, END, "El Nuevo Día, Nov. 26, 2026", "Same as HOW-28", "", "", ""),
("07", "PROMESA lets the Legislature ask the board for a nonbinding preliminary review of a bill.", "", "", V, P, "https://www.govinfo.gov/content/pkg/USCODE-2021-title48/pdf/USCODE-2021-title48-chap20.pdf", "48 U.S.C. 2144(a)(6)", "Same as HOW-27", "", "", ""),
("08", "The public interest vote rule the Supreme Court applied to LUMA's extension was removed by law in 2017 and restored in 2018.", "2017;2018", "", V, P, SC, "Op. pp. 29 to 30, 35 to 36", "Same as HOW-08", "", "", ""),
("09", "COFINA plan confirmed in 2019 declared the government's promises valid, binding and enforceable; the 2022 Commonwealth order said the government could not repeal the plan's debt authorization until paid.", "2019;2022", CW, V, P, COF, "COFINA para. 1(B)(xi); Commonwealth para. 13", "Same as HOW-05, HOW-09, HOW-10", "", "", ""),
("10", "Constitution bars laws impairing contracts; author's reading that a sale ban covenant holds and a board covenant is less sure.", "", "", V, OPN, CONST, "Art. II, Sec. 7; U.S. Trust", "Same as HOW-11 to HOW-13", "", "", ""),
("11", "An amendment needs two thirds of each chamber and a referendum; PNP alone has exactly two thirds, 19 of 28 senators and 36 of 53 representatives; three quarters needed to go on the general election ballot.", "19;28;36;53", BALLOT, VC, S, BALLOT, "Ballotpedia tables; Const. Art. VII", "Same as HOW-14, HOW-55 to HOW-58", "Senate split by party varies slightly between January 2025 and November 2026 counts; PNP 19 in both.", "", ""),
("12", "Congress created the board and can change PROMESA at will.", "", "", V, P, "https://www.supremecourt.gov/opinions/19pdf/18-1334_new_fd9g.pdf", "Aurelius p. 5", "Same as HOW-36", "", "", ""),
("13", "PR Supreme Court said removal comes with appointment (Santana 2005) and in 2021 struck a law taking an appointment from the governor; in Guzmán v. Calderón (2005) it upheld a just cause removal limit for the public broadcasting corporation's board because members adopt regulations and serve a perpetual corporation with its own personality barred from partisan use, and said it prevents one administration from suddenly replacing the board; the 2005 court said it followed the federal reading; in June 2026 the U.S. Supreme Court let the president fire members of agencies thought independent; Guzmán remains PR law.", "2021;2005", CEE, VC, P, "164 DPR 220 (2005), copy supplied by andres", "Guzmán pp. 238 to 243; Santana pp. 22, 26; Metro; NCC", "Same as HOW-16, HOW-17, HOW-18, HOW-69, HOW-70", "The argument a governor could make after Slaughter is the author's inference.", "", ""),
("14", "Design to reduce the risk is the author's proposal.", "", "", V, OPN, MEMO, "Governor's power section", "Same as HOW-21", "", "", ""),
("15", "Board letter of July 17, 2026: fund of about $750 million for advancing FEMA work, should be prioritized for the grid, authorized but unavailable pending guidelines; authority ends June 30, 2027; extension needs a joint resolution.", "17;2026;750;30;2027", RF, VC, P, RF, "Letter", "Same as HOW-06, HOW-53", "Mirror copy; 'autorizado pero no disponible' is our translation of 'authorized but unavailable'.", "", ""),
("16", "LUMA's exit plan, approved in 2021, lets the government take over the company that employs LUMA's workers with its books.", "2021", BET, VC, P, BET, "Sec. 7.11.3, pp. 14 to 15", "Same as HOW-45", "Plan says ownership interests in ServCo and its books; contracts are our inference of a going concern.", "", ""),
("17", "LUMA's contract keeps the AEE as FEMA applicant.", "", "", V, P, OMA, "Sec. 1.2(i), p. 33", "Same as HOW-46", "", "", ""),
("18", "FEMA mitigation money can begin to expire September 2027; LUMA transition ends late November 2027; revolving fund ends June; bankruptcy open since 2017; board offered $3,000 million, bondholders near $12,000 million.", "2027;2017;3,000;12,000", "", VC, P, GAO, "GAO; Op. p. 85; Board; Metro", "Same as HOW-04, SUB-04", "GAO says can begin to expire.", "", ""),
("19", "Author's judgment: a confirmed plan before September 2027 is possible but not probable.", "", "", V, OPN, MEMO, "Votes and timeline", "Same as HOW-61", "", "", ""),
("20", "Boulder voters decided in 2011 to create a city utility; nearly a decade and $28.75 million later, in 2020, they set it aside for a deal with the incumbent; the city ran out of money (CPR).", "2011;28.75;2020", BB, VC, S, BB, "Boulder Beat; CPR", "Same as HOW-66", "CPR: 'started to run out of the $29 million'.", "", ""),
("21", "Verdict and three weak links (board, settlement, FEMA) are the author's judgment; fifty years of a system where everyone but the ratepayer holds a piece of the grid is rhetoric anchored in the 1974 bond contract and later history.", "", "", V, OPN, MEMO, "Weakest links", "Same as HOW-68", "", "", ""),
]



from how_rows import SANT  # noqa: E402
AUD2 = "Second audit Dec. 1, 2026: "
PATCH2 = {
 "02": dict(claim="Bondholders hold a lien on what the grid produces; their 1974 contract restricts sale of the grid; the author's reading is that outside the bankruptcy a public entity taking the grid would take the debt too.", fix="712(c) is a coverage waiver, not the only route; the conclusion is now marked as the author's reading."),
 "11": dict(claim="An amendment needs two thirds of each chamber and a referendum; as of November 2026 (Ballotpedia) the PNP alone held exactly two thirds, 19 of 28 senators and 36 of 53 representatives; three quarters needed to go on the general election ballot.", fix="Count dated and attributed to Ballotpedia, November 2026."),
 "13": dict(claim="PR Supreme Court said removal comes with appointment (Santana 2005, p. 22) and in 2021 struck a law letting the court itself name the elections commission's president; in Guzmán v. Calderón (2005) it upheld a just cause removal limit for the public broadcasting corporation's board because members adopt regulations and serve a perpetual corporation with its own personality barred from partisan use, and said it prevents one administration from suddenly replacing the board; the 2005 court said it followed the federal reading; in June 2026 the U.S. Supreme Court (Slaughter) recognized the president's power to fire an FTC commissioner; Guzmán remains PR law.", urls=CEE + ";" + SANT, fix="The 2021 law did not take an appointment from the governor: it let the court name the CEE president. The removal and appointment principle now cites Santana, not Metro. Slaughter narrowed to the FTC."),
 "18": dict(claim="Potential FEMA mitigation money expires September 2027 if not obligated; LUMA transition ends late November 2027; revolving fund ends June; bankruptcy open since 2017; board offered $3,000 million, bondholders near $12,000 million.", fix="Was 'puede empezar a vencer'; GAO says it expires."),
}

AUD3 = "Third audit Dec. 1, 2026: "
CLAR = "https://claridadpuertorico.com/juramenta-la-asamblea-legislativa/"
PATCH3 = {
 "11": dict(numbers="19;28;36;53;2025", claim="An amendment needs two thirds of each chamber and a referendum; the PNP alone has exactly the seats two thirds requires, 19 of 28 senators and 36 of 53 representatives, as sworn in January 2025 (no change found through November 2026); one absence or defection leaves it short; three quarters needed to go on the general election ballot.", urls=CLAR + ";" + BALLOT, fix="'Exactamente esas dos terceras partes' was arithmetically loose and dated to Ballotpedia only; now 'exactamente los escaños que hacen falta', dated to the January 2025 swearing in, with Claridad added and a sentence that one absence leaves the party short, true either way."),
 "18": dict(numbers="2027;2017;3,000;12,000;30", fix="'El fondo rotatorio vence en junio' now gives the date, June 30, 2027."),
}

def rows():
    out = []
    for (n, c, nums, urls, st, k, b, loc, ev, fx, calc, exp) in R:
        pt = PATCH2.get(n, {})
        c = pt.get("claim", c); nums = pt.get("numbers", nums); urls = pt.get("urls", urls)
        if "fix" in pt: fx = (fx + " " if fx else "") + AUD2 + pt["fix"]
        p3 = PATCH3.get(n, {})
        c = p3.get("claim", c); nums = p3.get("numbers", nums); urls = p3.get("urls", urls)
        if "fix" in p3: fx = (fx + " " if fx else "") + AUD3 + p3["fix"]
        out.append({"id": f"SUB2-{n}", "doc": DOC, "line": "", "claim": c, "numbers": nums, "doc_urls": urls,
             "status": st, "source_kind": k, "best_source": b, "locator": loc, "evidence_note": ev,
             "fix": fx, "checked_on": D, "calc": calc, "expected": exp})
    return out


if __name__ == "__main__":
    led = ROOT / "audit" / "claims.csv"
    with led.open(encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f); fields = rd.fieldnames; keep = [r for r in rd if r["doc"] != DOC]
    with led.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n"); w.writeheader(); w.writerows(keep + rows())
    print(f"wrote {len(R)} rows for {DOC}")
