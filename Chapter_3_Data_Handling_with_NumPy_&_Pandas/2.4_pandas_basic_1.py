import pandas as pd

"""# creating a data frame 
data = {'Name': ['John', 'Anna', 'Peter', 'Linda'],
        'Age': [25, 30, 35, 28],
        'City': ['New York', 'Paris', 'London', 'Tokyo']}
df = pd.DataFrame(data)
print(df)

#exporting data to csv and excel

df.to_csv('./test_files/data.csv', index=False)

df.to_excel('./test_files/data.xlsx', index=False)

df.to_json('./test_files/data.json', orient='records', lines=True)"""

data_1 = {
    "Name": ['Alice', 'Bob', 'Charlie', 'David', 'Emma', 'Frank', 'Grace', 'Henry'],
    "Age": [25, 30, 35, 28, 32, 29, 27, 31],
    "Salary": [45000, 55000, 65000, 48000, 58000, 52000, 47000, 60000],
    "Performance_Score": [85, 90, 88, 82, 91, 87, 84, 89]
}

df = pd.DataFrame(data_1)
print(df)

print("----------------------------------------------------------------")

#Adding a new coloumn to the data frame which is 10% of the salary
df['Bonus'] = df['Salary'] * 0.1
print(df)

print("----------------------------------------------------------------")
#inserting a new coloumn at a specific position in the data frame

df.insert(0, 'Employee_ID', [101, 102, 103, 104, 105, 106, 107, 108])
print(df)

