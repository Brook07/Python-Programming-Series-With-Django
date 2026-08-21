'''#multiplication of a number using while loop

num = int(input("Enter a number : "))

i = 1
while i <= 10:
    print(num, '*', i, '=', num * i)
    i += 1

#addition of given all digits of number using while loop

num1 = int(input("Enter a number : "))
total = 0
while num1 > 0:
    rem = num1 % 10
    total =  total + rem
    num1 = num1 // 10

print("Sum of digits is : ", total)

#keep accepting the number from user until user enters 0 using while loop

total = 0
count = 0

x = int(input("Enter a number (0 to exit): "))
while x != 0:
    total += x
    count += 1
    x = int(input("Enter a number (0 to exit): "))

print("Total is : ", total)
print("Count is : ", count)
print("Average is : ", total / count)
'''

#while loop with else statement
x = 1

while x < 3:
  print(x)
  x += 1

else:
  print('limit crossed')