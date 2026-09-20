'''
#Set is unordered collection of unique elements. It is mutable, meaning you can add or remove elements from a set after it has been created. Sets are defined using curly braces {} or the set() constructor.

#characteristics of set
1. Unordered: Sets do not maintain any order of elements. The order in which elements are added to a set is not necessarily the order in which they will be stored or retrieved.
2. Unique Elements: Sets automatically eliminate duplicate elements. If you try to add a duplicate element to a set, it will be ignored.
3. Mutable: Sets are mutable, meaning you can add or remove elements from a set after it has been created. However, the elements themselves must be immutable (e.g., numbers, strings, tuples).
4. No Indexing: Sets do not support indexing or slicing like lists or tuples. You cannot access elements in a set using an index.
5. Set Operations: Sets support various mathematical operations such as union, intersection, difference, and symmetric difference. These operations can be performed using operators or methods.

#creating a set

s = {}
print(type(s))  # Output: <class 'dict'>
print(s)  # Output: {}

s1 = set()
print(type(s1))  # Output: <class 'set'>
print(s1)  # Output: set()

# del
s = {1,2,3,4,5}

s.discard(5)
# print(s)
print(s)

s.remove(5)
print(s)

s.pop()
print(s)

s.clear()
print(s)


s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}

print(s1 ^ s2)  # Symmetric difference of s1 and s2
'''

# union/update
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}

# s1 | s2
s1.union(s2) #s1 ma temporary union of s1 and s2
print(s1)
s1.update(s2) #s1 ma s2 ko elements add garne permanently
print(s1)
print(s2)

'''
#accessing elements in set
s1 = {1,2,3,4}
# s1[0:3]  # This will raise a TypeError since sets do not support indexing
for element in s1:
    print(element)
    '''


"""
Editing items in a set is not possible because sets are unordered collections of unique elements. You cannot access or modify individual elements in a set using indexing or slicing like you can with lists or tuples. However, you can add or remove elements from a set using methods like add(), remove(), discard(), and pop().
s1 = {1,2,3,4}
s1[0] = 100  # This will raise a TypeError since sets do not support indexing or item assignment
s1[0:2] = {100,200}  # This will also raise a TypeError since sets do not support slicing or item assignment
"""


#adding elements in set
S = {1,2,3,4}
# add
# S.add(5)
# print(S)
# update
S.update([5,6,7])
print(S)

# deleting elements in set
s = {1,2,3,4,5}
# print(s)
# del s[0]
# print(s)
# discard
# s.discard(50)
# print(s)
# remove
# s.remove(50)
# print(s)
# pop
# s.pop()
# clear
s.clear()
print(s)