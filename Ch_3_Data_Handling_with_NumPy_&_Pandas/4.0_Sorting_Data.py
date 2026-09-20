import pandas as pd
"""
data_1 = {
    "Name": ['Alice', 'Bob', 'Charlie', 'David', 'Emma', 'Frank', 'Grace', 'Henry'],
    "Age": [25, 30, 35, 28, 32, 29, 27, 31],
    "Salary": [45000, 55000, 65000, 48000, 58000, 52000, 47000, 60000],
}

df = pd.DataFrame(data_1)
print("Before sorting:")
print (df)


df.sort_values(by='Salary', ascending=False, inplace=True)
print("\nAfter sorting by Salary in descending order:")
print(df)
"""

data = {
    "Name": ['Alice', 'Bob', 'Charlie'],
    "Age": [30, 25, 35],
    "Salary": [55000, 45000, 65000]
}

df = pd.DataFrame(data)
df.sort_values(by=["Age", "Salary"], ascending=[True, False], inplace=True)
print('Sorted by Age (Ascending) and Salary (Descending)')
print(df)