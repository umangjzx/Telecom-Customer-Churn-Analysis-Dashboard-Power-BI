import pytest

pytest.importorskip("pbixray")
from analysis import verify_kpis as v  # noqa: E402


@pytest.fixture(scope="module")
def df():
    return v.load()


def test_kpis_match_the_readme_cards(df):
    k = v.kpis(df)
    assert (k["total_customers"], k["active_customers"], k["churned_customers"]) == (7043, 5174, 1869)
    assert round(k["churn_rate_pct"]) == 27
    assert round(k["monthly_recurring_revenue"] / 1000, 2) == 456.12
    assert round(k["monthly_revenue_of_churned"] / 1000, 2) == 139.13


def test_counts_are_consistent(df):
    k = v.kpis(df)
    assert k["active_customers"] + k["churned_customers"] == k["total_customers"]
    for col, groups in v.insights(df).items():
        assert sum(g["customers"] for g in groups.values()) == len(df), col


def test_readme_insights_hold_in_the_data(df):
    i = v.insights(df)
    t = {k: g["churn_pct"] for k, g in i["Tenure Group"].items()}
    assert t["0-1 year"] == max(t.values()) and t["4-6 years"] == min(t.values())
    c = {k: g["churn_pct"] for k, g in i["Contract"].items()}
    assert c["Month-to-month"] == max(c.values()) and c["Two year"] == min(c.values())
    p = {k: g["churn_pct"] for k, g in i["PaymentMethod"].items()}
    assert p["Electronic check"] == max(p.values())
    assert max(p["Bank transfer (automatic)"], p["Credit card (automatic)"]) < 0.5 * p["Electronic check"]
