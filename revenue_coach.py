import streamlit as st
import pandas as pd

# Page Config for a professional financial tool look
st.set_page_config(page_title="CMI Max Revenue Coach", page_icon="💰", layout="wide")

# Custom Wall Street CSS
st.markdown("""
    <style>
    .main {
        background-color: #0f172a;
    }
    /* Metric Card Styling */
    [data-testid="stMetricValue"] {
        font-size: 38px;
        color: #10b981;
    }
    /* Professional Header */
    .header-style {
        font-size: 50px;
        font-weight: 700;
        color: #f8fafc;
        text-align: center;
        padding-bottom: 20px;
    }
    /* Summary Box */
    .summary-box {
        background-color: #1e293b;
        padding: 30px;
        border-radius: 15px;
        border-left: 10px solid #00818A;
        margin-top: 25px;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<div class="header-style">CMI MAX: Revenue Coach</div>', unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: #94a3b8;'>PDPM Reimbursement Optimization Engine</h3>", unsafe_allow_html=True)
st.divider()

# Layout: 1 Column for inputs, 2 Columns for visuals
col_input, col_visual = st.columns([1, 2])

with col_input:
    st.subheader("📋 Facility Parameters")
    current_cmi = st.slider("Baseline CMI Score", 0.500, 2.500, 1.000, 0.001)
    rec_cmi = st.slider("Optimized CMI Score", 0.500, 2.500, 1.150, 0.001)
    
    st.markdown("---")
    rate = st.number_input("Base Daily Reimbursement Rate ($)", value=550.0)
    beds = st.number_input("Average Number of Occupied Beds", value=50)

# Calculations
cmi_diff = rec_cmi - current_cmi
daily_revenue_per_bed = cmi_diff * rate
total_daily_impact = daily_revenue_per_bed * beds
monthly_impact = total_daily_impact * 30
annual_impact = total_daily_impact * 365

with col_visual:
    st.subheader("📈 12-Month Revenue Forecast")
    
    # Financial Chart Data
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    baseline_revenue = [rate * beds * 30] * 12
    optimized_revenue = [(rate + (cmi_diff * rate)) * beds * 30] * 12
    
    df = pd.DataFrame({
        "Status Quo": baseline_revenue,
        "CMI Max Optimized": optimized_revenue
    }, index=months)
    
    st.line_chart(df, color=["#64748b", "#10b981"])

# High Impact Summary Metrics
st.markdown('<div class="summary-box">', unsafe_allow_html=True)
m1, m2, m3 = st.columns(3)
m1.metric("CMI Variance", f"+{cmi_diff:.3f}")
m2.metric("Monthly Found Revenue", f"${monthly_impact:,.2f}")
m3.metric("Annual Alpha Impact", f"${annual_impact:,.2f}")
st.markdown('</div>', unsafe_allow_html=True)

st.write("")
st.caption("Disclaimer: This tool provides clinical reimbursement estimates based on Case Mix Index variance. Final reimbursement is subject to MDS accuracy and payer guidelines.")