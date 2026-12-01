#!/usr/bin/env python3
"""Cost model: a public grid trust against a new private operator and a
return to PREPA, Puerto Rico, fiscal 2028 to fiscal 2038.

What it models. Only the costs that differ between the three options: who
gets paid to run the grid (an operator fee or in house management), the
trust's governance costs, one time setup costs and how they are financed, a
working capital reserve, and any efficiency gain or loss on grid O&M. Fuel,
purchased power, generation, pensions and legacy debt are the same under all
three options and are left out on purpose. Results are shown as dollars, as
cents per kWh of retail sales, and as dollars on a monthly 800 kWh bill.

Every input below carries the id of its row in audit/claims.csv. Sourced
inputs point to the document they come from. Assumptions say what anchors
them. audit/check.py confirms each value here matches the ledger.

Usage:
    python3 model/trust_cost_model.py              # print the results tables
    python3 model/trust_cost_model.py --markdown   # same, as the report block
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

M = 1_000_000

# ---------------------------------------------------------------- inputs
# id: (value, ledger id). Dollar values in millions unless noted.
INPUTS: dict[str, tuple[float, str]] = {
    # Sourced
    "gridco_om_fy27": (982.692, "MODEL-IN-01"),        # FOMB certified FY2027 budget, GridCo O&M
    "fee_fy27": (143.2, "MODEL-IN-02"),                # LUMA fixed fee FY2027, PREB rate order
    "fee_fy28": (147.139, "MODEL-IN-03"),              # LUMA fixed fee FY2028, PREB rate order
    "fee_no_t3_fy27": (103.7, "MODEL-IN-04"),          # FY2027 fee without Title III, PREB rate order
    "fee_interim_2020": (115.0, "MODEL-IN-05"),        # interim fee in 2020 dollars, LUMA contract
    "incentive_max_2020": (20.0, "MODEL-IN-06"),       # max yearly incentive, 2020 dollars, LUMA contract
    "sales_fy27_kwh": (15_526_219_788, "MODEL-IN-07"),  # LUMA FY2027 retail sales forecast, kWh
    "entry_cost_luma": (117.8, "MODEL-IN-08"),         # LUMA's sworn cost to bring in a replacement
    "exit_claim_itemized": (378.9, "MODEL-IN-09"),     # LUMA's fee + exit work + entry claims, summed
    "lipa_onetime_low": (16.0, "MODEL-IN-10"),         # LIPA commission one time cost, low
    "lipa_onetime_high": (59.0, "MODEL-IN-11"),        # LIPA commission one time cost, high
    "lipa_savings_low": (48.0, "MODEL-IN-12"),         # LIPA commission yearly savings, low
    "lipa_savings_high": (78.0, "MODEL-IN-13"),        # LIPA commission yearly savings, high
    "lipa_fee": (80.0, "MODEL-IN-14"),                 # PSEG Long Island base fee, about $80M a year
    "kwoka_net": (0.025, "MODEL-IN-15"),               # Kwoka net public saving at sample means
    "rate_now_cents": (33.85, "MODEL-IN-16"),          # residential rate Oct to Dec 2026, 28.57 + 5.2848
    "fuel_pp_fy27": (2436.713, "MODEL-IN-17"),         # FY2027 certified fuel and purchased power
    "total_om_fy27": (3779.138, "MODEL-IN-18"),        # FY2027 certified total O&M
    "cne_rate_low": (0.045, "MODEL-IN-19"),            # CNE's tax exempt borrowing assumption, low
    "cne_rate_high": (0.05, "MODEL-IN-20"),            # CNE's tax exempt borrowing assumption, high
    # Assumptions (each labeled in the ledger with its anchor)
    "retained_low": (0.20, "MODEL-AS-01"),             # share of fee still needed as in house management
    "retained_mid": (0.40, "MODEL-AS-01"),
    "retained_high": (0.70, "MODEL-AS-01"),
    "gov_low": (3.0, "MODEL-AS-02"),                   # trust governance cost per year
    "gov_mid": (5.0, "MODEL-AS-02"),
    "gov_high": (8.0, "MODEL-AS-02"),
    "setup_legal": (15.0, "MODEL-AS-03"),              # trust only: law, charter, board, ratings
    "setup_low": (59.0, "MODEL-AS-04"),                # one time setup or entry cost, low case
    "setup_high_mult": (1.5, "MODEL-AS-04"),           # high case: 1.5 times LUMA's entry estimate
    "reserve_days_low": (0.0, "MODEL-AS-05"),          # trust working capital reserve, days of O&M
    "reserve_days_mid": (45.0, "MODEL-AS-05"),
    "reserve_days_high": (90.0, "MODEL-AS-05"),
    "rate_mid": (0.0475, "MODEL-AS-06"),               # borrowing and discount rate, CNE midpoint
    "rate_stress": (0.07, "MODEL-AS-06"),
    "rate_floor": (0.04, "MODEL-AS-06"),
    "bond_term": (30.0, "MODEL-AS-07"),
    "issuance_cost": (0.015, "MODEL-AS-07"),
    "sales_decline": (-0.01, "MODEL-AS-08"),           # sensitivity only
    "federal_loss": (1000.0, "MODEL-AS-09"),           # sensitivity: $1 billion of federal money lost
}


def v(key: str) -> float:
    return INPUTS[key][0]


FIRST_OP_YEAR = 2029        # fiscal 2029 is the first full year under the new arrangement
SETUP_YEAR = 2028           # transition year; the court's deadline falls in fiscal 2028
YEARS = list(range(FIRST_OP_YEAR, FIRST_OP_YEAR + 10))
BILL_KWH = 800

# Derived inputs
ESC = v("fee_fy28") / v("fee_fy27") - 1                       # PREB's own indexation, FY27 to FY28
INDEX_2020_TO_FY27 = v("fee_fy27") / v("fee_interim_2020")    # how much the 2020 fee has been indexed
INCENTIVE_FY27 = v("incentive_max_2020") * INDEX_2020_TO_FY27


def factor(year: int) -> float:
    """Escalation from fiscal 2027 dollars to the given fiscal year."""
    return (1 + ESC) ** (year - 2027)


def annuity(principal: float, rate: float, years: float) -> float:
    return principal * rate / (1 - (1 + rate) ** -years)


@dataclass
class Case:
    """One combination of assumptions."""
    fee: float                 # private operator fee, FY2027 dollars
    retained: float            # share of the fee still needed in house
    gov: float                 # trust governance, FY2027 dollars
    efficiency: float          # change in grid O&M under public operation (negative saves)
    setup_trust: float         # one time, FY2028 dollars
    setup_prepa: float
    entry_private: float
    reserve_days: float
    rate: float
    sales_growth: float = 0.0
    trust_finance: str = "rates"    # rates, bond or budget; rates keeps the three options comparable
    prepa_finance: str = "rates"
    private_finance: str = "rates"


def mid_case(**kw) -> Case:
    base = dict(
        fee=v("fee_fy27"), retained=v("retained_mid"), gov=v("gov_mid"), efficiency=0.0,
        setup_trust=v("entry_cost_luma") + v("setup_legal"), setup_prepa=v("entry_cost_luma"),
        entry_private=v("entry_cost_luma"), reserve_days=v("reserve_days_mid"), rate=v("rate_mid"),
    )
    base.update(kw)
    return Case(**base)


def low_cost_case() -> Case:
    """Everything breaks in the trust's favor, within the sourced ranges."""
    return mid_case(retained=v("retained_low"), gov=v("gov_low"), efficiency=-v("kwoka_net"),
                    setup_trust=v("setup_low"), setup_prepa=v("setup_low"),
                    reserve_days=v("reserve_days_low"), rate=v("rate_floor"))


