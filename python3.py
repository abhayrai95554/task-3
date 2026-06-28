# ==========================================
# Data Analysis using Pandas
# ==========================================

import pandas as pd

try:
    # Load the CSV dataset
    df = pd.read_csv("employees.csv")

    # Display the first 5 rows
    print("=== Dataset Preview ===")
    print(df.head())

    # Display dataset information
    print("\n=== Dataset Information ===")
    print(df.info())

    # Check for missing values
    print("\n=== Missing Values ===")
    print(df.isnull().sum())

    # -----------------------------
    # Data Cleaning
    # -----------------------------
    # Fill missing Age with average Age
    df["Age"] = df["Age"].fillna(df["Age"].mean())

    # Fill missing Salary with average Salary
    df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

    print("\nMissing values have been cleaned.")

    # -----------------------------
    # Filtering
    # -----------------------------
    print("\n=== Employees with Salary > 60000 ===")
    high_salary = df[df["Salary"] > 60000]
    print(high_salary)

    # -----------------------------
    # Grouping & Aggregation
    # -----------------------------
    print("\n=== Average Salary by Department ===")
    print(df.groupby("Department")["Salary"].mean())

    print("\n=== Maximum Salary by Department ===")
    print(df.groupby("Department")["Salary"].max())

    print("\n=== Employee Count by Department ===")
    print(df.groupby("Department").size())

except FileNotFoundError:
    print("Error: employees.csv not found.")

except Exception as e:
    print("An error occurred:", e)