'''
Some of the common operaors in python are :
1.arithmetic operators : +, -, *, /,etc.
2.assignments operators : =, +=, -=, etc.
3.comparison operators : ==, >, >=, <, !=, etc.
4.logical operators : and ,or ,not
'''


# Arithmetic Operation

a = 8 
b = 6 
c = a + b
print (c)

# Assignment Operators
a = 8-5 # assign 8-5 in a 
print(a)
b = 4
b += 3 # Increment the value of b by 3 and then assign it to b
b -= 3 # Decrease the value of b by 3 and then assign it to b
print (b)

 # Comparision Operators

u = 3<1
p = 4<=7
y = 4!=8
print(u,p,y)

# Logical Operators

e = True or False
print(e)

#truth table of or 
print ("The truth table of or is :\n")
print ("True or False is ", True or False )
print ("True or True is ", True or False )
print ("False or True is ", False or True )
print ("False or False is ", False or False )

#Truth table of 'and'
print ("\nThe truth table of and is : \n")
print ("True and  False is ", True and False )
print ("True and  True is ", True and True )
print ("False and True is ", False and True )
print ("False and False is ", False and False)

# not 
print("\n")
print (not(True))