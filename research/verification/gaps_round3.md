# Research gaps, round 3

Checked 2026-11-30. Every claim carries the date of its source and a URL. "[Calc]" marks my own arithmetic; "[Est]" marks my own estimate with stated assumptions. Primary documents were downloaded and read in text form unless noted.

## Summary

| # | Question | Answer in one line |
|---|---|---|
| 1 | PR retail sales vs Kwoka's 16.0 million MWh | EIA: 17.14 million MWh in 2025, 17.78 million in 2024. LUMA forecasts 15.53 million for FY2027. Puerto Rico sits right at the threshold, slightly above it on EIA figures. |
| 2 | Avoided generation cost of rooftop solar | Forward fuel cost in the Oct to Dec 2026 FCA is about 14.0 c/kWh sold. The FCA (17.36 c) plus the PPCA (4.51 c) is 21.9 c. Marginal ULSD peakers burn roughly 36 to 43 c/kWh of fuel at Oct 2026 prices [Est]. Gabel (2024, solar industry side) put avoided energy at 27.25 c. All exceed Borenstein's California 10 c benchmark. |
| 3 | Reconsideration of 2026 TSPR 118 filed by Nov 30? | No filing found. Canadian Utilities said on Nov 25 that LUMA "plans to file." The deadline is 10 days from notification, so about Dec 5, 2026. |
| 4 | Case number and date of the blackout final report | **NEPR-IN-2025-0003**, "Informe Final," dated **Sept 21, 2026** (confirmed on the PDF). Case closed by Final Resolution on Oct 14, 2026. |
| 5 | Did NFE's restructuring trigger Genera's termination clause? | Not formally, on the public record. The restructuring used UK Part 26A plans by two subsidiaries plus Chapter 15 recognition. NFE says neither it nor any other subsidiary was a party to "any other restructuring, bankruptcy or insolvency proceeding." Genera stays a wholly owned NFE subsidiary. In Nov 2026 the government took no termination action; PREB kept issuing operational orders. |
| 6 | Can a statute's supermajority clause bind future legislatures? | Very likely not. Art. III § 19 sets a simple majority of all members to pass a bill. *Pueblo v. Tribunal de Distrito*, 70 DPR 678, 681 (1949): "una legislatura no puede restringir o limitar su poder ni el de futuras legislaturas para aprobar, enmendar o derogar leyes." Art. VII text is quoted below. |

---

## 1. Puerto Rico retail sales vs Kwoka's 16.0 million MWh threshold

**Kwoka's threshold** (from `kwoka_alesina.md`): the public ownership advantage in distribution holds only below **16.0 million MWh/yr** of distribution output (Kwoka 2005, eq. 3, p. 634). The data are from 1989.

**EIA, Electric Power Annual, Table 12.2, "Puerto Rico - Sales of Electricity to Ultimate Customers: by Sector, 2015 through 2025 (Megawatthours)"** (fetched 2026-11-30): https://www.eia.gov/electricity/annual/html/epa_12_02.html

| Year | Residential | Commercial | Industrial | **Total (MWh)** |
|---|---|---|---|---|
| 2019 | 6,205,152 | 7,905,084 | 2,048,192 | 16,158,428 |
| 2020 | 6,908,138 | 7,320,018 | 1,909,660 | 16,137,816 |
| 2021 | 7,119,383 | 7,484,529 | 1,853,200 | 16,457,112 |
| 2022 | 6,723,199 | 7,511,478 | 1,768,396 | 16,003,073 |
| 2023 | 7,402,045 | 8,083,092 | 1,684,002 | 17,169,139 |
| 2024 | 7,853,014 | 8,369,293 | 1,558,835 | 17,781,142 |
| **2025** | 7,666,908 | 8,044,140 | 1,424,627 | **17,135,675** |

(2017, the Hurricane María year, was 13,611,491.) The page shows no release date. Sources listed are EIA-861M, EIA-826 and EIA-861.

