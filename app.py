import streamlit as st
import pandas as pd

st.set_page_config(page_title="Churn Assistant", page_icon="📊")
st.title(" Customer Churn Assistant")
st.write("AI app to predict which customer will leave. Built by Zunaira-coder.")

st.sidebar.header("Customer Details")
tenure = st.sidebar.slider("Tenure (months)", 0, 72, 12)
monthly = st.sidebar.number_input("Monthly Charges", 20, 200, 70)
total = st.sidebar.number_input("Total Charges", 0, 9000, 800)
contract = st.sidebar.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
support = st.sidebar.selectbox("Tech Support", ["Yes", "No"])

if st.button("Predict Churn"):
    risk = 0
    if contract == "Month-to-month":
        risk += 40
    if support == "No":
        risk += 20
    if tenure < 12:
        risk += 20
    if monthly > 80:
        risk += 10
    risk = min(risk, 95)
    st.metric("Churn Risk", f"{risk}%")
    if risk > 60:
        st.error("⚠️ High Risk - Offer discount / call customer")
    elif risk > 30:
        st.warning("Medium Risk - Send retention offer")
    else:
        st.success("✅ Low Risk - Happy Customer")

st.divider()
st.subheader("Bulk Prediction - Upload CSV")
file = st.file_uploader("Upload customer CSV", type=["csv"])
if file:
    df = pd.read_csv(file)
    st.dataframe(df.head())
    st.success(f"Loaded {len(df)} customers successfully!")
