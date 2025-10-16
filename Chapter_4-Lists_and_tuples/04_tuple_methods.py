a = (1, 7, 4.5, "ronaldo", False) #tuples are unmutable
print(type(a))
print(a)

n = a.count(7) #Returns the number of times a specified value appears in the tuple
print(n)


x = a.index(4.5) #Returns the index of the first occurrence of a specified value
print(x)