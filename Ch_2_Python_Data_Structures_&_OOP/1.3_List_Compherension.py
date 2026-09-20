'''#list compherension - It is a concise way to create lists in Python. It allows you to generate a new list by applying an expression to each item in an existing iterable (like a list, tuple, or string) and optionally filtering the items based on a condition.

#for eg
L = []

for i in range(10):
    L.append(i**2)  # Appends the square of each number from 0 to 9 to the list L

print (L)  # Prints the list L containing the squares of numbers from 0 to 9


L = [i**2 for i in range(10)]  # Creates a new list containing the squares of numbers from 0 to 9 using list comprehension
print(L)  # Prints the list L containing the squares of numbers from 0 to 9


#scalar multiplication of list using list compherension
v = [1, 2, 3, 4, 5]  # Creates a list v containing the numbers from 1 to 5
x = 2  # Defines a scalar value x to multiply each element of the list v
result = [i * x for i in v]  # Creates a new list containing the result of multiplying each element of the list v by the scalar x
print(result)  # Prints the list result containing the products of each element in v multiplied by x


# Add squares
L = [1,2,3,4,5]

print([i**2 for i in L])
'''

# Print all numbers divisible by 5 in the range of 1 to 50

print([i for i in range(1,51) if i%5 == 0])  # Creates a new list containing all numbers from 1 to 50 that are divisible by 5 and prints it

# find languages which start with letter p
languages = ['java','python','php','c','javascript']

print([language for language in languages if language.startswith('p')])

# Nested if with List Comprehension
basket = ['apple','guava','cherry','banana']
my_fruits = ['apple','kiwi','grapes','banana']

# add new list from my_fruits and items if the fruit exists in basket and also starts with 'a'

print([fruit for fruit in my_fruits if fruit in basket if fruit.startswith('a')])

# cartesian products -> List comprehension on 2 lists together
L1 = [1,2,3,4]
L2 = [5,6,7,8]

print([i*j for i in L1 for j in L2])