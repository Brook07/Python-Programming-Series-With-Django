# 1. Basic if Statement
print("=== 1. Basic if Statement ===")
budget = 150
jersey_price = 100
if jersey_price <= budget:
    print("You can buy this jersey!")

#if...else Statement
print("\n=== 2. if...else Statement ===")
budget = 150 
item_price = 200
if item_price <= budget:
    print("You can buy this item!")
else:
    print("You cannot buy this item!")

#elif Statement
print("\n=== 3. elif Statement ===")
print("Enter your marks :")
grade = int(input())
if grade >= 90:
    print("You got an A+ grade!")
elif grade >= 80:
    print("You got a A grade!")
elif grade >= 70:
    print("You got a B+ grade!")
elif grade >= 60:
    print("You got a B grade!")
elif grade >= 50:
    print("You got an C+ grade!")
elif grade <= 40:
    print("You are failed!")

##Nested if Statement
# 4. Nested if Statement
print("=== 4. Nested if Statement ===")
budget = 150
item_price = 120
item_in_stock = True
is_member = True

if item_in_stock:
    print("Item is available.")
    if budget >= item_price:
        print("You can buy the item.")
        if is_member:
            print("You get a 10% member discount!")
        else:
            print("No member discount available.")
    else:
        print("You do not have enough money to buy this item.")
else:
    print("Sorry, the item is out of stock.")

# Login And Authentication Example
# Correct PIN: 4321

pin = input("Enter your ATM PIN: ")

if pin == "4321":
    print("Access granted. Welcome!")

else:
    print("Incorrect PIN.")
    pin = input("Please enter your PIN again: ")

    if pin == "4321":
        print("Access granted. Welcome!")
    else:
        print("Your account has been temporarily locked.")

# ----------------------------------------
# Find the Smallest Number
# ----------------------------------------

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))

if a < b and a < c:
    print("The smallest number is:", a)
elif b < c:
    print("The smallest number is:", b)
else:
    print("The smallest number is:", c)