def high_cost_case() -> Case:
    """Everything breaks against the trust, within the stated ranges."""
    hi = v("entry_cost_luma") * v("setup_high_mult")
    return mid_case(retained=v("retained_high"), gov=v("gov_high"), efficiency=v("kwoka_net"),
                    setup_trust=hi + v("setup_legal"), setup_prepa=hi,
                    reserve_days=v("reserve_days_high"), rate=v("rate_stress"))


def sales(year: int, growth: float) -> float:
    return v("sales_fy27_kwh") * (1 + growth) ** (year - 2027)


def setup_stream(amount: float, how: str, rate: float) -> dict[int, float]:
    """Yearly cost to ratepayers of a one time amount spent in fiscal 2028."""
    if how == "budget":
        return {y: 0.0 for y in YEARS}
    if how == "rates":
        return {y: (amount / 2 if y in (FIRST_OP_YEAR, FIRST_OP_YEAR + 1) else 0.0) for y in YEARS}
    if how == "bond":
        pay = annuity(amount * (1 + v("issuance_cost")), rate, v("bond_term"))
        return {y: pay for y in YEARS}
    raise ValueError(how)


def option_costs(c: Case) -> dict[str, dict[int, float]]:
    """Yearly cost, in millions of nominal dollars, of the parts that differ."""
    out: dict[str, dict[int, float]] = {}
    om = {y: v("gridco_om_fy27") * factor(y) for y in YEARS}

    priv_setup = setup_stream(c.entry_private, c.private_finance, c.rate)
    out["New private operator"] = {y: c.fee * factor(y) + priv_setup[y] for y in YEARS}

    reserve = c.reserve_days / 365 * om[FIRST_OP_YEAR]
    trust_setup = setup_stream(c.setup_trust, c.trust_finance, c.rate)
    out["Public trust"] = {
        y: (c.retained * v("fee_fy27") + c.gov) * factor(y) + c.efficiency * om[y]
        + trust_setup[y] + reserve * c.rate
        for y in YEARS
    }

    prepa_setup = setup_stream(c.setup_prepa, c.prepa_finance, c.rate)
    out["Return to PREPA"] = {
        y: c.retained * v("fee_fy27") * factor(y) + c.efficiency * om[y] + prepa_setup[y]
        for y in YEARS
    }
    return out


