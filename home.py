import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import math

st.title(" Mortgage Repayment Calculator")

#Sidebar Display
st.sidebar.header("Repayment Calculator🧮")
if st.sidebar.checkbox("Knowledge"):
    st.header("Breif Knowledge")
    st.write("A Mortgage Repayment Calculator is a simple online tool that helps you estimate how much you need to pay regularly to repay a home loan. By entering details such as the loan amount, interest rate, loan term, and repayment frequency, the calculator quickly shows your monthly or chosen repayment amount, the total interest you’ll pay over time, and the overall cost of the loan. It’s useful for planning your budget, comparing loan options, and understanding how extra repayments can save money and shorten your loan term. This tool makes it easier to make informed financial decisions before taking a mortgage.")

st.sidebar.title("Color Picker")
bg_color=st.sidebar.color_picker("Color Picker","#ffffff")
st.markdown(
    f"""
    <style>
        .stApp{{

            background-color:{bg_color};
        }}
    </style>
    """,
    unsafe_allow_html=True
)





#Input Data 
st.write("## Input Data")
col1,col2 = st.columns(2)
home_value = col1. number_input("Home Value",min_value=0,value=500000)
deposite = col1.number_input("Deposite",min_value=0,value=100000)
interest_rate=col2.number_input("Interest rate(in %)",min_value=0.0,value=4.5)
loan_term=col2.number_input("Loan term(in years)",min_value=1,value=10)


#Calculate the Replayments
loan_amount=home_value-deposite
monthly_interest_rate=(interest_rate/100)/12
number_of_payments=loan_term*12
monthly_payment = (
    loan_amount*(monthly_interest_rate*(1+monthly_interest_rate)**number_of_payments)
    /((1+monthly_interest_rate)** number_of_payments-1)
    
)


#Display the Repayments
total_payments = monthly_payment*number_of_payments
total_interest = total_payments-loan_amount

st.write("### Repayments")
col1,col2,col3=st.columns(3)
col1.metric(label="Monthly Repayments",value=f'4{monthly_payment:,.2f}')
col2.metric(label="Total Repayments",value=f'${total_payments:,.0f}')
col3.metric(label="Total Interest",value=f'${total_interest:,.0f}')


#Create a data-frame with payment schedule
schedule = []
remaining_balance = loan_amount
for i in range(1 ,number_of_payments +1 ):
    interest_payment = remaining_balance * monthly_interest_rate
    principal_payment=monthly_payment - interest_payment
    remaining_balance -= principal_payment
    year=math.ceil(i/12) #Calculate the year into the loan
    schedule.append(
        [
            i,
            monthly_payment,
            principal_payment,
            interest_payment,
            remaining_balance,year
        ]
    )


df=pd.DataFrame(
    schedule,
    columns=["Month","Payment","Principal","Interest","Remaining Balance","Year"],
    
)

#Display the Data-Frame as a chart
st.write("### Payment Schedule")
payment_df=df[["Year","Remaining Balance"]].groupby("Year").min()
st.line_chart(payment_df)

if st.sidebar.button("Send Snow"):
    st.snow()