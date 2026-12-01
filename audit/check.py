#!/usr/bin/env python3
"""Audit check: every number and every link in an audited document must be
covered by a row in audit/claims.csv, and every calculation must reproduce.

Usage:
    python3 audit/check.py            # coverage and schema check (CI runs this)
    python3 audit/check.py --strict   # also fail on any claim not yet verified
    python3 audit/check.py --report   # print the open claims and their fixes

Rules the check enforces:
1. Every row has the required fields and a known status and source kind.
2. Every number written with digits in an audited document appears in the
   "numbers" field of some row for that document.
3. Every link in an audited document appears in the "doc_urls" field of some
   row for that document.
4. Every row with a "calc" expression reproduces its "expected" value within
   0.5%.
5. With --strict, every row must be "verified" or "verified_caveat".

Numbers spelled out in words ("cinco a cuatro", "siete años") cannot be found
by a script. They still need a row, and a reviewer has to check them by eye.
"""

from __future__ import annotations

import argparse
import ast
import csv
import operator
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "audit" / "claims.csv"

REQUIRED = ["id", "doc", "claim", "status", "source_kind", "best_source", "checked_on"]
STATUSES = {
    "verified": "Matches the source; nothing to change.",
    "verified_caveat": "True, but the text or citation should carry the caveat in the fix column.",
    "partial": "Partly true or worded too strongly; the fix column says how to correct it.",
    "unverified": "Not yet checked against a source we have read.",
    "wrong": "Contradicted by the source; must be removed or corrected.",
    "assumption": "A model assumption, labeled as one, with the anchor it rests on.",
}
PUBLISHABLE = {"verified", "verified_caveat", "assumption"}
KINDS = {"primary", "secondary", "own_calc", "opinion", "assumption"}
BEGIN, END = "<!-- model:begin -->", "<!-- model:end -->"

LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")
BARE_URL_RE = re.compile(r"(?<!\()https?://[^\s)>\]]+")
NUM_RE = re.compile(r"\d[\d,]*(?:\.\d+)?")

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg}


def safe_eval(expr: str) -> float:
    """Evaluate arithmetic only: numbers, + - * / ** and parentheses."""
    def ev(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](ev(node.operand))
        raise ValueError(f"not allowed in calc: {ast.dump(node)}")
    return ev(ast.parse(expr, mode="eval"))


def split(field: str) -> list[str]:
    return [x.strip() for x in (field or "").split(";") if x.strip()]


def norm_num(tok: str) -> str:
    return tok.replace(",", "").rstrip(".")


def doc_tokens(text: str) -> tuple[dict[str, list[int]], dict[str, list[int]]]:
    """Return {number: [line numbers]} and {url: [line numbers]} for a document."""
    nums: dict[str, list[int]] = defaultdict(list)
    urls: dict[str, list[int]] = defaultdict(list)
    for i, line in enumerate(text.splitlines(), start=1):
        for u in LINK_RE.findall(line):
            urls[u].append(i)
        stripped = LINK_RE.sub("]", line)
        for u in BARE_URL_RE.findall(stripped):
            urls[u].append(i)
        stripped = BARE_URL_RE.sub(" ", stripped)
        for tok in NUM_RE.findall(stripped):
            nums[norm_num(tok)].append(i)
    return nums, urls


