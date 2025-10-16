import sqlite3
import pandas as pd

# 1️⃣ Connect to SQLite database (or create one)
conn = sqlite3.connect('employees.db')
cursor = conn.cursor()

# Optional: Create a sample table and insert data
cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary REAL
)
''')

# Insert sample data (skip if table already has data)
sample_data = [
    (1, 'Alice', 'HR', 60000),
    (2, 'Bob', 'IT', 75000),
    (3, 'Charlie', 'Finance', 70000),
    (4, 'David', 'IT', 80000),
    (5, 'Eve', 'HR', 65000)
]
cursor.executemany('INSERT OR IGNORE INTO employees VALUES (?, ?, ?, ?)', sample_data)
conn.commit()

# 2️⃣ Fetch data into a Pandas DataFrame
df = pd.read_sql_query("SELECT * FROM employees", conn)
print("✅ Data fetched from SQL:\n", df)

# 3️⃣ Analyze / process with Pandas
# Example: Average salary by department
avg_salary = df.groupby('department')['salary'].mean().reset_index()
print("\n📊 Average salary by department:\n", avg_salary)

# 4️⃣ Export results automatically
avg_salary.to_csv('avg_salary_by_department.csv', index=False)
print("\n✅ Exported analysis to 'avg_salary_by_department.csv'")

# Close the connection
conn.close()
