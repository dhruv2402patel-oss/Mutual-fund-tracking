"""
================================================================================
INDIAN MUTUAL FUNDS ANALYZER - WEB DASHBOARD
Built with Streamlit | Real-time Data Fetching | Interactive Charts
================================================================================
Installation:
  pip install streamlit pandas yfinance plotly requests

Running:
  streamlit run app.py

Deployment (FREE):
  1. Push this file to GitHub
  2. Go to https://share.streamlit.io
  3. Connect your GitHub repo
  4. Select this file → Deployed!
================================================================================
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import yfinance as yf
import requests
import datetime as dt
from datetime import timedelta
import time

# ===============================================================================
# PAGE CONFIG
# ===============================================================================
st.set_page_config(
    page_title="Indian MF vs Sensex Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77d2;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .ath-indicator {
        background-color: #ffd700;
        color: #000;
        padding: 0.2rem 0.5rem;
        border-radius: 4px;
        font-weight: bold;
        font-size: 0.85rem;
    }
    .positive {color: #28a745;}
    .negative {color: #dc3545;}
</style>
""", unsafe_allow_html=True)

# ===============================================================================
# CACHING FOR PERFORMANCE
# ===============================================================================
@st.cache_data(ttl=3600)
def fetch_fund_nav(scheme_code):
    """Fetch NAV history with caching"""
    try:
        r = requests.get(f"https://api.mfapi.in/mf/{scheme_code}", timeout=10)
        data = r.json()["data"]
        df = pd.DataFrame(data)
        df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y")
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
        return df.set_index("date")["nav"].sort_index().dropna()
    except:
        return None

@st.cache_data(ttl=3600)
def fetch_sensex():
    """Fetch Sensex data with caching"""
    try:
        end_date = dt.date.today()
        start_date = end_date - timedelta(days=730)
        sensex = yf.download("^BSESN", start=start_date, end=end_date, 
                             progress=False, auto_adjust=True)["Close"]
        return sensex.squeeze()
    except:
        return None

# ===============================================================================
# DATA
# ===============================================================================
SCHEME_CODES = {
    "Axis ELSS Tax Saver Direct Plan-Growth": 120503,
    "Axis Large Cap Fund - Direct Plan - Growth": 120465,
    "Axis Midcap Fund Direct Plan - Growth": 120509,
    "Axis Small Cap Fund - Direct Plan - Growth": 120493,
    "DSP Small Cap Fund - Direct Plan - Growth": 119551,
    "Franklin India Focused Equity Fund Direct Growth": 119220,
    "Franklin India Smaller Companies Fund Direct Growth": 119253,
    "HDFC Flexi Cap Fund - Direct Plan - Growth Option": 118955,
    "HDFC Mid-Cap Opportunities Fund - Direct Plan - Growth": 118951,
    "HDFC Value Fund - Direct Plan - Growth": 118953,
    "ICICI Prudential Business Cycle Fund Direct Growth": 120722,
    "ICICI Prudential Flexicap Fund Direct Growth": 120719,
    "ICICI Prudential Bluechip Fund Direct Plan - Growth": 120718,
    "ICICI Prudential Value Fund Direct Plan - Growth": 120323,
    "Mirae Asset Emerging Bluechip Fund Direct Plan - Growth": 120474,
    "Mirae Asset Large Cap Fund Direct Plan - Growth": 120473,
    "Nippon India Focused Equity Fund Direct Growth": 119241,
    "Nippon India Small Cap Fund Direct Growth": 119244,
    "Parag Parikh Flexi Cap Fund Direct Plan - Growth": 119456,
    "SBI Focused Equity Fund Direct Plan - Growth": 120595,
    "Tata Value Fund Direct Plan - Growth": 143835,
}

FUND_COLORS = {
    'Axis': '#FF6B6B', 'DSP': '#4ECDC4', 'Franklin': '#45B7D1',
    'HDFC': '#FFA07A', 'ICICI': '#98D8C8', 'Mirae': '#F7DC6F',
    'Nippon': '#BB8FCE', 'Parag': '#85C1E2', 'SBI': '#52C98A',
    'Tata': '#CD6155',
}

def get_color(fund_name):
    for key, color in FUND_COLORS.items():
        if key in fund_name:
            return color
    return '#95A5A6'

# ===============================================================================
# HEADER
# ===============================================================================
st.markdown('<div class="main-header">📊 Indian Mutual Funds Analysis Dashboard</div>', 
            unsafe_allow_html=True)
