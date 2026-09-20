import pandas as pd

data = {
    "Name": ['Alice', 'Utsav', 'Charlie', 'David', 'Emma', 'Frank', 'Grace', 'Henry'],
    "Age": [25, None, 35, 28, 32, 29, 27, 31],
    "Salary": [45000, None, 65000, 48000, 58000, 52000, 47000, 60000],
    "Performance_Score": [85, None, 88, 82, 91, 87, 84, 89]
}

df = pd.DataFrame(data)
print(df)

print("\nMissing values count:")
print(df.isnull().sum())


"""#dropping rows with missing values

df.dropna(inplace=True)
print("\nAfter dropping rows with missing values:")
print(df)"""


"""#filling missing values with a specific value 

df.fillna(0, inplace=True)
print("\nAfter filling missing values with 0:")
print(df)
"""

#filling missing values with the mean of the column
df.fillna({
    'Age': df['Age'].mean(),
    'Salary': df['Salary'].mean(),
    'Performance_Score': df['Performance_Score'].mean()
}, inplace=True)
print("\nAfter filling missing values with the mean:")
print(df)