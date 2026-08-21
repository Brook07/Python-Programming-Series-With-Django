num = 123
total = 0

while(num > 0):
    rem = num % 10
    total = total + rem
    num = num // 10

print(f"Sum of digits : {total}")