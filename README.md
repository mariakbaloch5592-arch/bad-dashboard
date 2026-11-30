# BAD — Business Automation & Development
## Dashboards, Reporting & Analytics

End-to-end Streamlit dashboard recreating the shared BAD design
(May 1–16, 2024): KPI cards, revenue trend, revenue by source,
sales pipeline, sales activity, team performance and a May revenue forecast.

> **Sample data:** every figure comes from the design image shared by the
> user — Total Revenue $1,248,290, New Clients 142, Win Rate 32.6%,
> Net Profit $312,590, May forecast $2.48M vs $2.70M goal.
> These are **demo numbers, not real business accounts**.
> Replace the CSVs in `data/` with real exports to go live with real numbers.
> Daily splits inside May 1–16 were generated to sum exactly to the
> published totals (see `analysis.py`).

## Verified totals
| KPI | Value |
|---|---|
| Total Revenue (May 1–16) | $1,248,290 (+18.6% vs Apr 15–30: $1,052,430) |
| New Clients | 142 (+24.3%) |
| Open Opportunities | 238 (+12.5%) |
| Avg. Deal Value | $5,243 (+15.7%) |
| Win Rate | 32.6% |
| Net Profit | $312,590 (+22.1%) |
| Revenue by Source | Website $542,320 · Referral $318,750 · Paid Ads $209,430 · Partner $118,600 · Other $59,190 |
| Pipeline | Leads 1,248 → Qualified 842 → Proposal 496 → Negotiation 238 → Closed Won 142 |
| Sales Activity | Emails 1,842 · Calls 368 · Meetings 96 · Tasks 512 |
| May forecast | $2,480,000 — 92% of the $2,700,000 goal |

## Structure
```
bad-dashboard/
  app.py                  # Streamlit app (dark theme, sidebar nav)
  analysis.py             # recomputes all KPIs from data/
  requirements.txt
  README.md
  data/
    revenue_daily.csv
    revenue_previous_period.csv
    revenue_by_source.csv
    pipeline.csv
    sales_activity.csv
    team_performance.csv
    forecast.csv
```

## Run locally
```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python analysis.py
streamlit run app.py        # http://localhost:8501
```

## Deploy (Streamlit Cloud via GitHub)
1. Push this folder to a public GitHub repo (e.g. `bad-dashboard`).
2. Go to https://share.streamlit.io/ → New app → pick the repo, branch `main`, main file `app.py` → Deploy.
3. Share the `*.streamlit.app` link.

## Next upgrade
Connect real data: CRM export (deals/clients), accounting export
(revenue/profit) and a daily sales-activity feed, then replace the
sample CSVs — no app code change needed, the app reads `data/*.csv`.
