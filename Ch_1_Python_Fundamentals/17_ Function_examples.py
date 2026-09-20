"""#function to check if a number is even or odd 
input_num = int(input("Enter a number: "))
def check_even_odd(num):
    if num == 0:
        return "Zero"
    elif num < 0:
        return "Negative"
    elif num % 2 == 0:
        return "Even"
    elif num % 2 == 1:
        return "Odd"
    else:
        return "Invalid input"
    
result = check_even_odd(input_num)
print(f"The number {input_num} is {result}.")   

#parameters and arguments in funciton
#default argument


#positional argument
from numpy import power

power(2,3) #2 is base and 3 is exponent

#keyword argument

#power(b=2, e=3) #b is base and e is exponent    

"""
           
    