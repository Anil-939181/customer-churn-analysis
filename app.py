import streamlit as st
import pandas as pd
import numpy as np
import joblib
rf_model = joblib.load("rf_churn_model.pkl")
X_test = joblib.load("X_test.pkl")
st.title("📊 Customer Churn Risk Dashboard")
st.write("Telecom Customer Churn Prediction & Retention Insights")

customer_index = st.selectbox(
    "Select a customer record",
    X_test.index
)

customer_data = X_test.loc[[customer_index]]
churn_prob = rf_model.predict_proba(customer_data)[0][1]

if churn_prob < 0.4:
    risk = "Low Risk"
    action = "Upsell / Cross-sell opportunities"
elif churn_prob < 0.7:
    risk = "Medium Risk"
    action = "Proactive engagement & loyalty offers"
else:
    risk = "High Risk"
    action = "Immediate retention campaign & contract upgrade"
st.metric("Churn Probability", f"{churn_prob:.2f}")
st.metric("Risk Segment", risk)

if customer_data["high_value_customer"].values[0] == 1:
    st.success("High Value Customer")
else:
    st.info("Low Value Customer")

st.write("### 🧠 Recommended Business Action")
st.write(action)