def bond_balance_after(amount: float, rate: float, payments: int) -> float:
    """Principal still owed on the setup bond after the given number of yearly payments."""
    p = amount * (1 + v("issuance_cost"))
    pay = annuity(amount, rate, v("bond_term")) * (1 + v("issuance_cost"))
    return p * (1 + rate) ** payments - pay * ((1 + rate) ** payments - 1) / rate


def pv(stream: dict[int, float], rate: float) -> float:
    return sum(x / (1 + rate) ** (y - SETUP_YEAR) for y, x in stream.items())


def cents(dollars_m: float, year: int, growth: float) -> float:
    return dollars_m * M / sales(year, growth) * 100


def summary(c: Case) -> dict[str, dict[str, float]]:
    costs = option_costs(c)
    base = costs["New private operator"]
    res = {}
    for name, s in costs.items():
        diff = {y: s[y] - base[y] for y in YEARS}
        avg_c = sum(cents(diff[y], y, c.sales_growth) for y in YEARS) / len(YEARS)
        res[name] = {
            "total": sum(s.values()),
            "pv": pv(s, c.rate),
            "diff_total": sum(diff.values()),
            "diff_pv": pv(diff, c.rate),
            "avg_cents": avg_c,
            "avg_bill": avg_c * BILL_KWH / 100,
            "share_of_rate": avg_c / v("rate_now_cents"),
        }
    return res


# ---------------------------------------------------------------- output

def money(x: float) -> str:
    sign = "-" if x < 0 else ""
    x = abs(x)
    return f"{sign}${x / 1000:,.2f} billion" if x >= 1000 else f"{sign}${x:,.1f} million"


