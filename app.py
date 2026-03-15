import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from cx_data import df_calls, df_agents, df_churn
from cx_engine import predict_churn_risk, analyze_sales_conversion

# ── Page Config ────────────────────────────────────────────────────
st.set_page_config(
    page_title="CX Command Center | Kareem Elshafey",
    page_icon="🏢",
    layout="wide",
)

# ── Premium Dark Corporate Styling ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
    background-color: #0B132B;
    color: #E5E7EB;
}

.stApp { background: linear-gradient(160deg, #0B132B 0%, #1C2541 100%); }
.stSidebar { background-color: #070B19 !important; border-right: 1px solid rgba(255,255,255,0.05); }

.card {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    padding: 24px;
    margin-bottom: 20px;
    backdrop-filter: blur(10px);
}

.metric-label {
    font-size: 0.85rem;
    color: #9CA3AF;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 8px;
}

.metric-value {
    font-size: 2.5rem;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 1.1;
}

.metric-trend-up { color: #10B981; font-size: 0.85rem; font-weight: 700; }
.metric-trend-down { color: #EF4444; font-size: 0.85rem; font-weight: 700; }

.pill {
    display: inline-block;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
}
.pill-blue { background: rgba(59, 130, 246, 0.15); color: #60A5FA; border: 1px solid #3B82F6; }
.pill-green { background: rgba(16, 185, 129, 0.15); color: #34D399; border: 1px solid #10B981; }
.pill-red { background: rgba(239, 68, 68, 0.15); color: #F87171; border: 1px solid #EF4444; }

h1, h2, h3 { font-weight: 800 !important; color: #FFFFFF !important; }
hr { border-color: rgba(255,255,255,0.08); }
</style>
""", unsafe_allow_html=True)

# ── Sidebar Navigation ──────────────────────────────────────────────
st.sidebar.markdown("""
<div style="padding: 10px 0 25px 0; border-bottom: 1px solid #E5E7EB; margin-bottom: 20px;">
    <div style="font-size: 2.5rem; margin-bottom: 5px;">🏢</div>
    <div style="font-size: 1.25rem; font-weight: 800; color: #111827; letter-spacing: -0.5px;">CX COMMAND CENTER</div>
    <div style="font-size: 0.75rem; color: #6B7280; font-weight: 500;">ENTERPRISE INTELLIGENCE</div>
</div>
""", unsafe_allow_html=True)

nav = st.sidebar.radio("Navigation", [
    "📈 Executive Overview",
    "📞 Operations & Abandonment",
    "💰 Revenue & Agent Leaderboard",
    "🚨 Churn Prediction Engine"
])

st.sidebar.markdown("""
<div style="margin-top: 40px; padding: 16px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px;">
    <div style="font-size: 0.75rem; color: #9CA3AF; text-transform: uppercase; font-weight: 700; margin-bottom: 8px;">Managed By</div>
    <div style="font-weight: 800; color: #FFFFFF;">Kareem Elshafey</div>
    <div style="font-size: 0.85rem; color: #60A5FA;">Operations Data Analyst</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# 📈 EXECUTIVE OVERVIEW
# ─────────────────────────────────────────────────────────────────
if nav == "📈 Executive Overview":
    st.markdown("<h1>📈 Executive Performance Overview</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#6B7280; font-size:1.1rem; margin-bottom:30px;'>30-Day Snapshot of Support Operations, Revenue, and Customer Health.</p>", unsafe_allow_html=True)
    
    # Calculate Top KPIs
    total_calls = df_calls["Incoming Calls"].sum()
    abandoned_calls = df_calls["Calls Abandoned"].sum()
    abandonment_rate = (abandoned_calls / total_calls) * 100
    
    sales_data = analyze_sales_conversion(df_agents)
    total_revenue = sales_data["total_revenue"]
    
    avg_csat = df_agents["CSAT"].mean()
    
    # 4-Column KPI Layout
    c1, c2, c3, c4 = st.columns(4)
    
    with c1:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">Total Incoming Calls</div>
            <div class="metric-value">{total_calls:,}</div>
            <div style="margin-top:8px;"><span class="metric-trend-up">↑ 12%</span> <span style="color:#9CA3AF; font-size:0.8rem;">vs last month</span></div>
        </div>
        """, unsafe_allow_html=True)
        
    with c2:
        abad_color = "#EF4444" if abandonment_rate > 10 else "#10B981"
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">Abandonment Rate</div>
            <div class="metric-value" style="color:{abad_color};">{abandonment_rate:.1f}%</div>
            <div style="margin-top:8px;"><span class="metric-trend-down">↓ 1.2%</span> <span style="color:#9CA3AF; font-size:0.8rem;">vs last month</span></div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label">Support-Driven Revenue</div>
            <div class="metric-value" style="color:#60A5FA;">${total_revenue:,.0f}</div>
            <div style="margin-top:8px;"><span class="metric-trend-up">↑ 5.4%</span> <span style="color:#9CA3AF; font-size:0.8rem;">vs last month</span></div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div class="card">
            <div class="metric-label" title="Customer Satisfaction Score (out of 5)">Average CSAT (out of 5) ⓘ</div>
            <div class="metric-value">{avg_csat:.2f}</div>
            <div style="margin-top:8px;"><span class="metric-trend-up">↑ 0.1</span> <span style="color:#9CA3AF; font-size:0.8rem;">vs last month</span></div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 📊 30-Day Call Volume Trend")
    
    # Group by Date
    daily_calls = df_calls.groupby("Date").agg({"Incoming Calls": "sum", "Calls Abandoned": "sum"}).reset_index()
    
    fig = px.area(daily_calls, x="Date", y=["Calls Abandoned", "Incoming Calls"],
                  color_discrete_map={"Incoming Calls": "rgba(96, 165, 250, 0.2)", "Calls Abandoned": "rgba(239, 68, 68, 0.2)"},
                  labels={"value": "Total Calls", "variable": "Call Type"})
    
    # Customize traces
    fig.data[0].line.color = "#EF4444" # Abandoned outline
    fig.data[1].line.color = "#60A5FA" # Incoming outline
    
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=20, l=40, r=40, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color="#E5E7EB")),
        xaxis_title="",
        yaxis_title="Volume",
        font=dict(family="Space Grotesk", color="#9CA3AF")
    )
    fig.update_xaxes(showgrid=False, tickfont=dict(color="#9CA3AF"))
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.05)", tickfont=dict(color="#9CA3AF"))
    st.plotly_chart(fig, use_container_width=True)

# ─────────────────────────────────────────────────────────────────
# 📞 OPERATIONS & ABANDONMENT
# ─────────────────────────────────────────────────────────────────
elif nav == "📞 Operations & Abandonment":
    st.markdown("<h1>📞 Call Center Operations Data</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#6B7280; font-size:1.1rem; margin-bottom:30px;'>Identify bottlenecks by tracking hourly wait times and call abandonment.</p>", unsafe_allow_html=True)
    
    st.info("💡 **Manager Insight:** Customers usually hang up (abandon) when Wait Times exceed 60 seconds. Look at the peak hours below to see when your team is most overwhelmed.")

    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("<div class='card'><h3>⏱️ Average Wait Time by Hour of Day</h3></div>", unsafe_allow_html=True)
        # Average wait time purely by hour
        hourly_wait = df_calls.groupby("Hour")["Wait Time (sec)"].mean().reset_index()
        
        fig = px.bar(hourly_wait, x="Hour", y="Wait Time (sec)", 
                     color="Wait Time (sec)", color_continuous_scale="Reds",
                     labels={"Wait Time (sec)": "Avg Wait (s)"})
        fig.update_layout(
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", margin=dict(t=10, l=10, r=10, b=20),
            font=dict(family="Space Grotesk", color="#9CA3AF"), coloraxis_showscale=False
        )
        fig.update_xaxes(showgrid=False, tickfont=dict(color="#9CA3AF"))
        fig.update_yaxes(gridcolor="rgba(255,255,255,0.05)", tickfont=dict(color="#9CA3AF"))
        # Add a baseline threshold line
        fig.add_hline(y=60, line_dash="dash", line_color="#EF4444", annotation_text="Danger Zone (>60s)")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("<div class='card'><h3>🚨 Top Abandonment Hours</h3>", unsafe_allow_html=True)
        hourly_abandon = df_calls.groupby("Hour").agg({"Incoming Calls": "sum", "Calls Abandoned": "sum"}).reset_index()
        hourly_abandon["Abandon Rate %"] = (hourly_abandon["Calls Abandoned"] / hourly_abandon["Incoming Calls"] * 100).round(1)
        top_abandon = hourly_abandon.sort_values("Abandon Rate %", ascending=False).head(5)
        
        st.dataframe(
            top_abandon[["Hour", "Calls Abandoned", "Abandon Rate %"]].style.background_gradient(subset=["Abandon Rate %"], cmap="Reds"),
            width="stretch", hide_index=True
        )
        st.markdown("</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# 💰 REVENUE & AGENT LEADERBOARD
# ─────────────────────────────────────────────────────────────────
elif nav == "💰 Revenue & Agent Leaderboard":
    st.markdown("<h1>💰 Agent Revenue & Efficiency Leaderboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#9CA3AF; font-size:1.1rem; margin-bottom:20px;'>Who handles tickets the fastest, makes customers happy, and generates the most upsell revenue?</p>", unsafe_allow_html=True)

    # Metric Explainer Box
    st.markdown("""
    <div style="margin-bottom:25px; padding:15px; background:rgba(96, 165, 250, 0.05); border:1px solid rgba(96, 165, 250, 0.3); border-radius:10px;">
        <div style="font-weight:700; color:#60A5FA; margin-bottom:8px;">📚 Metric Navigator (What do these numbers mean?)</div>
        <ul style="color:#D1D5DB; font-size:0.9rem; margin:0; padding-left:20px;">
            <li><b>AHT (Average Handling Time):</b> How long it takes an agent to solve a ticket (lower is better, meaning they are fast).</li>
            <li><b>CSAT (Customer Satisfaction):</b> Score out of 5 based on post-call surveys.</li>
            <li><b>Revenue Generated:</b> The total dollar amount of new sales or upgrades the agent convinced the customer to buy during the support call.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    sales_kpis = analyze_sales_conversion(df_agents)
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
        <div class="card" style="border-top: 4px solid #60A5FA;">
            <div style="font-size:0.875rem; color:#9CA3AF; margin-bottom:5px; text-transform:uppercase; letter-spacing:1px; font-weight:600;">Top Revenue Generator</div>
            <div style="font-size:1.5rem; font-weight:800; color:#FFFFFF;">{sales_kpis["top_agent_name"]}</div>
            <div style="font-size:1.5rem; color:#60A5FA; font-weight:800;">${sales_kpis["top_agent_revenue"]:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="card" style="border-top: 4px solid #10B981;">
            <div style="font-size:0.875rem; color:#9CA3AF; margin-bottom:5px; text-transform:uppercase; letter-spacing:1px; font-weight:600;">Highest CSAT Score</div>
            <div style="font-size:1.5rem; font-weight:800; color:#FFFFFF;">{df_agents.loc[df_agents['CSAT'].idxmax()]['Agent Name']}</div>
            <div style="font-size:1.5rem; color:#10B981; font-weight:800;">{df_agents['CSAT'].max()} ⭐</div>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="card" style="border-top: 4px solid #F5A623;">
            <div style="font-size:0.875rem; color:#9CA3AF; margin-bottom:5px; text-transform:uppercase; letter-spacing:1px; font-weight:600;">Top Converting Dept.</div>
            <div style="font-size:1.5rem; font-weight:800; color:#FFFFFF;">{sales_kpis["top_dept_name"]}</div>
            <div style="font-size:1.5rem; color:#F5A623; font-weight:800;">{sales_kpis["top_dept_sales"]} Sales</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 🏆 Full Agent Roster")
    st.dataframe(
        df_agents.sort_values("Revenue Generated ($)", ascending=False).style.format({
            "CSAT": "{:.1f}",
            "Revenue Generated ($)": "${:,.0f}",
            "AHT (sec)": "{:.0f}s"
        }).background_gradient(subset=["Revenue Generated ($)"], cmap="Greens")
          .background_gradient(subset=["AHT (sec)"], cmap="Reds")
          .background_gradient(subset=["CSAT"], cmap="Blues"),
        width="stretch", hide_index=True
    )

# ─────────────────────────────────────────────────────────────────
# 🚨 CHURN PREDICTION ENGINE
# ─────────────────────────────────────────────────────────────────
elif nav == "🚨 Churn Prediction Engine":
    st.markdown("<h1>🚨 AI Churn Command Center</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#6B7280; font-size:1.1rem; margin-bottom:30px;'>AI scoring model predicting which customers are at risk of canceling based on recent support experiences.</p>", unsafe_allow_html=True)

    # Process all customers through the engine
    results = []
    for _, row in df_churn.iterrows():
        customer_dict = row.to_dict()
        prediction = predict_churn_risk(customer_dict)
        results.append({
            "Customer ID": customer_dict["Customer ID"],
            "Tier": customer_dict["Subscription Tier"],
            "Recent Tickets": customer_dict["Recent Tickets"],
            "Wait Time (sec)": customer_dict["Avg Wait Time (sec)"],
            "CSAT Trend": customer_dict["Avg Sentiment (1-5)"],
            "Risk Score": prediction["risk_score"],
            "Status": prediction["category"],
            "Action Required": prediction["action_recommended"]
        })
        
    df_results = pd.DataFrame(results).sort_values("Risk Score", ascending=False)
    
    # ── High Risk Alert Cards ──
    high_risk_customers = df_results[df_results["Risk Score"] >= 75].head(3)
    
    if not high_risk_customers.empty:
        st.error("⚠️ **CRITICAL ALERT:** The following high-value accounts have experienced severe support friction and are highly likely to churn. Immediate action required.")
        
        cols = st.columns(len(high_risk_customers))
        for i, (_, row) in enumerate(high_risk_customers.iterrows()):
            with cols[i]:
                st.markdown(f"""
                <div class="card" style="border: 1px solid rgba(239, 68, 68, 0.5); background: rgba(239, 68, 68, 0.05);">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <h3 style="margin:0; color:#F87171 !important;">{row['Customer ID']}</h3>
                        <span class="pill pill-red">{row['Tier']}</span>
                    </div>
                    <div style="font-size:3rem; font-weight:800; color:#EF4444; margin:10px 0; text-align:center;">{row['Risk Score']}%</div>
                    <div style="font-size:0.85rem; color:#D1D5DB;"><b>Tickets:</b> <span style="color:#FFF;">{row['Recent Tickets']}</span> | <b>Wait:</b> <span style="color:#FFF;">{row['Wait Time (sec)']}s</span> | <b>Sentiment:</b> <span style="color:#FFF;">{row['CSAT Trend']}</span></div>
                    <hr style="border-color:rgba(239, 68, 68, 0.2);">
                    <div style="font-size:0.85rem; font-weight:700; color:#FCA5A5;">Action: {row['Action Required']}</div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("### 📋 Full Customer Risk Database")
    
    def color_status(val):
        if val == "CRITICAL RISK": return 'color: #EF4444; font-weight: bold;'
        elif val == "MODERATE RISK": return 'color: #F5A623; font-weight: bold;'
        return 'color: #10B981;'
        
    st.dataframe(
        df_results.style.map(color_status, subset=["Status"])
                  .background_gradient(subset=["Risk Score"], cmap="Reds")
                  .format({"Risk Score": "{:.0f}%", "CSAT Trend": "{:.1f}"}),
        width="stretch", hide_index=True
    )
    
    st.markdown("""
    <div style="margin-top:20px; padding:15px; background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.08); border-radius:12px;">
    <h4 style="color:#60A5FA !important;">💡 How the AI calculates Churn Risk:</h4>
    <p style="color:#D1D5DB; font-size:0.9rem;">The AI analyzes the customer's <b>Avg Sentiment</b> (heavy weight), the <b>number of recent tickets</b> (showing friction), and compares their <b>Wait Time</b> against their Subscription Tier's tolerance limit (Enterprise customers have lower patience). Scores above 75% require manual intervention.</p>
    </div>
    """, unsafe_allow_html=True)