**LUMA and PREB figures:**
- LUMA's estimated "retail kWh sales" for **FY2027 (July 1, 2026 to June 30, 2027) is 15,526,219,788 kWh, or about 15.53 million MWh**. LUMA motion filed June 1, 2026, NEPR-MI-2020-0001, ¶ 8: https://energia.pr.gov/wp-content/uploads/sites/7/2026/06/20260601-MI20200001-Motion-Submitting-Cilta-SUBA-HH-and-SUBA-NHH-Reconciliations-and-Calculated-Factors-EE-Program-Costs-and-Proposed-Factors.pdf. Caveat: this is "applicable" sales for rider calculations. It may net out some load and it reflects LUMA's rooftop solar (DG) modifier, so it runs below EIA's total.
- PREB's Oct to Dec 2026 factor order uses estimated sales of 1,398,035,588 + 1,305,044,478 + 1,244,156,160 = **3,947,236,226 kWh for the quarter** (PREB Resolución y Orden, NEPR-MI-2020-0001, Sept 30, 2026, p. 8): https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260930-MI20200001-Resolucion-y-Orden.pdf
- The PREB rate case final order (NEPR-AP-2023-0003, Apr 15, 2026) uses a Guidehouse regression load forecast. I did not extract its test-year GWh.

**Use in the op ed / paper:** Puerto Rico is a single island-wide system with retail sales of about 15.5 to 17.8 million MWh/yr. That is **right at Kwoka's 16.0 million cutoff**: just above it on EIA calendar-year data for 2023 to 2025, just below it on LUMA's FY2027 forecast. In Kwoka's sample only two public systems were larger (LADWP 21.9 million and SRP 17.2 million), and he found "the largest publicly owned distribution systems have no advantage over their private counterparts" (p. 635). The honest framing: Kwoka's evidence neither promises nor rules out a public distribution cost advantage at Puerto Rico's scale. PR is at the edge where his estimated advantage fades. Caveats: his data are from 1989 U.S. mainland utilities, and his "distribution output" lumps in transmission (p. 626, n. 4).

---

## 2. Avoided generation cost that rooftop solar displaces

### 2a. PREB Oct to Dec 2026 quarterly factors (primary)

PREB Resolución y Orden, NEPR-MI-2020-0001, dated **Sept 30, 2026**: https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260930-MI20200001-Resolucion-y-Orden.pdf

- **FCA (fuel charge): $0.173576/kWh.** LUMA proposed 18.0736 c. PREB deferred $17,649,888.46 tied to NFE's alleged gas delivery shortfalls and excluded bad debt (pp. 1, 7–8).
- How the FCA is built (p. 8): projected fuel cost of $196,982,605.76 (Oct) + $189,272,913.71 (Nov) + $184,887,981.25 (Dec), minus the $17.65M deferral, gives **$553,493,612.26**. Adding the Jun to Aug reconciliation of **$131,650,334.94** gives $685,143,947.20, divided by 3,947,236,226 kWh.
- **[Calc] Forward-looking fuel cost alone: $553.49M / 3.947 billion kWh = 14.02 c/kWh sold.** The other 3.34 c of the FCA is catch-up for past under-recovery. For "avoided cost," 14.0 c is the cleaner figure. It is an average, per kWh sold, so it includes T&D losses.
- **PPCA (purchased power): $0.045090/kWh** (pp. 8–9). It covers EcoEléctrica, AES, renewable PPAs, the CBES battery program ($10.78M) and ASAP ($0.37M). Projected purchased power cost for the quarter: $180,464,322.68.
- **FOS (fuel subsidy): $0.020822/kWh.** This is a subsidy rider, not avoided cost.
- **Drivers of the increase** (pp. 3–4): baseload units out of service, which forces more **ULSD (ultra-low-sulfur diesel)** and **HFO (bunker)**. Gas delivery shortfalls were replaced with ULSD and HFO (0.6654 c/kWh, about $26.3M). Forced outages required costlier ULSD units (0.5629 c/kWh, about $22.2M). The Oct to Dec projection adds 2.0912 c/kWh, "principalmente" because baseload remains out and ULSD is pricier. PREB also **ordered an audit of natural gas supply costs and NFE disputes**.

