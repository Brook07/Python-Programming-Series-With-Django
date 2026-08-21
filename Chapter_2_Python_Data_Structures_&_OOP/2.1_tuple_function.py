
# len/sum/min/max/sorted
t = (1,2,3,4)
print(len(t))
print(sum(t))
print(min(t))
print(max(t))
print(sorted(t,reverse=True))


'''
#difference between tuple and list 
1.syntax: tuple is defined by () and list is defined by []
2. mutability: tuple is immutable and list is mutable   
3. performance: tuple is faster than list because of immutability
4.built-in functions: tuple has less built-in functions than list because of immutability
5. memory: tuple uses less memory than list because of immutability
6. iteration: tuple is faster than list because of immutability
7. use case: tuple is used when the data is not going to change and list is used when the data is going to change
8. error: tuple will raise an error if you try to change the value of an element in the tuple and list will not raise an error if you try to change the value of an element in the list'''


#Using sys.getsizeof() to compare the memory usage of a list and a tuple with the same elements
import sys

L = list(range(1000))
T = tuple(range(1000))

print('List size',sys.getsizeof(L))
print('Tuple size',sys.getsizeof(T))


#append function in list and tuple
a = [1,2,3]
b = a

a.append(4)
print(a)
print(b)


# tuple unpacking
a,b,c = (1,2,3)
print(a,b,c)

#assingment of tuple to variables
a = 1
b = 2
a,b = b,a

print(a,b)

#* is used to unpack the remaining elements of the tuple into a list. In this case, a and b are assigned the first two elements of the tuple, and the remaining elements are assigned to the list others.
a,b,*others = (1,2,3,4)
print(a,b)
print(others)