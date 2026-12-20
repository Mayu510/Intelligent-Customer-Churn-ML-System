import streamlit as st
import pandas as pd
import joblib

model = joblib.load("churn_model.pkl")

st.title("Customer Churn Prediction")

st.write("Enter customer details to predict churn.")

customer = {}

customer["tenure"] = st.number_input(
    "Tenure (Months)", 0, 72, 12
)

customer["MonthlyCharges"] = st.number_input(
    "Monthly Charges", 18.25, 118.75, 50.0
)

customer["TotalCharges"] = st.number_input(
    "Total Charges", 0.0, 9000.0, 600.0
)

customer["Contract"] = st.selectbox(
    "Contract", ["Month-to-month", "One year", "Two year"]
)

customer["InternetService"] = st.selectbox(
    "Internet Service", ["DSL", "Fiber optic", "No"]
)

customer["PaymentMethod"] = st.selectbox(
    "Payment Method", [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

for feature in ["Partner", "Dependents", "PhoneService",
                "PaperlessBilling"]:

    customer[feature] = st.selectbox(feature, ["Yes", "No"])

if customer["PhoneService"] == "No":
    customer["MultipleLines"] = "No phone service"
else:
    customer["MultipleLines"] = st.selectbox(
        "Multiple Lines", ["Yes", "No"]
    )

for feature in ["OnlineSecurity", "OnlineBackup",
                "DeviceProtection", "TechSupport",
                "StreamingTV", "StreamingMovies"]:

    if customer["InternetService"] == "No":
        customer[feature] = "No internet service"
    else:
        customer[feature] = st.selectbox(feature, ["Yes", "No"])

if st.button("Predict Churn"):

    if customer["tenure"] == 0 and customer["TotalCharges"] != 0:

        st.error("Total charges must be zero for zero months of tenure.")

    else:
        try:
            customer_data = pd.DataFrame([customer])

            prediction = model.predict(customer_data)[0]

            probability = model.predict_proba(customer_data)[0][1]

            if prediction == 1:
                st.error("Customer may leave the service.")
            else:
                st.success("Customer may stay with the service.")

            st.write("Estimated Churn Probability:",
                     round(probability * 100, 2), "%")

            st.info("This prediction is an estimate, not a guarantee.")

        except Exception as e:
            st.error("Prediction failed. Please check customer details.")