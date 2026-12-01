"""Ledger rows for reports/After LUMA report.md. Run to (re)write them into audit/claims.csv."""
import csv, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DOC = "reports/After LUMA report.md"
D = "2026-12-01"
SC = "https://dts.poderjudicial.pr/ts/2026/2026tspr118.pdf"
GAO = "https://files.gao.gov/reports/GAO-26-107772/index.html"
GAOH = "https://www.gao.gov/assets/gao-26-107772-highlights.pdf"
GAOP = "https://www.gao.gov/assets/gao-26-107772.pdf"
AP = "https://fortune.com/2026/10/02/puerto-rico-electric-bills-record-high/"
PREB930 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260930-MI20200001-Resolucion-y-Orden.pdf"
PH = "https://www.primerahora.com/noticias/puerto-rico/notas/de-cuanto-es-el-aumento-de-la-factura-de-la-luz-a-partir-de-este-jueves/"
CEN = "https://www.census.gov/library/stories/2025/05/puerto-rico-community-survey.html"
ACEEE = "https://www.energy.gov/sites/default/files/2023-05/Attachment%20J%20-%20ACEEE%2C%20How%20High%20are%20Household%20Energy%20Burdens.pdf"
EIA26 = "https://www.eia.gov/todayinenergy/detail.php?id=67926"
EIA111 = "https://www.eia.gov/electricity/annual/html/epa_11_01.html"
EIA113 = "https://www.eia.gov/electricity/annual/html/epa_11_03.html"
EIA06 = "https://www.eia.gov/todayinenergy/detail.php?id=67406"
P402 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/04/20260402-MI20190007-Resolution-and-Order.pdf"
L720 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/07/20260720-MI20190007-Motion-Submitting-the-Quarterly-Report-on-System-Data-for-April-Through-June-2026.pdf"
P908 = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260908-MI20190007-Resolution-and-Order-LUMA.pdf"
RATE = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/04/20260415-AP20230003-Final-Resolution-and-Order.pdf"
PERLA = "https://www.periodicolaperla.com/actualidad/relevos-de-carga-dejaron-a-mas-de-200-mil-clientes-sin-servicio/"
NOTI = "https://noticel.com/en/ultima-hora/20261015/el-apagon-de-semana-santa-fue-provocado-por-fallas-en-el-mantenimiento-de-luma/"
LAR = "https://energia.pr.gov/wp-content/uploads/sites/7/2025/10/20251028-MI20210004-Motion-Subm-Luma-Annual-Report.pdf"
P2023 = "https://energia.pr.gov/wp-content/uploads/sites/7/2023/06/20230630-AP20230003-Resolution-and-Order.pdf"
TRIB = "https://www.tribunapr.com/2015/02/03/bajo-lupa-senatorial-contribucion-en-lugar-de-impuestos-de-aee-municipios.html"
ACT83 = "https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/2-ingles/83-1941.pdf"
L2019 = "https://www.lexjuris.com/lexlex/leyes2019/lexl2019017.htm"
TELE = "https://www.telemundopr.com/noticias/destacados/Renuncian-todos-los-miembros-de-la-Junta-de-Gobierno-de-la-AEE--488020941.html"
VOC = "https://www.elvocero.com/gobierno/pendiente-nombramiento-de-representantes-de-consumidores-en-la-aaa-y-aee/article_5c1530ea-40a3-40a2-b068-de1c3275ba9b.html"
TVA = "https://www.wbir.com/article/news/local/tva-without-quorum-needed-to-do-business-following-latest-firing-board-chairman/51-6cb7381a-92e1-4b3d-af43-209ef238a2ae"
SJ13 = "https://www.sanjuandailystar.com/post/luma-argues-before-high-court-that-voiding-extension-would-cost-1-3-billion"
SJ70 = "https://www.sanjuandailystar.com/post/gov-t-rejects-luma-s-1-3-billion-cost-estimate-says-70-is-unrelated-to-transition"
SJFB = "https://www.sanjuandailystar.com/post/fiscal-board-no-known-candidates-to-replace-luma"
CA24 = "https://www.ca1.uscourts.gov/sites/ca1/files/opnfiles/23-1737P-01A.pdf"
TA = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/02/20260123-SREAEEs-Legal-Brief-Exhibit-A-Trust-Agreement.pdf"
CA18 = "https://www.ca1.uscourts.gov/sites/ca1/files/opnfiles/17-2079P-01A.pdf"
OMA = "https://docs.pr.gov/files/P3-PublicaPrivadas/Projects/Projects/TD%20-%20LUMA/OM%20Agreement/executed-consolidated-om-agreement-td.pdf"
APPA1 = "https://www.publicpower.org/periodical/article/lipa-pseg-long-island-reach-agreement-contract-reforms-response-tropical-storm-failures"
END = "https://www.elnuevodia.com/negocios/economia/notas/enorme-incertidumbre-junta-fiscal-lanza-advertencia-ante-la-cancelacion-del-contrato-de-luma/"
A120 = "https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/2-ingles/120-2018.pdf"
FAO = "https://fao-on.org/en/report/hydro-one-update/"
A173 = "https://bvirtualogp.pr.gov/ogp/Bvirtual/LeyesOrganicas/PDF/173-1999.pdf"
A271 = "https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/Fideicomisos/271-2002.pdf"
A219 = "https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/Fideicomisos/219-2012.pdf"
SB350 = "https://legiscan.com/CA/text/SB350/2019"
PUC = "https://law.justia.com/codes/california/2020/code-puc/division-1-7/part-3/section-3430/"
GPA = "https://www.guampowerauthority.com/corporate/about-us"
APPA2 = "https://www.publicpower.org/periodical/article/lipa-board-approves-five-year-extension-pseg-long-island-agreement"
BUD = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/07/20260709-MI20210004-Exhibit-I-LUMAs-Motion-to-Inform-Variance-Between-Gridco-Fiscal-Year-2027-Certified-Budget-and-Budget-Approved-in-Final-Rate-Order-and-Request-for-Remedies.pdf"
NYC = "https://www.nylipa.gov/storage/20230512_comptroller_recommendation.pdf"
KW = "https://onlinelibrary.wiley.com/doi/abs/10.1111/j.0008-4085.2005.00296.x"
USC745 = "https://www.law.cornell.edu/uscode/text/48/745"
CNE = "https://grupocne.org/wp-content/uploads/2026/03/2026.03-PREPA-Title-III-Threading-the-Needle.pdf"
PROM = "https://www.congress.gov/114/plaws/publ187/PLAW-114publ187.htm"
PR100 = "https://www.osti.gov/biblio/2335361"
FOMB = "https://oversightboard.pr.gov/bondholder-group-rejects-offer-to-resolve-prepa-bankruptcy/"
L4Q = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/08/20260814-MI20200019-Motion-to-Submit-Quarterly-Report-for-the-Fourth-Quarterly-of-Fiscal-Year-2026.pdf"
PAUG = "https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260901-MI20210004-Motion-PREPAs-Federal-Funding-Report-for-August-2026.pdf"
MET714 = "https://www.metro.pr/noticias/2026/07/14/bonistas-de-la-aee-rechazan-oferta-de-la-junta-fiscal-y-la-acusan-de-prolongar-la-quiebra/"
MET630 = "https://www.metro.pr/noticias/2026/06/30/junta-fiscal-eleva-a-3000-millones-su-oferta-a-bonistas-de-la-aee-para-intentar-cerrar-la-quiebra/"
F428 = "https://recovery.pr.gov/documents/PAAP_Guide_for_Permanent_Work_DR_4339_PR_V3_2_10_2020_FINAL_508.pdf"
PONCE = "https://www.fema.gov/appeal/legal-responsibility-59"
P3M = "https://docs.pr.gov/files/P3-PublicaPrivadas/Projects/Projects/TD%20-%20LUMA/White%20papers/White_Paper_TD_Data_Room_Federal_Funding_Version_FINAL.pdf"
DET = "https://detroithistorical.org/learn/encyclopedia-of-detroit/grand-bargain"
S2161 = "https://statecodesfiles.justia.com/us/2021/title-48/chapter-20/subchapter-iii/sec-2161/sec-2161.pdf"
S2174 = "https://statecodesfiles.justia.com/us/2021/title-48/chapter-20/subchapter-iii/sec-2174/sec-2174.pdf"
FOMB37 = "https://oversightboard.pr.gov/board-welcomes-ruling-denying-3-7b-prepa-bondholder-claims/"
SJ1C = "https://www.sanjuandailystar.com/post/first-circuit-hears-high-stakes-clash-over-prepa-bondholder-claims"
BB = "https://www.bondbuyer.com/news/scotus-decisions-could-impact-puerto-rico-board-prepa-restructuring"
PED = "https://www.washingtontimes.com/news/2015/may/3/utility-regains-footing-after-criminal-activity-re/"
BALL = "https://ballotpedia.org/Maine_Pine_Tree_Power_Company_Initiative_%282023%29"
NFE = "https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2026/07/new-fortress-energy.pdf"
MUJ = "https://www.elnuevodia.com/negocios/economia/notas/robert-mujica-poco-probable-resolver-este-ano-la-quiebra-de-la-aee/"
DATA = "research_notes/Informe CNE/data_pulls.md"
CM = "reports/Public trust cost model.md"

