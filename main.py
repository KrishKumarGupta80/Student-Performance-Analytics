import pandas as pd
import numpy as np

# Load datasets
df1 = pd.read_csv("datasets/student_performance.csv")
df2 = pd.read_csv("datasets/student_exam_scores.csv")

print("========== DATA PREPROCESSING ==========")

# Check duplicate records
print("\nDuplicate IDs in Dataset 1:")
print(df1[df1.duplicated("student_id", keep=False)])

# Remove duplicate student records
df1 = df1.drop_duplicates(subset="student_id", keep="first")

# Handle missing values using median
numeric_columns1 = df1.select_dtypes(include=np.number).columns

df1[numeric_columns1] = df1[numeric_columns1].fillna(
    df1[numeric_columns1].median()
)

numeric_columns2 = df2.select_dtypes(include=np.number).columns

df2[numeric_columns2] = df2[numeric_columns2].fillna(
    df2[numeric_columns2].median()
)

# Merge datasets
df = pd.merge(df1, df2, on="student_id", how="inner")

# Calculate average subject score
df["average_exam_score"] = df[
    ["math_score", "reading_score", "writing_score"]
].mean(axis=1)

# Performance classification
df["performance"] = np.where(
    df["average_exam_score"] >= 75,
    "Excellent",
    np.where(
        df["average_exam_score"] >= 50,
        "Average",
        "Needs Improvement"
    )
)

# Save cleaned dataset
df.to_csv("cleaned_student_data.csv", index=False)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nCleaned Dataset Shape:", df.shape)

print("\nPerformance Distribution:")
print(df["performance"].value_counts())

print("\nAverage Exam Score:", round(df["average_exam_score"].mean(), 2))

print("\nData cleaning completed successfully!")
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create visualization folder
os.makedirs("visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Subject-wise Average Marks
subjects = ["math_score", "reading_score", "writing_score"]

subject_avg = df[subjects].mean()

plt.figure(figsize=(8, 5))
subject_avg.plot(kind="bar", color=["royalblue", "mediumseagreen", "orange"])

plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("visualizations/subject_average.png")
plt.close()


# 2. Attendance vs Exam Performance
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="attendance_percent",
    y="average_exam_score",
    hue="performance"
)

plt.title("Attendance vs Academic Performance")
plt.xlabel("Attendance Percentage")
plt.ylabel("Average Exam Score")
plt.tight_layout()

plt.savefig("visualizations/attendance_performance.png")
plt.close()


# 3. Performance Distribution
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="performance",
    hue="performance",
    palette="viridis",
    legend=False
)

plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")
plt.tight_layout()

plt.savefig("visualizations/performance_distribution.png")
plt.close()


# 4. Correlation Heatmap
plt.figure(figsize=(9, 6))

correlation = df[
    [
        "attendance_percent",
        "study_hours_weekly",
        "quiz_average_10",
        "midterm_marks_30",
        "final_marks_50",
        "math_score",
        "reading_score",
        "writing_score",
        "average_exam_score"
    ]
].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Academic Performance Correlation Heatmap")
plt.tight_layout()

plt.savefig("visualizations/correlation_heatmap.png")
plt.close()

print("\nAll 4 visualization charts generated successfully!")
print("Check the visualizations folder.")