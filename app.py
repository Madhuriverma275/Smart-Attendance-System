import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Attendance Dashboard",
    page_icon="📊"
)

st.title("📊 Smart Attendance Dashboard")

try:
    df = pd.read_csv("attendance/attendance.csv")

    st.subheader("Attendance Records")
    st.dataframe(df)

    st.subheader("Total Attendance Records")
    st.metric("Records", len(df))

    if len(df) > 0:
        attendance_count = df["Name"].value_counts()

        st.subheader("Student-wise Attendance Count")
        st.bar_chart(attendance_count)

except FileNotFoundError:
    st.error("attendance.csv file not found!")

except Exception as e:
    st.error(f"Error: {e}")