V, VC, A = "verified", "verified_caveat", "assumption"
P, S, O, OP = "primary", "secondary", "own_calc", "opinion"

# id, claim, numbers, urls, status, kind, best_source, locator, evidence, fix, calc, expected
R = [
("01", "Report header: dated Dec. 1, 2026; numbered sections, tables and list items (1 to 12, Table 1 to 9, recommendation rows 1 to 9) are numbering, not claims.", "1;2;3;4;5;6;7;8;9;10;11;12;2026", "", V, OP, DOC, "Headings and table numbers", "Numbering", "", "", ""),
("02", "On Nov. 25, 2026 the Supreme Court of Puerto Rico voided the 2022 extension of LUMA's contract and gave one year for the transition, running to about Nov. 25, 2027.", "25;2022;2026;2027;118", SC, V, P, SC, "Opinion and remedy", "Same as OPED-01, OPED-02, TIII-13, TIII-35", "", "", ""),
("03", "On Dec. 26, 2025 the Oversight Board said it knew of no company seeking to replace LUMA and called a return to PREPA 'an unacceptable outcome and contrary to law and policy'.", "26;2025", SJFB, VC, S, SJFB, "Board statement as reported", "Same as OPED-28, GOV-06", "Secondary report of a board statement; text says 'a year earlier' in the summary and gives the date in section 3.", "", ""),
("04", "The residential rate for October to December 2026 is a record 33.86 cents per kWh, against a U.S. residential average of 18.3 cents (EIA, cited by AP); the Energy Bureau approved an increase of 5.28 cents driven by fuel.", "33.86;18.3;5.28;2026;2", AP, VC, S, AP, "AP story, Oct. 2, 2026; El Nuevo Día, Sept. 30, 2026 gives the same rate", DATA, "AP cites EIA for the U.S. figure; EPM table 5.6.a did not load Dec. 1, 2026. Earlier OPED-07 read EIA directly at about 18 cents.", "", ""),
("05", "Our arithmetic: Puerto Rico's rate is about 1.85 times, nearly twice, the U.S. average.", "1.85", "", V, O, AP, "33.86 / 18.3", DATA, "", "33.86/18.3", "1.85"),
("06", "In 2025 the average Puerto Rico customer lost power 36 hours outside major events; major events added 23 hours; mainland about two hours outside major events.", "36;2025;23", EIA26, V, P, EIA26, "Today in Energy, Aug. 10, 2026", DATA, "", "", ""),
("07", "Our arithmetic: 36 hours is about 2,160 minutes, about 18 times the U.S. 120.8 minutes outside major events.", "18;2160", "", V, O, EIA26, "36*60 / 120.8 = 17.9", DATA, "", "36*60/120.8", "17.88"),
("08", "An 800 kWh bill takes about 13% of median household income, more than twice the 6% high burden threshold.", "800;13;6", "", V, O, CEN, "Table 1 rows", "AL-11, AL-12, AL-13", "", "270.86*12/25096*100", "12.95"),
("09", "The base rate was frozen from 1989 to 2015 and the difference paid with debt.", "1989;2015;30;2023", P2023, V, P, P2023, "Energy Bureau order, June 30, 2023", "Same as OPED-11", "", "", ""),
("10", "LUMA claims about $1.3 billion to leave; the government says about 70% is unrelated to the transition.", "1.3;70", SJ13 + ";" + SJ70, V, S, SJ13, "LUMA sworn filing as reported", "Same as OPED-09", "", "", ""),
("11", "An 800 kWh residential bill was $270.86 for October to December 2026; over a year that is $3,250.32 (our arithmetic).", "800;270.86;3,250.32", PH, V, S, PH, "Primera Hora bill table; AP gives $271", "Same as TIII-32; AP agrees at $271", "", "270.86*12", "3250.32"),
("12", "Median household income in Puerto Rico was $25,096 (ACS 2019 to 2023, 2023 dollars).", "25,096;2019;2023;2025;28", CEN, VC, P, CEN, "Census story, May 28, 2025", DATA, "Text says it is a five year average in 2023 dollars set against a 2026 bill.", "", ""),
("13", "Our arithmetic: the yearly 800 kWh bill is 12.95% of median household income; about twice the 6% high burden line and about four times the 3.1% U.S. median.", "12.95", "", V, O, CEN, "3,250.32 / 25,096", DATA, "", "3250.32/25096*100", "12.95"),
("14", "ACEEE: high energy burden is more than 6% of income; U.S. households spend a median 3.1% of income on home energy bills.", "6;3.1;2020", ACEEE, VC, P, ACEEE, "ACEEE, How High Are Household Energy Burdens?, September 2020, pp. ii and iii", DATA, "ACEEE covers all home energy, not only electricity; the text says so.", "", ""),
("15", "More than 17 cents of the rate is the fuel charge and about three of those recover earlier unbilled fuel costs; about half of each kWh pays for fuel (our reading: 17 / 33.86).", "17;30;2026", PREB930, V, P, PREB930, "Energy Bureau order, Sept. 30, 2026", "Same as OPED-06", "", "", ""),
("16", "More than 40% of Puerto Ricans live in poverty (AP).", "40", AP, VC, S, AP, "AP story, Oct. 2, 2026", DATA, "Secondary; Data USA gives 40.5% for 2024. Census QuickFacts did not load.", "", ""),
("17", "Table 2 values for the U.S. and states, 2025, from EIA Electric Power Annual tables 11.1 and 11.3 (any method): U.S. 120.8 min, 1.053 interruptions, 262.6 min all events; FL 63.4, 0.777, 70.5; HI 187.5, 1.636, 282.1; ME 191.7, 1.834, 363.4; LA 218.9, 2.02, 269.5; WV 498.1, 2.463, 1,013.2.", "120.8;1.053;262.6;63.4;0.777;70.5;187.5;1.636;282.1;191.7;1.834;363.4;218.9;2.02;269.5;498.1;2.463;1,013.2;11.1;11.3", EIA111 + ";" + EIA113, V, P, EIA113, "Tables 11.1 and 11.3, 2025 columns", DATA, "", "", ""),
("18", "Table 2 Puerto Rico row: about 2,160 minutes and almost 16 interruptions outside major events; about 3,540 minutes all events (36 plus 23 hours, our conversion).", "2,160;16;3,540", EIA26, V, O, EIA26, "(36+23)*60", DATA, "", "(36+23)*60", "3540"),
("19", "Puerto Rico's frequency is about 15 times the U.S. (16 / 1.053); hours rose 19% from 2024; frequency outside major events doubled since 2021.", "15;19;2024;2021", EIA26, V, P, EIA26, "Today in Energy, Aug. 10, 2026; ratio ours", DATA, "", "16/1.053", "15.2"),
("20", "West Virginia, the worst state in the table, lost about a quarter of Puerto Rico's hours (498.1 / 2,160).", "", "", V, O, EIA113, "498.1/2160 = 0.23", DATA, "", "498.1/2160", "0.2306"),
("21", "Table 2 caveat: EIA's Puerto Rico figures may be built on a different basis from the state tables.", "", "", VC, OP, EIA26, "Methods note", DATA, "Stated in 'What we do not know'.", "", ""),
("22", "LUMA's reported SAIDI/SAIFI follow IEEE 1366, exclude major event days and 12 cause codes including all load shed types; the Bureau ordered generation, unadjusted and all in measures in April 2026.", "12;2;2026;5;6", P402, V, P, P402, "Energy Bureau order, April 2, 2026, pp. 5 and 6", DATA, "", "", ""),
("23", "LUMA's July 20, 2026 filing says generation performance 'is the sole responsibility of individual generators and not LUMA's'.", "20;2026;4", L720, V, P, L720, "p. 4", DATA, "", "", ""),
("24", "On Sept. 8, 2026 the Bureau demanded FY2022 to FY2025 SAIDI and SAIFI on a consistent basis 'both before and after all exclusions'.", "8;2026", P908, V, P, P908, "Attachment A, ROI 3", DATA, "", "", ""),
("25", "The Energy Bureau calculates Puerto Rico will fall short of generation 32.5 days a year against a standard of 0.1; Genera has run the plants since 2023.", "32.5;0.1;15;2026;2023", RATE, V, P, RATE, "Rate order, April 15, 2026", "Same as OPED-05, OPED-08", "", "", ""),
("26", "In June 2026 load shedding cut service to 205,778 customers.", "2026;205,778", PERLA, V, S, PERLA, "La Perla del Sur", "Same as OPED-04", "", "", ""),
("27", "The April 16, 2025 islandwide blackout began with a tree on a line and a breaker that failed because rodents damaged its control cable, per the Bureau's final report of Sept. 21, 2026, mostly confidential.", "16;2025;21;2026", NOTI, V, S, NOTI, "NotiCel, Oct. 15, 2026", "Same as OPED-03", "", "", ""),
("28", "At the end of 2025: 1,456 MW rooftop solar on 191,929 systems, about 20% of capacity and more than all gas; 171,372 customers with batteries, 2,864 MWh.", "2025;1,456;191,929;20;171,372;2,864;2;2026", EIA06, V, P, EIA06, "Today in Energy, April 2, 2026", "Same as OPED-19; DATA", "", "", ""),
("29", "FEMA obligated $11.1 billion for the grid and disbursed about $2.7 billion; $7.6 billion in mitigation money of which $661 million obligated as of December 2025; mitigation money can expire September 2027.", "11.1;2.7;7.6;661;2025;2027;26;107772", GAO + ";" + GAOH, V, P, GAO, "GAO-26-107772", "Same as OPED-23, OPED-34, GOV-10", "", "", ""),
("30", "Our arithmetic: 24% disbursed (2.7 / 11.1) and 8.7% of mitigation obligated (661 / 7,600).", "24;8.7", "", V, O, GAO, "2.7/11.1; 661/7600", "", "", "2.7/11.1*100", "24.3"),
("31", "Our arithmetic: mitigation money obligated is 8.7% of $7.6 billion.", "", "", V, O, GAO, "661/7600", "", "", "661/7600*100", "8.7"),
("32", "LUMA's fiscal 2025 federally funded spending: budget $1,207.2 million, actual $684.1 million; 56.7% spent (our arithmetic).", "1,207.2;684.1;56.7;2025", LAR, VC, P, LAR, "FY2025 annual report, financial performance table, footnote 6 (federally funded includes capital and G&A)", DATA, "Federally funded spending includes capital and G&A charges, per the report's footnote.", "684.1/1207.2*100", "56.67"),
("33", "In 2013 free power and other payments in lieu of taxes to municipalities cost PREPA $261 million.", "2013;261", TRIB, V, S, TRIB, "Tribuna PR, Feb. 3, 2015", "Same as RPT-25", "", "", ""),
("34", "PREPA's 1941 charter (Act 83) makes it a corporation separate and independent from the government; the Legislature rewrote its board by ordinary law in 2014, 2016 and 2019.", "1941;2014;2016;2019;83", ACT83 + ";" + L2019, VC, P, ACT83, "Act 83 Sec. 3(b); Acts 57-2014, 4-2016, 17-2019", "Same as OPED-10, OPED-12", "Charter independence language is in the English compilation; carry as 'charter says'.", "", ""),
("35", "The independent board resigned en bloc on July 12, 2018; the required public interest vote was repealed in 2017 and restored in 2018 by simple statute.", "12;2018;2017", TELE, V, S, TELE, "Telemundo PR; supreme_court_opinion.md", "Same as OPED-13, OPED-26", "", "", ""),
("36", "The customer elected seat has been empty since March 2024; PREPA asked $1.06 million for the election and the Bureau approved $212,447.", "2024;1.06;212,447", VOC, V, S, VOC, "El Vocero", "Same as OPED-14", "", "", ""),
("37", "The TVA board had no removal protection, and in 2025 dismissals left it without a quorum.", "2025", TVA, V, S, TVA, "WBIR", "Same as OPED-22", "", "", ""),
("38", "LUMA took over the grid in 2021 and Genera the plants in 2023; the holdup reading is our argument.", "2021;2023", "", V, OP, DOC, "Argument", "Same as OPED-08", "", "", ""),
("39", "Bondholders hold a lien on net revenues (First Circuit 2024); the 1974 Trust Agreement defines revenues by 'ownership or operation of the System' and binds successors; the First Circuit in 2018 left open a receiver.", "1974;2018;2024", CA24 + ";" + TA + ";" + CA18, VC, P, TA, "Trust Agreement PDF pp. 19, 35; First Circuit opinions", "Same as OPED-36, OPED-37, TIII-15, TIII-18", "Trust Agreement read only through Section 206.", "", ""),
("40", "LUMA contract: in effect through the 15th anniversary of service commencement (Section 2.3(a)); operator termination fee defined as one year's fixed fee plus maximum incentive in 2020 dollars times the Annex XIII multiplier.", "15;2.3;2020", OMA, V, P, OMA, "Printed pp. 23 and 36", DATA, "", "", ""),
("41", "Annex XIII multiplier is 1.00 in contract years one to six and falls 0.05 a year to 0.50; the fee is owed for a Puerto Rico law annulling the contract confirmed by final judgment, or a sale of the grid (Section 14.6(c)); in Title III it equals the $115 million interim fee in 2020 dollars and is a PREPA administrative expense (supplemental agreement Sec. 3.3).", "1.00;0.05;0.50;14.6;115;2020;3.3", "", VC, P, OMA, "Annex XIII; Section 14.6(c)(i); supplemental agreement 3.3", "reports/Esquema LUMA se va ahora qué hacemos v2.md, Argument 1 (earlier direct read); CNE 2022 brief p. 4 confirms $115M interim fee; TIII-22", "Article 14 and the annex could not be reopened Dec. 1, 2026; text says the figures come from our earlier reading.", "", ""),
("42", "Owner termination fee: $20 million in 2020 dollars in contract years one to five and $10 million after, CPI adjusted; payable for missed minimum performance thresholds or budget overruns (Section 14.6(c)).", "20;2020;10;14.6", "", VC, P, OMA, "Definition, printed p. 25; triggers from Section 14.6(c)(ii) per earlier read", "DATA; outline v2 Argument 1; CNE 2022 brief p. 7", "Triggers from earlier read; amount confirmed Dec. 1, 2026.", "", ""),
("43", "Our arithmetic: outside Title III in years four to six the operator fee for cancellation by law is about $125 million in 2020 dollars ($105 million plus $20 million times 1.00), at least six times the operator's $10 million to $20 million failure fee.", "125;105;20;2020;10", "", VC, O, OMA, "105+20; 125/20", "Outline v2; fixed fee schedule Annex VIII per earlier read", "Fixed fee $105M from Annex VIII per earlier read, not reopened Dec. 1, 2026.", "(105+20)*1.00", "125"),
("44", "LUMA's $143.3 million termination fee figure is close to the $143.2 million interim fee the Bureau approved for fiscal 2027; our inference.", "143.3;143.2;2027;6", RATE, VC, P, RATE, "Rate order ch. 6; San Juan Daily Star", "TIII-22; MODEL-IN-09", "Labeled as inference.", "", ""),
("45", "Long Island raised its operator's yearly compensation at risk from $10 million to $40 million after Isaias in 2020.", "10;40;2020", APPA1, V, S, APPA1, "APPA", "Same as OPED-41", "", "", ""),
("46", "Gómez-Ibáñez: incomplete contracts lose their advantages; public owners may hire contractors under narrower, shorter contracts (Regulating Infrastructure, 2003, pp. 13 and 36).", "2003;13;36", "", V, P, "Gómez-Ibáñez, Regulating Infrastructure, Harvard University Press, 2003", "pp. 13, 36", "Same as GOV-52", "", "", ""),
("47", "We tested 10 frameworks against seven constraints; Table 4 ratings are our judgment.", "10", "", V, OP, "research_notes/Modelos de gobernanza/governance_frameworks.md", "Scorecard", "Same as GOV-42", "", "", ""),
("48", "On Nov. 26, 2026 the Oversight Board said the system 'debe ser administrado por un operador privado'.", "26;2026", END, VC, S, END, "El Nuevo Día", "Same as TIII-20, OPED-39", "Board statement as reported.", "", ""),
("49", "Act 120 of 2018 allows grid transactions only through partnership contracts and declares PREPA's assets 'the property of the People of Puerto Rico'; a sale would need a new law.", "120;2018", A120, VC, P, A120, "Secs. 3, 5(b)", "Same as GOV-07, GOV-08", "Paraphrase of Sec. 5(b).", "", ""),
("50", "Ontario's FAO found selling 53% of Hydro One raised about C$9.2 billion and would 'cost the Province $1.8 billion on a discounted cash flow basis'.", "53;9.2;1.8", FAO, V, P, FAO, "FAO, Feb. 12, 2018", "Same as GOV-20", "", "", ""),
("51", "Kauai's customers bought their utility in 2002; rates went from 69% above Oahu at launch to 22% above by 2014, and it reported 52.8% renewable for 2025 (text: cut the gap, passed 50%); a cooperative of 1.5 million members cannot be built in a year (our judgment).", "2002;50;1.5", "", VC, S, "research_notes/Fideicomiso eléctrico y verificación/fact_check.md rows 35 and 37", "GOV-33", "Same as GOV-33; PREPA's about 1.5 million customers per EIA state profile", "CEO statements, secondary.", "", ""),
("52", "Puerto Rico's fondo público en fideicomiso was used for the Children's Trust (1999) and Special Communities Trust (2002); Act 219 of 2012 makes public purpose trusts irrevocable, court enforced and suable by persons with a special interest.", "173;1999;271;2002;219;2012", A173 + ";" + A271 + ";" + A219, V, P, A173, "Act 173 Art. 4; Act 271 Art. 2; Act 219 Arts. 62 to 68", "Same as OPED-51, OPED-53, TRUST-05 to TRUST-07", "", "", ""),
("53", "Both statutory trusts were run by the governor's officials and appointees, and their money was tied to the GDB, whose debts were restructured under court approval in 2018.", "2018", "", VC, P, A173, "Act 173 Art. 5; Act 271 Art. 4; Washington Times Nov. 6, 2018", "Same as OPED-52, TRUST-18, TRUST-19", "Majority governor controlled, per TRUST-18.", "", ""),
("54", "Table 5 design is our proposal; daylight provisions (live meetings, contracts posted within 10 days, monthly financials) already apply to PREPA; Detroit's 2014 plan is the entrenchment precedent; Vector's trust, Guam, Pine Tree, Britain's DfT Operator and CHM are precedents.", "10;2014", "", VC, OP, "research_notes/Fideicomiso público/what_a_public_trust_is.md", "Enabling law checklist", "Same as OPED-54, TRUST-31, GOV-37, GOV-44, GOV-48, OPED-45", "Design is our judgment.", "", ""),
("55", "Golden State Energy was created in 2020 as a dormant public successor in case PG&E lost its license, and its law moves its board toward six customer elected seats of nine (SB 350; PUC 3430).", "2020;350;3430", SB350 + ";" + PUC, VC, P, PUC, "PUC 3430; SB 350", "Same as GOV-38, OPED-42", "Board composition moves toward customer elected seats over time; text says moves toward.", "", ""),
("56", "Guam Power Authority has 53,696 customers (FY2025), is governed by five elected commissioners and regulated by the Guam PUC, and holds BBB (S&P, Fitch) and Baa2 (Moody's) ratings.", "53,696", GPA, VC, P, GPA, "GPA About Us; fact sheet", DATA, "About Us prints 'Baas2'; the fact sheet prints Baa2.", "", ""),
("57", "Long Island studied public operation without a ready public operator and on Sept. 25, 2025 extended its operator five years.", "25;2025", APPA2, V, S, APPA2, "APPA", "Same as OPED-43", "", "", ""),
("58", "The law sets a path to 100% renewable by 2050; Tucker warns against several goals of equal weight (Unelected Power, Princeton University Press, 2018, pp. 346 and 347).", "100;2050;2018;346;347", "", VC, P, "Tucker, Unelected Power, Princeton University Press, 2018", "pp. 346, 347", "Same as OPED-16, OPED-17", "100% by 2050 from Act 17 of 2019 as summarized in OPED-16.", "", ""),
("59", "The cost model compares three options over the 10 fiscal years 2029 to 2038; FY2027 certified grid O&M $982.692 million and fee $143.2 million, 0.92 cents per kWh and 14.6% of grid O&M; management share 2.5% to 40%, 40% used.", "10;2029;2038;982.692;143.2;0.92;14.6;2027;2.5;40", BUD, V, P, BUD, "Certified budget Appendix A; cost model Table 1", "Same as RPT rows and MODEL-IN-01, MODEL-IN-02", "", "", ""),
("60", "Table 6 rows from cost model Table 2: low -$1.69 billion, -1.087, -8.70, -3.2%; middle trust -$892.5 million, -0.575, -4.60, -1.7%; PREPA -$1.03 billion, -0.662, -5.30, -2.0%; high $128.6 million, +0.083, +0.66, +0.2%.", "1.69;1.087;8.70;3.2;892.5;0.575;4.60;1.7;1.03;0.662;5.30;2.0;128.6;0.083;0.66;0.2;800", "", V, O, CM, "Table 2 (generated by model/trust_cost_model.py)", "Same as RPT rows", "", "", ""),
("61", "PREPA is about $136 million cheaper than the trust over the decade, about $14 million a year.", "136;14", "", V, O, CM, "Middle case: 1029.6 vs 892.5", "Same as OPED-29, GOV-15", "", "136/10", "13.6"),
("62", "Long Island's commission estimated savings of 1% to 2%, which the comptroller called modest.", "1;2", NYC, V, P, NYC, "Comptroller recommendation, May 12, 2023", "Same as OPED-31", "", "", ""),
("63", "Pollitt (1995, p. 189) found no evidence private ownership lowers T&D cost; Kwoka (2005) found lower public distribution costs across more than 500 utilities with 1989 data.", "1995;189;500;1989;2005", KW, V, P, KW, "Pollitt p. 189; Kwoka 2005", "Same as OPED-20, OPED-32", "", "", ""),
("64", "Table 7 rows from cost model Table 5: $103.7 million fee -$419.8 million, -2.16; 70% -$378.4 million, -1.95; 20% -$1.24 billion, -6.36; 2.5% costlier -$598.5 million, -3.08; 7% borrowing -$863.7 million, -4.45.", "103.7;419.8;2.16;70;378.4;1.95;20;1.24;6.36;2.5;598.5;3.08;7;863.7;4.45", "", V, O, CM, "Table 5", "Same as RPT rows", "", "", ""),
("65", "Puerto Rico public bonds are triple tax exempt (48 U.S.C. 745); we test 4% to 7% with CNE's 4.5% to 5% as middle; bonds nearly double first year savings and leave about $108.5 million owed after FY2038; PROMESA Sec. 207 requires Board approval for any debt.", "48;745;4;7;4.5;5;108.5;2038;2026;207", USC745 + ";" + CNE + ";" + PROM, V, P, USC745, "48 U.S.C. 745; CNE p. 5; cost model Table 4; PROMESA 207", "Same as RPT rows, TIII-23, TIII-24", "", "", ""),
("66", "Settlement table: level payment over 35 years at 5% on PR100 sales of 16,282 GWh (FY2022 actual) and 14,240 GWh (FY2030 mid case); rows for $2.6B, $3B, $8.5B and $12B as in the Title III note.", "35;5;16,282;14,240;2022;2030;100;2.6;158.8;0.98;1.12;7.80;8.92;3;183.2;1.13;1.29;9.00;10.29;8.5;519.1;3.19;3.65;25.51;29.16;12;732.9;4.50;5.15;36.01;41.17", PR100, V, O, PR100, "PR100 final report p. xxx; our level payment arithmetic", "Same as TIII-24 to TIII-31", "", "", ""),
("67", "Settlement sources: Fifth Amended Plan $2.6 billion bonds; Board offer $3 billion June 2026; bondholders near $12 billion July 14, 2026.", "2026;14;30", FOMB + ";" + MET714 + ";" + MET630, VC, S, FOMB, "Oversight Board; Metro PR", "Same as TIII-09, TIII-10, TIII-14", "Plan terms from press reports.", "", ""),
("68", "Our arithmetic: the gap from the offer to $12 billion is about $27 to $31 a month on 800 kWh, about six or seven times the trust's $4.60.", "27;31;800", "", V, O, DOC, "36.01-9.00=27.01; 41.17-10.29=30.88", "", "", "41.17-10.29", "30.88"),
("69", "Each $1 billion lost and replaced with 30 year debt costs $63.2 million a year, 0.41 cents, $3.26 a month for 30 years, about 70% of the trust's savings; a contested exit at $378.9 million adds 1.22 cents for two years.", "1;30;63.2;0.41;3.26;70;378.9;1.22;800", "", V, O, CM, "Table 6", "Same as OPED-33, RPT rows", "", "", ""),
("70", "FEMA's Section 428 guide for DR-4339 allows transfer of legal responsibility to another eligible public subrecipient with an unbroken chain back to the disaster, and excludes private nonprofits from that path.", "428;4339", F428, V, P, F428, "Section 1.D and footnote", "Same as FEMA-02, FEMA-03, OPED-49", "", "", ""),
("71", "In May 2025 FEMA denied the Ponce Port Authority because the transfer was incomplete at María; LUMA has run the grid since 2021 with PREPA as FEMA's owner of record; the P3 Authority told bidders in 2019 that an ownership transfer 'would require FEMA's pre-approval'.", "2025;2021;2019;26;107772;3", PONCE + ";" + GAOP + ";" + P3M, VC, P, PONCE, "FEMA appeal; GAO pp. 5 and 6; P3 memo", "Same as FEMA-11, FEMA-14, FEMA-15", "P3 memo is guidance to bidders, not FEMA's own rule.", "", ""),
("72", "Our reading: risk of losing obligated money is low if the trust is public and papered correctly; risk of delay is high.", "", "", V, OP, "research_notes/Fondos de FEMA y el traspaso/fema_transfer.md", "Section 3", "Same as FEMA-21", "", "", ""),
("73", "Detroit's 2014 plan moved its art museum into an independent charitable trust funded by $816 million; PROMESA 301(a) omits section 363 (48 U.S.C. 2161); confirmation requires consistency with the fiscal plan (48 U.S.C. 2174).", "2014;816;48;2161;2174", DET + ";" + S2161 + ";" + S2174, VC, P, S2161, "Statutes; Detroit Historical Society", "Same as TIII-17, TIII-34", "Detroit funding was from foundations, donors and the state.", "", ""),
("74", "Judge Swain denied the $3.7 billion priority claim March 16, 2026; the First Circuit heard the appeal Sept. 15; the Board's makeup may change after removal power rulings.", "3.7;16;2026;15", FOMB37 + ";" + SJ1C + ";" + BB, VC, S, FOMB37, "Oversight Board; San Juan Daily Star; Bond Buyer", "Same as TIII-07, TIII-11, TIII-36", "No appellate decision found as of Dec. 1, 2026.", "", ""),
("75", "PREPA filed Title III on July 2, 2017; on Nov. 12, 2026 the Board's executive director said a resolution this year was unlikely.", "2;2017;12;2026", MUJ, V, S, MUJ, "El Nuevo Día", "Same as TIII-03, TIII-12", "", "", ""),
("76", "Pedernales's board once selected its own members; its former general manager was convicted in 2010; it now has an elected board.", "2010", PED, V, S, PED, "Washington Times, May 3, 2015", "Same as GOV-34", "", "", ""),
("77", "Maine rejected Pine Tree Power 69.74% to 30.26% in 2023 after opponents raised $39.9 million against $1.2 million.", "69.74;30.26;2023;39.9;1.2", BALL, V, P, BALL, "Ballotpedia", "Same as OPED-47, GOV-45", "", "", ""),
("78", "Fallbacks if FEMA requires restarted reviews, if the plan stalls past September 2027, or if no operator bids are our judgment.", "2027", "", V, OP, "research_notes/Modelos de gobernanza/governance_frameworks.md", "What would change this verdict", "Same as GOV-47", "", "", ""),
("79", "Table 9 dates (March 31, 2027; June 30, 2027; Nov. 25, 2027; September 2027; 2028) are our targets.", "31;2027;30;25;2028", "", V, OP, DOC, "Our recommendation", "", "", "", ""),
("80", "New Fortress runs the plants through Genera and sells them gas, and took a plan to restructure $6.5 billion of debt to court in the UK this year.", "6.5", NFE, V, P, NFE, "Clifford Chance briefing, July 2026", "Same as OPED-25", "", "", ""),
("81", "What we do not know: PAPPG version 2 of April 2017 now read on legal responsibility and disposition; 1974 trust agreement read on rates, sale and remedies, with the 1947 bond status and plan override open; LUMA contract definitions confirmed Dec. 1, 2026, Article 14 not reopened; CNE's 2022 brief.", "2;2017;1974;1947;1;2026;14;2022;712;804", "", V, OP, DOC, "Open questions", "Same as OPED-48, TIII-40, FEMA-13", "", "", ""),
("82", "Section 1 notes FEMA mitigation money can begin to expire in September 2027 and Title III has been open since July 2, 2017.", "2027", GAO, V, P, GAO, "GAO-26-107772", "Same as GOV-10", "", "", ""),
("83", "Executive summary: trust saves about $892.5 million over 10 years, $4.60 a month, 1.7%; PREPA about $136 million cheaper; each $1 billion lost costs $3.26 a month for 30 years; settlement 1.1 to 1.3 and 4.5 to 5.1 cents.", "892.5;10;4.60;800;1.7;136;1;3.26;30;3;1.1;1.3;12;4.5;5.1;11.1;2.7;7.6;2027", "", V, O, CM, "Cost model Tables 2 and 6; Title III table", "Same as OPED-30, OPED-33, OPED-35", "", "", ""),
("84", "Methods: income from the Census Bureau's Puerto Rico Community Survey; Table 4, 5 and 9 judgments labeled.", "4;5;9", "", V, OP, DOC, "Methods", "", "", "", ""),
("85", "Unnumbered claims checked by eye: PREPA's charter bars actions impairing its bonds (Act 83 Sec. 10); the Bureau's April 2026 rate order put no legacy debt in rates; LUMA withheld six new metrics pending reconsideration; numbers in words (one year, two hours, five more years, six of nine seats, two years of setup paid from rates) match their sources.", "", RATE, V, P, RATE, "Rate order ch. 6 part XXXVII; Act 83 Sec. 10; LUMA filing July 20, 2026 pp. 5 and 6", "Same as TIII-16, TIII-37; DATA", "", "", ""),
("86", "1974 Trust Agreement: Sec. 502 rates must cover current expenses plus 120% of next year's debt service, and holders of 10% can have the trustee sue to compel rate increases; Sec. 802(f), (g) a proceeding to adjust claims under federal law is an event of default; Sec. 804 trustee must seek a receiver on request of holders of 25%; the bankruptcy stay holds these back (PROMESA 301(a) imports 362).", "1974;120;10;502;802;25;804", "", V, P, TA, "Printed pp. 63 to 65, 102 to 105 (full text supplied by andres Dec. 1, 2026)", DATA + "; TIII-17 for the stay", "", "", ""),
("87", "Trust Agreement Sec. 712(a) bars selling, leasing or otherwise disposing of the System while bonds are outstanding except as permitted; Sec. 712(c) lets a transferee stand in for PREPA if it assumes the Authority's obligations, and permits a transfer to a public corporation or governmental entity notwithstanding coverage tests; so outside a plan a public trust takes the debt with the grid (our reading).", "712;97;100", TA, VC, P, TA, "Printed pp. 97 to 100", DATA, "Sec. 712(c) applies after the 1947 Indenture bonds are paid or provided for; that status is unverified and flagged in section 12; the conclusion is our reading for a lawyer to check.", "", ""),
("88", "Executive summary: the bond contract lets a public body take over system property only if it takes on PREPA's bond obligations and lets holders of a quarter of the bonds demand a receiver.", "", TA, VC, P, TA, "Secs. 712(c), 804", "AL-86, AL-87", "Summary of Secs. 712(c) and 804 with the same caveat.", "", ""),
("89", "FEMA PAPPG version 2 (April 2017): legal responsibility judged by ownership 'at the time of the incident' (pp. 21 and 22); disposition of FEMA improved real property needs specific instructions from FEMA headquarters, policy 'under development' (p. 31); no rule found for moving a whole utility mid project.", "2;2017;21;22;31", "", V, P, "FEMA, Public Assistance Program and Policy Guide, FP 104-009-2, version 2, April 2017 (text supplied by andres Dec. 1, 2026)", "pp. 21, 22, 31 and n. 109", DATA, "", "", ""),
("90", "Executive summary and Table 3: LUMA spent 48% ($581.9 million, 48.2%) of its $1,207.2 million federal budget in fiscal 2026, down from 57% in fiscal 2025; the fiscal 2026 budget repeated fiscal 2025's to the decimal.", "48;57;1.1;2026;581.9;48.2", L4Q, VC, P, L4Q, "Federally funded capital table, total row; filed Aug. 14, 2026", "Same as FED-02, FED-03, FED-04, FED-20; data/federal/", "Fiscal 2026 figures are preliminary and unaudited; Table 3 labels them so.", "100*581.9/1207.2", "48.2"),
("91", "Section 8: four LUMA programs spent 12%, 20%, 24% and 4% of budget, $69.0 million of $429.3 million; LUMA blames FEMA obligations and procurement.", "12;20;24;4;69.0;429.3", "", V, O, "reports/Federal money tracker.md", "Chart and Table 1", "Same as FED-07, FED-08, FED-09", "", "13.0+32.3+21.2+2.5", "69.0"),
("92", "Section 8: PREPA manages 25 federally funded projects worth about $3.87 billion; FEMA approved five by Aug. 31, 2026; reimbursed $88.0 million; 17 of 21 dated projects pushed back 14 months on average in six months.", "25;3.87;31;2026;88.0;17;21;14", PAUG, VC, P, PAUG, "Table 'PREB Approved Projects Federal Approval & Funding'", "Same as FED-10, FED-12, FED-13", "Transcribed from the PDF text layer; column sums match the printed totals.", "", ""),
("93", "Section 8 and executive summary: $1,111,422,980.66 in Guajataca Dam mitigation costs approved but not yet obligated; our reading that it falls under the September 2027 deadline.", "1,111,422,980.66;1.1;2027", PAUG, VC, P, PAUG, "Note F", "Same as FED-14, FED-15", "The link to the deadline is our reading, labeled in the text.", "", ""),

]

def rows():
    out = []
    for (n, claim, nums, urls, status, kind, best, loc, ev, fix, calc, exp) in R:
        out.append({"id": f"AL-{n}", "doc": DOC, "line": "", "claim": claim, "numbers": nums,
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
