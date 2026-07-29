'''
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