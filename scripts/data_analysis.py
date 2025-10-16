import os
import pandas as pd

# Define data folder path (same as before)
BASE_DIR = r"C:\Users\vijay\Desktop\employees_ automation"
DATA_DIR = os.path.join(BASE_DIR, "data")

# Load the CSV file created earlier
csv_path = os.path.join(DATA_DIR, "employees.csv")
df = pd.read_csv(csv_path)

print("✅ Data successfully loaded!")
print("\n--- Employee Data ---")
print(df)

# Step 2: Filter employees with salary greater than 55,000
high_salary = df[df["Salary"] > 55000]
print("\n💰 Employees with salary > 55,000:")
print(high_salary)

# Step 3: Calculate average, min, max salary
print("\n📊 Salary Stats:")
print("Average Salary:", df["Salary"].mean())
print("Minimum Salary:", df["Salary"].min())
print("Maximum Salary:", df["Salary"].max())

# Step 4: Save filtered data to a new CSV file
output_path = os.path.join(DATA_DIR, "high_salary_employees.csv")
high_salary.to_csv(output_path, index=False)

print(f"\n✅ Filtered data saved to: {output_path}")
