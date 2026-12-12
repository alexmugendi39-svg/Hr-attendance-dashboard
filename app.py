import streamlit as st
import pandas as pd

st.set_page_config(page_title="HR Attendance Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("hr_attendance.csv")
    df["date"] = pd.to_datetime(df["date"])
    df["attendance_rate"] = df["present"] / df["total_staff"] * 100
    return df

df = load_data()

st.title("HR Attendance Dashboard")
st.caption("Staff Attendance - HR Manager View")
st.write("""
Track daily staff attendance by department and date.
Use the filters on the left to explore a specific department or day.
Last updated: Friday 11 December 2026 at 08:30.
""")

# Filters
st.sidebar.header("Filters")
depts = ["All Departments"] + sorted(df["department"].unique().tolist())
selected_dept = st.sidebar.selectbox("Select Department", depts)
dates = ["All Dates"] + sorted(df["date"].dt.strftime("%Y-%m-%d").unique().tolist())
selected_date = st.sidebar.selectbox("Select Date", dates)

filtered = df.copy()
if selected_dept != "All Departments":
    filtered = filtered[filtered["department"] == selected_dept]
if selected_date != "All Dates":
    filtered = filtered[filtered["date"].dt.strftime("%Y-%m-%d") == selected_date]

# KPIs
total_present = int(filtered["present"].sum())
total_absent = int(filtered["absent"].sum())
total_staff = int(filtered["total_staff"].sum())
avg_rate = (total_present / total_staff * 100) if total_staff>0 else 0

k1, k2, k3 = st.columns(3)
k1.metric("Total Present", f"{total_present:,}")
k2.metric("Total Absent", f"{total_absent:,}")
k3.metric("Attendance Rate", f"{avg_rate:.1f}%")

st.divider()

# Chart 1 - Trend
st.subheader("1. Attendance Trend by Day")
daily = filtered.groupby("date")["attendance_rate"].mean()
st.line_chart(daily)

# Chart 2 - By Department
st.subheader("2. Attendance Rate by Department")
by_dept = filtered.groupby("department")["attendance_rate"].mean().sort_values(ascending=False)
st.bar_chart(by_dept)

# Chart 3 - Absent by Department
st.subheader("3. Absent by Department")
absent_by_dept = filtered.groupby("department")["absent"].sum().sort_values(ascending=False)
st.bar_chart(absent_by_dept)

st.caption("Built for HR Managers. Data updates daily. v1.0")