st.markdown("Compare 21 Indian equity mutual funds vs BSE Sensex benchmark")
st.markdown("---")

# ===============================================================================
# SIDEBAR - CONTROLS
# ===============================================================================
with st.sidebar:
    st.header("⚙️ Configuration")
    
    analysis_period = st.selectbox(
        "Analysis Period",
        ["2 Years", "3 Years", "1 Year", "All Available"],
        index=0
    )
    
    period_days = {
        "2 Years": 730,
        "3 Years": 1095,
        "1 Year": 365,
        "All Available": 10000
    }
    
    selected_funds = st.multiselect(
        "Select Funds to Display",
        list(SCHEME_CODES.keys()),
        default=list(SCHEME_CODES.keys())[:10],
        help="Choose which funds to compare"
    )
    
    show_sensex = st.checkbox("Show Sensex Benchmark", value=True)
    
    chart_type = st.radio(
        "Chart Type",
        ["Normalized (Base 100)", "Absolute NAV", "Returns %"]
    )
    
    st.markdown("---")
    st.markdown("**About**")
    st.markdown("Dashboard shows 21 Indian equity mutual funds normalized to ₹100 base.")
    st.markdown("⭐ = Fund at all-time high (within 5%)")
    
    if st.button("🔄 Refresh All Data"):
        st.cache_data.clear()
        st.success("Cache cleared! Fetching fresh data...")

# ===============================================================================
# FETCH DATA
# ===============================================================================
st.markdown("## Loading Data...")
progress_bar = st.progress(0)

funds_data = {}
failed_funds = []
total_funds = len(selected_funds)

for idx, fund_name in enumerate(selected_funds):
    progress_bar.progress((idx + 1) / total_funds)
    code = SCHEME_CODES[fund_name]
    nav = fetch_fund_nav(code)
    
    if nav is not None:
        funds_data[fund_name] = nav
    else:
        failed_funds.append(fund_name)

sensex = fetch_sensex()
if sensex is not None and show_sensex:
    funds_data["BSE Sensex"] = sensex

progress_bar.empty()

# ===============================================================================
# METRICS ROW
# ===============================================================================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Funds", len(funds_data) - (1 if show_sensex else 0), 
              f"Loaded {len(funds_data) - (1 if show_sensex else 0)} of {total_funds}")

with col2:
    st.metric("Failed Loads", len(failed_funds), help="Funds that failed to load")

with col3:
    if funds_data:
        end_date = max([v.index.max() for v in funds_data.values()])
        days = (end_date - min([v.index.min() for v in funds_data.values()])).days
        st.metric("Data Range", f"{days} days", f"~{days//365} years")

with col4:
    if "BSE Sensex" in funds_data:
        latest_sensex = funds_data["BSE Sensex"].iloc[-1]
        sensex_ath = funds_data["BSE Sensex"].max()
        distance = (latest_sensex / sensex_ath - 1) * 100
        st.metric("Sensex from ATH", f"{distance:.2f}%", 
                 f"₹{latest_sensex:.0f}" if latest_sensex > 100 else f"{latest_sensex:.2f}")

st.markdown("---")

if not funds_data:
    st.error("❌ No funds loaded. Please check your internet connection and refresh.")
    st.stop()

# ===============================================================================
# PREPARE ANALYSIS DATA
# ===============================================================================
# Find overlap period
dates = [v.index for v in funds_data.values()]
overlap_start = max([d.min() for d in dates])
overlap_end = min([d.max() for d in dates])

# Create aligned dataframe
frame = pd.DataFrame(index=pd.date_range(overlap_start, overlap_end, freq='D'))
for fund_name, nav_series in funds_data.items():
    frame[fund_name] = nav_series

# Forward fill for weekends/holidays
frame = frame.ffill(limit=5).dropna(how='all')

# Calculate metrics for each fund
metrics_data = []
for col in frame.columns:
    series = frame[col].dropna()
    if len(series) < 2:
        continue
    
    start_date = series.index[0]
    end_date = series.index[-1]
    start_v = series.iloc[0]
    end_v = series.iloc[-1]
    days = (end_date - start_date).days
    years = days / 365.25
    
    total_ret = (end_v / start_v - 1) * 100
    cagr = ((end_v / start_v) ** (1 / years) - 1) * 100 if years > 0.1 else 0
    ath = series.max()
    ath_distance = (end_v / ath - 1) * 100
    is_ath = end_v >= ath * 0.95
    
    metrics_data.append({
        "Fund": col,
        "Start Date": start_date.date(),
        "End Date": end_date.date(),
        "Start NAV": round(start_v, 2),
        "End NAV": round(end_v, 2),
        "NAV Change": round(end_v - start_v, 2),
        "Total Return %": round(total_ret, 2),
        "CAGR %": round(cagr, 2),
        "ATH": round(ath, 2),
        "% from ATH": round(ath_distance, 2),
        "At ATH": "⭐ YES" if is_ath else "NO"
    })

