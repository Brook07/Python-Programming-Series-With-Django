"""
Dictionary Functions in Python
1. get()
2. keys()
3. values()
4. items()
"""

dict1 = {
    'name':'nitish',
    'age':32,
    'gender':'male'
    }

dict2 = dict1.copy()
dict2['name'] = 'rahul'
print(dict1)  # Output: {'name': 'nitish', 'age': 32, 'gender': 'male
print(dict2)  # Output: {'name': 'rahul', 'age': 32, 'gender': 'male

dict1.get('name')  # Output: nitish
dict1.keys()  # Output: dict_keys(['name', 'age', 'gender'])
dict1.values()  # Output: dict_values([nitish, 32, male])
dict1.items()  # Output: dict_items([('name', 'nitish'), ('age', 32), ('gender', 'male


print(len(dict1))  # Output: 3
print(dict1.clear())  # Output: None