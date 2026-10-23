import streamlit as st
import sys 
import os

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)
    
from src.predict import predict
import plotly.graph_objects as go

st.set_page_config(layout="wide")

# ---------- CLEAN CSS ----------
st.markdown("""
<style>
.stApp {
    background-color: #eef2f7;
}

/* Main container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1100px;
}

/* Center ONLY main title */
.main-title {
    text-align: center;
}

/* Center subtitle */
.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 10px;
}

/* Headings */
h2, h3 {
    color: #1f2937;
}

/* Card (now visible with shadow) */
.form-card {
    background: transparent;
    padding: 25px;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.06);
    margin-bottom: 25px;
}

/* Buttons */
.stButton>button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    height: 50px;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------

st.markdown("<h1 class='main-title'>💳 AI Credit Risk Engine</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Loan Decision System</div>", unsafe_allow_html=True)

st.markdown("---")

# ---------- FORM (CARD WRAPPED) ----------
st.markdown("<div class='form-card'>", unsafe_allow_html=True)

st.subheader("🧾 Applicant Information")

col1, col2 = st.columns(2)

with col1:
    dependents = st.number_input("Number of Dependents", 0, 10, 1)
    education = st.selectbox("Education Level", ["Graduate", "Not Graduate"])
    self_emp = st.selectbox("Self Employed (Yes/No)", ["Yes", "No"])
    income = st.number_input("Annual Income (₹)", value=500000)

with col2:
    loan = st.number_input("Loan Amount (₹)", value=200000)
    term = st.number_input("Loan Term (in months)", value=12)
    cibil = st.number_input("CIBIL Score (0 if no credit history)", 0, 900)
    bank = st.number_input("Bank Balance (₹)", value=0)

# ✅ Added emoji here
st.markdown("### 🏦 Asset Values (₹)")

a1, a2, a3 = st.columns(3)
with a1:
    res = st.number_input("Residential Assets Value", value=0)
with a2:
    com = st.number_input("Commercial Assets Value", value=0)
with a3:
    lux = st.number_input("Luxury Assets Value", value=0)

st.markdown("</div>", unsafe_allow_html=True)

# ---------- SNAPSHOT ----------
st.markdown("## 📊 Summary")

total_assets = res + com + lux + bank
ratio = loan / income if income else 0

s1, s2, s3 = st.columns(3)

s1.metric("Total Assets", f"₹{total_assets:,}")
s2.metric("Loan Ratio", f"{ratio:.2f}")
s3.metric("Income per Dependent", f"₹{int(income/(dependents+1)):,}")

# ---------- BUTTON ----------
st.markdown("###")
if st.button("Evaluate Loan", use_container_width=True):

    data = {
        'no_of_dependents': dependents,
        'education': education,
        'self_employed': self_emp,
        'income_annum': income,
        'loan_amount': loan,
        'loan_term': term,
        'cibil_score': cibil if cibil != 0 else None,
        'residential_assets_value': res,
        'commercial_assets_value': com,
        'luxury_assets_value': lux,
        'bank_asset_value': bank
    }

    pred, prob = predict(data)
    risk = 1 - prob

    st.markdown("---")
    st.markdown("## 📈 Decision")

    d1, d2 = st.columns([1, 2])

    # ---------- RESULT ----------
    with d1:
        if pred == 1:
            st.success("Loan Approved")
        else:
            st.error("Loan Rejected")

        st.metric("Approval Probability", f"{prob:.2f}")
        st.metric("Risk Score", f"{risk:.2f}")

    # ---------- GAUGE ----------
    with d2:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk * 100,
            title={'text': "Risk Score"},
            gauge={
                'axis': {'range': [0, 100]},
                'bar': {'color': "#2563eb"},
                'steps': [
                    {'range': [0, 30], 'color': "#d1fae5"},
                    {'range': [30, 70], 'color': "#fef3c7"},
                    {'range': [70, 100], 'color': "#fee2e2"}
                ],
            }
        ))

        fig.update_layout(paper_bgcolor="white")
        st.plotly_chart(fig, use_container_width=True)

    # ---------- LABEL ----------
    if risk < 0.3:
        st.success("Low Risk Customer")
    elif risk < 0.6:
        st.warning("Medium Risk Customer")
    else:
        st.error("High Risk Customer")
