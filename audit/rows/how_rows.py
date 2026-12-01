"""Ledger rows for reports/How the trust gets built.md. Run to (re)write them into audit/claims.csv."""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from after_luma_rows import SC, TA, CA18, CA24, OMA, END, A120, ACT83, A173, PUC, APPA2  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DOC = "reports/How the trust gets built.md"
D = "2026-12-01"
LOG = "research/how-trust/sources_log.md"
V, VC, OP = "verified", "verified_caveat", "verified"
P, S, O, OPN = "primary", "secondary", "own_calc", "opinion"

COF = "https://promesa.prd.uscourts.gov/sites/default/files/5048%20-%20Ord%20and%20Judgment%20Confirming%20the%203rd%20Amended%20Title%20III%20Plan%20of%20Adjustment%20of%20COFINA_0.pdf"
CW = "https://promesa.prd.uscourts.gov/sites/default/files/19813-main.pdf"
UAW = "https://www.ca1.uscourts.gov/sites/ca1/files/opnfiles/10-1069P-01A.pdf"
UST = "https://www.law.cornell.edu/supremecourt/text/431/1"
CONST = "https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/Derechos%20Civiles/CONST/CONST.pdf"
SANT = "https://dts.poderjudicial.pr/opiniones/2005/2005TSPR86.pdf"
CEE = "https://www.metro.pr/noticias/2021/10/15/supremo-declara-inconstitucional-se-le-delegue-nombramiento-presidente-cee"
RJ = "https://derecho.uprrp.edu/revistajuridica/wp-content/uploads/sites/4/2024/06/12-Normas-constitucionales-sobre-nombramientos-.pdf"
NCC = "https://constitutioncenter.org/blog/supreme-court-allows-trump-to-fire-ftc-member-but-not-fed-director"
U745 = "https://law.justia.com/codes/us/title-48/chapter-4/subchapter-i/sec-745/"
PRM = "https://www.govinfo.gov/content/pkg/USCODE-2021-title48/pdf/USCODE-2021-title48-chap20.pdf"
ACT41 = "https://caselaw.findlaw.com/court/us-1st-circuit/114843442.html"
S2174 = "https://statecodesfiles.justia.com/us/2021/title-48/chapter-20/subchapter-iii/sec-2174/sec-2174.pdf"
U1123 = "https://www.govinfo.gov/content/pkg/USCODE-2024-title11/html/USCODE-2024-title11-chap11-subchapII-sec1123.htm"
FIRE = "https://noticel.com/noticias/20250805/miembros-de-junta-solo-pueden-ser-removidos-con-causa-pero-eso-no-ha-detenido-a-trump/"
REMAND = "https://www.elnuevodia.com/corresponsalias/washington-dc/notas/gobierno-de-donald-trump-pide-que-el-caso-de-los-despidos-de-la-junta-fiscal-regrese-al-tribunal-federal-en-san-juan/"
AUR = "https://www.supremecourt.gov/opinions/19pdf/18-1334_new_fd9g.pdf"
FRK = "https://supreme.justia.com/cases/federal/us/579/15-233"
A17 = "https://energia.pr.gov/wp-content/uploads/sites/7/2019/05/17-2019.pdf"
COLON = "https://www.metro.pr/noticias/2026/11/26/josue-colon-asegura-que-3ppo-no-participara-en-proceso-de-transicion-de-luma"
DACO = "https://dts.poderjudicial.pr/ts/2025/2025tspr126.pdf"
GOV = "https://noticel.com/en/noticias/20261125/gobernadora-anuncia-proceso-para-sustituir-a-luma-y-designara-comite-de-transicion"
BET = "https://energia.pr.gov/wp-content/uploads/sites/7/2021/06/Back-End-Transition-Plan-NEPR-MI-2020-0008.pdf"
SJ13 = "https://www.sanjuandailystar.com/post/luma-argues-before-high-court-that-voiding-extension-would-cost-1-3-billion"
AAFR = "https://aafaf.pr.gov/aafafinthenews/fiscal-board-urges-judge-to-keep-prepa-bondholders-receiver-bid-on-hold"
F428 = "https://recovery.pr.gov/documents/PAAP_Guide_for_Permanent_Work_DR_4339_PR_V3_2_10_2020_FINAL_508.pdf"
PONCE = "https://www.fema.gov/appeal/legal-responsibility-59"
ER1 = "https://recuperacion.pr.gov/en/energy-grid-rehabilitation-and-reconstruction-cost-share-program/"
GAOH = "https://www.gao.gov/assets/gao-26-107772-highlights.pdf"
GAO = "https://files.gao.gov/reports/GAO-26-107772/index.html"
RF = "https://aldia.microjuris.com/wp-content/uploads/2026/07/FOMB-Letter-AAFAF-Revolving-Fund-July-17-2026.pdf"
CH7 = "https://recovery.pr.gov/documents/CH7-Payment-and-Cash-Management-V6.0-June-2025-SIGNED_20250630T213834.636Z.pdf"
WCA = "https://aafaf.pr.gov/aafafinthenews/cor3-disburses-147-5m-to-rebuild-puerto-ricos-power-grid"
BALLOT = "https://ballotpedia.org/Puerto_Rico_State_Legislature"
PH25 = "https://www.primerahora.com/noticias/gobierno-politica/notas/juramentan-26-senadores-y-52-representantes-en-el-capitolio/"
MET25 = "https://www.metro.pr/noticias/2025/01/14/quienes-son-los-miembros-del-senado-y-la-camara-de-representantes-para-el-cuatrienio-del-2025-al-2029/"
MUJ = "https://www.elnuevodia.com/negocios/economia/notas/robert-mujica-poco-probable-resolver-este-ano-la-quiebra-de-la-aee/"
SJ1C = "https://www.sanjuandailystar.com/post/first-circuit-hears-high-stakes-clash-over-prepa-bondholder-claims"
WLIPA = "https://en.wikipedia.org/wiki/Long_Island_Power_Authority"
DIA = "https://detroithistorical.org/learn/encyclopedia-of-detroit/grand-bargain"
BB = "https://boulderbeat.news/2020/11/04/boulder-xcel-franchise-muni-history/"
CPR = "https://www.cpr.org/2020/11/20/boulder-ends-decade-long-pursuit-of-city-owned-power-utility/"
FOMB = "https://oversightboard.pr.gov/bondholder-group-rejects-offer-to-resolve-prepa-bankruptcy/"
MET12 = "https://www.metro.pr/noticias/2026/07/14/bonistas-de-la-aee-rechazan-oferta-de-la-junta-fiscal-y-la-acusan-de-prolongar-la-quiebra/"

