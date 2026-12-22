# 📊 Telecom Customer Churn Analysis – Power BI Dashboard

A complete **data-driven churn analysis dashboard** built in **Power BI** to analyze customer behavior, detect churn patterns, and identify business risks such as revenue loss, contract vulnerability, and customer tenure impact.

This dashboard highlights **why customers leave**, which segments are **high risk**, and how businesses can design **effective retention strategies**.

---

## 🚀 Project Overview

This project analyzes a telecom customer dataset to uncover key factors influencing churn.  
The Power BI dashboard visualizes customer demographics, contract types, payment patterns, internet services, and revenue metrics to help reduce churn and improve customer retention.

---

## Architecture

Data flow of the dashboard and of the repo's verification script (derived from the `.pbix`, `analysis/` and `.github/workflows/ci.yml`).

```mermaid
flowchart LR
    src["Telco customer churn data<br/>7,043 customers"] --> tbl["WA_Fn-UseC_-Telco-Customer-Churn table<br/>inside customer churn.pbix"]
    tbl --> kpi["KPI cards<br/>churn rate, customers, revenue"]
    tbl --> vis["Charts and slicers<br/>tenure group, contract, payment method,<br/>internet service, active vs churned"]
    tbl --> ver["analysis/verify_kpis.py<br/>PBIXRay reads the table"]
    ver --> res["results/verified_kpis.json"]
    res --> tst["tests/test_kpis.py"]
    tst --> ci["GitHub Actions CI<br/>pytest + saved results are current"]
```

- **Data table, KPI cards, charts and slicers**: live inside `customer churn.pbix`. The source CSV is not stored in the repo.
- **Verification**: `analysis/verify_kpis.py` recomputes the numbers from the table embedded in the `.pbix` and writes `results/verified_kpis.json`.
- **Checks**: `tests/test_kpis.py` and `.github/workflows/ci.yml` (pytest, then a diff to confirm the saved results are current).

## 📈 Key Metrics (KPIs)

| KPI | Value |
|------|--------|
| **Churn Rate** | **27%** |
| **Total Customers** | **7,043** |
| **Active Customers** | **5,174** |
| **Churned Customers** | **1,869** |
| **Total Revenue** (monthly recurring, see note below) | **$456.12K** |
| **Lost Revenue** (monthly recurring of churned customers) | **$139.13K** |

---

## 🔍 Insights Discovered

### **1️⃣ Tenure Matters**
- Customers in their **first year churn the most**.
- Long-term customers show **strong retention**.

### **2️⃣ Contract Type Risk**
- **Month-to-month** contracts have the **highest churn**.
- **One-year** and **two-year** contracts improve retention.

### **3️⃣ Payment Method Influence**
- **Electronic check** users churn significantly more.
- **Auto-pay methods** reduce churn likelihood.

### **4️⃣ Revenue Impact**
- High churn results in **major revenue leakage**.
- Early identification of at-risk customers helps prevent losses.

---

## 🛠️ Dashboard Features

✔ Interactive slicers (Gender, Contract, Tenure Group, Payment Method, Internet Service)  
✔ Churn by Tenure Group visualization  
✔ Payment Method vs Churn comparison  
✔ Contract Type & Churn analysis  
✔ Active vs Churned Customer Trend  
✔ Revenue comparison (Active vs Churned)  
✔ Fully dynamic KPI cards based on filters  

---

## ✅ Verified numbers

Every figure above was recomputed from the data stored inside `customer churn.pbix` (no Power BI needed): `python analysis/verify_kpis.py`, results in `results/verified_kpis.json`, checked by `pytest` and CI. The dataset is the public IBM Telco Customer Churn table (7,043 customers).

- The KPI cards match exactly: 7,043 customers, 5,174 active, 1,869 churned (26.54%, shown rounded as 27%).
- **"Total Revenue" is the sum of `MonthlyCharges`**: one month of recurring charges, not revenue earned to date. So the $139.13K "lost revenue" is **monthly**: the churned customers were paying 30.5% of the monthly total, about **$1.67M a year** if it kept recurring (12 x $139.13K).
- Churn rate by group, as the insights claim: first-year customers **47.4%** vs 4-6 years **9.5%**; month-to-month **42.7%** vs two-year **2.8%**; electronic check **45.3%** vs automatic bank transfer 16.7% and credit card 15.2%.
- Two things the dashboard shows but the insights don't say: **fiber optic customers churn at 41.9%** (DSL 19.0%, no internet 7.4%), and **senior citizens at 41.7%** (others 23.6%). Gender makes no difference (26.9% vs 26.2%).
- These are associations in one snapshot, not causes: for example, month-to-month customers are also newer and more often on electronic check.
