"""
Dictionary Operations in Python
1.Membership Operators
2. Iteration
"""

dict1 = {
    'name':'nitish',
    'age':32,
    'gender':'male'
    }

print('name' in dict1)  # Output: True

for i in dict1:
    print(i, dict1[i])  # Output: name nitish, age 32, gende