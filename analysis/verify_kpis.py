"""Recompute every number on the dashboard from the data stored inside customer churn.pbix (no Power BI needed).

    pip install -r requirements-analysis.txt
    python analysis/verify_kpis.py        # prints a summary and writes results/verified_kpis.json
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
from pbixray import PBIXRay

ROOT = Path(__file__).resolve().parents[1]
PBIX = ROOT / "customer churn.pbix"
TABLE = "WA_Fn-UseC_-Telco-Customer-Churn"


def load(path: Path = PBIX) -> pd.DataFrame:
    return PBIXRay(str(path)).get_table(TABLE)


def churn_pct(df: pd.DataFrame, by: str) -> dict:
    g = df.groupby(by)["Churn"].agg(customers="size", churned=lambda s: int((s == "Yes").sum()))
    g["churn_pct"] = (100 * g["churned"] / g["customers"]).round(1)
    return {str(k): {"customers": int(v["customers"]), "churn_pct": float(v["churn_pct"])} for k, v in g.iterrows()}


def kpis(df: pd.DataFrame) -> dict:
    churned = df["Churn"] == "Yes"
    mc = pd.to_numeric(df["MonthlyCharges"])
    return {
        "total_customers": int(len(df)), "active_customers": int((~churned).sum()), "churned_customers": int(churned.sum()),
        "churn_rate_pct": round(100 * churned.mean(), 2),
        # the dashboard's "Total Revenue" is SUM(MonthlyCharges): one month of recurring charges, not revenue earned to date
        "monthly_recurring_revenue": round(float(mc.sum()), 2), "monthly_revenue_of_churned": round(float(mc[churned].sum()), 2),
        "share_of_monthly_revenue_lost_pct": round(100 * float(mc[churned].sum() / mc.sum()), 1),
        "annualised_lost_revenue": round(12 * float(mc[churned].sum()), 0),
    }


def insights(df: pd.DataFrame) -> dict:
    return {c: churn_pct(df, c) for c in ["Tenure Group", "Contract", "PaymentMethod", "InternetService", "SeniorCitizen", "gender"]}


def run() -> dict:
    df = load()
    return {"rows": int(len(df)), "kpis": kpis(df), "churn_pct_by": insights(df)}


if __name__ == "__main__":
    r = run()
    with open(ROOT / "results" / "verified_kpis.json", "w", encoding="utf-8", newline="\n") as f:  # LF on every OS, so CI can diff it
        f.write(json.dumps(r, indent=2) + "\n")
    print(json.dumps(r["kpis"], indent=2))
    for k, v in r["churn_pct_by"].items():
        print(k, {a: b["churn_pct"] for a, b in v.items()})
