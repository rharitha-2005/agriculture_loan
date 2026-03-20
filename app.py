import streamlit as st
import sqlite3
import pandas as pd
import numpy as np
import random
import matplotlib.pyplot as plt
from datetime import datetime

st.set_page_config(page_title="BharatKredit AI", layout="wide")

# Scrolling text at top
st.markdown("""
<style>
.scroll-bar {
    background: #1a5f2a;
    color: white;
    padding: 10px 0;
    font-size: 1.1rem;
    font-weight: 600;
    margin-bottom: 1rem;
}
.scroll-bar marquee {
    font-family: inherit;
}
/* Apply Loan and action buttons - green */
.stButton > button {
    background-color: #1a5f2a !important;
    color: white !important;
    font-weight: 600;
    border: none;
}
.stButton > button:hover {
    background-color: #2d8a3e !important;
    color: white !important;
}
</style>
<div class="scroll-bar">
<marquee behavior="scroll" direction="left" scrollamount="6">Sri Venkateswara College of Engineering , Tirupati.</marquee>
</div>
""", unsafe_allow_html=True)

# Banner image
banner_path = "BharatKredit.jpg"
st.image(banner_path, use_container_width=True)



# -----------------------------
# DATABASE
# -----------------------------

conn = sqlite3.connect("farmer_ai.db",check_same_thread=False)
c = conn.cursor()

def init_db():

    c.execute("""CREATE TABLE IF NOT EXISTS farmers(
    name TEXT,
    region TEXT,
    crop TEXT,
    practice TEXT,
    lat REAL,
    lon REAL
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS loans(
    farmer TEXT,
    amount INTEGER,
    status TEXT,
    score INTEGER,
    date TEXT
    )""")

    conn.commit()

init_db()

# -----------------------------
# FARMER DATA
# -----------------------------

farmers = [
("Raju","Andhra Pradesh","Rice","organic",15.9,80.6),
("Meena","Maharashtra","Cotton","chemical",19.7,75.3),
("Singh","Punjab","Wheat","traditional",30.9,75.8),
("Arun","Tamil Nadu","Sugarcane","drip irrigation",11.0,78.6),
("Rahul","Karnataka","Millets","organic",15.3,75.7),
("Suresh","Telangana","Rice","organic",17.3,78.4),
("Lakshmi","Kerala","Coconut","organic",10.8,76.2),
("Prakash","Gujarat","Groundnut","traditional",22.3,72.6),
("Anita","Rajasthan","Millets","organic",26.9,75.7),
("Vikram","Haryana","Wheat","chemical",29.1,76.9),

("Deepak","Uttar Pradesh","Sugarcane","traditional",26.8,80.9),
("Kiran","Madhya Pradesh","Soybean","chemical",23.2,77.4),
("Naveen","Bihar","Rice","organic",25.6,85.1),
("Pooja","West Bengal","Rice","traditional",22.5,88.3),
("Ajay","Odisha","Pulses","organic",20.2,85.8),
("Manoj","Chhattisgarh","Rice","traditional",21.2,81.6),
("Harish","Jharkhand","Maize","chemical",23.6,85.2),
("Ramesh","Assam","Tea","organic",26.1,91.7),
("Sanjay","Himachal Pradesh","Apple","organic",31.1,77.1),
("Tsering","Ladakh","Barley","traditional",34.1,77.6)
]

c.execute("DELETE FROM farmers")

for f in farmers:
    c.execute("INSERT INTO farmers VALUES(?,?,?,?,?,?)",f)

conn.commit()

# -----------------------------
# AI CREDIT SCORE
# -----------------------------

def credit_score():
    return random.randint(50,95)

# -----------------------------
# CROP RISK
# -----------------------------

def crop_risk():
    return random.choice(["Low","Medium","High"])

# -----------------------------
# LOAN RECOMMENDATION
# -----------------------------

def recommend_loans(score):

    loans = [

("Premium Farm Loan","500000","4%"),
("Advanced Equipment Loan","700000","4.5%"),
("Green Agriculture Loan","450000","4.8%"),
("Farm Expansion Loan","300000","5%"),
("Organic Farming Loan","250000","5.2%"),
("Smart Irrigation Loan","220000","5.5%"),
("Seasonal Crop Loan","200000","6%"),
("Drip Irrigation Loan","180000","6.2%"),
("Seed Loan","150000","6.5%"),
("Livestock Loan","170000","6.8%"),

("Farm Machinery Loan","350000","5.6%"),
("Agri Storage Loan","280000","5.7%"),
("Solar Pump Loan","190000","5.4%"),
("Crop Insurance Loan","90000","6.9%"),
("Rural Development Loan","210000","5.9%"),
("Paddy Loan","140000","6%"),
("Wheat Loan","130000","6.2%"),
("Cotton Loan","160000","6.1%"),
("Sugarcane Loan","220000","6.3%"),
("Millet Loan","100000","5.8%")
]

    rec = []

    for loan in loans:

        if score>80:
            rec.append(loan)

        elif score>60:
            if "Premium" not in loan[0]:
                rec.append(loan)

        else:
            if "Premium" not in loan[0] and "Advanced" not in loan[0]:
                rec.append(loan)

    return rec

