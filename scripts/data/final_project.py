import os
import sqlite3
import pandas as pd

# Base directory (same as before)
BASE_DIR = r"C:\Users\vijay\Desktop\employees_ automation"
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "company.db")

# Ensure data folder exists
os.makedirs(DATA_DIR, exist_ok=True)

# --- 1️⃣ Create Database Connection ---
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

print("✅ Connected to Database:", DB_PATH)

# --- 2️⃣ Create Employees Table ---
cursor.execute("""
CREATE TABLE IF NOT EXISTS Employees (
    EmpID INTEGER PRIMARY KEY,
    Name TEXT,
    Department TEXT,
    Salary REAL
)
""")
conn.commit()

print("📦 Table 'Employees' created (if not exists).")

# --- 3️⃣ Insert Sample Data ---
sample_data = [
    (101, 'Vijay', 'HR', 50000),
    (102, 'Rahul', 'IT', 60000),
    (103, 'Neha', 'Finance', 55000),
    (104, 'Anita', 'IT', 65000)
]

cursor.executemany("INSERT OR IGNORE INTO Employees VALUES (?, ?, ?, ?)", sample_data)
conn.commit()

print("✅ Sample data inserted.\n")

# --- 4️⃣ Fetch Data into Pandas ---
df = pd.read_sql_query("SELECT * FROM Employees", conn)
print("📊 Employee Data from SQL:\n", df)

# --- 5️⃣ Analysis using Pandas ---
# Filter employees with salary > 55,000
high_salary = df[df["Salary"] > 55000]
print("\n💰 Employees with Salary > 55,000:\n", high_salary)

# Department-wise summary
summary = df.groupby("Department")["Salary"].agg(["mean", "min", "max", "count"])
print("\n📈 Department-wise Summary:\n", summary)

# --- 6️⃣ Export Reports ---
high_salary.to_csv(os.path.join(DATA_DIR, "SQL_high_salary.csv"), index=False)
summary.to_csv(os.path.join(DATA_DIR, "SQL_department_summary.csv"))

print("\n✅ Reports exported to 'data' folder.")

# --- 7️⃣ Close Database Connection ---
conn.close()
print("\n🔒 Database connection closed successfully.")
