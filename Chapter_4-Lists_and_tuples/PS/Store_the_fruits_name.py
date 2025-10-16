# Program to store 5 fruits entered by the user in a list

fruits = []

print("Enter any 5 fruit names : ")

for i in range(5):
    fruit = input(f"{i+1}.")
    fruits.append(fruit)

print("The List of the fruit names are :")
print(fruits)