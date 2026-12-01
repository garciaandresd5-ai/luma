#!/usr/bin/env python3
"""Build the federal recovery money tracker for Puerto Rico's grid.

Reads the transcriptions in data/federal/transcribed/ (each copied from a
public Energy Bureau filing; see data/federal/README.md for the source of every
file) and writes:

  data/federal/prepa_projects.csv     one row per PREPA federally funded project,
                                      Feb. 27, 2026 vs Aug. 31, 2026
  data/federal/luma_programs.csv      one row per LUMA federally funded program,
                                      fiscal 2026 budget vs actual
  data/federal/summary.json           every figure the findings note prints
  reports/figures/fed_*.svg / .png    charts

Run: python3 data/federal/build_tracker.py
"""

from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data" / "federal" / "transcribed"
OUT = ROOT / "data" / "federal"
FIG = ROOT / "reports" / "figures"

MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), start=1)}


def num(s: str) -> float | None:
    s = (s or "").replace(",", "").replace("$", "").strip()
    if s in {"", "-", "NA", "TBD"}:
        return None
    try:
        return float(s)
    except ValueError:
        return None


def month(s: str) -> tuple[int, int] | None:
    """'Dec-28' -> (2028, 12)."""
    try:
        m, y = s.split("-")
        return 2000 + int(y), MONTHS[m]
    except (ValueError, KeyError):
        return None


def kind(title: str) -> str:
    t = title.lower()
    if "irrigation" in t or "canals" in t:
        return "irrigation"
    if "dredging" in t:
        return "reservoir dredging"
    if "dam" in t or "early warning" in t or "seismic" in t:
        return "dam safety"
    if "hydro" in t:
        return "hydroelectric"
    return "generation and other"


def status(stage: str, approval: str) -> str:
    s = stage.lower()
    if "denied" in s:
        return "denied"
    if num(approval) is not None:
        return "FEMA approved"
    return "not yet approved by FEMA"


def read(name: str) -> list[dict]:
    with open(SRC / name, newline="") as f:
        return [r for r in csv.DictReader(f) if r["row"] != "TOTAL"]


def prepa() -> tuple[list[dict], dict]:
    feb = {r["fema_id"]: r for r in read("prepa_table_2026-02-27.csv")}
    aug = read("prepa_table_2026-08-31.csv")
    rows = []
    for a in aug:
        f = feb[a["fema_id"]]
        cf, ca = month(f["anticipated_completion"]), month(a["anticipated_completion"])
        slip = (ca[0] - cf[0]) * 12 + (ca[1] - cf[1]) if cf and ca else None
        approved_on = a["approval_date"]
        y = int(approved_on.split("/")[-1])
        rows.append({
            "fema_id": a["fema_id"],
            "project": a["title"],
            "type": kind(a["title"]),
            "fund": a["fund"],
            "federal_share": a["cost_share"],
            "energy_bureau_approved_on": approved_on,
            "cost_estimate_feb_2026": num(f["cost_estimate"]),
            "cost_estimate_aug_2026": num(a["cost_estimate"]),
            "fema_approved_aug_2026": num(a["approval_amount"]),
            "status_aug_2026": status(a["formulation_stage"], a["approval_amount"]),
            "formulation_stage_aug_2026": a["formulation_stage"],
            "reimbursed_feb_2026": num(f["reimbursed_expenses"]) or 0.0,
            "reimbursed_aug_2026": num(a["reimbursed_expenses"]) or 0.0,
            "design_pct_aug_2026": a["pct_design"],
            "work_stage_aug_2026": f'{a["stage"]}: {a["substage"]}',
            "completion_feb_2026": f["anticipated_completion"],
            "completion_aug_2026": a["anticipated_completion"],
            "completion_slip_months": slip,
            "years_since_energy_bureau_approval": round(
                (date(2026, 8, 31) - date(y, *map(int, approved_on.split("/")[:2]))).days / 365.25, 1),
            "notes": a["notes"],
        })
    ce = sum(r["cost_estimate_aug_2026"] or 0 for r in rows)
    ap = sum(r["fema_approved_aug_2026"] or 0 for r in rows)
    rb_a = sum(r["reimbursed_aug_2026"] for r in rows)
    rb_f = sum(r["reimbursed_feb_2026"] for r in rows)
    not_appr = [r for r in rows if r["status_aug_2026"] == "not yet approved by FEMA"]
    slips = [r for r in rows if (r["completion_slip_months"] or 0) > 0]
    s = {
        "prepa_projects": len(rows),
        "prepa_cost_estimate": ce,
        "prepa_fema_approved": ap,
        "prepa_fema_approved_projects": sum(r["status_aug_2026"] == "FEMA approved" for r in rows),
        "prepa_not_approved_projects": len(not_appr),
        "prepa_not_approved_cost": sum(r["cost_estimate_aug_2026"] or 0 for r in not_appr),
        "prepa_not_approved_approved_2021": sum(r["energy_bureau_approved_on"].endswith("2021") for r in not_appr),
        "prepa_denied_projects": sum(r["status_aug_2026"] == "denied" for r in rows),
        "prepa_reimbursed_aug": rb_a,
        "prepa_reimbursed_feb": rb_f,
        "prepa_reimbursed_change": rb_a - rb_f,
        "prepa_reimbursed_share_of_estimate_pct": 100 * rb_a / ce,
        "prepa_slipped_projects": len(slips),
        "prepa_slip_comparable": sum(r["completion_slip_months"] is not None for r in rows),
        "prepa_slip_mean_months": sum(r["completion_slip_months"] for r in slips) / len(slips),
        "prepa_slip_max_months": max(r["completion_slip_months"] for r in slips),
        "prepa_mitigation_awaiting_obligation": 1111422980.66,
    }
    return rows, s


