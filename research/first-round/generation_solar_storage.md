# Puerto Rico Generation and Decarbonization Pathway: Rooftop Solar + Batteries, Utility-Scale Renewables, Gas, Legal Targets (as of Nov 2026)

Research note scope: about 22 tool calls, run Nov 27, 2026. Two hosts were unreachable: nrel.gov (blocked in the session network) and ieefa.org/sepapower.org (HTTP 403). PR100 quantitative detail is therefore thin. Search-engine summaries were cross-checked against fetched pages where possible. Items marked "(snippet)" come only from search-result summaries.

## 1. PR100 study (DOE/NREL, final results Feb 2024): what it says about distributed solar+storage

### Takeaway
PR100 found that Puerto Rico can reach 100% renewable electricity by 2050. In every scenario, rooftop solar and storage grow a lot. Even with solar on every suitable roof, utility-scale renewables and storage are still needed for reliability. Technical rooftop potential (>20 GW) is several times the island's whole current generation fleet.

### Cited Findings
- Final results were released at a public event in San Juan on Feb 7, 2024. The study was led by DOE's Grid Deployment Office with NREL and funded by FEMA. It was a 2-year study launched Feb 2022, with an advisory group of ~100 people from 60 organizations. — [CleanTechnica / DOE release, Feb 8, 2024](https://cleantechnica.com/2024/02/08/u-s-department-of-energy-fema-study-finds-puerto-rico-can-achieve-100-renewable-energy-future-by-2050/); [DOE event page](https://www.energy.gov/node/4836708)
- "Under all scenarios of the study, Puerto Rico's rooftop solar capacity and storage capacity will significantly increase by 2050". However, "utility-scale renewable energy and storage projects will still be needed to meet electric load reliably," even if rooftop solar covers every suitable roof. — [Latitude Media / DOE](https://www.latitudemedia.com/industry-news/u-s-department-of-energy-and-fema-study-finds-puerto-rico-can-achieve-100-renewable-energy-future-by-2050/); [News is My Business](https://newsismybusiness.com/pr100-study-confirms-island-can-achieve-100-renewable-energy-use-by-2050/)
- Priority actions in the study: accelerate rooftop solar, add storage to stabilize the grid during generation disruptions, and improve extreme-weather/hurricane modeling. In the near term, new generation "on the scale of hundreds of megawatts" is needed to close current shortfalls. — [CleanTechnica](https://cleantechnica.com/2024/02/08/u-s-department-of-energy-fema-study-finds-puerto-rico-can-achieve-100-renewable-energy-future-by-2050/)
- There is enough renewable potential on non-agricultural land, but those sites tend to cost more. Grid investments could raise rates, so PR100 recommends a plan to limit rate impacts. — [CleanTechnica](https://cleantechnica.com/2024/02/08/u-s-department-of-energy-fema-study-finds-puerto-rico-can-achieve-100-renewable-energy-future-by-2050/)
- Rooftop potential: early NREL PR100 material puts residential rooftop PV capacity potential above 20 GW, which is more than Puerto Rico's current generation. Preliminary scenario results ranged from ~3 GW to nearly 7 GW of rooftop PV plus storage by 2050. The summary report wording is "2,500 MW to 6,100 MW" of increase (snippet, truncated). The "maximum adoption" scenario (all suitable roofs) roughly doubles the economic-adoption scenario. — [NREL PR100 docs (fy23osti/85126; fy24osti/90720)](https://nrel.gov/docs/fy24osti/90720.pdf) (snippet)
- The PR100 summary report is on ResearchGate/pr100.gov in English and Spanish. — [ResearchGate](https://www.researchgate.net/publication/378070211_Puerto_Rico_Grid_Resilience_and_Transitions_to_100_Renewable_Energy_Study_PR100_Summary_Report)

### Inferences
- PR100 supports a "both/and" strategy rather than an all-rooftop one: distributed solar+storage for resilience, plus utility-scale solar/storage and transmission for bulk reliability. Recommendations that dismiss utility-scale or that treat gas as the backbone both go beyond what PR100 found.
- Actual rooftop adoption (~1.46 GW at end-2025) is already roughly half to more than half of the low end of PR100's 2050 rooftop range. Adoption is running ahead of the study's trajectory.

### Gaps
- I could not retrieve PR100 cost figures (system cost by scenario, $/kWh, rate impacts), health/air-quality benefit numbers, or outage-hours/critical-load metrics comparing scenarios, because nrel.gov was blocked. The report writer should not cite specific PR100 cost comparisons from these notes.
- I did not verify the exact final-report rooftop technical potential number (GW, or rooftop share of load).

## 2. Rooftop solar and battery adoption, and LUMA's virtual power plant (CBES)

### Takeaway
At end-2025 Puerto Rico had about 192,000 rooftop systems and 1,456 MW of rooftop solar, which is 20% of all capacity. It also had about 171,000 battery sites with 2,864 MWh. By Nov 2026 the count was over 207,000 systems. About 115,000 of these batteries form LUMA's Customer Battery Energy Sharing VPP, which has prevented or mitigated outages more than 60 times since June 1, 2026.

### Cited Findings
- EIA (Apr 2, 2026), end-2025 figures: rooftop solar 1,456 MW, 20% of capacity, second-largest source. That is ahead of natural gas (1,391 MW) and behind petroleum liquids (3,671 MW). There were 191,929 cumulative systems, with an average of 3,850 new systems per month in 2025. Distributed batteries: 171,372 households/businesses, 2,864 MWh. — [EIA Today in Energy](https://www.eia.gov/todayinenergy/detail.php?id=67406)
- LUMA reports more than 191,900 net-metering customers with ~1,456 MW interconnected. — [LUMA 2026 Annual Compliance Report (PREB MI20200015)](https://energia.pr.gov/wp-content/uploads/sites/7/2026/04/20260331-MI20200015-2026-Annual-Compliance-Report.pdf) (snippet). An earlier figure was 180,000+ customers and 1,335 MW by Sept 2025. — (snippet via [Ley 1-2025 search results / Energía Estratégica](https://www.energiaestrategica.com/tras-anos-de-demoras-puerto-rico-se-aproxima-a-un-hito-en-su-transicion-energetica/))
- As of Nov 17, 2026 there were over 207,000 rooftop systems, a 20-fold increase since before Hurricane María, on an archipelago of under 3.2 million people. — [WLRN/Canary-type report, Nov 17, 2026](https://www.wlrn.org/americas/2026-11-17/as-outages-persist-puerto-rico-finds-a-way-to-help-keep-the-lights-on-with-virtual-power-plant)
- Conflicting growth-rate numbers: a SEPA piece (May 2026) reportedly says ~1,500 new systems per month, with batteries on virtually all new installs, and 1.55 GW including small commercial (snippet; page returned 403). EIA's 2025 average was 3,850 per month. — [SEPA](https://sepapower.org/knowledge/what-puerto-rico-can-teach-the-mainland-about-distributed-energy-resources/) vs [EIA](https://www.eia.gov/todayinenergy/detail.php?id=67406). The difference may reflect a 2026 slowdown or different definitions; it is unresolved.
- Rooftop solar supplied more than 62% of the renewable energy available to the grid in 2025. — [El Nuevo Día, Feb 23, 2026](https://www.elnuevodia.com/english/news/story/renewable-energy-in-puerto-rico-surpassed-8-in-2025-despite-policies-aiming-to-limit-its-growth/)
- **CBES VPP (Customer Battery Energy Sharing):**
  - LUMA started a small pilot in late 2023. By Nov 2026 there were nearly 115,000 households, more than half of solar customers.
  - Enrollees typically offer ~30% of their battery. Events last ~4 hours. LUMA says each event supports the equivalent of ~80,000 residential customers, and the VPP prevented or mitigated outages more than 60 times since June 1, 2026.
  - LUMA pays solar providers 3x the residential electricity price for battery energy taken. One customer received $162 in a year.
  - LUMA says reliance on battery sharing partly contributed to recent rate increases.
  - Javier Rúa Jovet (SESA): "There's nothing virtual about it."
  - — [WLRN, Nov 17, 2026](https://www.wlrn.org/americas/2026-11-17/as-outages-persist-puerto-rico-finds-a-way-to-help-keep-the-lights-on-with-virtual-power-plant)
- CBES enrollment was 82,421 customers per an Apr 20, 2026 LUMA filing. Reportedly ~110,000 by summer 2026 (snippet, SEPA). — [search summary of SEPA/LUMA filing](https://sepapower.org/knowledge/what-puerto-rico-can-teach-the-mainland-about-distributed-energy-resources/) (snippet)
- SESA filed comments at PREB (May 12, 2026) on LUMA's Energy Efficiency and Demand Response Three-Year Plan, opposing restrictions on CBES auto-enrollment. — [PREB docket MI20260002, SESA comments](https://energia.pr.gov/wp-content/uploads/sites/7/2026/05/20260512-MI20260002-Comments-of-the-Solar-and-Energy-Storage-Association-of-Puerto-Rico-on-LUMA-Energys-Proposed-Energy-Efficiency-and-Demand-Response-Three-Year-Plan.pdf) (snippet)
- The PREB chair (May 22, 2026) said residential rooftop solar with batteries has accelerated "dramatically" and is growing faster than utility-scale renewables. — [Utility Dive op-ed, Edison Avilés](https://www.utilitydive.com/news/puerto-ricos-electric-system-transformation-where-the-island-stands-and/820576/)

### Inferences
- About 2.9 GWh of customer-sited storage is already one of the largest distributed battery fleets per capita anywhere. Mobilizing ~30% of it (~0.8–0.9 GWh) over 4-hour events is comparable to a mid-size peaker. This makes it the fastest-deployed resource in PR, deployed with private capital.
- The 3x-retail-rate compensation is generous and is becoming a rate-pressure talking point for LUMA. Program design (pricing, auto-enrollment) is now a live policy fight.

### Gaps
- I found no verified MW or MWh dispatched per CBES event, and no cost-per-kWh comparison with peaker or temporary generation.
- I found no official 2026 year-to-date installation total or battery MWh beyond end-2025.

## 3. Legal targets: Law 17-2019, Act 1-2025, net metering, IRP, actual renewable share

### Takeaway
Act 1-2025 (signed March 2025) eliminated Law 17-2019's interim targets (40% by 2025, 60% by 2040). It kept 100% by 2050 and extended AES Guayama coal to December 2032 (previously 2028). As a result, LUMA reports no applicable RPS requirement now. Renewables were only about 8% of 2025 consumption, roughly 62% of it from rooftop solar. Net metering is protected to 2030 by Act 10-2024, which the Oversight Board is suing to void. No final PREB order on LUMA's October 2025 IRP was found.

### Cited Findings
- Law 17-2019 targets were 40% renewable by 2025, 60% by 2040, and 100% by 2050, with coal ended in 2028. — [Utility Dive, May 22, 2026](https://www.utilitydive.com/news/puerto-ricos-electric-system-transformation-where-the-island-stands-and/820576/); [Ley 17-2019 text](https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/17-2019.pdf)
- Act 1-2025 (PC 267) does three things:
  - eliminates the interim renewable targets but keeps 100% by 2050;
  - extends coal generation to December 2032, which allows AES's ~450–510 MW Guayama plant (coal was ~25% of demand) to keep running;
  - is framed by the government as giving flexibility for gas/hydrogen conversions.
  - The approval date is listed as March 3 or March 19, 2025, depending on the source.
  - — [Ley 1-2025 official text](https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/2020/0001-2025.pdf); [El Diario NY, Mar 11, 2025](https://eldiariony.com/2025/03/11/puerto-rico-senadores-del-pnp-aprueban-extender-quema-de-carbon-de-aes-hasta-el-2032/); [BNamericas](https://www.bnamericas.com/en/features/grid-crisis-forces-puerto-rico-to-eliminate-renewable-energy-targets); [Noticel, Mar 19, 2025](https://noticel.com/en/ultima-hora/20250319/gobernadora-firma-sus-primeras-dos-leyes-para-transformar-el-sistema-energetico-2/)
- LUMA's 2026 Annual Compliance Report says there is "currently no applicable annual RPS requirement in effect". — [PREB MI20200015](https://energia.pr.gov/wp-content/uploads/sites/7/2026/04/20260331-MI20200015-2026-Annual-Compliance-Report.pdf) (snippet)
- P. del S. 696 (Aug 2025) would repeal Ley 1-2025 and restore the 2028 coal phaseout. Its status is unknown. — [Senado PR](https://senado.pr.gov/document_vault/legislative_measures/6021/document/ps0696-25.pdf) (snippet)
- Actual share:
  - Renewables exceeded 8% of total electricity consumption in 2025, up more than 2 points year on year, driven mainly by net metering. — [El Nuevo Día, Feb 23, 2026](https://www.elnuevodia.com/english/news/story/renewable-energy-in-puerto-rico-surpassed-8-in-2025-despite-policies-aiming-to-limit-its-growth/)
  - EIA's earlier profile gave ~7%. — [EIA state profile](https://www.eia.gov/state/analysis.php?sid=RQ) (snippet)
  - Either way, 2025 fell about 32 points short of the original 40% target.
- Net metering:
  - Act 10-2024 keeps net-metering compensation unchanged and bars PREB from starting a net-metering study before January 2030.
  - The Fiscal Oversight Board sued in federal (Title III) court in 2024 to void it, arguing it intrudes on PREB's independence.
  - I found no merits ruling as of Nov 2026.
  - — [Microjuris](https://pr.microjuris.com/noticias/noticia/junta-ordena-no-implementar-ley-que-da-paso-a-cambios-en-el-programa-de-medicion-neta); [Primera Hora](https://www.primerahora.com/noticias/gobierno-politica/notas/junta-de-supervision-fiscal-demanda-al-gobierno-por-lio-de-la-medicion-neta/); [Metro PR, Feb 24, 2025](https://www.metro.pr/noticias/2025/02/24/junta-de-supervision-fiscal-reafirma-su-postura-en-contra-del-programa-de-medicion-neta/)
  - Resident Commissioner Pablo José Hernández introduced a federal "Net Metering Protection Act". — [hernandez.house.gov](https://hernandez.house.gov/media/press-releases/comisionado-residente-presenta-el-net-metering-protection-act-para-garantizar) (snippet)
- IRP:
  - LUMA filed a new IRP with PREB on Oct 17, 2025. It prioritizes converting existing plants to gas, and later to biodiesel. Earthjustice opposes it. — [Earthjustice](https://earthjustice.org/feature/puerto-rico-energy-solar) (snippet)
  - The PREB chair (May 2026) said the 2025 IRP weights reserve margins, transmission resilience, flexible generation and storage, and that "recent modeling suggests additional combined-cycle natural gas capacity may be needed". He called gas a possible "bridge fuel" that risks becoming a long-term dependency. — [Utility Dive](https://www.utilitydive.com/news/puerto-ricos-electric-system-transformation-where-the-island-stands-and/820576/)
  - Genera was ordered incorporated into the IRP process (2025). — [PREB AP20230004 motion](https://energia.pr.gov/wp-content/uploads/sites/7/2025/04/20240403-AP20230004-Informative-Motion-and-Request-for-Order-to-Incorporate-Genera-into-the-IRP-Process.pdf)
- Rates: on Apr 15, 2026, PREB approved $1.78B of the ~$3.14B base-rate revenue requested for FY2026, a 43% cut. The residential customer charge rises from $4 to $8 (FY27) and $16 (FY28). The energy charge falls ~3.3¢/kWh, and the rate moves to a flat one-tier design. — [Utility Dive, May 22, 2026](https://www.utilitydive.com/news/puerto-ricos-electric-system-transformation-where-the-island-stands-and/820576/)

### Inferences
- Rising fixed customer charges ($4 to $16) weaken the bill-savings value of rooftop solar under net metering. Combined with the FOMB challenge to Act 10-2024, this is the main regulatory risk to continued DER growth.
- With no binding interim RPS, nothing legally pushes the current IRP or procurement process toward renewables before 2050.

### Gaps
- I found no PREB final resolution approving or modifying LUMA's 2025 IRP as of Nov 2026.
- I did not confirm whether the user's premise that "net metering protections were extended to 2030/2031" was changed by any 2025–2026 law beyond Act 10-2024.
- I found no outcome of the Title III suit over Act 10-2024.

## 4. Utility-scale renewable procurement (Tranches 1–6) and battery storage (ASAP)

### Takeaway
PREPA's six-tranche RFP sought more than 1,000 MW (the broader plan envisioned ~3,000 MW for 2021–2025). Only three tranches were completed, and projects are stuck in contract amendments, interconnection and financing. PREB ordered prioritization of Tranches 1, 2 and 4 (June 2025) and Gantt schedules by Jan 15, 2026. Marisol Solar (58 MW) is one of the few projects moving.

### Cited Findings
- The tender sought more than 1,000 MW in six tranches, and only three were completed. On June 12, 2025, PREB ordered LUMA/PREPA to prioritize shovel-ready projects from Tranches 1, 2 and 4 plus advanced legacy projects. In early January 2026, PREB ordered PREPA to file detailed updates and Gantt schedules by Jan 15, 2026, under threat of fines (Act 57-2014 §6.36). Projects are "stalled at various contractual and development stages", with pending PPOA and energy storage service agreement amendments. — [San Juan Daily Star, Jan 2026](https://www.sanjuandailystar.com/post/preb-rebukes-luma-prepa-over-delays-in-clean-energy-projects)
- A Jan 29, 2026 PREB resolution (MI20250005) concerned speeding approvals so projects can qualify for federal ITCs before the 2025 federal budget law (OBBBA) deadlines. Filings argue that forcing re-bids would add cost and delay. Only a small number of projects have advanced. — [PREB resolution](https://energia.pr.gov/wp-content/uploads/sites/7/2026/02/20260129-MI20250005-Resolution-and-Order.pdf); [Urgent motion Mar 16, 2026](https://energia.pr.gov/wp-content/uploads/sites/7/2026/03/20260316-MI20250005-Urgent-Motion-for-Relief-and-Notice.pdf) (snippets)
- Marisol Solar grew to 58 MW (an additional 18 MW). Caribbean Business calls this ~0.6% of the ~3,000 MW envisioned for 2021–2025. — [Caribbean Business, Aug 2026 (related headline Nov 25, 2026)](https://caribbean.business/puerto-ricos-path-out-of-power-crisis-just-got-longer/)
- Reasons for lag (PREB chair): transmission constraints, permitting delays, procurement disputes, financing uncertainty. The chair expects utility-scale storage to begin entering service, with no dates or MW given. — [Utility Dive, May 22, 2026](https://www.utilitydive.com/news/puerto-ricos-electric-system-transformation-where-the-island-stands-and/820576/)
- Regional cost benchmarks (Ember, Oct 2026):
  - In June 2026 the Dominican Republic awarded 326 MW of renewables with 50% battery backup at 10.6–10.9¢/kWh, below the 14.9¢ average generator price.
  - Jamaica's solar awards came in at 6.5–7.0¢.
  - Bahamas solar was 11.5¢ (14.8¢ with batteries) vs 23.3¢ for LNG.
  - IRENA puts firm solar+storage at 6.5–8.2¢/kWh, and 4-hour utility batteries at $140/kWh (2025).
  - Ember concludes that policy and regulatory barriers, not cost, block Caribbean renewables.
  - — [Ember, "Renewable Caribbean," Oct 1, 2026](https://ember-energy.org/latest-insights/renewable-caribbean-towards-energy-independence)

### Inferences
- Utility-scale delays are institutional: PREPA as contracting counterparty, interconnection studies, and OBBBA tax-credit cliffs. They are not economic. Regional solar+storage prices (~11¢) sit well below PR's fuel-driven costs. PR expects to spend >$1.7B on imported fuel in 2026 ([WLRN](https://www.wlrn.org/americas/2026-11-17/as-outages-persist-puerto-rico-finds-a-way-to-help-keep-the-lights-on-with-virtual-power-plant)).
- Federal ITC phase-down deadlines under OBBBA create urgency. Every month of delay risks losing roughly 30–40% of project economics. This is an inference: I did not verify the exact deadline dates for PR.

### Gaps
- I found no current MW-contracted vs MW-operating tally per tranche.
- I found no information on the Accelerated Storage Addition Program (ASAP: Genera/PREPA batteries at existing plants), including MW, schedule or status. This needs a follow-up search.

## 5. Gas buildout: New Fortress Energy, the 2025 gas contract, temporary generation, new plants

### Takeaway
Gas expansion is the government's de facto strategy, but it is also stalling:
- The FOMB rejected a 15-year NFE contract in 2025, then approved a 7-year, ~75 TBtu deal (Dec 4, 2025).
- NFE, Genera's parent, went through a $6.5B debt restructuring in 2026.
- The FOMB froze the 3,000 MW flexible-generation and 600 MW Costa Sur procurements.
- The FOMB revoked a $5.9B, 400 MW temporary-generation contract (Aug 2026) over an apparent unauthorized-signature scandal.
- The new gas plants (AES conversion, Hostos/Dominican Republic cable) could come online no earlier than 2031.

### Cited Findings
- In July 2025 the FOMB raised "profound concerns" and halted a proposed 15-year (~$20B) Genera–NFE LNG supply contract. — [Energy Connects/Bloomberg, Jul 2025](https://www.energyconnects.com/news/utilities/2025/july/new-fortress-20-billion-puerto-rico-deal-halted-by-board)
- The FOMB gave conditional approval on Nov 28, 2025 and final approval on Dec 4, 2025 to a 7-year Gas Supply Agreement (~75 TBtu). Temporary-unit gas price falls 22% ($10.29 to $7.95/MMBtu), and San Juan 5&6 stays at $6.50. The government claims >$54M/year savings. The government has a fallback tolling right at the San Juan terminal at $0.50/MMBtu. — [San Juan Daily Star](https://www.sanjuandailystar.com/post/fiscal-board-approves-new-lnf-supply-deal-with-new-fortress); [NFE release](https://ir.newfortressenergy.com/news-releases/news-release-details/new-fortress-energy-receives-approval-milestone-agreement-long); [Rigzone, Dec 7, 2025](https://www.rigzone.com/news/new_fortress_energy_seals_deal_to_continue_supplying_gas_to_puerto_rico-07-dec-2025-182462-article/)
- NFE restructuring:
  - A Restructuring Support Agreement was signed in March 2026 (97% of in-scope creditors), via a UK Restructuring Plan with Chapter 15 recognition. Creditors are owed $6.5B. London High Court convening was in May 2026.
  - The plan splits NFE into a creditor-owned "BrazilCo" and a "New NFE" that keeps Genera PR. New NFE's debt falls from ~$5.7B to $527.5M. Closing was reported for Sept 11, 2026 (not independently confirmed).
  - IEEFA argues the restructuring may give PR an opening to cancel the contract with the NFE subsidiary, and questions NFE's claim that it can quintuple gas sales to PR.
  - — [NFE RSA release](https://ir.newfortressenergy.com/news-releases/news-release-details/new-fortress-energy-signs-restructuring-support-agreement); [Bloomberg, May 14, 2026](https://www.bloomberg.com/news/articles/2026-05-14/new-fortress-energy-takes-6-5-billion-debt-plan-to-london-court); [IEEFA](https://ieefa.org/resources/what-does-new-fortress-energys-bankruptcy-mean-puerto-rico); [San Juan Daily Star](https://www.sanjuandailystar.com/post/genera-pr-parent-firm-new-fortress-restructures-its-debt)
- Frozen procurements and revoked contracts (Caribbean Business, Aug 21, 2026):
  - The 3,000 MW flexible-generation RFP (launched Oct 2025) is frozen.
  - The 600 MW Costa Sur replacement track (split off Feb 2026; the existing units date from 1972–73) is frozen.
  - The FOMB sent an RFI on Jul 17, 2026 covering ports, fuel logistics, permitting, interconnection, cost and affordability.
  - On Aug 14, 2026 the FOMB revoked approval of the $5.9B, 400 MW Power Expectations temporary-generation contract after Enchanted Rock said its name and signature were used without authorization. The FOMB called the procurement "fundamentally flawed".
  - Energiza, a 478 MW gas plant contracted Dec 2024, was upsized to 560 MW (PREB approved Sept 2025). Unnamed executives doubt it will be built.
  - The AES Guayama gas conversion (510 MW coal to up to 700 MW gas) and Project Hostos ($2.5B, 500–700 MW gas plant in the Dominican Republic plus a submarine cable) are each earliest 2031. Together they are ~1,200 MW, against ~5,500 MW "experts say is needed". Genera still has near-daily breakdowns.
  - — [Caribbean Business](https://caribbean.business/puerto-ricos-path-out-of-power-crisis-just-got-longer/)
- A $141M Genera gas-conversion project is reported stalled, with federal environmental permits overdue. — [Caribbean Business (snippet)](https://caribbean.business/with-the-local-energy-future-in-disarray-at-least-one-power-project-is-still-moving/); FOMB halt of new permanent plants — [CoquiList](https://www.coquilist.com/en/news/junta-fiscal-frena-la-contratacion-de-nuevas-plantas-de-gene-480731) (snippet)
- IEEFA warned that ad-hoc contracting (the 560 MW gas plant, 800 MW temporary generation) goes far beyond the prior IRP, which called only for evaluating a single 300 MW gas plant. "Puerto Rico is contracting for more power than it needs." — [San Juan Daily Star / IEEFA](https://www.sanjuandailystar.com/post/puerto-rico-is-contracting-for-more-power-than-it-needs-ieefa-warns) (dated)

### Inferences
- New gas capacity cannot arrive before about 2031, and its main counterparty (NFE) just went through a near-insolvency restructuring. Before 2031, the only resources that can add capacity at scale are rooftop and utility solar+storage and the VPP.
- Gas price exposure persists: even at $6.50–$7.95/MMBtu, plus fuel spending of over $1.7B a year, gas-centered plans lock in import dependence.

### Gaps
- I found no quantified health-impact data (AES coal ash in Guayama/Salinas, gas or diesel plant emissions) in this round. This needs a targeted search (e.g., Earthjustice, CDC/ATSDR on AES coal ash).
- I found no current status of the existing ~800 MW of FEMA-funded temporary generation units (San Juan/Palo Seco) or of the 2026 temporary-generation RFP after the Power Expectations revocation.

## 6. DOE Puerto Rico Energy Resilience Fund ($1B) under the Trump administration

### Takeaway
Congress created the $1B PR-ERF in 2022 to fund rooftop solar+storage for up to ~40,000 low-income and medically vulnerable households. It was dismantled in 2025–Jan 2026 after only about 6,000 systems were installed. DOE stated that "the electric system of Puerto Rico cannot afford to operate with more distributed solar." Funds were redirected, without competition, toward PREPA and fossil-plant repair. Residents and groups sued.

### Cited Findings
- Structure of the fund:
  - ~$490M to Sunnova and Generac for low-income households.
  - $48M to four nonprofits for up to 2,000 systems.
  - $365M for community health and community centers.
  - Up to 40,000 households were targeted.
- The administration paused, then rescinded funding through 2025. In January 2026 DOE cancelled $350M in grants for low-income household systems. Only ~6,000 systems were installed.
- More than a third of the solar money was redirected to PREPA via a noncompetitive award. The remaining $350M is likely to go to PREPA as well (per former DOE officials). DOE says the money will repair existing fossil plants and modernize the grid.
- DOE stated: "The electric system of Puerto Rico cannot afford to operate with more distributed solar". Grist notes there is little evidence that rooftop solar has hurt reliability. PREPA had completed only 16 projects with its grid funding, spending under $100M.
- — [Grist, Apr 2, 2026](https://grist.org/energy/puerto-rico-solar-funding-prepa-fossil-fuel-trump/)
- DOE notified on Jan 9, 2026 that it was cancelling cooperative agreements (>$300M). About 6,000 households had been served and more than 12,000 had been approved but not installed. DOE cited "unacceptable instability and fragility" from rapid DER deployment. — [EDF](https://www.edf.org/media/us-department-energy-cancels-funding-community-solar-energy-projects-puerto-rico); [Washington Post/AP, Jan 22, 2026](https://www.washingtonpost.com/world/2026/01/22/puerto-rico-trump-us-solar-energy-projects-cancelled/1df883b6-f7a7-11f0-9ceb-4c268b6e1369_story.html)
- Lawyers for Good Government, LatinoJustice PRLDEF and Ayuda Legal PR sued in federal court in PR, alleging violations of the APA, appropriations law and separation of powers. — [L4GG](https://www.lawyersforgoodgovernment.org/blog/puerto-rico-residents-sue-trump-administration-over-cancellation-of-1-billion-energy-resilience-program)
- Also see the account by former DOE staff of the dismantling. — [DOE Alumni Network Substack](https://doealumninetwork.substack.com/p/the-dismantling-of-the-puerto-rico); [Latitude Media, "The end of DOE's grid work in Puerto Rico"](https://www.latitudemedia.com/news/the-end-of-does-grid-work-in-puerto-rico/)
- An April 23, 2026 congressional letter to Sec. Chris Wright concerns PR energy. — [Rep. Larson letter](https://larson.house.gov/sites/evo-subsites/larson.house.gov/files/evo-media-document/puerto-rico-energy-letter.pdf) (contents not reviewed)
- In Salinas, a $6M grant for ~150 systems (La Margarita community) was lost. — [Grist](https://grist.org/energy/puerto-rico-solar-funding-prepa-fossil-fuel-trump/)

### Inferences
- DOE's "distributed solar destabilizes the grid" rationale conflicts with LUMA's own reports that the same customer batteries prevented or mitigated outages more than 60 times in 2026. This contradiction is a strong evidence point for recommendations.

### Gaps
- I found no lawsuit ruling as of Nov 2026, and no confirmed final disposition of the remaining $350M.
- Figures vary across sources ($350M vs $365M cancelled; 30,000 vs 40,000 households). Ranges are noted above.

## 7. Community microgrids, cooperatives, Queremos Sol

### Takeaway
Community energy is real but small, at kW-to-low-MW scale.
- Casa Pueblo (Adjuntas) runs interconnected solar microgrids, with 400+ solar projects and 3,000+ panels.
- A mountain-region cooperative raised $5.7M (Feb 2026) for 10 microgrids totaling 875 kW solar and 1.85 MWh storage.
- These models show governance options (cooperatives, community associations), not bulk supply.

### Cited Findings
- An electric cooperative in the central mountain region attracted $2.2M from a private nonprofit and $3.5M from DOE for 10 microgrids (875 kW solar, 1.85 MWh storage) for essential services. The Adjuntas community microgrid (launched 2021) is owned by the Cooperativa Hidroeléctrica de la Montaña. — [Microgrid Knowledge, Feb 2026](https://www.microgridknowledge.com/remote-and-island-microgrids/article/55359498/rebuilding-from-devastation-private-nonprofit-helps-fund-10-puerto-rico-microgrids-while-federal-government-funding-lags) (snippet)
- In Adjuntas, the Community Solar Energy Association (ACESA) was formed by 16 participants (pizzeria, bakery, pharmacy, hardware store, church) to manage the town-center microgrid. Casa Pueblo has done 400+ solar projects and installed 3,000+ panels without government backing. Homes with solar save ~$40/month (Casa Pueblo estimate). The system was built with Oak Ridge National Laboratory. — [Solutions Project, Feb 10, 2026](https://thesolutionsproject.org/casa-pueblo-shows-puerto-rico-a-path-towards-energy-independence/); [Next City](https://nextcity.org/forefront/view/grassroots-movement-puerto-ricos-first-community-owned-solar-microgrid); [IEEE Spectrum](https://spectrum.ieee.org/puerto-rico-solar-microgrids) (snippets)
- The Monte Azul Foundation is developing a microgrid in Maricao. — [search summary](https://www.popsci.com/environment/puerto-rico-solar-microgrid/) (snippet)

### Gaps
- I found no 2026 data on the Castañer, Toro Negro or Coamo solar communities.
- I did not research the "Queremos Sol" proposal (its content: 50% renewables by 2035 and 100% by 2050, emphasis on rooftop and public-utility reform) in this round. Treat it as unverified here.
- I did not verify the status of the 10-microgrid buildout.

## 8. Comparable islands

### Takeaway
Kauai's member-owned cooperative reached 52.8% RPS in 2025, aims for ~90% by late 2029 with solar+storage, and has kept among the lowest rates in Hawaii. Barbados slipped its 95% target from 2030 to 2035 after its utility froze new solar connections for two years, a cautionary example of utility-gatekeeping.

### Cited Findings
- KIUC: 52.8% RPS in 2025, second in Hawaii, well ahead of the state's 40%-by-2030 requirement. The AES Kaawanui and AES Mānā solar+storage projects (late 2029) should take it to near 90%. KIUC has had the lowest or among the lowest rates in Hawaii since May 2022. — [The Garden Island, May 22, 2026](https://www.thegardenisland.com/2026/05/22/business/kauai-island-public-utilities-2nd-in-state-in-renewable/); [Hawaii Free Press, May 2026](https://www.hawaiifreepress.com/Articles-Main/ID/49207/KIUC-2nd-Highest-in-State-in-Renewable-Generation-for-2025)
- Barbados: the 95% renewable target moved from 2030 to 2035. The utility stopped connecting new solar customers for ~2 years, citing grid limits, without outside review. Solar was procured project by project without storage, and a 60 MW/240 MWh storage tender is now being used to clear the backlog. The 2024 residential tariff was 32.3¢/kWh, and imported fuel was 7.3% of GDP (2023). — [Ember, Oct 2026](https://ember-energy.org/latest-insights/renewable-caribbean-towards-energy-independence)
- The Dominican Republic raised its renewable share from 7.6% (2015) to 16.6% (2024), and its June 2026 auction got 32 qualified bidders. — [Ember](https://ember-energy.org/latest-insights/renewable-caribbean-towards-energy-independence)

### Inferences
- Barbados shows that adding solar without storage leads to interconnection freezes. PR's storage-paired rooftop model (about 90%+ of new systems with batteries) avoids this, which supports keeping storage tied to DER policy.
- KIUC suggests that a cooperative/public-interest governance model can deliver high renewables with stable rates. This is relevant to post-LUMA governance options.

### Gaps
- I found no verified 2026 data on HECO performance-based regulation outcomes, Cyprus, Malta (interconnector plus gas), Guadeloupe or Cabo Verde in this round. The report writer should not draw specific comparisons to these without further sourcing.