summary_df = pd.DataFrame(metrics_data).sort_values("CAGR %", ascending=False).reset_index(drop=True)

# ===============================================================================
# TABS
# ===============================================================================
tab1, tab2, tab3, tab4 = st.tabs(["📈 Chart", "📊 Performance Table", "🏆 Rankings", "📋 Details"])

# ===============================================================================
# TAB 1: CHART
# ===============================================================================
with tab1:
    st.subheader("Fund Performance Comparison")
    
    # Normalize data
    if chart_type == "Normalized (Base 100)":
        plot_data = frame / frame.iloc[0] * 100
        y_label = "Growth of ₹100 Invested"
    elif chart_type == "Absolute NAV":
        plot_data = frame
        y_label = "NAV (Rs)"
    else:  # Returns %
        plot_data = ((frame / frame.iloc[0]) - 1) * 100
        y_label = "Return %"
    
    # Create plotly figure
    fig = go.Figure()
    
    for col in plot_data.columns:
        is_sensex = col == "BSE Sensex"
        is_ath = col in [r["Fund"] for r in metrics_data if r["At ATH"] == "⭐ YES"]
        
        fig.add_trace(go.Scatter(
            x=plot_data.index,
            y=plot_data[col],
            name=col,
            mode='lines',
            line=dict(
                color='black' if is_sensex else get_color(col),
                width=4 if is_sensex else (2.5 if is_ath else 2),
                dash='dash' if is_sensex else 'solid'
            ),
            opacity=1.0 if is_ath else 0.75 if not is_sensex else 0.9,
            hovertemplate=f"<b>{col}</b><br>%{{x|%d-%b-%y}}<br>{y_label}: ₹%{{y:.2f}}<extra></extra>"
        ))
    
    fig.update_layout(
        title="Indian Mutual Funds vs BSE Sensex",
        xaxis_title="Date",
        yaxis_title=y_label,
        hovermode="x unified",
        template="plotly_white",
        height=600,
        font=dict(size=11),
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="top",
            y=1,
            xanchor="left",
            x=1.01
        )
    )
    
    st.plotly_chart(fig, use_container_width=True)

# ===============================================================================
# TAB 2: PERFORMANCE TABLE
# ===============================================================================
with tab2:
    st.subheader("Complete Performance Metrics")
    
    # Color formatting
    def color_cagr(val):
        if pd.isna(val):
            return 'background-color: white'
        if val > 15:
            return 'background-color: #90EE90'
        elif val > 5:
            return 'background-color: #FFFFE0'
        else:
            return 'background-color: #FFB6C6'
    
    display_df = summary_df.copy()
    
    st.dataframe(
        display_df.style.applymap(color_cagr, subset=['CAGR %']),
        use_container_width=True,
        height=600
    )
    
    # Download button
    csv = display_df.to_csv(index=False)
    st.download_button(
        label="📥 Download as CSV",
        data=csv,
        file_name="mutual_funds_analysis.csv",
        mime="text/csv"
    )

# ===============================================================================
# TAB 3: RANKINGS
# ===============================================================================
with tab3:
    st.subheader("🏆 Fund Rankings")
    
    col_rank1, col_rank2 = st.columns(2)
    
    # CAGR Rankings
    with col_rank1:
        st.markdown("### By CAGR %")
        top_cagr = summary_df[summary_df["Fund"] != "BSE Sensex"].head(10)
        for idx, row in top_cagr.iterrows():
            col_rank1_inner1, col_rank1_inner2 = st.columns([3, 1])
            with col_rank1_inner1:
                st.write(f"**{idx+1}. {row['Fund'][:35]}**")
            with col_rank1_inner2:
                color = "green" if row["CAGR %"] > 0 else "red"
                st.markdown(f"<span style='color: {color}; font-weight: bold;'>{row['CAGR %']:.2f}%</span>", 
                           unsafe_allow_html=True)
    
    # Total Returns Rankings
    with col_rank2:
        st.markdown("### By Total Return %")
        top_ret = summary_df[summary_df["Fund"] != "BSE Sensex"].sort_values("Total Return %", ascending=False).head(10)
        for idx, row in top_ret.iterrows():
            col_rank2_inner1, col_rank2_inner2 = st.columns([3, 1])
            with col_rank2_inner1:
                st.write(f"**{idx+1}. {row['Fund'][:35]}**")
            with col_rank2_inner2:
                color = "green" if row["Total Return %"] > 0 else "red"
                st.markdown(f"<span style='color: {color}; font-weight: bold;'>{row['Total Return %']:.2f}%</span>", 
                           unsafe_allow_html=True)
    
    # All-Time High Funds
    st.markdown("---")
    st.markdown("### 🌟 Funds at All-Time High")
    ath_funds = summary_df[summary_df["At ATH"] == "⭐ YES"][["Fund", "CAGR %", "% from ATH"]]
    if len(ath_funds) > 0:
        st.dataframe(ath_funds, use_container_width=True)
    else:
        st.info("No funds currently at all-time high")

