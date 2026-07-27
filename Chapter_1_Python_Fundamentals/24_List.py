'''#print the address of the list and its elements

L = [1,2,3,4,5]

print(id(L))  # Prints the memory address of the list L
print(L)      # Prints the contents of the list L

print(id(1))  # Prints the memory address of the integer 1
print(id(2))  # Prints the memory address of the integer 2

print(L[0])  # Prints the first element of the list L

print(id(L[0]))  # Prints the memory address of the first element of the list L


#creation of list 

print([]) # Prints an empty list


#1D list
print([1,2,3,4,5]) # Prints a list with elements 1, 2, 3, 4, and 5

#2d list
print([[1,2],[4,5],5,6]) # Prints a 2D list with two sublists

#3d list
print([[[1,2],[4,5]],[[6,7],[8,9]]]) # Prints a 3D list with two 2D sublists

#heterogeneous list
print([1,2,3,4,5,"hello",True]) # Prints a heterogeneous list containing integers, a string, and a boolean

#type conversion 
print(list("hello")) # Converts the string "hello" into a list of its characters and prints it

'''