def table(header: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(lines)


def report() -> str:
    mid = mid_case()
    parts = []

    # Table 1: derived inputs
    om29 = v("gridco_om_fy27") * factor(FIRST_OP_YEAR)
    parts.append("**Table 1. Derived inputs** (our arithmetic from the sourced inputs)\n")
    parts.append(table(["Item", "Value"], [
        ["Yearly escalation (PREB fee, fiscal 2027 to 2028)", f"{ESC:.2%}"],
        ["Fee indexation since 2020 (fiscal 2027 fee over $115 million)", f"{INDEX_2020_TO_FY27:.4f}"],
        ["Maximum incentive in fiscal 2027 dollars", money(INCENTIVE_FY27)],
        ["Grid O&M in fiscal 2029, escalated", money(om29)],
        ["Operator fee as a share of grid O&M, fiscal 2027", f"{v('fee_fy27') / v('gridco_om_fy27'):.1%}"],
        ["Fuel and purchased power as a share of all O&M, fiscal 2027", f"{v('fuel_pp_fy27') / v('total_om_fy27'):.1%}"],
        ["Operator fee in cents per kWh, fiscal 2027", f"{cents(v('fee_fy27'), 2027, 0):.3f}"],
    ]))

    # Table 2: ten year results, three cases
    rows = []
    for label, c in (("Low cost for the trust", low_cost_case()), ("Middle", mid), ("High cost for the trust", high_cost_case())):
        s = summary(c)
        for name in ("Public trust", "Return to PREPA"):
            r = s[name]
            rows.append([label, name, money(r["diff_total"]), money(r["diff_pv"]),
                         f"{r['avg_cents']:+.3f}", f"{r['avg_bill']:+.2f}", f"{r['share_of_rate']:+.1%}"])
    parts.append("\n**Table 2. Ten years, fiscal 2029 to 2038, compared with a new private operator.** "
                 "Negative numbers are savings. Present value at the case's borrowing rate, to fiscal 2028.\n")
    parts.append(table(["Case", "Option", "10 year total", "Present value", "Cents per kWh, average",
                        "800 kWh bill, $ a month", "Share of today's rate"], rows))

    # Table 3: rate path, middle case
    costs = option_costs(mid)
    rows = []
    for y in YEARS:
        p = costs["New private operator"][y]
        t = costs["Public trust"][y]
        a = costs["Return to PREPA"][y]
        rows.append([f"FY{y}", money(p), money(t), money(a),
                     f"{cents(t - p, y, 0):+.3f}", f"{cents(a - p, y, 0):+.3f}",
                     f"{cents(t - p, y, 0) * BILL_KWH / 100:+.2f}"])
    parts.append("\n**Table 3. Year by year, middle case.** Cost of the parts that differ, nominal dollars.\n")
    parts.append(table(["Year", "Private operator", "Public trust", "Return to PREPA", "Trust vs private, cents per kWh",
                        "PREPA vs private, cents per kWh", "Trust vs private, 800 kWh bill $"], rows))

    # Table 4: financing the trust's one time costs, middle case
    rows = []
    for how, label in (("rates", "Paid from rates over two years (base case)"),
                       ("bond", "Tax exempt bonds, 30 years"), ("budget", "Legislative appropriation")):
        for rate in (v("rate_floor"), v("rate_mid"), v("rate_stress")):
            if how != "bond" and rate != v("rate_mid"):
                continue
            c = mid_case(trust_finance=how, rate=rate)
            r = summary(c)["Public trust"]
            first = option_costs(c)
            d1 = first["Public trust"][FIRST_OP_YEAR] - first["New private operator"][FIRST_OP_YEAR]
            owed = bond_balance_after(c.setup_trust, rate, len(YEARS)) if how == "bond" else 0.0
            rows.append([label + (f" at {rate:.2%}" if how == "bond" else ""),
                         f"{cents(d1, FIRST_OP_YEAR, 0):+.3f}", money(r["diff_total"]), money(owed)])
    parts.append("\n**Table 4. How the trust pays its setup costs, middle case.** First year and 10 year effect "
                 "against a private operator. Bonds lower the first year cost but leave payments after fiscal 2038, "
                 "shown in the last column, which the 10 year total does not count.\n")
    parts.append(table(["Financing", "Fiscal 2029, cents per kWh", "10 year total",
                        "Bond principal still owed after FY2038"], rows))

    # Table 5: sensitivities on the trust vs private, middle case
    base = summary(mid)["Public trust"]["diff_total"]
    sens = [
        ("Middle case", mid),
        ("Private fee at PREB's no Title III level ($103.7 million)", mid_case(fee=v("fee_no_t3_fy27"))),
        ("Private fee plus the maximum incentive", mid_case(fee=v("fee_fy27") + INCENTIVE_FY27)),
        ("Trust keeps 20% of the fee as management cost", mid_case(retained=v("retained_low"))),
        ("Trust keeps 70% of the fee as management cost", mid_case(retained=v("retained_high"))),
        ("Public operation 2.5% cheaper on grid O&M", mid_case(efficiency=-v("kwoka_net"))),
        ("Public operation 2.5% costlier on grid O&M", mid_case(efficiency=v("kwoka_net"))),
        ("Sales fall 1% a year", mid_case(sales_growth=v("sales_decline"))),
        ("Borrowing at 7%", mid_case(rate=v("rate_stress"))),
    ]
    rows = []
    for label, c in sens:
        r = summary(c)["Public trust"]
        rows.append([label, money(r["diff_total"]), f"{r['avg_cents']:+.3f}", f"{r['avg_bill']:+.2f}"])
    parts.append("\n**Table 5. What moves the answer.** Public trust against a new private operator, 10 year total.\n")
    parts.append(table(["Change from the middle case", "10 year total", "Cents per kWh, average",
                        "800 kWh bill, $ a month"], rows))

    # Table 6: risks that dwarf the fee
    fed_pay = annuity(v("federal_loss"), v("rate_mid"), v("bond_term"))
    exit_total = v("exit_claim_itemized")
    rows = [
        ["Each $1 billion of federal grid money lost and replaced with 30 year debt", money(fed_pay) + " a year",
         f"{cents(fed_pay, FIRST_OP_YEAR, 0):.3f}", f"{cents(fed_pay, FIRST_OP_YEAR, 0) * BILL_KWH / 100:.2f}"],
        ["One more contested operator exit at LUMA's itemized claim, paid over two years", money(exit_total) + " once",
         f"{cents(exit_total / 2, FIRST_OP_YEAR, 0):.3f}", f"{cents(exit_total / 2, FIRST_OP_YEAR, 0) * BILL_KWH / 100:.2f}"],
    ]
    parts.append("\n**Table 6. Risks outside the base case.** Cents per kWh and dollars a month on an 800 kWh bill, "
                 "in the years they hit.\n")
    parts.append(table(["Risk", "Size", "Cents per kWh", "800 kWh bill, $ a month"], rows))
    parts.append(f"\nGenerated by `model/trust_cost_model.py`. Base residential rate for the share column: "
                 f"{v('rate_now_cents')} cents per kWh.")
    return "\n".join(parts) + "\n"


def main() -> None:
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args()
    print(report(), end="")


if __name__ == "__main__":
    main()
