#!/usr/bin/env python3
"""
Real-Invoice SME / B2B Multilateral Clearing Benchmark (ker(D) in Z)
====================================================================
Uses real invoice amounts (exact integer cents) and supplier counterparties
from Kaggle `findi360/accounts-payable-dataset-power-bi-excel`
(FactSupplierInvoices.csv, 3,279 invoices, 108 suppliers).

Tests 3 honest mixed-graph regimes (unequal real invoice amounts):
  - Scenario A: 15% cyclic / 85% open bilateral invoices
  - Scenario B: 40% cyclic / 60% open bilateral invoices
  - Scenario C: 70% cyclic / 30% open bilateral invoices
Also sends a 500-invoice batch live to https://blockchaindorada.onrender.com.
"""

from __future__ import annotations

import csv
import json
import os
import random
import sys
import time
import urllib.request

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from dorada_store import DoradaStore


def load_kaggle_invoices(csv_path: str):
    amounts_cents = []
    suppliers = set()
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            amt_cents = int(round(float(row["Amount"]) * 100))
            if amt_cents > 0:
                amounts_cents.append(amt_cents)
                suppliers.add(row["SupplierCode"])
    return sorted(suppliers), amounts_cents


def build_mixed_obligations(suppliers, amounts_cents, total_obligations: int, cyclic_ratio: float, seed: int = 42):
    rng = random.Random(seed)
    n_cyclic_edges = int(total_obligations * cyclic_ratio)
    n_open_edges = total_obligations - n_cyclic_edges
    obs = []
    idx = 0

    # Add 3-hop and 2-hop cycles using REAL unequal invoice amounts
    while len(obs) < n_cyclic_edges:
        if len(obs) + 3 <= n_cyclic_edges and rng.random() < 0.7:
            a, b, c = rng.sample(suppliers, 3)
            obs.append({"sender": a, "receiver": b, "amount": amounts_cents[idx % len(amounts_cents)]})
            obs.append({"sender": b, "receiver": c, "amount": amounts_cents[(idx + 1) % len(amounts_cents)]})
            obs.append({"sender": c, "receiver": a, "amount": amounts_cents[(idx + 2) % len(amounts_cents)]})
            idx += 3
        else:
            a, b = rng.sample(suppliers, 2)
            obs.append({"sender": a, "receiver": b, "amount": amounts_cents[idx % len(amounts_cents)]})
            obs.append({"sender": b, "receiver": a, "amount": amounts_cents[(idx + 1) % len(amounts_cents)]})
            idx += 2

    # Add open (acyclic / asymmetric) supplier invoices
    for _ in range(n_open_edges):
        u = rng.choice(suppliers)
        v = f"RETAIL_BUYER_{rng.randint(1, 15)}"
        obs.append({"sender": v, "receiver": u, "amount": amounts_cents[idx % len(amounts_cents)]})
        idx += 1

    return obs[:total_obligations]


def main() -> None:
    csv_path = os.path.join(ROOT, "data", "kaggle_ap", "FactSupplierInvoices.csv")
    suppliers, amounts_cents = load_kaggle_invoices(csv_path)
    store = DoradaStore(use_supabase=False)

    scenarios = [
        ("A: 15% Ciclos (Empresas Aisladas)", 0.15, 101),
        ("B: 40% Ciclos (Cadena PyME Regional)", 0.40, 202),
        ("C: 70% Ciclos (Camara PyME Acoplada)", 0.70, 303),
    ]

    results = []
    for label, ratio, seed in scenarios:
        obs = build_mixed_obligations(suppliers, amounts_cents, total_obligations=1000, cyclic_ratio=ratio, seed=seed)
        t0 = time.perf_counter()
        res = store.solve_and_settle_clearing_batch(obs, settle_on_chain=False)
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        results.append({
            "scenario": label,
            "cyclic_ratio": ratio,
            "obligations": len(obs),
            "gross_before_usd": round(res["gross_before"] / 100.0, 2),
            "gross_after_usd": round(res["gross_after"] / 100.0, 2),
            "liquidity_saved_usd": round(res["liquidity_saved"] / 100.0, 2),
            "liquidity_saved_pct": res["liquidity_saved_pct"],
            "cycles_cancelled": res["cycles_cancelled"],
            "pacioli_preserved": res["pacioli_net_invariant_preserved"],
            "elapsed_ms": elapsed_ms,
        })

    # Live Render test with 500 real-amount mixed obligations (Scenario B)
    live_obs = build_mixed_obligations(suppliers, amounts_cents, total_obligations=500, cyclic_ratio=0.40, seed=777)
    req = urllib.request.Request(
        "https://blockchaindorada.onrender.com/api/v1/testnet/clearing/batch",
        data=json.dumps({"obligations": live_obs, "settle_on_chain": False}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        live_res = json.loads(resp.read().decode("utf-8"))

    # Generate Chart
    fig, ax = plt.subplots(figsize=(10, 5), dpi=150)
    fig.patch.set_facecolor("#0f141d")
    ax.set_facecolor("#151c28")
    labels = [r["scenario"].split("(")[0].strip() for r in results]
    before_m = [r["gross_before_usd"] / 1e6 for r in results]
    after_m = [r["gross_after_usd"] / 1e6 for r in results]
    x = range(len(labels))
    w = 0.35
    b1 = ax.bar([i - w / 2 for i in x], before_m, width=w, color="#f85149", label="Liquidez Bruta Requerida (Sin Clearing)")
    b2 = ax.bar([i + w / 2 for i in x], after_m, width=w, color="#3fb950", label="Liquidez Residual (Con ker(D))")
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels, color="#e6edf3", fontsize=9)
    ax.tick_params(colors="#c9d1d9")
    ax.set_ylabel("Millones USD (Centavos Exactos Kaggle AP)", color="#c9d1d9")
    ax.set_title("Clearing Multilateral ker(D) sobre 1,000 Facturas Reales (Kaggle findi360)", color="#f5b942", fontweight="bold")
    ax.legend(facecolor="#0f141d", labelcolor="#e6edf3")
    for idx, r in enumerate(results):
        ax.text(idx + w / 2, after_m[idx] + 0.5, f"-{r['liquidity_saved_pct']}%", ha="center", color="#3fb950", fontweight="bold", fontsize=9)
    for sp in ax.spines.values():
        sp.set_color("#2b3648")
    plt.tight_layout()
    chart_path = os.path.join(ROOT, "reports", "charts", "kaggle_sme_clearing_benchmark.png")
    plt.savefig(chart_path, facecolor=fig.get_facecolor())
    plt.close(fig)

    report = {
        "dataset": "findi360/accounts-payable-dataset-power-bi-excel (FactSupplierInvoices.csv)",
        "real_invoices_loaded": len(amounts_cents),
        "unique_suppliers": len(suppliers),
        "scenarios": results,
        "live_render_500_invoices_test": {
            "gross_before_usd": round(live_res["gross_before"] / 100.0, 2),
            "gross_after_usd": round(live_res["gross_after"] / 100.0, 2),
            "liquidity_saved_pct": live_res["liquidity_saved_pct"],
            "cycles_cancelled": live_res["cycles_cancelled"],
            "pacioli_net_invariant_preserved": live_res["pacioli_net_invariant_preserved"],
        },
        "chart_path": chart_path,
    }
    rep_path = os.path.join(ROOT, "reports", "kaggle_sme_clearing_report.json")
    with open(rep_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
