import streamlit as st
import pandas as pd
import os
import csv

FILE = "data.csv"
REGIONS = ["Banjul", "Kanifing", "Brikama", "Mansakonko", "Kerewan", "Kuntaur", "Janjanbureh", "Basse"]
QUALIFICATIONS = ["Diploma", "Advanced Diploma", "Degree"]

st.set_page_config(page_title="GRCT Data App", layout="centered")
st.title("GRCT - Gambian Research & Consultancy Technology")
st.write("Data Collection & Analysis Platform")

st.header("Add New Respondent")
with st.form("form"):
    name = st.text_input("Full Name")
    region = st.selectbox("Region", REGIONS)
    qual = st.selectbox("Qualification", QUALIFICATIONS)
    score = st.slider("Satisfaction (1-5)", 1, 5, 5)
    submitted = st.form_submit_button("Save Response")
    if submitted:
        exists = os.path.exists(FILE)
        with open(FILE, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if not exists:
                w.writerow(["Name", "Region", "Qualification", "Satisfaction"])
            w.writerow([name, region, qual, score])
        st.success(f"Saved! Thank you {name}")

st.header("Analysis")
if os.path.exists(FILE):
    df = pd.read_csv(FILE)
    st.write(f"**Total respondents:** {len(df)}")
    st.write(f"**Overall Avg Satisfaction:** {df['Satisfaction'].mean():.2f}")
    st.subheader("By Region")
    st.bar_chart(df["Region"].value_counts())
    st.subheader("Avg Satisfaction by Qualification")
    st.bar_chart(df.groupby("Qualification")["Satisfaction"].mean())
    st.subheader("All Data")
    st.dataframe(df)
else:
    st.info("No data yet. Add your first respondent above.")