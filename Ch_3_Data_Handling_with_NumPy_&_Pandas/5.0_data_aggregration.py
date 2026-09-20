import pandas as pd

data_1 = {
    "Name": ['Alice', 'Bob', 'Charlie', 'David', 'Emma', 'Frank', 'Grace', 'Henry'],
    "Age": [25, 30, 35, 28, 32, 29, 27, 31],
    "Salary": [45000, 55000, 65000, 48000, 58000, 52000, 47000, 60000],
    "Performance_Score": [85, 90, 88, 82, 91, 87, 84, 89]
}

df = pd.DataFrame(data_1)

avg_salary = df['Salary'].mean()
print("Average Salary:")
print(avg_salary)

print("----------------------------------------------------------------")

df = pd.DataFrame(data_1)
grouped = df.groupby("Age")["Salary"].sum()
print("Total Salary by Age:")
print(grouped)