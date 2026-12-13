import streamlit as st
import pandas as pd

st.set_page_config(page_title="Customer Churn Assistant", page_icon="📊")
st.title("📊 Customer Churn Assistant")
st.write("Predict which customers are likely to leave.")

# Sidebar inputs
st.sidebar.header("Customer Details")
tenure = st.sidebar.slider("Tenure (months)", 0, 72, 12)
monthly = st.sidebar.number_input("Monthly Charges ($)", 0, 200, 70)
contract = st.sidebar.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.sidebar.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])

if st.button("Predict Churn"):
    # Simple risk logic
    risk = 20
    if contract == "Month-to-month":
        risk += 30
    if internet == "Fiber optic":
        risk += 10
    if tenure < 12:
        risk += 20
    if monthly > 80:
        risk += 10
    if risk > 95:
        risk = 95

    # KPI Metrics
    st.subheader("Result")
    col1, col2, col3 = st.columns(3)
    col1.metric("Churn Risk", f"{risk}%")
    col2.metric("Tenure", f"{tenure} months")
    col3.metric("Monthly Charges", f"${monthly}")

    if risk >= 70:
        st.error(f"🔴 High Risk - {risk}% - Send retention offer NOW")
        action = "Send retention offer NOW"
    elif risk >= 40:
        st.warning(f"🟡 Medium Risk - {risk}% - Send retention offer")
        action = "Send retention offer"
    else:
        st.success(f"🟢 Low Risk - {risk}% - Customer is Safe")
        action = "Customer is Safe"

    # Chart
    st.subheader("Churn Risk Breakdown")
    chart_data = pd.DataFrame({
        "Factor": ["Contract", "Tenure", "Charges", "Internet"],
        "Impact": [30 if contract=="Month-to-month" else 5, 20 if tenure<12 else 5, 10 if monthly>80 else 3, 10 if internet=="Fiber optic" else 2]
    })
    st.bar_chart(chart_data.set_index("Factor"))

    # Download Button
    result_df = pd.DataFrame([{
        "Tenure": tenure,
        "Monthly Charges": monthly,
        "Contract": contract,
        "Internet": internet,
        "Churn Risk %": risk,
        "Action": action
    }])
    st.download_button(
        label="📥 Download Result as CSV",
        data=result_df.to_csv(index=False),
        file_name="churn_result.csv",
        mime="text/csv"
    )
    st.success("Report ready to download!")
