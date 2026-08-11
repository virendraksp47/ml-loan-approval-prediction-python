import streamlit as st
import pickle as pkl
import pandas as pd

model = pkl.load(open("models/model.pkl", "rb"))
scaler = pkl.load(open("models/scaler.pkl", "rb"))

st.header("Loan Prediction App")

no_of_dep=st.slider("Choose no of dependents",0,5)

grad=st.selectbox("Chosse education",["Graduated","Not Graduated"])
self_emp=st.selectbox("Self Employed",["Yes","No"])
annual_income=st.slider("Choose Annual income",0,10000000)
loan_amount=st.slider("Choose loan amount",0,10000000)
loan_dur=st.slider("Choss loan duration",0,24)
cibil=st.slider("Choose cibil score",0,1000)
assets=st.slider("Choose assets",0,10000000)

if grad=="Graduated":
    grad_s=1
else:
    grad_s=0

if self_emp=="No":
    emp_s=0
else:
    emp_s=1

if st.button("Predict"):

    pred_data = pd.DataFrame(
    [[no_of_dep, grad_s, emp_s, annual_income,
      loan_amount, loan_dur, cibil, assets]],
    columns=[
        "no_of_dependents",
        "education",
        "self_employed",
        "income_annum",
        "loan_amount",
        "loan_term",
        "cibil_score",
        "Assets"
    ]
)
    pred_data=scaler.transform(pred_data)
    predict=model.predict(pred_data)
    if predict==1:
        st.markdown("Loan is Approved")
    else:
        st.markdown("Loan is Rejected")