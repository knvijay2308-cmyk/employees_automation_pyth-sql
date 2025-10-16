import os
import pandas as pd

# Correct base directory — matches your real folder name
BASE_DIR = r"C:\Users\vijay\Desktop\employees_ automation"
DATA_DIR = os.path.join(BASE_DIR, "data")

# Create folder if missing
os.makedirs(DATA_DIR, exist_ok=True)

# Sample data
data = {
    "EmpID": [101, 102, 103, 104],
    "Name": ["Vijay", "Rahul", "Neha", "Anita"],
    "Salary": [50000, 60000, 55000, 65000]
}

df = pd.DataFrame(data)
df.to_csv(os.path.join(DATA_DIR, "employees.csv"), index=False)

print("✅ CSV file created successfully at:", os.path.join(DATA_DIR, "employees.csv"))

