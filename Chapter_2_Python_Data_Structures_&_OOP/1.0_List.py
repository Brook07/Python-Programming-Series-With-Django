#print the address of the list and its elements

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




#zip 

L1 = [1, 2, 3, 4]
L2 = [-1, -2, -3, -4]

result = zip(L1, L2)
print(result)

print(list(zip(L1, L2)))  # Converts the zip object into a list of tuples and prints it

for L1, L2 in zip(L1, L2):  # This line is incomplete and will raise a syntax error if executed
    print(L1 + L2)  # This line will print the sum of each pair of elements

L = [print,1, 1.4, "hello", True]  # Creates a heterogeneous list containing a function, an integer, a float, a string, and a booleen


L1 = [1, 2, 3, 4]

L1[1:3] = [5, 6]  # Replaces the elements at index 1 and 2 with 5 and 6
print(L1)  # Prints the modified list L1

#Advantages of list over array
"""
1. Lists are mutable, meaning their elements can be changed after creation.
2. Lists can contain elements of different data types.
3. Lists have a dynamic size, meaning they can grow or shrink as needed.
4. Lists provide a simple and intuitive way to store and manipulate collections of data.
5. Lists have built-in methods for common operations like appending, removing, and sorting elements.
"""


L3 = [[[1,2],[3,4],[5,6]]]
print(L3[0][1][1])  # Accesses and prints the element 4 from the 3D list L3

print(L3[-1][1][0])  # Accesses and prints the element 5 from the 3D list L3

L4 = [1,2,3,4,5]
print(L4[::-1])  # Prints the 3D list L4 in reverse order   


#Append and extend

L5 = [7, 8, 9]
L5.append(10)  # Appends the element 10 to the end of the list L5
print(L5)  # Prints the modified list L5

L5.extend([11, 12, 13])  # Extends the list L5 by appending elements from another list
print(L5)  # Prints the modified list L5 after extending it

#insert - this method inserts an element at a specified index in the list
L5.insert(1, 15)  # Inserts the element 15 at index 1
print(L5)  # Prints the modified list L5



#editing items in list

L6 = [1, 2, 3, 4, 5]
L6[2] = 10  # Changes the third element of the list L6
L6[0] = 20  # Changes the first element of the list L6 to 20
L6[1:3] = [30, 40]  # Changes the elements at index 1 and 3 of the list L5 to 30 and 40 respectively
print(L6)  # Prints the modified list L6



#Deleting items from a list
 
L7 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

del L7[4]  # Deletes the element at index 4 from the list L7
del L7[1:3]  # Deletes the elements at index 1 and 2 from the list L7
print(L7)  # Prints the modified list L7 after deleting the element at index    

L7.remove(9)  # Removes and returns the element at index 2 from the list L7
print(L7)  # Prints the removed element     

popped_element = L7.pop(9)  # Removes and returns the element at index 2 from the list L7
print(popped_element)  # Prints the removed element

#clear - this method removes all elements from the list

L8 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
L8.clear()  # Removes all elements from the list L8
print(L8)  # Prints the empty list L8 after clearing it
    


#disadvantages of list in python 
#1. Lists are not as efficient as arrays for numerical computations, especially for large datasets.
#2. Lists can consume more memory than arrays, as they store additional information for each element.
#3. Lists do not support vectorized operations, which can make certain computations slower compared to using arrays.
#4. List are Slower than arrays for certain operations, such as searching and sorting, due to their dynamic nature and lack of optimization for specific data types.