# -----------------------------
# CHATBOT
# -----------------------------

def chatbot(msg):

    msg = msg.lower()

    if "loan" in msg:
        return "Farmers can apply for crop loans, machinery loans, and irrigation loans."

    elif "pm kisan" in msg:
        return "PM-Kisan provides ₹6000 yearly support to farmers."

    elif "insurance" in msg:
        return "Pradhan Mantri Fasal Bima Yojana protects crops from natural disasters."

    elif "subsidy" in msg:
        return "Government provides subsidies for irrigation, fertilizers, and seeds."

    else:
        return "I am here to help farmers with loans and schemes."

# -----------------------------
# SIDEBAR MENU
# -----------------------------

menu = st.sidebar.selectbox("Menu",[
"Farmer Dashboard",
"Loan Calculator",
"Government Schemes",
"AI Chatbot",
"Admin Dashboard",
"AI Analytics"
])

# -----------------------------
# FARMER DASHBOARD
# -----------------------------

if menu=="Farmer Dashboard":

    st.title("Farmer Loan Dashboard")

    df = pd.read_sql("SELECT * FROM farmers",conn)

    farmer = st.selectbox("Select Farmer",df["name"])

    f = df[df["name"]==farmer].iloc[0]

    st.write("Region:",f.region)
    st.write("Crop:",f.crop)

    score = credit_score()

    risk = crop_risk()

    st.metric("AI Credit Score",score)

    st.metric("Crop Risk",risk)

    loans = recommend_loans(score)

    st.subheader("Loan Recommendations")

    loan_choice = st.selectbox("Choose Loan",[l[0] for l in loans])

    amount = st.number_input("Loan Amount",10000,1000000)

    if st.button("Apply Loan"):

        status = "Approved" if score>65 else "Rejected"

        c.execute("INSERT INTO loans VALUES(?,?,?,?,?)",
        (farmer,amount,status,score,str(datetime.now())))

        conn.commit()

        st.success(f"Loan {status}")

        report = pd.DataFrame({
        "Farmer":[farmer],
        "Score":[score],
        "Risk":[risk],
        "Loan":[loan_choice],
        "Amount":[amount],
        "Status":[status]
        })

        csv = report.to_csv(index=False)

        st.download_button("Download Report",csv,"loan_report.csv")

# -----------------------------
# LOAN CALCULATOR
# -----------------------------

elif menu=="Loan Calculator":

    st.title("Loan Eligibility Calculator")

    income = st.number_input("Monthly Income")

    land = st.number_input("Land Acres")

    debt = st.number_input("Existing Debt")

    if st.button("Calculate"):

        score = int((income*0.3)+(land*20)-(debt*0.1))

        st.metric("Eligibility Score",score)

        if score>60:
            st.success("Eligible for Loan")

        else:
            st.error("Low Eligibility")

# -----------------------------
# GOVT SCHEMES
# -----------------------------

elif menu=="Government Schemes":

    st.title("Farmer Government Schemes")

    schemes = {

"PM-Kisan":"₹6000 yearly income support",

"Crop Insurance":"Pradhan Mantri Fasal Bima Yojana",

"Soil Health Card":"Soil nutrient monitoring",

"PM Irrigation":"Pradhan Mantri Krishi Sinchai Yojana",

"Kisan Credit Card":"Easy credit for farmers"

}

    for s in schemes:

        st.subheader(s)

        st.write(schemes[s])

# -----------------------------
# CHATBOT
# -----------------------------

elif menu=="AI Chatbot":

    st.title("Farmer AI Assistant")

    msg = st.text_input("Ask Question")

    if msg:

        st.write(chatbot(msg))

# -----------------------------
# ADMIN DASHBOARD
# -----------------------------

elif menu=="Admin Dashboard":

    st.title("Admin Panel")

    df = pd.read_sql("SELECT * FROM loans",conn)

    st.dataframe(df)

    st.metric("Total Loans",len(df))

    approved = len(df[df.status=="Approved"])

    st.metric("Approved Loans",approved)

# -----------------------------
# AI ANALYTICS
# -----------------------------

elif menu=="AI Analytics":

    st.title("AI Analytics")

    df = pd.read_sql("SELECT * FROM loans",conn)

    if len(df)>0:

        fig = plt.figure()

        df["score"].hist()

        st.pyplot(fig)

        fig2 = plt.figure()

        df["amount"].plot(kind="bar")

        st.pyplot(fig2)

    else:

        st.info("No data yet")