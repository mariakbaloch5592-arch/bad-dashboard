"""BAD — Business Automation & Development: Dashboards, Reporting & Analytics.

Streamlit app recreating the shared design (May 1-16, 2024).
IMPORTANT: all figures are SAMPLE / DEMO data taken from that design image,
not real business accounts. Replace data/*.csv with real exports to go live
with real numbers.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="BAD — Dashboards, Reporting & Analytics", page_icon="📊", layout="wide")

# --- Dark theme (matches the design) ---
st.markdown("""
<style>
.stApp { background-color: #0b0e1a; color: #e8eaf2; }
section[data-testid="stSidebar"] { background-color: #0f1226; }
section[data-testid="stSidebar"] * { color: #c9cde0; }
div[data-testid="stMetric"] { background-color: #151936; border: 1px solid #262b4d; border-radius: 12px; padding: 12px; }
div[data-testid="stMetric"] label { color: #9aa0c3; }
div[data-testid="stMetric"] div[data-testid="stMetricValue"] { color: #ffffff; }
h1, h2, h3 { color: #ffffff; }
.stCaption, small { color: #9aa0c3; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load():
    d = {}
    for name in ["revenue_daily", "revenue_previous_period", "revenue_by_source",
                 "pipeline", "sales_activity", "team_performance", "forecast"]:
        d[name] = pd.read_csv(f"data/{name}.csv", parse_dates=["Date"] if "Date" in open(f"data/{name}.csv").readline() else None)
    return d

data = load()
rev = data["revenue_daily"]
prev = data["revenue_previous_period"]

# Sidebar — like the design
st.sidebar.markdown("## BAD")
st.sidebar.caption("Business Automation & Development")
page = st.sidebar.radio("Navigate", ["Overview", "Forecasting", "Team Performance", "Sales", "Data Explorer"],
                        index=0, label_visibility="collapsed")
st.sidebar.markdown("---")
st.sidebar.markdown("**Data Status**")
st.sidebar.success("● All systems connected")
st.sidebar.caption("Last updated: 2 min ago  •  Sample data: May 1–16, 2024")
st.sidebar.markdown("---")
st.sidebar.caption("🔔 Alerts (3)  •  ⚙️ Settings")

def kpi(label, value, delta):
    st.metric(label, value, delta)

if page == "Overview":
    st.title("Dashboards, Reporting & Analytics")
    st.caption("Real-time insights to drive smarter decisions.  •  May 1 – May 16, 2024  •  Compare to: Apr 15 – Apr 30, 2024")

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    c1.metric("Total Revenue", "$1,248,290", "+18.6%")
    c2.metric("New Clients", "142", "+24.3%")
    c3.metric("Open Opportunities", "238", "+12.5%")
    c4.metric("Avg. Deal Value", "$5,243", "+15.7%")
    c5.metric("Win Rate", "32.6%", "+6.4%")
    c6.metric("Net Profit", "$312,590", "+22.1%")

    left, right = st.columns([2, 1])
    with left:
        st.subheader("Revenue Over Time")
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=rev["Date"], y=rev["CumulativeRevenue"], mode="lines+markers",
                                 name="This Period", line=dict(color="#7c5cff", width=3)))
        fig.add_trace(go.Scatter(x=prev["Date"], y=prev["CumulativeRevenue"], mode="lines",
                                 name="Previous Period", line=dict(color="#8a8fa8", dash="dash")))
        fig.update_layout(template="plotly_dark", paper_bgcolor="#151936", plot_bgcolor="#151936",
                          height=340, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation="h"))
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Total Revenue $1,248,290  •  Previous Period $1,052,430  •  Difference $195,860")
    with right:
        st.subheader("Revenue by Source")
        src = data["revenue_by_source"]
        fig = px.pie(src, values="Revenue", names="Source", hole=0.55,
                     color_discrete_sequence=px.colors.qualitative.Plotly)
        fig.update_layout(template="plotly_dark", paper_bgcolor="#151936", height=340,
                          margin=dict(l=10, r=10, t=10, b=10))
        fig.update_traces(textinfo="none")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(src.assign(Revenue=src["Revenue"].map(lambda x: f"${x:,.0f}")),
                     hide_index=True, use_container_width=True)

    l2, m2, r2 = st.columns(3)
    with l2:
        st.subheader("Pipeline by Stage")
        pipe = data["pipeline"]
        fig = px.bar(pipe, x="Count", y="Stage", orientation="h",
                     color="Stage", color_discrete_sequence=px.colors.sequential.Plasma)
        fig.update_layout(template="plotly_dark", paper_bgcolor="#151936", height=300,
                          margin=dict(l=10, r=10, t=10, b=10), showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(pipe, hide_index=True, use_container_width=True)
    with m2:
        st.subheader("Sales Activity")
        act = data["sales_activity"]
        st.write(f"Emails Sent **1,842** (+22.4%)  •  Calls **368** (+8.7%)")
        st.write(f"Meetings Booked **96** (+17.3%)  •  Tasks Completed **512** (+14.8%)")
        melted = act.melt(id_vars="Date", value_vars=["Emails", "Calls", "Meetings", "Tasks"],
                          var_name="Activity", value_name="Count")
        fig = px.bar(melted, x="Date", y="Count", color="Activity", barmode="group")
        fig.update_layout(template="plotly_dark", paper_bgcolor="#151936", height=260,
                          margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, use_container_width=True)
    with r2:
        st.subheader("Top Performing Team Members")
        team = data["team_performance"].sort_values("Revenue", ascending=False)
        st.dataframe(team.assign(Revenue=team["Revenue"].map(lambda x: f"${x:,.0f}")),
                     hide_index=True, use_container_width=True)

    st.subheader("Revenue Forecast")
    fc = data["forecast"]
    st.metric("Predicted Revenue (May)", "$2.48M", "+16.2%")
    st.progress(0.92, text="Projected vs Goal: 92%  •  Monthly Goal: $2.70M")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=rev["Date"], y=rev["CumulativeRevenue"], mode="lines", name="Actual",
                             line=dict(color="#7c5cff", width=3)))
    fig.add_trace(go.Scatter(x=fc["Date"], y=fc["CumulativeForecast"], mode="lines", name="Projected",
                             line=dict(color="#7c5cff", width=3, dash="dash")))
    fig.add_hline(y=2700000, line_dash="dot", line_color="#8a8fa8", annotation_text="Goal $2.70M")
    fig.update_layout(template="plotly_dark", paper_bgcolor="#151936", height=300,
                      margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)
    st.info("**Insight:** Revenue is trending above the previous period (+18.6%). At the current pace May is projected at $2.48M — 92% of the $2.70M goal, a $220,000 shortfall to close.")

elif page == "Forecasting":
    st.title("Forecasting")
    st.caption("May 2024 projection, built from the May 1–16 trend in data/forecast.csv")
    fc = data["forecast"]
    st.metric("Predicted Revenue (May)", "$2,480,000", "+16.2% vs April pace")
    st.metric("Monthly Goal", "$2,700,000")
    st.metric("Projected vs Goal", "92%")
    st.dataframe(fc.assign(ForecastRevenue=fc["ForecastRevenue"].map(lambda x: f"${x:,.0f}"),
                           CumulativeForecast=fc["CumulativeForecast"].map(lambda x: f"${x:,.0f}")),
                 hide_index=True, use_container_width=True)
    st.download_button("Download forecast CSV", fc.to_csv(index=False).encode(), "forecast.csv", "text/csv")

elif page == "Team Performance":
    st.title("Team Performance")
    team = data["team_performance"].sort_values("Revenue", ascending=False)
    fig = px.bar(team, x="Revenue", y="Member", orientation="h", color="Revenue",
                 color_continuous_scale="Plasma")
    fig.update_layout(template="plotly_dark", paper_bgcolor="#151936", height=350)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(team, hide_index=True, use_container_width=True)

elif page == "Sales":
    st.title("Sales")
    st.subheader("Pipeline by Stage")
    st.dataframe(data["pipeline"], hide_index=True, use_container_width=True)
    st.subheader("Sales Activity (May 1–16)")
    st.dataframe(data["sales_activity"], hide_index=True, use_container_width=True)

else:  # Data Explorer
    st.title("Data Explorer")
    st.caption("All source files live in data/ — replace them with real exports to go live with real numbers.")
    for name, df in data.items():
        st.subheader(name)
        st.dataframe(df.head(20), use_container_width=True)
        st.download_button(f"Download {name}.csv", df.to_csv(index=False).encode(),
                           f"{name}.csv", "text/csv", key=name)

st.caption("Sample / demo data from the shared BAD design image (May 1–16, 2024). Not real business accounts.")