# (n, claim, numbers, doc_urls, status, kind, best_source, locator, evidence, fix, calc, expected)
R = [
("01", "Header: dated Dec. 1, 2026; companion to part two; rows use prefix HOW; Table 1 and Table 2 labels; three labels settled, open, inference.", "1;2026;2", "", V, OPN, DOC, "Header", LOG, "", "", ""),
("02", "Verdict: the trust can take the grid free of the old debt only inside the plan; PROMESA imports Bankruptcy Code 1123(a)(5), which allows transfer to entities organized before or after confirmation and sale free of any lien.", "", "", V, P, U1123, "11 U.S.C. 1123(a)(5)(B), (D); 48 U.S.C. 2161(a)", LOG, "", "", ""),
("03", "Only the Oversight Board may file the AEE's plan, and a plan must be consistent with the board's certified fiscal plan; the board's makeup is in litigation.", "", "", V, P, S2174, "48 U.S.C. 2172(a), 2174(b)(7)", LOG, "", "", ""),
("04", "The AEE has been in Title III since July 2, 2017 with no confirmed plan; board offered $3 billion in June 2026; bondholders put their claim near $12 billion; FEMA mitigation deadline September 2027.", "2;2017;3;2026;12;2027", "", VC, P, FOMB + ";" + MET12, "Board release; Metro July 14, 2026; GAO", "Same as TIII rows and AL-82", "Deadline is GAO's 'can begin to expire'.", "", ""),
("05", "Entrenchment: COFINA (2019) and Commonwealth (2022) orders declared Commonwealth covenants valid, binding, legal and enforceable; 2022 order said the government shall not repeal the plan's debt authorization.", "2019;2022", "", V, P, COF + ";" + CW, "COFINA paras. 1(B)(xi); Commonwealth para. 13", LOG, "", "", ""),
("06", "Revolving fund of about $750 million exists, authorized but unavailable, authority ends June 30, 2027; LUMA's transition plan lets the government take over the company that employs LUMA's workforce.", "750;30;2027", "", VC, P, RF, "Board letter July 17, 2026; BET Plan 7.11.3", LOG, "Board letter read from a mirror on aldia.microjuris.com, not the board's site; status after July 17, 2026 unknown.", "", ""),
("07", "Table 1 rows: FEMA guide Sec. 1.D and LUMA contract keep AEE as applicant; standby operator amends Act 17 of 2019 and Act 29 of 2009; Joint Resolution 85 of 2020 fund; COR3 advances up to 25%; 2026 TSPR 118 and contract Article 16; LUMA's $1.3 billion claim; Acts 83, 120 and 17; PROMESA 204(a), 301, 312, 314; Code 1123(a)(5); Constitution Art. VII; November 2028 earliest ballot. Ratings are our judgment.", "1;17;2019;29;2009;85;2020;25;2026;118;16;1.3;83;120;204;301;312;314;1123;5;2028;30;2027", "", V, OPN, DOC, "Table 1", "Facts as in rows HOW-02 to HOW-06 and below; ratings are opinion", "", "", ""),
("08", "Public interest vote rule removed by statute in 2017 and restored in 2018 (Act 95 of 2017, Act 120 of 2018), per 2026 TSPR 118 pp. 29 to 30 and 35 to 36; statutory trusts amended despite 'irrevocable y a perpetuidad'.", "2017;2018;2026;118;29;30;35;36", SC, V, P, SC, "Op. pp. 29 to 30, 35 to 36", "research/verification/supreme_court_opinion.md; TRUST rows", "", "", ""),
("09", "COFINA order Feb. 4, 2019: confirmation is a section 4 determination prevailing over territory law; Commonwealth non impairment covenant valid, binding, legal and enforceable; jurisdiction kept until bonds paid (paras. 1(A), 1(B)(ii), 1(B)(xi)).", "4;2019;1", COF, V, P, COF, "ECF 5048, paras. 1(A), 1(B)(ii), 1(B)(xi), pp. 4 to 7", LOG, "", "", ""),
("10", "Commonwealth order Jan. 18, 2022: post petition inconsistent laws unenforceable; no entity shall enact a law impeding the plan; government shall not repeal the debt authorization (paras. 3(B), 13, 25(c)).", "18;2022;3;13;25", CW, V, P, CW, "ECF 19813, paras. 3(B), 13, 25(c)", LOG, "", "", ""),
("11", "PR Constitution Art. II, Sec. 7 bars laws impairing contracts; First Circuit in UAW v. Fortuño (Jan. 27, 2011) noted the government did not contest the Contract Clause's applicability to Puerto Rico.", "7;27;2011", CONST + ";" + UAW, V, P, UAW, "Const. Art. II Sec. 7; 633 F.3d 37", LOG, "", "", ""),
("12", "U.S. Trust Co. v. New Jersey, 431 U.S. 1 (1977): retroactive repeal of the 1962 covenant violated the Contract Clause; a state need not keep a contract surrendering an essential attribute of sovereignty; purely financial promise not necessarily a compromise of reserved powers.", "1977;431;1", UST, VC, P, UST, "Syllabus and Part IV", LOG, "Cornell page read partly verbatim; pin cites to U.S. Reports pages not verified.", "", ""),
("13", "Inference: a sale ban covenant is a financial security term likely enforceable; a board seat covenant is less certain.", "", "", V, OPN, DOC, "Analysis", "Our reading of U.S. Trust", "", "", ""),
("14", "Art. VII, Sec. 1: amendment by two thirds of total members of each chamber, special referendum or with the general election by three quarters, at most three per referendum, published three months before, majority ratifies; Sec. 3 limits incl. Public Law 600.", "1;3;600", CONST, V, P, CONST, "Art. VII, Secs. 1 and 3", LOG, "", "", ""),
("15", "Art. IV, Sec. 4: governor appoints 'en la forma que se disponga por esta Constitución o por ley'.", "4", CONST, V, P, CONST, "Art. IV, Sec. 4", LOG, "", "", ""),
("16", "Santana v. Calderón (2005 TSPR 86, 2005): removal is consustantial with appointment; Myers adopted for officials of essentially executive function (pp. 22, 26).", "2005;86;22;26", SANT, V, P, SANT, "pp. 22, 26", LOG, "Reporter cite conflicts (164 vs 165 DPR); memo uses TSPR cite.", "", ""),
("17", "2021: Supreme Court struck the Electoral Code clause letting it name the CEE president as violating separation of powers (Metro, Oct. 15, 2021); per a 2023 law review, majority said the executive appoints executive officers even in independent agencies.", "2021;15;2023", CEE + ";" + RJ, VC, S, RJ, "Acevedo Vilá, 92 Rev. Jur. UPR 515 (2023), quoting 208 DPR at 148", LOG, "Quote is via the law review; the opinion itself was not read.", "", ""),
("18", "Trump v. Slaughter, June 29, 2026, 6 to 3: FTC for cause removal 'contrary to the separation of powers'; 'If anything more is left of Humphrey's, we overrule it.'", "29;2026;6;3", NCC, VC, S, NCC, "National Constitution Center, June 29, 2026", LOG, "Secondary; opinion not read.", "", ""),
("19", "Removed Dec. 1, 2026: the earlier claim that no PR decision addressed a for cause limit was superseded by Guzmán v. Calderón (HOW-69).", "", "", V, OPN, DOC, "Governor section", "Superseded by HOW-69", "", "", ""),
("20", "AEE board has a customer representative elected via the Ombudsman; P3 public interest members' veto enforced in 2026 TSPR 118 p. 36.", "2026;118;36", SC, V, P, SC, "Op. p. 36; Act 83 Sec. 4", "TRUST rows; supreme_court_opinion.md", "", "", ""),
("21", "Design inference: governor appoints whom the law names; trustees as fiduciaries; removal for cause after hearing; tie independence to plan and covenants.", "", "", V, OPN, DOC, "Analysis", "Our recommendation", "", "", ""),
("22", "Art. VI, Sec. 9: public property and funds only for public purposes by authority of law; inference that it anchors a sale ban; no case found applying it to a utility.", "9", "", V, P, CONST, "Art. VI, Sec. 9", LOG, "", "", ""),
("23", "Art. VI, Sec. 2: 15% limit covers direct and guaranteed Commonwealth debt; Sec. 8 priority applies to public debt; Act 271 of 2002 says its bonds are not Commonwealth debt; 48 U.S.C. 745 exempts bonds issued by Puerto Rico or by its authority.", "2;15;8;271;2002;48;745", U745, V, P, CONST, "Art. VI, Secs. 2, 8; 48 U.S.C. 745; Act 271 Art. 11(n)", LOG, "Tax exemption for a statutory trust is our inference.", "", ""),
("24", "Art. II, Sec. 9 just compensation; Sec. 7 contracts; bondholders hold a lien on net revenues (First Circuit 2024); 1974 trust agreement Sec. 712(c) lets a public body take system property only by assuming the bonds.", "9;7;2024;1974;712", CA24 + ";" + TA, V, P, TA, "Sec. 712(c); 23-1737", "Same as AL-87", "", "", ""),
("25", "48 U.S.C. 2103: PROMESA prevails over inconsistent territory law; 2128(a)(2) bars laws impairing PROMESA's purposes as determined by the board.", "48;2103;2128;2", PRM, V, P, PRM, "48 U.S.C. 2103, 2128(a)(2)", LOG, "", "", ""),
("26", "Section 204(a): governor submits new laws within seven business days; board may certify significant inconsistency, direct correction, and prevent enforcement; First Circuit affirmed nullification of a 2022 labor law on Aug. 10, 2023.", "204;2144;10;2022;2023;48", PRM + ";" + ACT41, V, P, PRM, "48 U.S.C. 2144(a)", LOG + "; TIII rows", "", "", ""),
("27", "Section 204(a)(6): preliminary review at the Legislature's request, not binding on the board.", "48;2144;6", "", V, P, PRM, "48 U.S.C. 2144(a)(6)", LOG, "", "", ""),
("28", "Board said Nov. 26, 2026 the system must be run by a private operator per the certified fiscal plan.", "26;2026", END, V, S, END, "El Nuevo Día, Nov. 26, 2026", "Same as AL rows", "", "", ""),
("29", "2144(b)(2): board may require prior approval of contracts; 2147: no debt without board approval while it operates.", "48;2144;2;2147", "", V, P, PRM, "48 U.S.C. 2144(b)(2), 2147", LOG, "", "", ""),
("30", "2172(a): only the board, after a 2124(j) certificate, may file a plan.", "48;2172;2124", S2174, V, P, S2174, "48 U.S.C. 2172(a)", LOG, "", "", ""),
("31", "2161(a) applies 944, 1123(a)(5), 1123(b), 1129(b)(1), 1129(b)(2)(A) and (B), 1142(b), 1145 and omits 363; 1123(a)(5) text on transfer, sale free of lien, lien modification, indenture cancellation; 1974 indenture.", "944;1123;5;1129;1;2;1142;1145;363;48;2161;11;1974", PRM + ";" + U1123, V, P, U1123, "48 U.S.C. 2161(a); 11 U.S.C. 1123(a)(5)(B), (D), (E), (F)", LOG, "", "", ""),
("32", "2174(b) requirements (3), (5), (6), (7) quoted.", "48;2174", S2174, V, P, S2174, "48 U.S.C. 2174(b)", LOG, "", "", ""),
("33", "Commonwealth plan rested on Act 53 of 2021; order paras. 13 and 26 on the pension condition and directing the governor and Legislature to carry out the plan.", "53;2021;13;26", CW, V, P, CW, "ECF 19813 paras. 13, 26", LOG, "", "", ""),
("34", "2149: board ends on market access and balanced budgets for at least four consecutive years (statute writes 4).", "48;2149;4", "", V, P, PRM, "48 U.S.C. 2149", LOG, "", "", ""),
("35", "2121(e)(5): three year terms, removal only for cause, holdover until successor; five members fired by White House email in 2025 (NotiCel Aug. 5, 2025); on Aug. 1, 2026 the government asked the First Circuit to send the case over three members back to San Juan.", "48;2121;5;2025;1;2026", FIRE + ";" + REMAND, VC, S, PRM, "48 U.S.C. 2121(e)(5); NotiCel; El Nuevo Día", LOG, "Firing date inferred as about Aug. 1, 2025; memo says only 2025.", "", ""),
("36", "Aurelius, June 1, 2020, pp. 2, 5 and 14: board created under the Territorial Clause; members not Officers of the United States.", "1;2020;2;5;14", AUR, V, P, AUR, "Slip op. pp. 2, 5, 14", LOG, "", "", ""),
("37", "Franklin, June 13, 2016: Section 903(1) preempts Puerto Rico's Recovery Act.", "903;1;13;2016", FRK, V, P, FRK, "Syllabus", LOG, "", "", ""),
("38", "Act 17 of 2019 Art. 1.7: government keeps title to T&D assets, AEE delegates operation by contract, provider of last resort; Art. 1.8(b): AEE must perfect partnership contracts transferring T&D functions; board argued in court a return to the AEE is illegal under it.", "17;2019;1.7;1.8", A17, V, P, A17, "Arts. 1.7, 1.8(b), pp. 14 to 15", LOG + "; supreme_court_opinion.md (board amicus)", "", "", ""),
("39", "Act 120 of 2018: transactions need Bureau compliance certificate and both public interest votes (2026 TSPR 118 pp. 66 to 68); assets 'the property of the People of Puerto Rico'.", "120;2018;2026;118;66;68", SC + ";" + A120, V, P, SC, "Op. pp. 66 to 68; Act 120 Sec. 3", "supreme_court_opinion.md; TRUST rows", "", "", ""),
("40", "Act 83 of 1941 Secs. 5(u) and 10: conveyance with Bureau approval; no impairment of bonds.", "83;1941;5;10", ACT83, V, P, ACT83, "Secs. 5(u), 10", "TIII rows", "", "", ""),
("41", "Act 29 of 2009: extensions need legislation (2026 TSPR 118 p. 31); P3 Authority runs procurement (Colón, Metro Nov. 25, 2026).", "29;2009;2026;118;31;25", SC + ";" + COLON, V, P, SC, "Op. p. 31; Metro", LOG, "", "", ""),
("42", "DACO v. LUMA, 2025 TSPR 126, Dec. 1, 2025: Bureau acted ultra vires on LUMA liability waiver.", "2025;126;1", DACO, V, P, DACO, "pp. 1 to 2", LOG, "", "", ""),
("43", "Court: main contract expired automatically; Article 16 governs; transition within 12 months under trial court (pp. 80 to 85); governor: private operator, companies interested (NotiCel Nov. 25, 2026).", "16;12;2026;118;80;85;25", SC + ";" + GOV, V, P, SC, "Op. pp. 80 to 85", "supreme_court_opinion.md; " + LOG, "", "", ""),
("44", "Back-End Transition Plan v1.1 of May 24, 2021: secs. 7.7.2 to 7.7.4 data handover; 7.5.2 managers up to six months; 6.5 federal funding cannot pay BET fee, owner prefunds four and a half months, operator may cease if short.", "1.1;24;2021;7.7;2;4;7.5;6;6.5", BET, V, P, BET, "pp. 6, 11, 12", LOG, "", "", ""),
("45", "BET Plan 7.11.3: ServCo ownership transfer to owner or designee; 7.5.4 severance not operator's cost; Article 16 and employment clauses unread.", "7.11;3;7.5;4;16", "", VC, P, BET, "pp. 11, 14 to 15", LOG, "Contract Article 16 and Sec. 4.2(k) not read verbatim.", "", ""),
("46", "LUMA contract Sec. 1.2(i): owner remains FEMA applicant unless FEMA approves a change.", "1.2", OMA, V, P, OMA, "p. 33", LOG, "", "", ""),
("47", "LUMA puts exit costs at about $1.3 billion, not adjudicated; our inference that expiry may cut against a termination fee.", "1.3", SJ13, VC, S, SC, "Colón Pérez dissent p. 13 n.3", "supreme_court_opinion.md", "Figure is LUMA's; the fee point is our inference.", "", ""),
("48", "Trust agreement: holders of 25% can require trustee to seek a receiver after default, bankruptcy is a default (Secs. 802, 804); First Circuit 2018 on lifting the stay; renewed request March 30, 2026, no ruling found; 1974; Section 305.", "25;1974;802;804;2018;30;2026;305", TA + ";" + CA18 + ";" + AAFR, V, P, TA, "Secs. 802, 804; 17-2079", "Same as AL-86, TIII rows", "", "", ""),
("49", "Section 314(b)(6) best interests test favors a plan that keeps the grid running (inference).", "314;6", "", V, OPN, DOC, "Analysis", "Our reading", "", "", ""),
("50", "FEMA guide Sec. 1.D transfer between public subrecipients; Ponce Port Authority denied in 2025.", "1;2025", F428 + ";" + PONCE, V, P, F428, "Sec. 1.D, p. 6", "Same as FEMA rows", "", "", ""),
("51", "HUD ER1 $500 million pays the FEMA local match; eligible entity is PREPA and/or its authorized agents.", "500", ER1, V, P, ER1, "Program page", LOG, "", "", ""),
("52", "GAO: about $14 billion obligated since 2017; about $2.7 billion of $11.1 billion FEMA disbursed; mitigation can begin to expire September 2027.", "14;2017;2.7;11.1;2027", GAOH + ";" + GAO, V, P, GAOH, "Highlights", LOG + "; AL-82", "", "", ""),
("53", "Board letter July 17, 2026: Joint Resolution 85 of 2020 revolving fund, extended through June 30, 2027 by Joint Resolution 42 of 2025, about $750 million, reimbursable line of credit, prioritize grid, authorized but unavailable.", "17;2026;85;2020;30;2027;42;2025;750", RF, VC, P, RF, "Letter", LOG, "Mirror copy; check status after July 2026.", "", ""),
("54", "COR3 ch. 7 v6.0 p. 4: advances in 5% steps up to 25%, reconciled within 180 days, at most 12 months; 2022 advance of $147.5 million to the AEE.", "7;6.0;4;5;25;180;12;2022;147.5", CH7 + ";" + WCA, V, P, CH7, "p. 4; AAFAF Aug. 22, 2022", LOG, "", "", ""),
("55", "Senate 28: PNP 19, PPD five, PIP two, two independents; House 53: PNP 36, PPD 13, PIP three, Dignidad one; Primera Hora Jan. 3, 2025; Metro Jan. 14, 2025.", "28;19;53;36;13;3;2025;14", BALLOT + ";" + PH25 + ";" + MET25, VC, S, BALLOT, "Ballotpedia tables as of November 2026", LOG, "Senate split differs slightly from January 2025 count (Dignidad 1, independent 1).", "", ""),
("56", "Own arithmetic: two thirds of 28 is 18.67, so 19 votes.", "", "", V, O, DOC, "Votes", LOG, "", "28*2/3", "18.67"),
("57", "Own arithmetic: two thirds of 53 is 35.33, so 36 votes.", "", "", V, O, DOC, "Votes", LOG, "", "53*2/3", "35.33"),
("58", "Own arithmetic: three quarters of 28 is 21 and of 53 is 39.75, so 40; Art. III, Sec. 19 override.", "21;40;19", "", V, O, DOC, "Votes", LOG, "", "53*3/4", "39.75"),
("59", "Board rewrites in 2014, 2016 and 2019; next general election November 2028 on the four year cycle (inference from the 2025 to 2029 term).", "2014;2016;2019;2028", "", VC, OPN, MET25, "Metro cuatrienio 2025 to 2029", "Same as OPED-12", "2028 date is our inference from the term.", "", ""),
("60", "Table 2: reconsideration about Dec. 5, 2026 on our count of ten days; dates March 31, June 30, September and Nov. 25, 2027; November 2028.", "5;2026;2027;31;30;25;2028", "", VC, OPN, SC, "Op. p. 85 (ten days)", "supreme_court_opinion.md", "Dec. 5 is our computation.", "", ""),
("61", "Mujica Nov. 12, 2026: resolution this year unlikely; First Circuit heard $3.7 billion appeal Sept. 15, 2026; Title III since July 2, 2017.", "12;2026;3.7;15;2;2017", MUJ + ";" + SJ1C, V, S, MUJ, "El Nuevo Día; San Juan Daily Star", "Same as TIII rows", "", "", ""),
("62", "LIPA created under a 1985 law, took over LILCO's transmission system May 1998, 2013 reform, PSEG from Jan. 1, 2014; extended its operator in 2025.", "1985;1998;2013;1;2014;2025", WLIPA + ";" + APPA2, VC, S, WLIPA, "Wikipedia; APPA", LOG, "Wikipedia is secondary; confirm against NY law.", "", ""),
("63", "Golden State Energy created 2020 as standby successor under PUC 3430.", "2020;3430", PUC, V, P, PUC, "Cal. PUC 3430", "Same as AL rows", "", "", ""),
("64", "Detroit 2014 plan moved art collection into a charitable trust.", "2014", DIA, V, S, DIA, "Detroit Historical Society", "Same as TIII rows", "", "", ""),
("65", "Children's Trust created 1999 by Act 173, run by the governor's officials.", "1999;173", A173, V, P, A173, "Act 173 Arts. 4, 5", "Same as TRUST rows", "", "", ""),
("66", "Boulder: voters approved in 2011, city spent $28.75 million over a decade, voters ended it Nov. 3, 2020.", "2011;28.75;3;2020", BB + ";" + CPR, VC, S, BB, "Boulder Beat Nov. 4, 2020; CPR Nov. 20, 2020", LOG, "Spending figure from Boulder Beat; CPR gives $29 million provided.", "", ""),
("67", "What we could not verify: contract read through Article 3; Article 16 unread; Guzmán v. Calderón (2005) unread; Commonwealth order read through para. 31; $3.7 billion appeal.", "3;16;2005;31;3.7", "", V, OPN, DOC, "Limits", LOG, "", "", ""),
("69", "Guzmán v. Calderón, 164 DPR 220, decided March 23, 2005 (per curiam, on certification from the federal district court): just cause removal limit for private members of the public broadcasting corporation's board 'no infringe' the governor's powers (p. 243); case by case test by function (p. 238); for purely executive officials legislative power to limit removal 'es mínima'; for quasi legislative or quasi judicial officials 'cualquier restricción razonable' is valid (pp. 238 to 239); board's power to 'aprobar, enmendar y derogar' regulations under LPAU (p. 240); perpetual existence and independent personality, no partisan use, just cause prevents 'una sola administración gubernamental' from replacing the board 'súbitamente' (pp. 241 to 242); governor keeps removal for misuse or neglect (p. 242).", "164;220;23;2005;243;238;239;240;241;242", "", V, P, "164 DPR 220 (2005), copy supplied by andres Dec. 1, 2026", "pp. 238 to 243", LOG, "", "", ""),
("70", "Guzmán p. 238: court followed 'el mandato que nos dieron los miembros de la Asamblea Constituyente' to adopt the federal interpretation, building on Humphrey's and Morrison; concurrence p. 277: the 1952 convention considered Myers and Humphrey's in drafting Art. IV, Sec. 4. Inference: a governor could argue Slaughter now controls; counter argument that the framers adopted the 1952 federal reading and Guzmán turned on function.", "238;277;1952", "", VC, P, "164 DPR 220 (2005), copy supplied by andres", "pp. 238, 277 (Rivera Pérez concurrence)", LOG, "The Slaughter risk and the counterargument are our inference; 1952 is the year the Constitution took effect.", "", ""),
("68", "Weakest links one to five and what would change the verdict are our judgment.", "", "", V, OPN, DOC, "Analysis", "", "", "", ""),
]

