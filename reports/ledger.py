#!/usr/bin/env python3
"""Money ledger for the LUMA transition research.

Every dollar figure cited in "LUMA se va ahora qué" lives here with its date
and source, so numbers can be checked, filtered, exported and extended.

Usage:
    python3 ledger.py                     # full ledger, grouped by category
    python3 ledger.py --category federal  # one category (partial match)
    python3 ledger.py --search fema       # text search in item and note
    python3 ledger.py --metrics           # derived ratios used in the report
    python3 ledger.py --csv out.csv       # export to CSV
    python3 ledger.py --json out.json     # export to JSON
    python3 ledger.py --add               # add an entry interactively

Entries added with --add are saved to ledger_extra.json next to this file and
merged on every run. Amounts are in US dollars. Rates are kept separately in
RATES because they are cents per kWh, not dollars.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict, dataclass, fields
from pathlib import Path

EXTRA_FILE = Path(__file__).with_name("ledger_extra.json")

M = 1_000_000
B = 1_000_000_000

SRC = {
    "gao": "https://files.gao.gov/reports/GAO-26-107772/index.html",
    "preb_rate": "https://energia.pr.gov/wp-content/uploads/sites/7/2026/04/20260415-AP20230003-Final-Resolution-and-Order.pdf",
    "prepa_sep26": "https://energia.pr.gov/wp-content/uploads/sites/7/2026/10/20260930-MI20210004-Motion-to-Submit-PREPAs-Federal-Funding-and-Grid-Modernization-Implementation-Report-for-September-2026.pdf",
    "sjds_luma": "https://www.sanjuandailystar.com/post/luma-argues-before-high-court-that-voiding-extension-would-cost-1-3-billion",
    "sjds_govt": "https://www.sanjuandailystar.com/post/gov-t-rejects-luma-s-1-3-billion-cost-estimate-says-70-is-unrelated-to-transition",
    "pbs": "https://www.pbs.org/newshour/nation/private-power-company-countersues-puerto-ricos-government-as-legal-woes-deepen",
    "endi_rate": "https://www.elnuevodia.com/noticias/locales/notas/nueva-tarifa-record-alza-de-18-lleva-el-costo-del-kilovatio-hora-a-336-centavos/",
    "endi_nfe": "https://www.elnuevodia.com/noticias/gobierno/notas/aee-demanda-a-new-fortress-energy-por-mas-de-54-millones-por-supuesto-incumplimiento-en-suministro-de-gas-natural/",
    "lipa": "https://nylipa.gov/storage/20230417_draft_report.pdf",
    "wb_dr": "https://documents1.worldbank.org/curated/en/099071125185032433/pdf/BOSIB-48001292-6d5b-438c-ad00-50db3a937c4b.pdf",
    "cb": "https://caribbean.business/puerto-ricos-path-out-of-power-crisis-just-got-longer/",
    "nfe": "https://ir.newfortressenergy.com/news-releases/news-release-details/new-fortress-energy-signs-restructuring-support-agreement",
    "ieefa_nfe": "https://ieefa.org/resources/major-flaws-emerge-new-fortress-energy-contract-puerto-rico",
    "indiario": "https://indiario.com/energia/negociado-de-energa-rechaza-pago-de-32-millones-solicitado-por-genera-pr-tras-alegados-ahorros-en-combustible",
    "wlrn": "https://www.wlrn.org/americas/2026-11-17/as-outages-persist-puerto-rico-finds-a-way-to-help-keep-the-lights-on-with-virtual-power-plant",
    "edf": "https://www.edf.org/media/us-department-energy-cancels-funding-community-solar-energy-projects-puerto-rico",
    "doe_365": "https://www.energy.gov/gdo/articles/energy-department-redirect-365-million-support-grid-resilience-efforts-puerto-rico",
    "aafaf": "https://www.aafaf.pr.gov/aafafinthenews/oversight-board-prepa-debt-plan-remains-confirmable",
    "fomb_37": "https://oversightboard.pr.gov/board-welcomes-ruling-denying-3-7b-prepa-bondholder-claims/",
    "metro_offer": "https://www.metro.pr/noticias/2026/07/14/bonistas-de-la-aee-rechazan-oferta-de-la-junta-fiscal-y-la-acusan-de-prolongar-la-quiebra/",
    "vocero_pen": "https://www.elvocero.com/gobierno/agencias/aee-propone-aumento-provisional-en-la-tarifa-de-luz-para-cubrir-pensiones-de-jubilados/article_c0a9b91e-6358-4d0f-ae18-d994ebb6174c.html",
}


@dataclass
class Entry:
    id: str
    category: str
    item: str
    amount: float          # US dollars
    as_of: str             # date or period the figure describes
    kind: str              # obligated, disbursed, claim, fee, cost, offer, etc.
    source: str            # URL
    note: str = ""


LEDGER: list[Entry] = [
    # Federal funds
    Entry("fema_obligated", "federal funds", "FEMA grid funds obligated", 11.1 * B, "2025-12", "obligated", SRC["gao"], "Of $13.2B total"),
    Entry("fema_total", "federal funds", "FEMA grid funds total", 13.2 * B, "2025-12", "allocated", SRC["gao"]),
    Entry("fema_disbursed", "federal funds", "FEMA grid funds disbursed", 2.7 * B, "2025-12", "disbursed", SRC["gao"]),
    Entry("hud_obligated", "federal funds", "HUD CDBG energy funds obligated", 2.3 * B, "2025-12", "obligated", SRC["gao"]),
    Entry("hud_disbursed", "federal funds", "HUD CDBG energy funds disbursed", 589 * M, "2025-12", "disbursed", SRC["gao"], "Approximate"),
    Entry("doe_obligated", "federal funds", "DOE resilience fund obligated", 925 * M, "2026-02", "obligated", SRC["gao"]),
    Entry("doe_disbursed", "federal funds", "DOE resilience fund disbursed", 254 * M, "2026-02", "disbursed", SRC["gao"]),
    Entry("hm_potential", "federal funds", "FEMA hazard mitigation potentially available", 7.6 * B, "2025-12", "allocated", SRC["gao"], "Unobligated balance can expire September 2027"),
    Entry("hm_obligated", "federal funds", "FEMA hazard mitigation obligated", 661 * M, "2025-12", "obligated", SRC["gao"]),
    Entry("hm_pending", "federal funds", "Mitigation costs approved, awaiting obligation", 1.11 * B, "2026-09", "pending", SRC["prepa_sep26"]),
    Entry("ami_obligated", "federal funds", "Smart meters (AMI) obligated, 0% complete", 789 * M, "2025-12", "obligated", SRC["gao"]),
    Entry("veg_obligated", "federal funds", "Vegetation management obligated", 103 * M, "2026-02", "obligated", SRC["gao"]),
    Entry("veg_plan", "federal funds", "Vegetation management plan", 1.2 * B, "2026-04", "plan", SRC["preb_rate"], "LUMA sought to cut it to $718M"),
    Entry("veg_cut", "federal funds", "LUMA's reduced vegetation plan", 718 * M, "2026-04", "plan", SRC["preb_rate"]),
    Entry("luma_at_risk", "federal funds", "Obligated federal funds LUMA says are at risk (279 projects)", 6.18 * B, "2026-10", "claim", SRC["sjds_luma"], "LUMA's sworn estimate"),
    Entry("luma_underspend", "federal funds", "LUMA federal underspend FY2022 to FY2025", 1.5 * B, "2026-04", "claim", SRC["preb_rate"], "Bondholders' figure"),
    Entry("doe_redirect", "federal funds", "DOE solar money redirected to grid", 365 * M, "2025-05", "redirected", SRC["doe_365"]),
    Entry("doe_cancel", "federal funds", "DOE rooftop solar grants canceled", 350 * M, "2026-01", "canceled", SRC["edf"]),
    Entry("doe_total_lost", "federal funds", "DOE solar money redirected or canceled", 715 * M, "2026-02", "canceled", SRC["gao"], "GAO total"),
    # LUMA transition
    Entry("luma_exit_total", "LUMA transition", "LUMA's estimated cost of voiding extension", 1.3 * B, "2026-10", "claim", SRC["sjds_luma"], "Government says about 70% is unrelated"),
    Entry("luma_term_fee", "LUMA transition", "Termination fee", 143.3 * M, "2026-10", "claim", SRC["sjds_luma"]),
    Entry("luma_exit_work", "LUMA transition", "One year of exit work", 117.8 * M, "2026-10", "claim", SRC["sjds_luma"]),
    Entry("luma_new_entry", "LUMA transition", "Bringing in a replacement operator", 117.8 * M, "2026-10", "claim", SRC["sjds_luma"]),
    Entry("luma_countersuit", "LUMA transition", "LUMA countersuit damages (minimum)", 4.5 * B, "2026-06", "claim", SRC["pbs"]),
    Entry("luma_fee_t3", "LUMA transition", "LUMA fixed fee per year during Title III", 115 * M, "2026-04", "fee", SRC["preb_rate"]),
    Entry("luma_fee_post", "LUMA transition", "LUMA fixed fee per year after Title III", 70 * M, "2026-04", "fee", SRC["preb_rate"], "Plus incentives"),
    Entry("luma_uncollected", "LUMA transition", "Uncollected billed revenue", 1.317 * B, "2025-05-31", "receivable", SRC["preb_rate"]),
    # Generation and fuel
    Entry("fuel_2026", "generation and fuel", "Imported fuel spending expected in 2026", 1.7 * B, "2026-11", "cost", SRC["wlrn"], "More than"),
    Entry("nfe_restructure", "generation and fuel", "New Fortress debt restructuring", 6.5 * B, "2026", "debt", SRC["nfe"]),
    Entry("nfe_pause_cost", "generation and fuel", "Cost to PR of NFE gas pause", 68 * M, "2026-11", "cost", SRC["ieefa_nfe"], "At least"),
    Entry("nfe_cap", "generation and fuel", "NFE annual liability cap", 40 * M, "2026-11", "cap", SRC["ieefa_nfe"], "Exceeding it is grounds for termination"),
    Entry("prepa_v_nfe", "generation and fuel", "PREPA lawsuit against NFE", 54 * M, "2026", "claim", SRC["endi_nfe"], "More than"),
    Entry("genera_incentive", "generation and fuel", "Genera fuel savings incentive rejected by PREB", 32.48 * M, "2026", "denied", SRC["indiario"]),
    Entry("temp_gen_revoked", "generation and fuel", "Temporary generation contract revoked by FOMB", 5.9 * B, "2026-08", "revoked", SRC["cb"]),
    # Debt and pensions
    Entry("bond_claim", "debt and pensions", "PREPA bond claims (principal, approximate)", 8.5 * B, "2026-07", "claim", SRC["metro_offer"]),
    Entry("fomb_offer", "debt and pensions", "FOMB offer to bondholders (about 35%)", 3.0 * B, "2026-06-30", "offer", SRC["metro_offer"], "Rejected July 14, 2026"),
    Entry("admin_claim", "debt and pensions", "Bondholder priority claim denied by Swain", 3.7 * B, "2026-03-16", "denied", SRC["fomb_37"], "On appeal at First Circuit"),
    Entry("prepa_deficit", "debt and pensions", "PREPA net deficit", 10.1 * B, "FY2023", "deficit", SRC["aafaf"]),
    Entry("rate_cut", "debt and pensions", "First year request cut by PREB rate order", 1.72 * B, "2026-04-15", "denied", SRC["preb_rate"]),
    Entry("pension_owed", "debt and pensions", "PREPA owed to its retirement system", 4.0 * B, "2026", "liability", SRC["vocero_pen"], "More than"),
    Entry("pension_monthly", "debt and pensions", "Monthly pension payments (about 12,500 retirees)", 25 * M, "2026", "cost", SRC["vocero_pen"]),
    # Comparisons
    Entry("lipa_save_low", "comparisons", "Long Island public operation yearly savings (low)", 50 * M, "2023-04", "estimate", SRC["lipa"]),
    Entry("lipa_save_high", "comparisons", "Long Island public operation yearly savings (high)", 80 * M, "2023-04", "estimate", SRC["lipa"]),
    Entry("lipa_cost_low", "comparisons", "Long Island one time transition cost (low)", 16 * M, "2023-04", "estimate", SRC["lipa"]),
    Entry("lipa_cost_high", "comparisons", "Long Island one time transition cost (high)", 59 * M, "2023-04", "estimate", SRC["lipa"]),
    Entry("dr_losses", "comparisons", "Dominican Republic distributor losses", 1.42 * B, "2022", "loss", SRC["wb_dr"]),
]

# Cents per kWh, kept apart from dollar amounts.
RATES = [
    ("Residential rate, Oct to Dec 2026", 33.86, SRC["endi_rate"]),
    ("Fuel charge, Oct to Dec 2026 (PREB set)", 17.36, SRC["preb_rate"]),
    ("U.S. average, Aug 2026 (secondary source)", 18.16, ""),
    ("Hawaii average, Aug 2026 (secondary source)", 47.18, ""),
]


def load() -> list[Entry]:
    entries = list(LEDGER)
    if EXTRA_FILE.exists():
        try:
            for row in json.loads(EXTRA_FILE.read_text()):
                entries.append(Entry(**row))
        except (json.JSONDecodeError, TypeError) as exc:
            print(f"Warning: could not read {EXTRA_FILE.name}: {exc}", file=sys.stderr)
    return entries


def get(entries: list[Entry], key: str) -> float:
    for e in entries:
        if e.id == key:
            return e.amount
    raise KeyError(key)


def money(x: float) -> str:
    if abs(x) >= B:
        return f"${x / B:,.2f}B"
    if abs(x) >= M:
        return f"${x / M:,.1f}M"
    return f"${x:,.0f}"


def show(entries: list[Entry]) -> None:
    by_cat: dict[str, list[Entry]] = {}
    for e in entries:
        by_cat.setdefault(e.category, []).append(e)
    for cat, rows in by_cat.items():
        print(f"\n{cat.upper()}")
        print("-" * 96)
        for e in rows:
            note = f"  ({e.note})" if e.note else ""
            print(f"{money(e.amount):>10}  {e.as_of:<11} {e.kind:<11} {e.item}{note}")
    print()


def metrics(entries: list[Entry]) -> None:
    def ratio(a: str, b: str) -> str:
        return f"{get(entries, a) / get(entries, b):.1%}"

    print("\nDERIVED METRICS")
    print("-" * 70)
    print(f"FEMA disbursed / obligated            {ratio('fema_disbursed', 'fema_obligated')}")
    print(f"HUD disbursed / obligated             {ratio('hud_disbursed', 'hud_obligated')}")
    print(f"DOE disbursed / obligated             {ratio('doe_disbursed', 'doe_obligated')}")
    print(f"Hazard mitigation obligated / total   {ratio('hm_obligated', 'hm_potential')}")
    at_risk = get(entries, "hm_potential") - get(entries, "hm_obligated")
    print(f"Hazard mitigation at risk (Sept 2027) {money(at_risk)}")
    print(f"Vegetation obligated / plan           {ratio('veg_obligated', 'veg_plan')}")
    print(f"FOMB offer / bond claim               {ratio('fomb_offer', 'bond_claim')}")
    unavoidable = get(entries, "luma_term_fee") + get(entries, "luma_exit_work") + get(entries, "luma_new_entry")
    print(f"LUMA itemized exit costs (fee+exit+entry) {money(unavoidable)}")
    print(f"Government's view of LUMA estimate (30% related) {money(get(entries, 'luma_exit_total') * 0.30)}")
    print(f"LUMA fee premium for staying in Title III, per year {money(get(entries, 'luma_fee_t3') - get(entries, 'luma_fee_post'))}")
    print(f"Pension payments per year             {money(get(entries, 'pension_monthly') * 12)}")

    print("\nRATES (cents per kWh)")
    print("-" * 70)
    for label, cents, _ in RATES:
        print(f"{cents:>6.2f}  {label}")
    pr, us = RATES[0][1], RATES[2][1]
    print(f"Puerto Rico vs U.S. average: {pr / us:.2f}x")
    print()


def export_csv(entries: list[Entry], path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=[fl.name for fl in fields(Entry)])
        w.writeheader()
        for e in entries:
            w.writerow(asdict(e))
    print(f"Wrote {len(entries)} entries to {path}")


def export_json(entries: list[Entry], path: str) -> None:
    Path(path).write_text(json.dumps([asdict(e) for e in entries], indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {len(entries)} entries to {path}")


def add_interactive(entries: list[Entry]) -> None:
    existing = {e.id for e in entries}
    print("Add a ledger entry. Amount in dollars; you can use 1.2B or 350M.")
    eid = input("id: ").strip()
    if not eid or eid in existing:
        sys.exit("Error: id must be new and not empty.")
    category = input("category: ").strip()
    item = input("item: ").strip()
    raw = input("amount: ").strip().upper().replace("$", "").replace(",", "")
    mult = B if raw.endswith("B") else M if raw.endswith("M") else 1
    try:
        amount = float(raw.rstrip("BM")) * mult
    except ValueError:
        sys.exit("Error: amount must be a number, optionally ending in B or M.")
    entry = Entry(eid, category, item, amount,
                  input("as_of (e.g. 2026-11): ").strip(),
                  input("kind (obligated, claim, cost...): ").strip(),
                  input("source URL: ").strip(),
                  input("note (optional): ").strip())
    extra = json.loads(EXTRA_FILE.read_text()) if EXTRA_FILE.exists() else []
    extra.append(asdict(entry))
    EXTRA_FILE.write_text(json.dumps(extra, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {eid} ({money(amount)}) to {EXTRA_FILE.name}")


def main() -> None:
    p = argparse.ArgumentParser(description="Money ledger for the LUMA transition research.")
    p.add_argument("--category", help="filter by category (partial match)")
    p.add_argument("--search", help="search item and note text")
    p.add_argument("--metrics", action="store_true", help="show derived ratios and rates")
    p.add_argument("--sources", action="store_true", help="include source URLs in listing")
    p.add_argument("--csv", metavar="PATH", help="export to CSV")
    p.add_argument("--json", metavar="PATH", help="export to JSON")
    p.add_argument("--add", action="store_true", help="add an entry interactively")
    args = p.parse_args()

    entries = load()
    if args.add:
        add_interactive(entries)
        return
    if args.category:
        entries = [e for e in entries if args.category.lower() in e.category.lower()]
    if args.search:
        q = args.search.lower()
        entries = [e for e in entries if q in e.item.lower() or q in e.note.lower() or q in e.id.lower()]

    if args.csv:
        export_csv(entries, args.csv)
    if args.json:
        export_json(entries, args.json)
    if args.metrics:
        metrics(load())
    if not (args.csv or args.json or args.metrics):
        show(entries)
        if args.sources:
            for e in entries:
                print(f"{e.id:<18} {e.source}")
        print(f"{len(entries)} entries. Run with --metrics for derived ratios.")


if __name__ == "__main__":
    main()