def luma() -> tuple[list[dict], dict]:
    with open(SRC / "luma_federal_capital_fy2026.csv", newline="") as f:
        raw = list(csv.DictReader(f))
    progs = [r for r in raw if r["level"] == "program"]
    ports = {r["portfolio"]: r for r in raw if r["level"] == "portfolio"}
    rows = []
    for r in progs:
        b, a = float(r["fy26_budget"]), float(r["ytd_actual_fy"])
        rows.append({"portfolio": r["portfolio"], "program": r["program"],
                     "budget_fy2026_musd": b, "spent_fy2026_musd": a,
                     "spent_q1_q3_musd": float(r["ytd_actual_q3"]),
                     "unspent_musd": round(b - a, 1),
                     "spent_pct": round(100 * a / b, 1) if b else None})
    # programs under 5% of a portfolio are not itemized in the filing; keep the residual
    for p, pr in ports.items():
        listed = [x for x in rows if x["portfolio"] == p]
        rb = float(pr["fy26_budget"]) - sum(x["budget_fy2026_musd"] for x in listed)
        ra = float(pr["ytd_actual_fy"]) - sum(x["spent_fy2026_musd"] for x in listed)
        if abs(rb) >= 0.05 or abs(ra) >= 0.05:
            rows.append({"portfolio": p, "program": "Smaller programs (residual, not itemized)",
                         "budget_fy2026_musd": round(rb, 1), "spent_fy2026_musd": round(ra, 1),
                         "spent_q1_q3_musd": None, "unspent_musd": round(rb - ra, 1),
                         "spent_pct": None})
    with open(SRC / "luma_federal_capital_fy2025_portfolios.csv", newline="") as f:
        fy25 = {r["portfolio"]: r for r in csv.DictReader(f)}
    port_rows = []
    for p, pr in ports.items():
        if p not in fy25:
            continue
        b25, a25 = float(fy25[p]["fy25_budget"]), float(fy25[p]["fy25_actual"])
        b26, a26 = float(pr["fy26_budget"]), float(pr["ytd_actual_fy"])
        port_rows.append({"portfolio": p, "budget_fy2025_musd": b25, "spent_fy2025_musd": a25,
                          "spent_pct_fy2025": round(100 * a25 / b25, 1),
                          "budget_fy2026_musd": b26, "spent_fy2026_musd": a26,
                          "spent_pct_fy2026": round(100 * a26 / b26, 1)})
    write(OUT / "luma_portfolios.csv", port_rows)
    total = next(r for r in raw if r["level"] == "total")
    tb, ta = float(total["fy26_budget"]), float(total["ytd_actual_fy"])
    big = [x for x in rows if x["budget_fy2026_musd"] >= 50 and "residual" not in x["program"]]
    under25 = [x for x in big if x["spent_pct"] < 25]
    s = {
        "luma_fy26_budget": tb, "luma_fy26_spent": ta,
        "luma_fy26_spent_pct": 100 * ta / tb, "luma_fy26_unspent": tb - ta,
        "luma_fy25_budget": float(fy25["Total"]["fy25_budget"]),
        "luma_fy25_spent": float(fy25["Total"]["fy25_actual"]),
        "luma_fy25_spent_pct": 100 * float(fy25["Total"]["fy25_actual"]) / float(fy25["Total"]["fy25_budget"]),
        "luma_two_year_budget": tb + float(fy25["Total"]["fy25_budget"]),
        "luma_two_year_spent": ta + float(fy25["Total"]["fy25_actual"]),
        "luma_big_programs": len(big),
        "luma_big_under25": len(under25),
        "luma_big_under25_budget": sum(x["budget_fy2026_musd"] for x in under25),
        "luma_big_under25_spent": sum(x["spent_fy2026_musd"] for x in under25),
    }
    return rows, s