# Second audit pass, Dec. 1, 2026.
from after_luma_rows import CHAP  # noqa: E402
AUD2 = "Second audit Dec. 1, 2026: "
PATCH2 = {
 "11": dict(claim="PR Constitution Art. II, Sec. 7 bars laws impairing contracts; in UAW v. Fortuño (Jan. 27, 2011, fn. 3) the First Circuit noted 'The defendants do not contest the Contract Clause's applicability to Puerto Rico, even though it is not a state.'", fix="The quote's opening words were wrong ('not contest' paraphrased as quote); now matches fn. 3."),
 "12": dict(claim="U.S. Trust Co. v. New Jersey, 431 U.S. 1 (1977): barred retroactive repeal of a bondholder covenant that 'totally eliminated an important security provision' (opinion); 'the Contract Clause does not require a State to adhere to a contract that surrenders an essential attribute of its sovereignty' (opinion); 'purely a financial obligation' and 'not necessarily a compromise of the States' reserved powers' are syllabus text, labeled as such.", fix="'The Contract Clause prohibits the retroactive repeal' is syllabus text; paraphrased. Syllabus quotes labeled."),
 "16": dict(claim="Santana v. Calderón (2005 TSPR 86, June 17, 2005): removal is consustantial with appointment for officials of essentially executive function (p. 22).", numbers="2005;86;22", fix="p. 26 could not be re-read; cite narrowed to p. 22."),
 "24": dict(claim="Art. II, Sec. 9 just compensation; Sec. 7 contracts; bondholders hold a lien on net revenues (First Circuit, June 12, 2024, via Chapman and Cutler summary); 1974 trust agreement Sec. 712(c) restricts sale and waives its coverage test for a public body only if it assumes the bond obligations.", numbers="9;7;12;2024;1974;712", urls=CHAP + ";" + TA, best=CHAP, fix="Old link (No. 23-1737 P-01A) is a Jan. 22, 2024 ruling on notice, not the lien holding; replaced with the Chapman summary of the June 12, 2024 ruling (2024 WL 2952154). 712(c) wording narrowed."),
 "30": dict(claim="2172(a): only the board, after a 2124(j) certificate that the plan is consistent with the certified fiscal plan, may file a plan.", urls=PRM, best=PRM, fix="Link pointed to the 2174 page; now the full PROMESA chapter."),
 "34": dict(claim="2149: board ends on market access and expenditures not exceeding revenues for at least four consecutive years (statute writes 4).", fix="Statute does not say 'balanced'; text now says 'spent no more than its revenues'."),
 "35": dict(claim="2121(e)(5): three year terms, removal only for cause, holdover until successor; five members fired by White House email in August 2025 (NotiCel Aug. 5, 2025); El Nuevo Día reported Aug. 1, 2026 that the government asked the First Circuit, without opposition, to send the case over three firings back to San Juan.", numbers="48;2121;5;2025;1;2026", fix="Dated as reported; month of the firings added."),
 "37": dict(claim="Franklin, June 13, 2016: 'Federal law, therefore, pre-empts the Recovery Act' (opinion).", numbers="13;2016", fix="The earlier quote naming Section 903(1) is from the syllabus; replaced with the opinion's sentence."),
 "39": dict(claim="Act 120 of 2018 as the court read it: transactions that do not sell the AEE's assets need the Bureau's compliance certificate and both public interest votes; asset sales need legislative approval (2026 TSPR 118 pp. 35 and 66 to 68); assets 'the property of the People of Puerto Rico'.", numbers="120;2018;2026;118;35;66;68", fix="The two vote rule applies to transactions that do not sell assets (op. p. 35, n. 12); memo now says so."),
 "40": dict(claim="Act 83 of 1941 Sec. 5(u): Bureau prior approval covers transactions with affiliates (our reading), not every conveyance.", numbers="83;1941;5", fix="The memo had said any conveyance needs Bureau approval and that the AEE may not impair its bonds; narrowed, and the bond covenant clause (not re-verified) cut."),
 "41": dict(claim="Act 29 of 2009: extensions need legislation (2026 TSPR 118 p. 31); the government runs the procurement for LUMA's successor under that law (Metro Nov. 25, 2026).", fix="Metro does not name the P3 Authority as running the procurement; text now says the government."),
 "47": dict(claim="LUMA estimates voiding its extension would cost about $1.3 billion, not adjudicated; our inference that expiry may cut against a termination fee.", fix="Was 'exit costs'; matched to the source."),
 "50": dict(claim="FEMA guide Sec. 1.D transfer between public subrecipients; in 2025 FEMA refused to move projects from the Municipality of Ponce to the Ponce Port Authority because the transfer was incomplete at María.", fix="Was 'denied the Ponce Port Authority'; corrected."),
 "51": dict(claim="HUD ER1 $500 million pays part of the FEMA local match; eligible entity is PREPA and/or its authorized agents.", fix="ER1 covers only a portion of the match; 'part of' added."),
 "52": dict(claim="GAO: about $14 billion obligated since 2017; about $2.7 billion of $11.1 billion FEMA disbursed; potential mitigation money expires September 2027 if not obligated.", fix="Was 'can begin to expire'; GAO says it expires."),
 "54": dict(claim="COR3 ch. 7 v6.0 p. 4: advances in 5% increments up to 25%, reconciled within 180 days, at most 12 months; in 2022 COR3 'disbursed some $147.5 million under the Working Capital Advance pilot program'.", fix="Was 'advanced to the AEE for grid materials'; quote matched to AAFAF."),
 "55": dict(loc="Ballotpedia, as of November 2026", fix="Text now dates the count to November 2026 and attributes it to Ballotpedia."),
 "61": dict(claim="Mujica May 21, 2026: resolution this year unlikely; First Circuit heard $3.7 billion appeal Sept. 15, 2026; Title III since July 2, 2017.", numbers="21;2026;3.7;15;2;2017", fix="Article is dated May 21, 2026, not Nov. 12."),
 "63": dict(claim="Golden State Energy authorized by a 2020 law as standby successor under PUC 3430; 'cheap to hold in reserve' is our inference.", fix="Was 'created in 2020'; the law authorizes it."),
 "67": dict(claim="What we could not verify: contract read through Article 3; Article 16 unread; Commonwealth order read through para. 40; current certified fiscal plan; $3.7 billion appeal.", numbers="3;16;40;3.7", fix="Guzmán has since been read in full; Commonwealth order read through para. 40."),
}


