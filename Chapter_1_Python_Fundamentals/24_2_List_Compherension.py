'''#list compherension - It is a concise way to create lists in Python. It allows you to generate a new list by applying an expression to each item in an existing iterable (like a list, tuple, or string) and optionally filtering the items based on a condition.

#for eg
L = []

for i in range(10):
    L.append(i**2)  # Appends the square of each number from 0 to 9 to the list L

print (L)  # Prints the list L containing the squares of numbers from 0 to 9
'''

L = [i**2 for i in range(10)]  # Creates a new list containing the squares of numbers from 0 to 9 using list comprehension
print(L)  # Prints the list L containing the squares of numbers from 0 to 9
