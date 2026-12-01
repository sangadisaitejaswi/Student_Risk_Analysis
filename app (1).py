
# ============================================
# Student Academic Risk Intelligence System
# Initial Setup + KPI Cards
# ============================================

import streamlit as st
import pandas as pd
import plotly.express as px


# --------------------------------------------
# Page Configuration
# --------------------------------------------
st.set_page_config(
    page_title="Student Academic Risk Intelligence System",
    layout="wide",
    page_icon="🎓"
)


# --------------------------------------------
# Load Data
# --------------------------------------------
df = pd.read_csv("maths.csv")


# --------------------------------------------
# Feature Engineering
# --------------------------------------------

# Result: Pass / Fail based on G3
df["Result"] = df["G3"].apply(lambda x: "Pass" if x >= 10 else "Fail")

# Percentage based on final grade (G3)
df["Percentage"] = (df["G3"] / 20) * 100

# Average alcohol consumption
df["avg_alcohol"] = (df["Dalc"] + df["Walc"]) / 2

# Average parental education
df["parent_edu_avg"] = (df["Medu"] + df["Fedu"]) / 2

# Grade trend from G1 to G2 to G3
df["grade_trend"] = (
    (df["G2"] - df["G1"]) +
    (df["G3"] - df["G2"])
)

# Total academic support
df["total_support"] = (
    df["schoolsup"].map({"yes": 1, "no": 0}) +
    df["famsup"].map({"yes": 1, "no": 0}) +
    df["paid"].map({"yes": 1, "no": 0})
)

# Risk score
df["risk_score"] = (
    (df["G3"] < 10).astype(int) +
    (df["absences"] > df["absences"].median()).astype(int) +
    (df["studytime"] < 2).astype(int)
)

# Average of G1 and G2
df["g1_g2_avg"] = (df["G1"] + df["G2"]) / 2


# --------------------------------------------
# Main Dashboard Title
# --------------------------------------------
st.title("🎓 Student Academic Risk Intelligence System")


# --------------------------------------------
# Prepare KPI Data
# --------------------------------------------

# Exclude dropout students for academic calculations
# Assumes the dataset contains a "dropout" indicator if available
if "dropout" in df.columns:
    non_dropout_df = df[df["dropout"] == 0]
else:
    non_dropout_df = df


total_students = len(df)

# Class Average G3 excluding dropouts
class_average_g3 = round(non_dropout_df["G3"].mean(), 2)

# Pass count and Pass Rate excluding dropouts
pass_count = (non_dropout_df["G3"] >= 10).sum()
non_dropout_count = len(non_dropout_df)

pass_rate = round(
    (pass_count / non_dropout_count) * 100, 1
) if non_dropout_count > 0 else 0.0

# At-Risk students: G3 between 1 and 9
at_risk_count = df["G3"].between(1, 9).sum()


# --------------------------------------------
# KPI Cards - One Row
# --------------------------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Students",
        value=total_students
    )

with col2:
    st.metric(
        label="Class Average G3",
        value=f"{class_average_g3:.2f}"
    )

with col3:
    st.metric(
        label="Pass Rate %",
        value=f"{pass_rate:.1f}%"
    )

with col4:
    st.metric(
        label="At-Risk Count",
        value=at_risk_count
    )
# ============================================
# 📊 Performance Charts
# ============================================

st.subheader("📊 Performance Charts")

# Create two columns to display charts side by side
col1, col2 = st.columns(2)

# --------------------------------------------
# Left Chart - Study Time vs Final Grade
# --------------------------------------------
with col1:
    fig_scatter = px.scatter(
        df,
        x="studytime",
        y="G3",
        color="Result",
        hover_data=["absences", "G1", "G2"],
        title="Study Time vs Final Grade",
        color_discrete_map={
            "Pass": "green",
            "Fail": "red",
            "Dropout": "grey"
        }
    )

    st.plotly_chart(
        fig_scatter,
        use_container_width=True
    )


# --------------------------------------------
# Right Chart - Average G3 by Internet Access
# --------------------------------------------
with col2:
    internet_avg = (
        df.groupby("internet", as_index=False)["G3"]
        .mean()
    )

    fig_bar = px.bar(
        internet_avg,
        x="internet",
        y="G3",
        title="Average G3 by Internet Access"
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )
# ============================================
# 🚨 Student Analysis Table
# ============================================

st.subheader("🚨 Student Analysis Table")

# Dropdown to filter students by their result
result_filter = st.selectbox(
    "Filter by Result",
    ["All", "Pass", "Fail", "Dropout"]
)

# Apply the selected filter
if result_filter == "All":
    filtered_df = df
else:
    filtered_df = df[df["Result"] == result_filter]

# Select only the required columns for the analysis table
analysis_columns = [
    "G1",
    "G2",
    "G3",
    "Result",
    "Percentage",
    "absences",
    "studytime",
    "failures",
    "risk_score"
]

# Display the filtered student data
st.dataframe(
    filtered_df[analysis_columns],
    use_container_width=True
)


# ============================================
# ⚠️ At-Risk Students
# ============================================

st.subheader("⚠️ At-Risk Students")

# Select students whose G3 score is between 1 and 9
at_risk_df = df[df["G3"].between(1, 9)].copy()

# Sort by G3 ascending so the worst performers appear first
at_risk_df = at_risk_df.sort_values(
    by="G3",
    ascending=True
)

# Select only the required columns
at_risk_columns = [
    "G1",
    "G2",
    "G3",
    "absences",
    "studytime",
    "failures"
]

# Display the total number of at-risk students
st.write(f"Total at-risk students: {len(at_risk_df)}")

# Display the at-risk student table
st.dataframe(
    at_risk_df[at_risk_columns],
    use_container_width=True
)
