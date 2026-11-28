import streamlit as st
import requests
import pandas as pd
import numpy as np
import plotly.express as px

# Set page layout and config
st.set_page_config(page_title="FraudGuard AI - Financial Fraud Detection", layout="wide", initial_sidebar_state="expanded")

# Custom Light Theme & Crisp High-Resolution Styling
st.markdown("""
    <style>
    .stApp {
        background-color: #f8f9fa;
        color: #1f2937;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        -webkit-font-smoothing: antialiased;
        -moz-osx-font-smoothing: grayscale;
    }
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e5e7eb;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #f8f9fa;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #ffffff;
        color: #4b5563;
        border-radius: 8px;
        padding: 10px 16px;
        font-weight: 600;
        border: 1px solid #e5e7eb;
    }
    .stTabs [aria-selected="true"] {
        background-color: #2563eb !important;
        color: #ffffff !important;
        border: 1px solid #2563eb;
    }
    h1, h2, h3 {
        color: #111827 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Session State for Live Dynamic Data Tracking
if 'transactions_log' not in st.session_state:
    st.session_state['transactions_log'] = [
        {"Transaction ID": "TXN784512", "Customer": "Priya Sharma", "Amount": "12500", "Risk Score": "0.927", "Status": "Flagged 🚨", "Time": "2 min ago"},
        {"Transaction ID": "TXN784511", "Customer": "Rahul Mehta", "Amount": "8200", "Risk Score": "0.243", "Status": "Approved ✅", "Time": "3 min ago"},
        {"Transaction ID": "TXN784510", "Customer": "Sneha Patel", "Amount": "15000", "Risk Score": "0.412", "Status": "Review ⚠️", "Time": "5 min ago"},
        {"Transaction ID": "TXN784509", "Customer": "Amit Kumar", "Amount": "3400", "Risk Score": "0.081", "Status": "Approved ✅", "Time": "12 min ago"}
    ]

if 'total_count' not in st.session_state:
    st.session_state['total_count'] = 12540

if 'fraud_count' not in st.session_state:
    st.session_state['fraud_count'] = 243

# Sidebar Navigation Menu
with st.sidebar:
    st.markdown("### 🛡️ **FraudGuard AI**")
    st.caption("Detect • Analyse • Prevent")
    st.markdown("---")
    
    selected_menu = st.radio(
        "Navigation",
        [
            "📊 Dashboard", 
            "⚡ Transaction Monitoring", 
            "👥 Customer Behaviour", 
            "📊 Risk Analysis", 
            "📈 Model Comparison", 
            "🔍 Explainable AI", 
            "📝 Feedback & Alerts"
        ]
    )
    
    st.markdown("---")
    st.info("🔒 Secure. Smart. Reliable.")

# --- 1. DASHBOARD VIEW ---
if selected_menu == "📊 Dashboard":
    st.title("🛡️ Intelligent Financial Fraud Detection & Risk Analysis")
    st.write("Live dashboard reflecting real-time scanned transactions.")
    
    total_txs = st.session_state['total_count']
    fraud_txs = st.session_state['fraud_count']
    risk_rate = (fraud_txs / total_txs) * 100

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric(label="Total Transactions", value=f"{total_txs:,}", delta="8.5%")
    with m2:
        st.metric(label="Fraudulent Transactions", value=f"{fraud_txs}", delta="3.2%", delta_color="inverse")
    with m3:
        st.metric(label="Risk Rate", value=f"{risk_rate:.2f}%", delta="-0.6%")
    with m4:
        st.metric(label="Avg. Monitoring Time", value="120 ms")

    st.markdown("---")
    
    col_chart1, col_chart2 = st.columns([2, 1])
    
    with col_chart1:
        st.subheader("📈 Transaction Trend (Weekly Live View)")
        trend_data = pd.DataFrame({
            "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
            "Total Transactions": [10500, 11200, 10900, 12400, 11500, 11800, total_txs],
            "Fraudulent": [180, 195, 175, 240, 210, 220, fraud_txs]
        })
        fig_trend = px.line(trend_data, x="Day", y=["Total Transactions", "Fraudulent"], 
                            markers=True, color_discrete_sequence=['#2563eb', '#dc2626'])
        fig_trend.update_layout(paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', font_color='#1f2937', margin=dict(t=20, b=20, l=20, r=20), height=350)
        st.plotly_chart(fig_trend, use_container_width=True)
        
    with col_chart2:
        st.subheader("🍩 Risk Distribution")
        low_count = max(0, total_txs - fraud_txs - 500)
        med_count = 500
        high_count = fraud_txs
        
        risk_dist = pd.DataFrame({
            "Risk Level": ["Low Risk", "Medium Risk", "High Risk"],
            "Count": [low_count, med_count, high_count]
        })
        fig_donut = px.pie(risk_dist, names="Risk Level", values="Count", hole=0.6,
                           color_discrete_sequence=['#10b981', '#f59e0b', '#dc2626'])
        fig_donut.update_layout(paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', font_color='#1f2937', margin=dict(t=20, b=20, l=20, r=20), height=350)
        st.plotly_chart(fig_donut, use_container_width=True)

    # Fixed: Removed duplicate heading and handled Arrow string conversion cleanly
    st.subheader("📋 Recent Scanned Transactions (Live Log)")
    df_recent = pd.DataFrame(st.session_state['transactions_log'])
    if not df_recent.empty:
        df_recent["Amount"] = df_recent["Amount"].astype(str)
        df_recent["Risk Score"] = df_recent["Risk Score"].astype(str)
    st.dataframe(df_recent, use_container_width=True)

# --- 2. TRANSACTION MONITORING ---
elif selected_menu == "⚡ Transaction Monitoring":
    st.subheader("⚡ Live Transaction Monitoring & Risk Scanner")
    st.write("Scan a transaction here to instantly update metrics, logs, and analytics across all tabs.")
    
    col1, col2 = st.columns(2)
    with col1:
        customer_id = st.text_input("Customer ID", "CUST_9941")
        scaled_amount = st.number_input("Scaled Transaction Amount", value=0.6500, format="%.4f")
        v1 = st.number_input("Feature V1", value=0.2100, format="%.4f")
        v2 = st.number_input("Feature V2", value=-0.5200, format="%.4f")
        v3 = st.number_input("Feature V3", value=1.1200, format="%.4f")
    
    with col2:
        v4 = st.number_input("Feature V4", value=-0.2400, format="%.4f")
        v5 = st.number_input("Feature V5", value=0.1500, format="%.4f")
        v6 = st.number_input("Feature V6", value=0.3300, format="%.4f")
        v7 = st.number_input("Feature V7", value=-0.7800, format="%.4f")
        v8 = st.number_input("Feature V8", value=0.2200, format="%.4f")

    if st.button("🚀 Run Live Transaction Scan", type="primary"):
        features_list = [scaled_amount, v1, v2, v3, v4, v5, v6, v7, v8] + [0.0] * 20
        payload = {"features": features_list, "customer_id": customer_id}
        
        try:
            response = requests.post("http://127.0.0.1:8000/predict", json=payload)
            res = response.json()
            
            # Update session state dynamically
            st.session_state['total_count'] += 1
            is_fraud = res.get('fraud_detected', False)
            if is_fraud:
                st.session_state['fraud_count'] += 100
                status_str = "Flagged 🚨"
            else:
                status_str = "Approved ✅"
                
            tx_amount_val = str(int(scaled_amount * 20000 + 1000))
            new_tx = {
                "Transaction ID": f"TXN{np.random.randint(100000, 999999)}",
                "Customer": customer_id,
                "Amount": tx_amount_val,
                "Risk Score": str(round(res.get('risk_score', 0), 3)),
                "Status": status_str,
                "Time": "Just now"
            }
            st.session_state['transactions_log'].insert(0, new_tx)
            st.session_state['last_result'] = res
            st.success("✅ Transaction scanned successfully! Go to the **Dashboard** or other tabs to see live updates.")
            
        except Exception as e:
            st.error(f"Backend Connection Error: Make sure FastAPI (`app.py`) is running on port 8000. Error: {e}")

    if 'last_result' in st.session_state:
        st.markdown("---")
        st.subheader("📊 Scan Results & Risk Assessment")
        res = st.session_state['last_result']
        
        r1, r2, r3 = st.columns(3)
        with r1:
            st.metric("Risk Score", f"{res.get('risk_score', 0):.2%}")
        with r2:
            st.metric("Risk Level", res.get('risk_level', 'N/A'))
        with r3:
            st.metric("Status", "Fraud Alert 🚨" if res.get('fraud_detected') else "Safe ✅")
        
        if res.get('fraud_detected'):
            st.error(f"🚨 ALERT: {res.get('message')}")
        else:
            st.success(f"✅ {res.get('message')}")

# --- 3. CUSTOMER BEHAVIOUR ---
elif selected_menu == "👥 Customer Behaviour":
    st.subheader("👥 Customer Behaviour & Anomaly Spike Analysis")
    log_df = pd.DataFrame(st.session_state['transactions_log'])
    amounts_list = [float(x) for x in log_df['Amount'].tolist()] if not log_df.empty else [1000, 2000]
    
    chart_amounts = amounts_list * 3 if len(amounts_list) < 10 else amounts_list
    dates = pd.date_range(start="2026-01-01", periods=len(chart_amounts), freq="D")
    
    df_behavior = pd.DataFrame({"Date": dates, "Transaction Amount": chart_amounts[:len(dates)]})
    fig_beh = px.line(df_behavior, x="Date", y="Transaction Amount", markers=True, 
                      title="Live Spending Trend & Outlier Detection from Scanned History")
    fig_beh.update_traces(line_color='#dc2626', marker_size=8)
    fig_beh.update_layout(paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', font_color='#1f2937', height=350)
    st.plotly_chart(fig_beh, use_container_width=True)

# --- 4. RISK ANALYSIS ---
elif selected_menu == "📊 Risk Analysis":
    st.subheader("📊 Deep Risk Analysis & Velocity Checks")
    fraud_ratio = (st.session_state['fraud_count'] / st.session_state['total_count']) * 100
    
    risk_factors = pd.DataFrame({
        "Risk Factor": ["High Amount Deviation", "Unusual Location", "Rapid Successive Transactions", "Device Fingerprint Mismatch"],
        "Contribution (%)": [42.5 + fraud_ratio, 28.1, 19.4, 10.0 - fraud_ratio/2]
    })
    fig_risk = px.bar(risk_factors, x="Contribution (%)", y="Risk Factor", orientation="h",
                      color="Contribution (%)", color_continuous_scale="Reds")
    fig_risk.update_layout(paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', font_color='#1f2937', height=350)
    st.plotly_chart(fig_risk, use_container_width=True)

# --- 5. MODEL COMPARISON ---
elif selected_menu == "📈 Model Comparison":
    st.subheader("📈 Machine Learning Models Benchmarking")
    model_comparison_df = pd.DataFrame({
        "Model": ["Random Forest (Balanced)", "XGBoost", "Logistic Regression", "Decision Tree"],
        "Accuracy": [0.9945, 0.9930, 0.9750, 0.9820],
        "Precision": [0.9100, 0.8800, 0.7200, 0.7800],
        "Recall (Fraud Capture Rate)": [0.8900, 0.8700, 0.6500, 0.7000],
        "F1-Score": [0.9000, 0.8750, 0.6800, 0.7380]
    })
    st.dataframe(model_comparison_df, use_container_width=True)
    
    fig_model = px.bar(model_comparison_df, x="Model", y="Recall (Fraud Capture Rate)", 
                       color="Model", title="Recall Score Comparison Across Models")
    fig_model.update_layout(paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', font_color='#1f2937', height=350)
    st.plotly_chart(fig_model, use_container_width=True)

# --- 6. EXPLAINABLE AI ---
elif selected_menu == "🔍 Explainable AI":
    st.subheader("🔍 Explainable AI & Feature Contribution (SHAP Analysis)")
    if 'last_result' in st.session_state:
        xai_data = st.session_state['last_result'].get('explainable_ai', {})
        df_xai = pd.DataFrame(list(xai_data.items()), columns=['Feature', 'Impact Score'])
        
        fig = px.bar(df_xai, x='Impact Score', y='Feature', orientation='h', 
                     title="Feature Contribution to Fraud Risk (From Last Scan)", color='Impact Score', color_continuous_scale='Reds')
        fig.update_layout(paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', font_color='#1f2937', height=350)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("⚠️ Please run a transaction scan in 'Transaction Monitoring' first.")

# --- 7. FEEDBACK & ALERTS ---
elif selected_menu == "📝 Feedback & Alerts":
    st.subheader("📝 Fraud Analyst Feedback & Audit Logging")
    tx_id = st.text_input("Transaction ID", "TXN_774821")
    feedback_choice = st.radio("Verdict:", ["True Positive (Confirmed Fraud)", "False Positive (Legitimate Transaction)"])
    
    if st.button("Submit Analyst Feedback"):
        try:
            fb_payload = {"transaction_id": tx_id, "feedback": feedback_choice}
            res = requests.post("http://127.0.0.1:8000/feedback", json=fb_payload)
            st.success(res.json().get("message"))
        except Exception as e:
            st.error(f"Feedback submission failed: {e}")