import streamlit as st
import pandas as pd
from datetime import date
import os

st.set_page_config(page_title="Alberto's Job Tracker", layout="wide")

CSV_FILE = "applications.csv"

# Load data
if os.path.exists(CSV_FILE):
    df = pd.read_csv(CSV_FILE)
else:
    df = pd.DataFrame(columns=[
        "Date", "Company", "Job Title", "Req Number",
        "Status", "Job Description Link", "Notes", "Resume Version"
    ])

# Sidebar form
with st.sidebar:
    st.header("➕ Add New Application")
    with st.form("add_form"):
        company = st.text_input("Company *")
        job_title = st.text_input("Job Title *")
        req_num = st.text_input("Req Number")
        status = st.selectbox("Status", 
                              ["Applied", "Interview", "Offer", "Rejected", "Ghosted", "Withdrawn"])
        desc_link = st.text_input("Job Description URL")
        notes = st.text_area("Notes")
        resume_version = st.text_input("Resume Version")
        submitted = st.form_submit_button("Save Application")

        if submitted:
            if company and job_title:
                new_row = pd.DataFrame([{
                    "Date": date.today().isoformat(),
                    "Company": company,
                    "Job Title": job_title,
                    "Req Number": req_num,
                    "Status": status,
                    "Job Description Link": desc_link,
                    "Notes": notes,
                    "Resume Version": resume_version 
                }])
                df = pd.concat([df, new_row], ignore_index=True)
                df.to_csv(CSV_FILE, index=False)
                st.success("Saved!")
                st.rerun()
            else:
                st.error("Company and Job Title are required.")

# Dashboard
st.title("📋 Job Tracker")

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Apps", len(df))
col2.metric("Interviewing", len(df[df["Status"]=="Interview"]) if not df.empty else 0)
col3.metric("Offers", len(df[df["Status"]=="Offer"]) if not df.empty else 0)

# Analytics chart
st.subheader("📊 Status Breakdown")
if not df.empty:
    st.bar_chart(df["Status"].value_counts())
else:
    st.info("Add your first application using the sidebar.")

# Filtering
col_f1, col_f2 = st.columns(2)
with col_f1:
    status_filter = st.multiselect("Filter by Status", 
                                   options=df["Status"].unique() if not df.empty else [],
                                   default=[])
with col_f2:
    company_filter = st.multiselect("Filter by Company",
                                    options=df["Company"].unique() if not df.empty else [],
                                    default=[])

filtered_df = df.copy()
if status_filter:
    filtered_df = filtered_df[filtered_df["Status"].isin(status_filter)]
if company_filter:
    filtered_df = filtered_df[filtered_df["Company"].isin(company_filter)]

filtered_df = filtered_df.sort_values("Date", ascending=False)

st.subheader("✏️ Edit / Delete Applications (Full List)")
edited_df = st.data_editor(
    df,                         # use the full dataframe, not filtered
    num_rows="dynamic",
    use_container_width=True,
    key="full_editor"
)
if st.button("💾 Save changes"):
    edited_df.to_csv(CSV_FILE, index=False)
    st.success("All changes saved!")
    st.rerun()
