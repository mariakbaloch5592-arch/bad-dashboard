"""BAD dashboard — end-to-end analysis (recomputes every KPI in app.py)."""
import pandas as pd

rev = pd.read_csv("data/revenue_daily.csv", parse_dates=["Date"])
prev = pd.read_csv("data/revenue_previous_period.csv", parse_dates=["Date"])
src = pd.read_csv("data/revenue_by_source.csv")
pipe = pd.read_csv("data/pipeline.csv")
team = pd.read_csv("data/team_performance.csv")
fc = pd.read_csv("data/forecast.csv", parse_dates=["Date"])

total = rev["Revenue"].sum()
prev_total = prev["Revenue"].sum()
print(f"Total Revenue (May 1-16): ${total:,.0f}")
print(f"Previous Period (Apr 15-30): ${prev_total:,.0f}")
print(f"Growth: {(total/prev_total-1)*100:.1f}%  Difference: ${total-prev_total:,.0f}")
print(f"Revenue by source sums to: ${src['Revenue'].sum():,.0f}")
print(f"Win rate check: Closed Won {pipe.loc[pipe.Stage=='Closed Won','Count'].iloc[0]} / Leads {pipe.loc[pipe.Stage=='Leads','Count'].iloc[0]}")
print(f"Top team member: {team.sort_values('Revenue', ascending=False).iloc[0]['Member']}")
print(f"May forecast total: ${total + fc['ForecastRevenue'].sum():,.0f} vs goal $2,700,000 "
      f"({(total + fc['ForecastRevenue'].sum())/2700000*100:.0f}% of goal)")
