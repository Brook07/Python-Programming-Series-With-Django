'''#function basic

name = input("Enter your name: ")

def greet(name):
    print("Hello, " + name + "!")  

greet(name)
'''

#is even or odd
def is_even_or_odd(num):
    if type(num) == int:
        if num % 2 == 0:
            return 'even'
        else:
            return 'odd'
    else:
        return 'Please enter a valid integer.'

for i in range(1, 11):
    print(f"{i} is {is_even_or_odd(i)}")

#fday 7