### 2b. Marginal fuel: ULSD peakers [Est]

- NY Harbor ULSD spot price (EIA, released 2026-11-25): **$4.956/gal in Sept 2026 and $4.950/gal in Oct 2026**, up from $2.26 in Jan 2026: https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=EER_EPD2DXL0_PF4_Y35NY_DPG&f=M. PREB's order attributes the 2026 volatility to war-related disruption, including the Strait of Hormuz (p. 1, n. 1).
- **[Est]** At about 0.1375 MMBtu/gal, that is about $36/MMBtu. At an assumed peaker heat rate of 10,000 to 12,000 Btu/kWh, **fuel alone costs about 36 to 43 c/kWh**, before delivery, island premium and O&M. Heat rate and delivered price are my assumptions, not PR-specific data, so label this as illustrative.
- Caution: rooftop solar produces midday. Peakers are not necessarily on the margin then; oil steam units or gas units may be. With 1.46 GW of rooftop PV, the hour-by-hour marginal unit needs a dispatch model (LUMA's PROMOD, which PREB cites at p. 7). I found no public hourly marginal cost series.

### 2c. NEPR net metering study (primary)

- **PREB, "Puerto Rico Net Energy Metering," draft study, June 2024.** Published by Resolución of **June 14, 2024**, docket **NEPR-MI-2024-0006**. Authors: Carl Pechman et al. (KeyLogic / OnLocation), 92 pp. https://energia.pr.gov/wp-content/uploads/sites/7/2024/06/20240614-MI20240006-Resolucion.pdf. Docket: https://energia.pr.gov/numero_orden/nepr-mi-2024-0006/
  - It gives **no single avoided cost in c/kWh for Puerto Rico**. It treats the FCA (and over time the PPCA) as the avoidable part. "In the short-term, only the FCA decreases as the penetration of renewables increases"; other riders "do not decrease" (§ 5.1.6, p. 75).
  - Its lower-bound cost shift is **about $400 per NEM customer per year**. The cumulative shift was **$48,746,482 for 2019 to 2022**, projected at **$621.6M for 2023 to 2030** with about 285,000 NEM customers by 2030 (pp. 75–76).
  - Its conclusion: NEM "as currently formulated in Puerto Rico—may not be the best pricing mechanism" for 100% renewables. It recommends public evaluation of alternatives while keeping the market stable (p. 82 area).
  - **Act 10-2024** (approved Jan 10, 2024) postponed the formal study and any NEM change. The draft says "until 2030"; the Oversight Board's FAQ says "until at least 2031." The Board sued to invalidate Act 10 (FAQ, undated): https://oversightboard.pr.gov/act-10-faq/. Act text: https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/2-ingles/0010-2024.pdf
  - A 2026 PREB community solar filing (NEPR-MI-2025-0003) says current avoided cost estimates are fine for a pilot but not for a permanent framework: https://energia.pr.gov/wp-content/uploads/sites/7/2026/06/20260529-MI20250003-Annex-A-Motion-to-Submit-Responses-to-th-April-10-2026-Questions.pdf (via search summary, not read in full).
- I found **no PREB "value of solar" or formal avoided cost study** with a c/kWh figure.

### 2d. Gabel Associates, "Value of Net Metered Solar Energy in Puerto Rico," Apr 16, 2024 (read in full)

https://gabelassociates.com/wp-content/uploads/2024/04/Gabel-Associates-Puerto-Rico-Value-of-Solar-NM-English-04.16.24.pdf
- **Avoided energy: 27.25 c/kWh.** Method: PREPA 2020 IRP fuel and variable O&M of the unit "most likely to be displaced," NREL PVWatts output, and U.S. proxy hourly load shapes (§ 4.1).
- Capacity 0.60 c, T&D 3.24 c, reliability 1.81 c: **total direct value 32.9 c ("33 cents")** against a NEM credit of about 24 c. Emissions add 54.46 c, for a "societal" total of about 103 c.
- The report names no sponsor. pv magazine (Sept 18, 2024) also does not say who commissioned it: https://pv-magazine-usa.com/2024/09/18/solar-tussles-in-puerto-rico/. It argues the pro-net-metering side, so treat it as advocacy-adjacent.

### 2e. Comparison with Borenstein

- **Borenstein (2017), JAERE 4(S1)** (see `borenstein_kishore.md`): if prices reflected the **long-run marginal cost of efficient gas generation including a GHG price, about $0.10/kWh in California**, rooftop solar would have a private cost disadvantage even with the federal tax credit.
- **Puerto Rico, Oct to Dec 2026:**
  - forward average fuel alone ≈ **14.0 c** [Calc]
  - FCA ≈ **17.4 c**
  - FCA + PPCA ≈ **21.9 c**
  - Gabel's avoided energy ≈ **27.3 c** (2024)
  - marginal ULSD fuel ≈ **36 to 43 c** [Est]
- So even the most conservative PR figure (short-run average fuel) is about **40% above** Borenstein's California benchmark, and the realistic marginal figures are 2 to 4 times higher. Caveats:
  - Borenstein's figure is long-run (capital plus fuel plus carbon, about 2016 dollars). The PR figures are short-run fuel only, in 2026 dollars, during a fuel price spike.
  - A fair long-run PR benchmark would be the all-in cost of new gas or solar-plus-storage. For reference, Dominican Republic solar plus storage was awarded at 10.6 to 10.9 c (see `fact_check.md`, item 21).
  - Bottom line for the paper: Borenstein's "rooftop solar is expensive" verdict rests on a cheap-gas avoided cost that **does not hold** in oil-dependent Puerto Rico. His other point does carry over: retail-rate NEM also pays for fixed T&D costs, which is the cost shift PREB's draft identifies.

---

## 3. Reconsideration of 2026 TSPR 118 (CT-2025-0006/0007) by Nov 30, 2026

- **No filing found** as of Nov 30, 2026, after searches in English and Spanish (ENDI, NotiCel, Metro, Primera Hora, NPR, Al Jazeera).
- **Canadian Utilities (ATCO)**, release dated Calgary Nov 25, 2026: it is reviewing the decision "and plans to file a reconsideration of the Court's decision." LUMA "is reviewing its options and intends to pursue all available rights and remedies." https://www.newswire.ca/news-releases/canadian-utilities-responds-to-puerto-rico-supreme-court-decision-regarding-luma-866994237.html
- **NPR, Nov 26, 2026:** the court gave LUMA 10 days to seek reconsideration. https://www.npr.org/2026/11/26/nx-s1-6054139/court-rules-puerto-ricos-governor-can-fire-company-that-runs-troubled-power-grid
- **Quanta:** no statement on reconsideration found.
- **Deadline:** the opinion shortens the term to 10 days from notification for a single motion (Op. p. 85; see `supreme_court_opinion.md`, § 3). Notification was Nov 25, 2026 (a Wednesday), so day 10 is **Sat., Dec 5, 2026**. Whether the term rolls to Mon., Dec 7 under the general weekend rule is unverified; check before stating a date. Primera Hora reported "15 días," which conflicts with the opinion.
- **Other Nov 26 to 30 news:**
  - Al Jazeera (Nov 28, 2026): thousands joined a "Day of National Outrage" protest on Fri., Nov 27, over record rates and services. It did not mention reconsideration. https://aljazeera.com/news/2026/11/28/thousands-of-puerto-ricans-join-day-of-national-outrage-protest
  - Ey Boricua (Nov 26): the governor will name a transition committee, with no names yet (in `fact_check.md`).
  - Primera Hora quotes a lawyer saying LUMA's chances of reversal are minimal: https://www.primerahora.com/noticias/gobierno-politica/notas/la-salida-de-luma-abre-una-nueva-interrogante-que-pasara-ahora-con-la-luz-en-puerto-rico/

---

## 4. PREB final report on the April 16, 2025 blackout

- **Case: NEPR-IN-2025-0003**, *In re: April 16, 2025, Bluesky Total Blackout Event*. Note the four-digit suffix, "-0003" not "-003."
- **"Informe Final," dated Sept 21, 2026.** It is 5 pages; the PDF metadata shows creation on Sept 21, 2026. The PDF is filed in the October 2026 upload folder. https://energia.pr.gov/wp-content/uploads/sites/7/2026/10/20260921-IN20250003-Informe-Final-.pdf
- Docket: https://energia.pr.gov/numero_orden/nepr-in-2025-0003/. **Final Resolution and Order closing the case: Oct 14, 2026.** https://energia.pr.gov/wp-content/uploads/sites/7/2026/10/20261014-IN20250003-Resolucion-Final-y-Orden.pdf
- The report records the event at **12:38 p.m., Apr 16, 2025**. Investigation steps: PREB order of Apr 22, 2025; LUMA's preliminary report filed Apr 24, 2025. The technical root cause analysis is **Exponent Inc., "Line 50100 Outage Event, April 16, 2025, Root Cause Evaluation,"** filed by LUMA on June 16, 2025 as Exhibit 1. PREB ruled on confidentiality on Sept 8, 2026, and corrected redacted exhibits were filed Sept 18, 2026 (Informe Final pp. 1–2).
- Press: Primera Hora (Oct 15, 2026) confirms "emitido el 21 de septiembre de 2026." Findings: a tree arc on 230 kV line 50100; the Cambalache breaker failed because rodents damaged the control cable; legacy design deficiencies; corrosion and underinvestment. https://www.primerahora.com/noticias/puerto-rico/notas/una-rama-de-un-arbol-y-ratones-fueron-los-responsables-del-apagon-de-semana-santa-de-2025/
- This **resolves the open item in `fact_check.md` #8**: both the date and the case number are now verified from the primary source.

---

## 5. NFE restructuring and Genera PR's termination clause

**What happened (primary):**
- NFE 10-Q for the quarter ended June 30, 2026 (filed Aug 6, 2026): https://www.sec.gov/Archives/edgar/data/1749723/000174972326000106/nfe-20260630.htm
  - The restructuring ran through **UK Companies Act 2006 Part 26A plans** promoted by two indirect subsidiaries, **NFE Global Holdings Limited** (the "CoreCo Plan") and **NFE Brazil Newco Limited**.
  - The **UK High Court sanctioned the plans on June 18, 2026**. **SDNY Bankruptcy Court recognized them under Chapter 15 on June 26, 2026.**
  - Key sentence: "neither the Company nor any of its subsidiaries other than the PlanCos were parties to the Restructuring Plans proceedings in the UK High Court, the chapter 15 recognition proceedings or any other restructuring, bankruptcy or insolvency proceeding in connection with the Restructuring Transaction."
  - The 10-Q still describes Genera as a "wholly-owned subsidiary" serving PREPA, with a service period that began July 1, 2023. Genera O&M revenue was $22.6M in Q2 2026.
- NFE Q3 2026 earnings release (8-K, **Nov 16, 2026**): recapitalization **completed Sept 11, 2026**, and the Brazil business went to creditors the same day. It does not mention Genera. https://www.sec.gov/Archives/edgar/data/0001749723/000174972326000183/nfe_q3x2026xearningsxrelea.htm
- San Juan Daily Star (Mar 19, 2026): under the plan, **Genera PR "will be part of the new NFE,"** the listed entity holding all non-Brazil assets. https://www.sanjuandailystar.com/post/genera-pr-parent-firm-new-fortress-restructures-its-debt

**Termination clause:**
- IEEFA (2026; the page returned 403 to fetch, so this comes from search summaries and the Daily Star of Mar 24, 2026): the Jan 2023 OMA "can be terminated by a voluntary bankruptcy filing by Genera or its parent company, NFE." IEEFA calls it unclear how the creation of "New NFE" affects this. https://ieefa.org/resources/what-does-new-fortress-energys-bankruptcy-mean-puerto-rico ; https://www.sanjuandailystar.com/post/new-fortress-restructuring-could-impact-genera-pr-s-contract
- I did **not** retrieve the OMA text or its exact section number.
- **PREB Resolution and Order, NEPR-AP-2022-0001, Sept 4, 2026:**
  - NFE is the **contractual Guarantor** under the Generation OMA (Art. 1; § 8.1).
  - "The record reviewed does not establish that Genera itself filed a voluntary bankruptcy petition."
  - PREB ordered Genera to answer an RFI within 10 days, with sworn certification, on the restructuring's effect on the guarantee, fuel supply and continuity (§ 8.2).
  - It was triggered by a House Government Commission hearing of Aug 27, 2026 (R. Cámara 42).
  - https://energia.pr.gov/wp-content/uploads/sites/7/2026/09/20260904-AP20220001-Resolution-and-Order.pdf
- **Assessment:** on the public record, the **termination trigger was not formally tripped**. NFE Inc. (the guarantor and parent) and Genera did not file voluntary bankruptcy petitions. Only two UK PlanCos were in proceedings, with Chapter 15 recognition in the U.S. Whether a Part 26A plan or Chapter 15 recognition of a subsidiary counts under the OMA's insolvency definitions is a contract-reading question. I found no government notice of termination asserting it.

**Government action:**
- House Concurrent Resolution 390 (PIP, filed about Aug 20, 2026) proposes immediate cancellation of the Genera contract. No committee action was reported. https://www.sanjuandailystar.com/post/pip-files-measures-to-cancel-genera-contract-investigate-aes-future
- **Nov 2026: no cancellation or termination step found.** PREB kept regulating Genera as operator:
  - Nov 15: about $4M approved for EPA-required work at Costa Sur 5 and Palo Seco 4. https://www.elnuevodia.com/english/news/story/4-million-approved-for-genera-pr-to-prevent-noncompliance-with-epa-orders/
  - Nov 24: Genera asked PREB to direct $74.7M of LUMA's unspent capital budget to cost relief. https://www.elnuevodia.com/english/news/story/genera-pr-states-that-luma-energys-budget-surplus-can-help-mitigate-high-energy-costs/
  - Nov 25: Genera ordered to submit decommissioning plans for Daguao and Jobos units so that 96 MW of GE Vernova units can be installed. https://www.elnuevodia.com/english/news/story/to-install-new-generators-genera-pr-ordered-to-submit-plans-to-decommission-emergency-units/
  - Separately, PREB's Sept 30, 2026 factor order deferred $17.65M of NFE gas-shortfall costs and ordered an audit of NFE gas supply (see 2a).

---

## 6. Supermajority entrenchment and Art. VII of the PR Constitution

**Art. VII, Constitución del ELA (text from Wikisource, fetched 2026-11-30):** https://es.wikisource.org/wiki/Constituci%C3%B3n_del_Estado_Libre_Asociado_de_Puerto_Rico

> **Sección 1. Proposición de Enmiendas.** La Asamblea Legislativa podrá proponer enmiendas a esta Constitución mediante resolución concurrente que se apruebe por no menos de dos terceras partes del número total de los miembros de que se compone cada cámara. Toda proposición de enmienda se someterá a los electores capacitados en referéndum especial, pero la Asamblea Legislativa podrá, siempre que la resolución concurrente se apruebe por no menos de tres cuartas partes del número total de los miembros de que se compone cada cámara, disponer que el referéndum se celebre al mismo tiempo que la elección general siguiente. Cada proposición de enmienda deberá votarse separadamente y en ningún caso se podrá someter más de tres proposiciones de enmienda en un mismo referéndum. Toda enmienda contendrá sus propios términos de vigencia y formará parte de esta Constitución si es ratificada por el voto de la mayoría de los electores que voten sobre el particular. Aprobada una proposición de enmienda, deberá publicarse con tres meses de antelación, por lo menos, a la fecha del referéndum.
>
> **Sección 2. Revisión de la Constitución por Convención Constituyente.** La Asamblea Legislativa podrá, mediante resolución concurrente aprobada por dos terceras partes del número total de los miembros de que se compone cada cámara, consultar a los electores capacitados si desean que se convoque a una convención constituyente para hacer una revisión de esta Constitución. La consulta se hará mediante referéndum que se celebrará al mismo tiempo que la elección general; y si se deposita a favor de la revisión una mayoría de los votos emitidos sobre el particular, se procederá a la revisión en Convención Constituyente elegida en la forma que se disponga por ley. Toda revisión de esta Constitución deberá someterse a los electores capacitados en referéndum especial para su aprobación o rechazo por mayoría de los votos que se emitan.
>
> **Sección 3. Limitación a las enmiendas.** Ninguna enmienda a esta Constitución podrá alterar la forma republicana de gobierno que por ella se establece o abolir su Carta de Derechos. Cualquier enmienda o revisión de esta Constitución deberá ser compatible con la resolución decretada por el Congreso de los Estados Unidos aprobando esta Constitución, con las disposiciones aplicables de la Constitución de los Estados Unidos, con la Ley de Relaciones Federales con Puerto Rico y con la Ley Pública 600 del Congreso Octogésimoprimero, adoptada con el carácter de un convenio.

(The Wikisource text omits a comma before "con las disposiciones" in § 3; I inserted it. Check against the official OGP text before quoting in print. The OGP PDF failed to download because of a proxy reset.)

**Art. III § 19 (passage of bills):** "Cualquier proyecto de ley que sea aprobado por una mayoría del número total de los miembros que componen cada cámara se someterá al Gobernador..." (same source).

**Case law and doctrine:**
- ***Pueblo v. Tribunal de Distrito*, 70 DPR 678, 681 (1949)**, before the 1952 Constitution: "[c]onvenimos con el acusado en que una legislatura no puede restringir o limitar su poder ni el de futuras legislaturas para aprobar, enmendar o derogar leyes." The Court applied the principle but found it inapplicable to the facts.
- ***Córdova v. Cámara de Representantes*, 171 DPR 789 (2007)** (2007 TSPR 133): the Court refused to compel the Legislature to start an Art. VII amendment after a consultative referendum held by a prior Assembly. Rodríguez Rodríguez, J., concurring (pp. 824–25): "una legislatura no tiene la facultad de compeler a otra a iniciar un proceso de enmienda a la Constitución." https://dts.poderjudicial.pr/ts/2007/2007TSPR133.pdf
- **Secondary:** J.B. Márquez Reyes & A. Padilla Babilonia, "La constitucionalidad de vincular legislaturas futuras mediante referéndum," 84 Rev. Jur. UPR 247 (2015): https://derecho.uprrp.edu/revistajuridica/wp-content/uploads/sites/4/2016/05/84-Rev.-Jur.-247.pdf
  - Only those **two** PR Supreme Court statements exist on the point (pp. 263–68).
  - A statute requiring a **supermajority to amend or repeal** "chocaría directamente con la sección 19" of Art. III, the exclusive bill-passing procedure (p. 266).
  - It would also bypass **Art. VII** by raising ordinary law to quasi-constitutional rank (p. 266). It also conflicts with Art. III § 1 (vesting) and four-year terms (pp. 264–65).
  - Their exception: "symmetric entrenchment por referéndum" (Part IV), which is untested.
- **U.S. analogues** cited there: *Newton v. Commissioners*, 100 U.S. 548 (1879); *Reichelderfer v. Quinn*, 287 U.S. 315 (1932); *United States v. Winstar*, 518 U.S. 839, 872 (1996).

**Bottom line for the trust design:**
- A statutory supermajority lock on the electric trust **would not bind a future Legislative Assembly**. A later simple-majority law could repeal the lock itself. Only an **Art. VII constitutional amendment** works: 2/3 of each chamber, then a referendum, or 3/4 to hold it with the general election.
- Weaker substitutes: political or reputational lock-ins; contractual commitments, such as a trust indenture with third-party beneficiaries, which bring federal Contract Clause protection (*U.S. Trust Co. v. New Jersey*, 431 U.S. 1 (1977), from my own knowledge, not fetched); and the Oversight Board's PROMESA powers while it exists.
