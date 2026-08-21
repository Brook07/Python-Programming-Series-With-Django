import pandas as pd

data_1 = {
    "Name": ['Alice', 'Bob', 'Charlie', 'David', 'Emma', 'Frank', 'Grace', 'Henry'],
    "Age": [25, 30, 35, 28, 32, 29, 27, 31],
    "Salary": [45000, 55000, 65000, 48000, 58000, 52000, 47000, 60000],
    "Performance_Score": [85, 90, 88, 82, 91, 87, 84, 89]
}

df = pd.DataFrame(data_1)
print("Before the update:")
print(df)

#.loc
# df.loc[<row_index>, <column_name>] = <new_value>
df.loc[0, 'Salary'] = 70000  # Update Charlie's salary
df.loc[4, 'Performance_Score'] = 95  # Update Emma's performance
print("\nAfter the update:")
print(df)


#dropping a column from the data frame
df.drop('Age',axis=1, inplace=True)
print("\nAfter dropping the 'Age' column:")
print(df)