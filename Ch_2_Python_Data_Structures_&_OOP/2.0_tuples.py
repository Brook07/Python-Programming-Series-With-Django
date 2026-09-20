#Tuples are immutable sequences, typically used to store collections of heterogeneous data. Tuples are defined by enclosing the elements in parentheses ().

# Creating a tuple:
T = (1, 2, 3, 4, 5)
print(T)  # Prints the tuple T


# empty
t1 = (1)
print(t1)
# create a tuple with a single item
t2 = ('hello',)
print(t2)
print(type(t2))
# homo
t3 = (1,2,3,4)
print(t3)
# hetro
t4 = (1,2.5,True,[1,2,3])
print(t4)
# tuple
t5 = (1,2,3,(4,5))
print(t5)
# using type conversion
t6 = tuple('hello')
print(t6)

#accesing items in tuple 
t3 = (1,2,3,4)
print(t3)
print(t3[0])
print(t3[-1])

#slicing
t4 = (1,2,3,4,5)
print(t4[1:4])
print(t4[:3])
print(t4[2:5])

#print(t3)
# t3[0] = 100  # This would raise a TypeError since tuples are immutable
# immutable just like strings


#print(t3)
# not possible

# + and *
t1 = (1,2,3,4)
t2 = (5,6,7,8)

print(t1 + t2)

print(t1*3)
# membership
print(1 in t1)
# iteration
for i in t1:
  print(i)


  