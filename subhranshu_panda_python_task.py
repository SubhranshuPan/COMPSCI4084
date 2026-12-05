import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

# task 1a : Load and print shape
df = pd.read_csv("employee_training.csv")
print(df.shape)

df_1 = pd.read_csv("employee_performance.csv")
print(df_1.shape)

print(df.duplicated().sum())  # how many duplicate rows
before = len(df)
df = df.drop_duplicates()
print("Duplicate rows removed : ", before - len(df))


merged = pd.merge(df, df_1, on='Employee_ID')
print(merged.head(5))

# Task 1b: 
plt.figure()
plt.scatter(merged['Training_Hours'], merged['Performance_Score'], alpha=0.5)
plt.title("Training Hours and Performance Score")
plt.xlabel("Training Hours")
plt.ylabel("Performance Score")
plt.show()

merged.boxplot(column='Performance_Score', by='Department', grid=True, figsize=(6,4))
plt.suptitle('')
plt.title('Performance Score by Department')
plt.xlabel('Department')
plt.ylabel('Performance Score')
plt.show()

# Task 2:
import sqlite3
conn = sqlite3.connect("EmployeeTrainingDB.db")
cursor = conn.cursor()

cursor.execute("""
        CREATE TABLE IF NOT EXISTS Performance (
            Employee_ID TEXT PRIMARY KEY,
            Department TEXT,
            Training_Hours REAL,
            Session_Attended INTEGER,
            Performance_Score INTEGER
        )
""")

merged.to_sql("Performance", conn, if_exists="replace", index=False)
conn.commit()

cursor.execute("SELECT COUNT(*) FROM Performance")
print("Rows inserted: ", cursor.fetchone()[0])

selected_department = "IT"

cursor.execute("SELECT * FROM Performance WHERE Department = ?", (selected_department,))
print("IT Employees: \n")
for row in cursor.fetchall():
    print(row)

cursor.execute("UPDATE Performance SET Performance_Score = 78 WHERE Employee_ID = 'E104'")
conn.commit()


cursor.execute("""SELECT Employee_ID, Department, Performance_Score FROM Performance
                    WHERE Performance_Score >= 70
                    ORDER BY Performance_Score ASC""")
print("Employees with Performance_Score >= 70: \n")
for row in cursor.fetchall():
    print(row)

sql = """SELECT Employee_ID, Department, Performance_Score FROM Performance
                    WHERE Performance_Score >= 70
                    ORDER BY Performance_Score ASC"""

result = pd.read_sql(sql, conn)
result.to_csv("high_performance_employees.csv", index=False)
conn.close()


# Task 3
import torch
import torch.nn as nn
import torch.optim as optim
class PerformanceNet(nn.Module):
    def __init__(self):
        super().__init__()

    def forward(self, x):
        return x

model = nn.Sequential(nn.Linear(6, 12), nn.ReLU(), nn.Linear(12, 6), nn.ReLU(), nn.Linear(6, 1))

loss_fn = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)
print(model)

X = torch.randn(180, 6)
w = torch.tensor([2,0, -1.0, 0.5, 3.0, 1.5, 1.0]).reshape(6, 1)
b = 1.5
noise = 0.1 * torch.randn(180, 1)

y = X @ w + b + noise

print(X.shape, y.shape)


losses = []
for epoch in range(20):
    optimizer.zero_grad()
    output = model(X)
    loss = loss_fn(output, y)
    loss.backward()
    optimizer.step()
    losses.append(loss.item())
    print(f"Epoch {epoch + 1:.2d}/20 | Loss = {loss.item():.4f}")




