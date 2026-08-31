import streamlit as st
import pandas as pd 
import joblib

model = joblib.load('../Models/Risk_model1.pkl')

st.title("Healthcare Risk Startisfication App")

age = st.number_input("Enter Age", min_value=0)
length_of_stay = st.number_input("Enter Length of Stay (in days)", min_value=0)
treatment_cost = st.number_input("Enter Treatment Cost", min_value=0.0)
AbnormalLabCount = st.number_input("Enter AbnormalLabCount", min_value=0)

if st.button("Predict"):
    input_data = pd.DataFrame([[age, length_of_stay, treatment_cost , AbnormalLabCount]], 
                              columns=['Age', 'LengthofStay', 'TreatementCost', 'AbnormalLabCount'])
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.write(f"Risk Prediction: {'High Risk' if prediction == 1 else 'Low Risk'}")
    st.write(f"Risk Probability: {round(probability ,2 )}")