def write(path: Path, rows: list[dict]) -> None:
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def charts(prepa_rows: list[dict], luma_rows: list[dict]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ink, ink2, grid = "#191919", "#666666", "#e6e6e6"
    blue, gray = "#257de0", "#cfcfcf"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.edgecolor": grid, "axes.labelcolor": ink2,
                         "xtick.color": ink2, "ytick.color": ink})
    FIG.mkdir(parents=True, exist_ok=True)

    # 1. LUMA: share of fiscal 2026 federal budget spent, programs of $50 million or more
    big = sorted([x for x in luma_rows if x["budget_fy2026_musd"] >= 50 and "residual" not in x["program"]],
                 key=lambda x: x["spent_pct"])
    fig, ax = plt.subplots(figsize=(8.5, 4.2), dpi=150)
    y = range(len(big))
    ax.barh(y, [min(x["spent_pct"], 140) for x in big], color=blue, height=0.6)
    ax.axvline(100, color=ink2, lw=1, ls="--")
    ax.text(101, len(big) - 0.4, "Budget", color=ink2, fontsize=9, va="center")
    for i, x in enumerate(big):
        ax.text(x["spent_pct"] + 1.5, i, f'{x["spent_pct"]:.0f}%  (\\${x["spent_fy2026_musd"]:.0f}M of \\${x["budget_fy2026_musd"]:.0f}M)',
                va="center", fontsize=8.5, color=ink)
    ax.set_yticks(list(y), [x["program"] for x in big])
    ax.set_xlim(0, 205)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("Share of fiscal 2026 federally funded budget spent (%)")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", color=grid, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title("LUMA's federally funded programs, fiscal 2026", loc="left", color=ink, fontsize=11)
    fig.tight_layout()
    for ext in ("svg", "png"):
        fig.savefig(FIG / f"fed_luma_programs.{ext}")
    plt.close(fig)

    # 2. PREPA: months each project's expected completion moved between February and August 2026
    sl = sorted([r for r in prepa_rows if r["completion_slip_months"] is not None and r["completion_slip_months"] >= 0],
                key=lambda r: r["completion_slip_months"])
    fig, ax = plt.subplots(figsize=(8, 5.2), dpi=150)
    vals = [r["completion_slip_months"] for r in sl]
    ax.barh(range(len(sl)), vals, color=[blue if v > 0 else gray for v in vals], height=0.6)
    for i, v in enumerate(vals):
        ax.text(v + (0.4 if v >= 0 else -0.4), i, f"{v:+d}" if v else "0", va="center",
                ha="left" if v >= 0 else "right", fontsize=8, color=ink)
    ax.set_yticks(range(len(sl)), [r["project"].replace("FAASt ", "").replace("FAAST ", "").replace("FAASt- ", "").replace("FAASt - ", "").replace("- ", "")[:44] for r in sl], fontsize=8)
    ax.axvline(0, color=ink2, lw=0.8)
    ax.set_xlabel("Months added to the expected completion date, Feb. 27 to Aug. 31, 2026")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", color=grid, lw=0.8)
    ax.set_axisbelow(True)
    ax.set_title("PREPA's federally funded projects: completion dates pushed back", loc="left", color=ink, fontsize=11)
    fig.tight_layout()
    for ext in ("svg", "png"):
        fig.savefig(FIG / f"fed_prepa_slip.{ext}")
    plt.close(fig)


def causes(luma_rows: list[dict]) -> dict:
    """Group LUMA's fiscal 2026 unspent federal budget by the cause LUMA gives for each program."""
    with open(SRC / "luma_program_causes.csv", newline="") as f:
        cause = {r["program"]: r for r in csv.DictReader(f)}
    groups: dict[str, dict] = {}
    for r in luma_rows:
        c = cause.get(r["program"])
        if not c or r["unspent_musd"] <= 0:
            continue
        g = groups.setdefault(c["cause_group"], {"cause_group": c["cause_group"], "unspent_musd": 0.0, "programs": []})
        g["unspent_musd"] = round(g["unspent_musd"] + r["unspent_musd"], 1)
        g["programs"].append(r["program"])
    rows = sorted(groups.values(), key=lambda g: -g["unspent_musd"])
    for g in rows:
        g["programs"] = "; ".join(g["programs"])
    write(OUT / "luma_underspend_by_cause.csv", rows)
    gross = sum(g["unspent_musd"] for g in rows)
    out = {"cause_gross_unspent": round(gross, 1)}
    for g in rows:
        key = g["cause_group"].replace(" ", "_")
        out[f"cause_{key}"] = g["unspent_musd"]
        out[f"cause_{key}_pct"] = round(100 * g["unspent_musd"] / gross, 1)
    return out


def main() -> None:
    p_rows, p_sum = prepa()
    l_rows, l_sum = luma()
    write(OUT / "prepa_projects.csv", p_rows)
    write(OUT / "luma_programs.csv", l_rows)
    summary = {**p_sum, **l_sum, **causes(l_rows)}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    charts(p_rows, l_rows)
    for k, v in summary.items():
        print(f"{k:45s} {v:,.2f}" if isinstance(v, float) else f"{k:45s} {v}")


if __name__ == "__main__":
    main()
