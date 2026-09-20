'''# Create 2 lists from a given list where
# 1st list will contain all the odd numbers from the original list and
# the 2nd one will contain all the even numbers

L = [1,2,3,4,5,6]
odd_list = []
even_list = []

for num in L:
    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)

print("Odd numbers:", odd_list)
print("Even numbers:", even_list)

# How to take list as input from user

n = int(input("How many numbers do you want to enter? "))

L = []

for i in range(n):
    num = int(input(f"Enter number {i + 1}: "))
    L.append(num)

print("List of numbers:", L)

# Write a program to merge 2 list without using the + operator
L1 = [1,2,3,4]
L2 = [4,5,6,7,8]

for i in L1:
    L2.append(i)
print("Merged list:", L2)


# Write a program to replace an item with a different item if found in the list
L = [1,2,3,4,5,3]
# replace 3 with 300
L[L.index(3)] = 300
print("Modified list:", L)

'''

# Write a program to remove duplicate items from a list

from itertools import count


L = [8,1,2,1,2,3,4,5,5,3,4]

new_list = []

for i in L:
    if i not in new_list:
        new_list.append(i)

print("List after removing duplicates:", new_list)
