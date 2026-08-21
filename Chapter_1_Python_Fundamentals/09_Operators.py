#Math Operartors in Python
print("Arithmetic Operators in Python") 
a = 10
b = 7

print(f"10 + 7 : {a + b}") #addition   f-formatted string
print(f"10 - 7 : {a - b}")  #subtraction
print(f"10 * 7 : {a * b}")  #multiplication
print(f"10 / 7 : {a / b}")  #division
print(f"10 // 7 : {a // b}") #floor division
print(f"10 % 7 : {a % b}")  #modulus    
print(f"10 ** 7 : {a ** b}") #exponentiation    10^7

#Assignment Operators in Python
print("\nAssignment Operators in Python") 
n = 9

print(f"Start with {n}")
n += 1
print(f"After n += 1 : {n}")
n -= 1
print(f"After n -= 1 : {n}")
n *= 2
print(f"After n *= 2 : {n}")
n /= 2
print(f"After n /= 2 : {n}")

###Comparison Operators (Checking Conditions)
print("3. COMPARISON OPERATORS")
marks = float(input("Enter your marks: "))
marks_obtain = 67
print(f"marks == 40: {marks == marks_obtain}")  # Equal to
print(f"marks != 40: {marks != 40}")  # Not equal to
print(f"marks > 40: {marks > 40}")    # Greater than
print(f"marks < 40: {marks < 40}")    # Less than
print(f"marks >= 40: {marks >= 40}")  # Greater or equal
print(f"marks <= 40: {marks <= 40}")  # Less or equal

#Logical Operators (Combining Conditions)
print("4. LOGICAL OPERATORS")
has_ticket = True
has_wallet = False
print(f"AND (both true): {has_ticket and has_wallet}") #Flse
print(f"OR (at least one true): {has_ticket or has_wallet}") #True
print(f"NOT (reverse): {not has_ticket}")

#eg of logical operators
age = int(input("Enter your age :"))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

#Not Operators
print("5. NOT OPERATORS")

a = True 
b = False
print(f"NOT a : {not a}") #False
print(f"NOT b : {not b}") #True


# Integer identity example
x = 20
y = 20
print(x is y) #here "is" is a keyword
z = x
print(z is x)
print(id(x))
print(id(y))
print(id(z))

#6. Membership Operators (In Collection Check)

print("6. MEMBERSHIP OPERATORS")
my_list = [1, 2, 3, 4, 5]   
print(f"Is 3 in my_list? : {3 in my_list}") #True
print(f"Is 6 not in my_list? : {6 not in my_list}") #true

# Registered-user login example
reg_user = ["utsav", "lujaw", "sushil", "masto"]

name = input("Enter your name: ")

if name in reg_user:
    print("Access granted. Welcome bro")
else:
    print("Access denied. You are not registered.")

#Bitwise Operators (Binary Operations)
print("7. BITWISE OPERATORS")   
x = 10  # Binary: 1010
y = 4   # Binary: 0100
print(f"x & y : {x & y}")  # Bitwise AND
print(f"x | y : {x | y}")  # Bitwise OR
print(f"x ^ y : {x ^ y}")  # Bitwise XOR
print(f"~x : {~x}")        # Bitwise NOT
print(f"x << 1 : {x << 1}") # Left shift
print(f"x >> 1 : {x >> 1}") # Right shift
