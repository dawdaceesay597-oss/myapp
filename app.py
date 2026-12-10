import streamlit as st
import pandas as pd
import os
import csv
from io import BytesIO

FILE = "data.csv"
REGIONS = ["Banjul", "Kanifing", "Brikama", "Mansakonko", "Kerewan", "Kuntaur", "Janjanbureh", "Basse"]
QUALIFICATIONS = ["Diploma", "Advanced Diploma", "Degree", "Masters", "Other"]
GENDERS = ["Male", "Female", "Prefer not to say"]

st.set_page_config(page_title="GRCT Data Platform", page_icon="🇬🇲", layout="centered")

# --- NICE GRCT HEADER / LOGO ---
st.markdown("""
<div style="background-color:#0E7A3E; padding:20px; border-radius:15px; text-align:center;">
  <h1 style="color:white; margin:0;">🇬🇲 GRCT</h1>
  <p style="color:#FFD700; font-size:20px; margin:0;"><b>Gambian Research & Consultancy Technology</b></p>
  <p style="color:white; margin:5px 0 0 0;">Data Collection & Analysis Platform</p>
</div>
""", unsafe_allow_html=True)
st.write("")

# --- FORM ---
st.header("📝 Add New Respondent")
with st.form("form"):
    name = st.text_input("Full Name *")
    phone = st.text_input("Phone Number (e.g. 3712345)")
    age = st.number_input("Age", min_value=10, max_value=100, value=25)
    gender = st.selectbox("Gender", GENDERS)
    region = st.selectbox("Region", REGIONS)
    qual = st.selectbox("Qualification", QUALIFICATIONS)
    score = st.slider("Satisfaction (1-5) - 1=Very Low, 5=Very High", 1, 5, 5)
    comments = st.text_area("Comments / Suggestions (optional)")
    submitted = st.form_submit_button("✅ Save Response")
    if submitted:
        if not name:
            st.warning("Please enter a name")
        else:
            exists = os.path.exists(FILE)
            with open(FILE, "a", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                if not exists:
                    w.writerow(["Name", "Phone", "Age", "Gender", "Region", "Qualification", "Satisfaction", "Comments"])
                w.writerow([name, phone, age, gender, region, qual, score, comments])
            st.success(f"Saved! Thank you {name} 🙏")

# --- ANALYSIS ---
st.header("📊 Analysis")
if os.path.exists(FILE):
    df = pd.read_csv(FILE)
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Respondents", len(df))
    col2.metric("Avg Satisfaction", f"{df['Satisfaction'].mean():.2f} / 5")
    col3.metric("Avg Age", f"{df['Age'].mean():.1f}")

    st.subheader("By Region")
    st.bar_chart(df["Region"].value_counts())

    st.subheader("By Gender")
    st.bar_chart(df["Gender"].value_counts())

    st.subheader("Avg Satisfaction by Qualification")
    st.bar_chart(df.groupby("Qualification")["Satisfaction"].mean())

    st.subheader("All Data")
    st.dataframe(df)

    # --- DOWNLOAD ---
    st.subheader("⬇️ Download Data")
    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download as CSV", csv_data, "GRCT_data.csv", "text/csv")

    # Excel
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="GRCT Data")
    st.download_button("Download as Excel 📥", output.getvalue(), "GRCT_data.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
else:
    st.info("No data yet. Add your first respondent above.")