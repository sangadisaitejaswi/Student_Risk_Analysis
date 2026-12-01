import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import os
def load_and_prepare_data("data/maths.csv"):
    import pandas as pd

    # Load the CSV file into a DataFrame
    df = pd.read_csv("data/maths.csv")

    # Create Result based on the final grade (G3)
    # G3 = 0 is treated as Dropout, not as a zero score
    df["Result"] = df["G3"].apply(
        lambda x: "Dropout" if x == 0 else ("Fail" if x <= 9 else "Pass")
    )

    # Convert G3 into percentage
    df["Percentage"] = (df["G3"] / 20) * 100

    # Calculate average alcohol consumption
    df["avg_alcohol"] = (df["Dalc"] + df["Walc"]) / 2

    # Calculate average education level of both parents
    df["parent_edu_avg"] = (df["Medu"] + df["Fedu"]) / 2

    # Calculate the grade trend from first period to final grade
    df["grade_trend"] = df["G3"] - df["G1"]

    # Count the number of "yes" values in support-related columns
    support_columns = ["schoolsup", "famsup", "paid"]
    df["total_support"] = (
        df[support_columns]
        .eq("yes")
        .sum(axis=1)
    )

    # Calculate the student's academic risk score
    df["risk_score"] = (
        (df["failures"] * 2)
        + (df["absences"] / 10)
        + df["avg_alcohol"]
        - df["studytime"]
    )

    # Calculate the average of G1 and G2
    df["g1_g2_avg"] = (df["G1"] + df["G2"]) / 2

    # Return the complete DataFrame with original and new columns
    return df

def calculate_statistics(df):
    import numpy as np

    # Exclude dropouts (G3 = 0) for academic performance calculations
    non_dropout = df[df["G3"] != 0]

    # Calculate the average final grade of non-dropout students
    class_avg_g3 = np.mean(non_dropout["G3"])

    # Calculate the number of students who passed (G3 >= 10)
    pass_count = np.sum(non_dropout["G3"] >= 10)

    # Calculate pass rate among non-dropout students only
    pass_rate = (pass_count / len(non_dropout)) * 100

    # Count students who dropped out (G3 = 0)
    dropout_count = np.sum(df["G3"] == 0)

    # Count students at risk of failing (G3 from 1 to 9)
    at_risk_count = np.sum((df["G3"] >= 1) & (df["G3"] <= 9))

    # Select G1, G2, and G3 for non-dropout students
    grades = non_dropout[["G1", "G2", "G3"]].to_numpy()

    # Calculate the correlation matrix using NumPy
    correlation_matrix = np.corrcoef(grades, rowvar=False)

    # Return all calculated statistics as a dictionary
    return {
        "class_avg_g3": class_avg_g3,
        "pass_rate": pass_rate,
        "dropout_count": dropout_count,
        "at_risk_count": at_risk_count,
        "correlation_matrix": correlation_matrix
    }


def generate_static_charts(df):
    import os
    import matplotlib.pyplot as plt

    # Create the output folder if it does not already exist
    os.makedirs("output", exist_ok=True)

    # -------------------------------
    # Chart 1: Average G3 by Study Time
    # -------------------------------

    # Calculate the average G3 for each studytime level
    avg_g3 = df.groupby("studytime")["G3"].mean()

    # Ensure all studytime levels (1, 2, 3, 4) are included
    avg_g3 = avg_g3.reindex([1, 2, 3, 4])

    # Create the bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(avg_g3.index, avg_g3.values)

    # Add chart title and axis labels
    plt.title("Average G3 by Study Time")
    plt.xlabel("Study Time (1=<2hrs, 2=2-5hrs, 3=5-10hrs, 4=>10hrs)")
    plt.ylabel("Average G3")

    # Set studytime levels on the X axis
    plt.xticks([1, 2, 3, 4])

    # Save the chart
    plt.tight_layout()
    plt.savefig("output/avg_g3_by_studytime.png")

    # Close the chart to free memory
    plt.close()

    # -------------------------------
    # Chart 2: Student Result Distribution
    # -------------------------------

    # Count students in each result category
    result_counts = df["Result"].value_counts()

    # Ensure the order is Pass, Fail, Dropout
    result_counts = result_counts.reindex(
        ["Pass", "Fail", "Dropout"],
        fill_value=0
    )

    # Create the pie chart
    plt.figure(figsize=(7, 7))
    plt.pie(
        result_counts.values,
        labels=result_counts.index,
        autopct="%1.1f%%"
    )

    # Add chart title
    plt.title("Student Result Distribution")

    # Save the pie chart
    plt.tight_layout()
    plt.savefig("output/pass_fail_dropout_pie.png")

    # Close the chart to free memory
    plt.close()

def generate_interactive_charts(df):
    import plotly.express as px

    # Define colors for each Result category
    result_colors = {
        "Pass": "green",
        "Fail": "red",
        "Dropout": "grey"
    }

    # -------------------------------
    # Chart 1: Study Time vs Final Grade
    # -------------------------------

    # Create an interactive scatter plot
    fig1 = px.scatter(
        df,
        x="studytime",
        y="G3",
        color="Result",
        color_discrete_map=result_colors,
        hover_data=["absences", "G1", "G2"],
        title="Study Time vs Final Grade (G3)"
    )

    # Display the interactive scatter plot
    fig1.show()

    # -------------------------------
    # Chart 2: Average G3 by Internet Access
    # -------------------------------

    # Calculate average G3 for students with and without internet access
    avg_g3_internet = (
        df.groupby("internet", as_index=False)["G3"]
        .mean()
    )

    # Create an interactive bar chart
    fig2 = px.bar(
        avg_g3_internet,
        x="internet",
        y="G3",
        color="internet",
        title="Average G3 by Internet Access"
    )

    # Display the interactive bar chart
    fig2.show()


    def print_summary(stats):
    # Print the formatted heading
    print("=" * 48)
    print("STUDENT ACADEMIC RISK INTELLIGENCE SYSTEM")
    print("ANALYSIS SUMMARY")
    print("=" * 48)

    # Print the calculated statistics in a clean format
    print(f"Total Students        : {stats['total_students']}")
    print(f"Class Average G3      : {stats['class_avg_g3']:.2f}")
    print(f"Pass Rate             : {stats['pass_rate']:.2f}%")
    print(f"At-Risk Count         : {stats['at_risk_count']}")
    print(f"Dropout Count         : {stats['dropout_count']}")

    # Print the closing line
    print("=" * 48)


if __name__ == "__main__":
    # Load the dataset and prepare all required features
    df = load_and_prepare_data("data/maths.csv")

    # Calculate summary statistics
    stats = calculate_statistics(df)

    # Generate and save static Matplotlib charts
    generate_static_charts(df)

    # Generate and display interactive Plotly charts
    generate_interactive_charts(df)

    # Print the analysis summary
    print_summary(stats)

    # Confirm that the analysis has completed successfully
    print("Analysis complete. Charts saved to output/ folder")
