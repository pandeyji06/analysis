import streamlit as st
import pandas as pd

st.set_page_config(page_title="Budget Dashboard", layout="wide")

st.title("📊 Government Budget Analytics (2014–2025)")

df = pd.read_csv("Budget 2014-2025.csv")

st.subheader("📄 Data Preview")
st.dataframe(df.head())

# ---------------------------
# Sidebar Filters
# ---------------------------
st.sidebar.header("Filters")

years = sorted(df["Year"].unique())
selected_years = st.sidebar.multiselect(
    "Select Year(s)",
    options=years,
    default=years
)

filtered_df = df[df["Year"].isin(selected_years)]

# ---------------------------
# KPIs
# ---------------------------
st.subheader("📌 Key Metrics")

total_plan = filtered_df["Total (Plan)"].sum()
total_non_plan = filtered_df["Total (Non-Plan)"].sum()
total_combined = filtered_df["Total Plan & Non-Plan"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Plan", f"{total_plan:,.2f}")
col2.metric("Total Non-Plan", f"{total_non_plan:,.2f}")
col3.metric("Combined Budget", f"{total_combined:,.2f}")

# ---------------------------
# Charts
# ---------------------------
st.subheader("📉 Visual Analytics")

tab1, tab2, tab3 = st.tabs([
    "Total Budget by Year",
    "Plan vs Non-Plan",
    "Ministry-wise Budget"
])

with tab1:
    st.write("### Total Budget by Year")
    chart_data = (
        df.groupby("Year")["Total Plan & Non-Plan"]
        .sum()
        .reset_index()
        .set_index("Year")
    )
    st.bar_chart(chart_data)

with tab2:
    st.write("### Plan vs Non-Plan Spending")
    pivot_data = (
        df.groupby("Year")[["Total (Plan)", "Total (Non-Plan)"]]
        .sum()
        .reset_index()
        .set_index("Year")
    )
    st.line_chart(pivot_data)

with tab3:
    st.write("### Highest Spending Ministries (selected years)")
    ministry_data = (
        filtered_df.groupby("Ministry Name")["Total Plan & Non-Plan"]
        .sum()
        .sort_values(ascending=False)
        .head(15)
        .reset_index()
        .set_index("Ministry Name")
    )
    st.bar_chart(ministry_data)

# ---------------------------
# Detailed Table
# ---------------------------
st.subheader("📘 Filtered Detailed Data")
st.dataframe(filtered_df)