# ===============================================================================
# TAB 4: DETAILED INSIGHTS
# ===============================================================================
with tab4:
    st.subheader("📊 Detailed Fund Insights")
    
    selected_fund = st.selectbox(
        "Select a fund to analyze:",
        [f for f in summary_df["Fund"] if f != "BSE Sensex"]
    )
    
    if selected_fund:
        fund_row = summary_df[summary_df["Fund"] == selected_fund].iloc[0]
        
        col_detail1, col_detail2, col_detail3 = st.columns(3)
        
        with col_detail1:
            st.metric("Start NAV", f"₹{fund_row['Start NAV']:.2f}", 
                     fund_row['Start Date'].strftime("%b %d, %Y"))
        
        with col_detail2:
            st.metric("End NAV", f"₹{fund_row['End NAV']:.2f}", 
                     fund_row['End Date'].strftime("%b %d, %Y"))
        
        with col_detail3:
            st.metric("Absolute Change", f"₹{fund_row['NAV Change']:.2f}", 
                     f"{(fund_row['NAV Change']/fund_row['Start NAV']*100):.1f}%")
        
        col_detail4, col_detail5, col_detail6 = st.columns(3)
        
        with col_detail4:
            st.metric("CAGR", f"{fund_row['CAGR %']:.2f}%")
        
        with col_detail5:
            st.metric("All-Time High", f"₹{fund_row['ATH']:.2f}")
        
        with col_detail6:
            color = "green" if fund_row['% from ATH'] > -2 else "orange" if fund_row['% from ATH'] > -5 else "red"
            st.markdown(f"<span style='color: {color}; font-weight: bold;'>{fund_row['% from ATH']:.2f}%</span> from ATH", 
                       unsafe_allow_html=True)
        
        # Individual chart
        st.markdown("---")
        st.markdown(f"### {selected_fund} - Growth Chart")
        
        fund_series = frame[selected_fund].dropna()
        normalized_fund = fund_series / fund_series.iloc[0] * 100
        
        fig_fund = go.Figure()
        fig_fund.add_trace(go.Scatter(
            x=normalized_fund.index,
            y=normalized_fund,
            fill='tozeroy',
            name=selected_fund,
            line=dict(color=get_color(selected_fund), width=3),
            hovertemplate="<b>%{x|%d-%b-%y}</b><br>Growth: ₹%{y:.2f}<extra></extra>"
        ))
        
        if show_sensex and "BSE Sensex" in frame.columns:
            sensex_series = frame["BSE Sensex"].dropna()
            normalized_sensex = sensex_series / sensex_series.iloc[0] * 100
            fig_fund.add_trace(go.Scatter(
                x=normalized_sensex.index,
                y=normalized_sensex,
                name="BSE Sensex",
                line=dict(color='black', width=2, dash='dash'),
                hovertemplate="<b>%{x|%d-%b-%y}</b><br>Sensex: ₹%{y:.2f}<extra></extra>"
            ))
        
        fig_fund.update_layout(
            title=f"{selected_fund} vs BSE Sensex",
            xaxis_title="Date",
            yaxis_title="Growth of ₹100",
            hovermode="x unified",
            template="plotly_white",
            height=400
        )
        
        st.plotly_chart(fig_fund, use_container_width=True)

# ===============================================================================
# FOOTER
# ===============================================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9rem;'>
    <p>📊 Data source: AMFI (mfapi.in) & Yahoo Finance | Updated: Real-time | Cache: 1 hour</p>
    <p>⚠️ Data is for informational purposes only. Consult a financial advisor before investing.</p>
</div>
""", unsafe_allow_html=True)