def check_model(rows_by_id: dict[str, dict], errors: list[str]) -> str | None:
    """Every model input must match its ledger row. Returns the model's report text."""
    sys.path.insert(0, str(ROOT / "model"))
    try:
        import trust_cost_model as model  # noqa: PLC0415
    except ImportError as exc:
        errors.append(f"model: could not import: {exc}")
        return None
    for key, (value, lid) in model.INPUTS.items():
        row = rows_by_id.get(lid)
        if row is None:
            errors.append(f"model input {key}: ledger row {lid} not found")
            continue
        allowed = [float(x) for x in split(row.get("expected", ""))]
        if not any(abs(value - a) <= 1e-9 * max(1.0, abs(a)) for a in allowed):
            errors.append(f"model input {key} = {value} does not match {lid} expected {row.get('expected')}")
    return model.report()


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--strict", action="store_true", help="fail on any claim not verified")
    p.add_argument("--report", action="store_true", help="list open claims with their fixes")
    p.add_argument("--doc", help="limit --strict to claims in this document (path as in the ledger)")
    args = p.parse_args()

    with LEDGER.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    errors: list[str] = []
    seen: set[str] = set()
    by_doc: dict[str, list[dict]] = defaultdict(list)

    for r in rows:
        rid = r.get("id", "?")
        for col in REQUIRED:
            if not (r.get(col) or "").strip():
                errors.append(f"{rid}: missing {col}")
        if rid in seen:
            errors.append(f"{rid}: duplicate id")
        seen.add(rid)
        if r["status"] not in STATUSES:
            errors.append(f"{rid}: unknown status '{r['status']}'")
        if r["source_kind"] not in KINDS:
            errors.append(f"{rid}: unknown source_kind '{r['source_kind']}'")
        if r["status"] in {"verified_caveat", "partial", "wrong"} and not r.get("fix", "").strip():
            errors.append(f"{rid}: status {r['status']} needs a fix note")
        if r.get("calc", "").strip():
            try:
                got = safe_eval(r["calc"])
                want = float(split(r["expected"])[0])
            except (ValueError, SyntaxError, KeyError, TypeError) as exc:
                errors.append(f"{rid}: calc could not run: {exc}")
            else:
                if want == 0 or abs(got - want) / abs(want) > 0.005:
                    errors.append(f"{rid}: calc gives {got:,.4f}, ledger says {want:,.4f}")
        by_doc[r["doc"]].append(r)

    model_text = check_model({r["id"]: r for r in rows}, errors)

    for doc, drows in by_doc.items():
        path = ROOT / doc
        if not path.exists():
            errors.append(f"{doc}: file not found")
            continue
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        if BEGIN in text:
            head, rest = text.split(BEGIN, 1)
            block, tail = rest.split(END, 1)
            if model_text is not None and block.strip() != model_text.strip():
                errors.append(f"{doc}: model tables are stale; rerun python3 model/trust_cost_model.py and paste")
            text = head + "\n" * block.count("\n") + tail
        nums, urls = doc_tokens(text)
        covered_nums = {norm_num(n) for r in drows for n in split(r.get("numbers", ""))}
        covered_urls = {u for r in drows for u in split(r.get("doc_urls", ""))}
        for n, lines in sorted(nums.items()):
            if n not in covered_nums:
                errors.append(f"{doc}: number {n} on line(s) {lines} has no ledger row")
        for u, lines in sorted(urls.items()):
            if u not in covered_urls:
                errors.append(f"{doc}: link on line(s) {lines} has no ledger row: {u}")
        for r in drows:
            for n in split(r.get("numbers", "")):
                if norm_num(n) not in nums:
                    errors.append(f"{r['id']}: number {n} is in the ledger but no longer in {doc}")

    counts: dict[str, int] = defaultdict(int)
    for r in rows:
        counts[r["status"]] += 1
    print(f"{len(rows)} claims across {len(by_doc)} document(s).")
    for s in STATUSES:
        print(f"  {s:<16} {counts.get(s, 0)}")

    open_rows = [r for r in rows if r["status"] not in PUBLISHABLE]
    if args.report:
        caveats = [r for r in rows if r["status"] == "verified_caveat"]
        for title, group in (("Open claims", open_rows), ("Caveats to carry", caveats)):
            print(f"\n{title}:")
            for r in group:
                print(f"  {r['id']} [{r['status']}] {r['claim']}\n      fix: {r.get('fix') or '-'}")

    if args.strict:
        for r in open_rows:
            if args.doc and r["doc"] != args.doc:
                continue
            errors.append(f"{r['id']}: status {r['status']} is not publishable")

    if errors:
        print("\nFAILED:")
        for e in errors:
            print(f"  {e}")
        return 1
    print("\nOK: every number and link is covered" + (" and every claim is verified." if args.strict else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
