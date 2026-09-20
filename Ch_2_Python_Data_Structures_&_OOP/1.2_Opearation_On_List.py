#Operation on list
# 1.Arithmentic
# 2.Membership
# 3.Loop


print("Arithmetic operation on list")
L1 = [1, 2, 3, 4]
L2 = [5, 6, 7, 8]

print(L1 + L2)  # Concatenates the two lists L1 and L2
print(L1 * 2)   # Repeats the list L1 two times


#membership operation on list
l3 = [1, 2, 3, 4, 5]
print(1 in l3)  # Checks if 1 is present in the list l

l4 = [[1,2],[3,4]]
print([1,2] in l4)  # Checks if the sublist [1,2] is present in the list l4

#function in list

l5 = [1, 2, 3, 4, 5]
print(len(l5))  # Prints the length of the list l5
# ASCII value of the elements in the list l5 is used to determine the maximum and minimum values
print(max(l5))  # Prints the maximum value in the list l5 based on the ASCII value of the elements=
print(min(l5))  # Prints the minimum value in the list l5 based on the ASCII value of the elements
print(sum(l5))  # Prints the sum of all values in the list l5

#sorted function prints the work only on the copy of the list and does not modify the original list. The sort() method modifies the original list in place and returns None.

print(sorted(l5))  # Prints a sorted version of the list l5 without modifying the original list
print(l5)  # Prints the original list l5 to show that it has not been modified by the sorted() function


print(l5.sort()) # Sorts the list l5 in place and returns None. The correct way to sort the list l5 in place is to use l5.sort().

#count function
L6 = [1, 2, 3, 4, 5]
L6.count(3)  # Counts the number of occurrences of the value 3 in the list L6

#index function
L7 = [1, 2, 3, 4, 5]
print(L7.index(3))  # Prints the index of the first occurrence of the value 3 in the list L7

#reverse function
L8 = [1, 2, 3, 4, 5]
L8.reverse()  # Reverses the order of elements in the list L8 in place
print(L8)  # Prints the modified list L8 after reversing it



#copy function
# copy -> shallow
L = [2,1,5,7,0]
print(L)
print(id(L))
L1 = L.copy()
print(L1)
print(id(L1)) 