AUD3 = "Third audit Dec. 1, 2026: "
CLAR = "https://claridadpuertorico.com/juramenta-la-asamblea-legislativa/"
PATCH3 = {
 "55": dict(claim="As sworn in January 2025, with no change found through November 2026: Senate 28: PNP 19, PPD five, PIP two, Proyecto Dignidad one, one independent; House 53 including one PIP minority clause seat: PNP 36, PPD 13, PIP three, Dignidad one; PNP has exactly the seats two thirds requires (19 and 36), none to spare; Primera Hora Jan. 3, 2025; Metro Jan. 14, 2025.", numbers="2025;2026;28;19;53;36;13;3;14;8", urls=CLAR + ";" + BALLOT + ";" + PH25 + ";" + MET25, best=CLAR, loc="Claridad, Jan. 8, 2025; House roster as of April 26, 2026", fix="Senate was given as 'two independents'; it is one Proyecto Dignidad and one independent (Eliezer Molina). 'Exactly the two thirds' reworded; one defection or absence leaves the party short."),
}

def rows():
    out = []
    for (n, c, nums, urls, st, k, b, loc, ev, fx, calc, exp) in R:
        pt = PATCH2.get(n, {})
        c = pt.get("claim", c); nums = pt.get("numbers", nums); urls = pt.get("urls", urls)
        b = pt.get("best", b); loc = pt.get("loc", loc)
        if "fix" in pt: fx = (fx + " " if fx else "") + AUD2 + pt["fix"]
        p3 = PATCH3.get(n, {})
        c = p3.get("claim", c); nums = p3.get("numbers", nums); urls = p3.get("urls", urls); b = p3.get("best", b); loc = p3.get("loc", loc)
        if "fix" in p3: fx = (fx + " " if fx else "") + AUD3 + p3["fix"]
        out.append({"id": f"HOW-{n}", "doc": DOC, "line": "", "claim": c, "numbers": nums, "doc_urls": urls,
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
