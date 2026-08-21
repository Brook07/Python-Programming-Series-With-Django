'''#Basic examle of for loop in python
number = {1, 2, 3, 4, 5}

for num in number:
    print(num)

#Sum sequence of numbers using for loop

num = int(input("Enter a number: "))
fact = 1
result = 0

for i in range(1, num + 1):
    fact = fact * i
    result = result + i/fact

print(result) 
'''

'''
#### For loop vs While loop (When to use what?)

- Use a **for loop** when you know in advance how many times you need to iterate (e.g. iterating over a known range, string, or list).
- Use a **while loop** when the number of iterations is not known beforehand and depends on a condition being true (e.g. keep asking for input until the user enters 0).
'''
#Nested for loop example
for i in range(1, 4):
    for j in range(1, 4):
        print(i,j)

#for loop with pattern printing
for i in range(1,6): #i = row 
    for j in range(1,i+1):  #coloumn
        print("*", end="")
    print()

#for loop with number pattern printing
rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()