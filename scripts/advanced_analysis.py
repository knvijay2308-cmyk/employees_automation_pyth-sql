import os
import pandas as pd

# Base directory (same as before)
BASE_DIR = r"C:\Users\vijay\Desktop\employees_ automation"
DATA_DIR = os.path.join(BASE_DIR, "data")

# Load data
csv_path = os.path.join(DATA_DIR, "employees.csv")
df = pd.read_csv(csv_path)

print("✅ Data Loaded Successfully\n")

# --- 1️⃣ SORTING ---
sorted_df = df.sort_values(by="Salary", ascending=False)
print("💼 Employees sorted by Salary (High to Low):")
print(sorted_df)

# --- 2️⃣ GROUPING ---
# Add Department info for better analysis
df["Department"] = ["HR", "IT", "Finance", "IT"]

grouped = df.groupby("Department")["Salary"].agg(["mean", "min", "max", "count"])
print("\n📊 Department-wise Salary Summary:")
print(grouped)

# --- 3️⃣ FILTERING + AGGREGATION ---
high_earners = df[df["Salary"] > 55000][["Name", "Salary", "Department"]]
print("\n💰 Employees earning more than 55,000:")
print(high_earners)

# --- 4️⃣ EXPORT ALL RESULTS ---
output_summary = os.path.join(DATA_DIR, "department_summary.csv")
output_high = os.path.join(DATA_DIR, "high_salary_report.csv")

grouped.to_csv(output_summary)
high_earners.to_csv(output_high, index=False)

print(f"\n✅ Reports generated successfully:")
print(f"   📁 {output_summary}")
print(f"   📁 {output_high}")
