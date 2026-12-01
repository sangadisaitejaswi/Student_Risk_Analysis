
# 🎓 Student Risk Analysis

## 📌 Overview

Student Risk Analysis is a machine learning-based project designed to analyze student academic performance and identify students who may be at risk of failing or dropping out.

The system analyzes various academic and behavioral factors such as previous grades, study time, failures, absences, parental education, and support received by students.

The project provides data analysis, academic risk assessment, student performance insights, and prediction through a user-friendly Streamlit dashboard and FastAPI backend.

---

## 🎯 Objectives

- Analyze student academic performance.
- Identify students who are at risk of failing.
- Identify students who may be at risk of dropping out.
- Calculate student academic risk scores.
- Analyze factors affecting student performance.
- Predict the expected final academic result.
- Provide visual insights through an interactive dashboard.
- Provide APIs for accessing student analysis and predictions.

---

## 🛠️ Technologies Used

- **Python**
- **Pandas** – Data processing and analysis
- **NumPy** – Numerical calculations
- **Matplotlib** – Data visualization
- **Plotly** – Interactive visualizations
- **FastAPI** – Backend API
- **Pydantic** – Data validation
- **Uvicorn** – API server
- **Streamlit** – Interactive dashboard

---

## 📂 Project Structure

```text
student-risk-analysis/
│
├── app.py                 # Streamlit frontend/dashboard
├── main.py                # FastAPI backend
├── analayis.py            # Data analysis and processing
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
│
├── data/
│   └── maths.csv          # Student dataset
│
└── output/                # Generated analysis/output files
