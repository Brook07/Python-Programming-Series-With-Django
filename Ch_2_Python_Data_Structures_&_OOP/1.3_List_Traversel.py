#there are two way to traverse a list in python
#1.itemwise traversal
#2.indexwise traversal

#itemwise traversal
L = [1,2,3,4,5]
for item in L:  # Iterates over each item in the list L
    print(item)  # Prints the current item in the iteration

#indexwise traversal
for i in range(len(L)):  # Iterates over the indices of the list L
    print(L[i])  # Prints the item at the current index i in the list L
